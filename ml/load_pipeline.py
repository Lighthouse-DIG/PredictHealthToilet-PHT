import argparse
import datetime
import yaml
from collections.abc import Mapping

from azure.ai.ml import MLClient, load_job, Input
from azure.identity import DefaultAzureCredential

def read_default_inputs_from_yaml(pipeline_path: str):
    path_inputs = []
    with open(pipeline_path, "r") as f:
        data = yaml.safe_load(f)

    # Extract the "inputs" block as a dict
    inputs = data.get("inputs", {})

    # Only keep literal primitive defaults (string, int, float, bool)
    cleaned_inputs = {}
    for key, value in inputs.items():
        # value can be a simple literal OR a complex data-input spec.
        if isinstance(value, (str, int, float, bool)):
            cleaned_inputs[key] = value
        # If it's a dict, it might contain nested structure (mltable/uri_file/etc.)
        elif isinstance(value, dict):
            if "default" in value:
                cleaned_inputs[key] = value["default"]
            if "path" in value:
                cleaned_inputs[key] = value["path"]
                path_inputs.append(key)
        else:
            cleaned_inputs[key] = value

    return cleaned_inputs, path_inputs


def set_compute_on_command_components(job, compute_cluster: str) -> None:
    target = compute_cluster

    def walk(node):
        if node is None:
            return

        # 1) Recurse into instantiated pipeline graph (PipelineJob.jobs)
        jobs = getattr(node, "jobs", None)
        if isinstance(jobs, Mapping):
            for child in jobs.values():
                walk(child)

        # 2) Recurse into embedded component definition graph (node.component.jobs)
        comp = getattr(node, "component", None)
        comp_jobs = getattr(comp, "jobs", None) if comp is not None else None
        if isinstance(comp_jobs, Mapping):
            for child in comp_jobs.values():
                walk(child)

        # 3) Set compute ONLY for non-pipeline nodes
        node_type = getattr(node, "type", None)  # often "pipeline", "command", etc.
        if node_type != "pipeline" and hasattr(node, "compute"):
            node.compute = target

    walk(job)


def load_pipeline(
    pipeline_path: str,
    subscription_id: str,
    resource_group: str,
    workspace_name: str,
    compute_cluster: str | None = None,
    force_rerun: bool = False,
) -> None:
    ml_client = MLClient(
        DefaultAzureCredential(),
        subscription_id=subscription_id,
        resource_group_name=resource_group,
        workspace_name=workspace_name
    )

    # IMPORTANT: load from the real path so relative refs resolve
    job = load_job(pipeline_path)
    if job.settings is None:
        job.settings = {}
    try:
        job.settings.force_rerun = force_rerun
    except AttributeError:
        job.settings["force_rerun"] = force_rerun

    # Force compute everywhere (main pipeline + included pipelines/components) if specified
    if compute_cluster is not None:
        set_compute_on_command_components(job, compute_cluster)

    inputs, path_inputs = read_default_inputs_from_yaml(pipeline_path)

    if "environment" not in inputs:
        env = "prod"  # default to prod if not specified, to avoid writing to unexpected dev paths
    else:
        env = inputs["environment"]
    if "model_name" not in inputs:
        model_name = "default_model"
    else:
        model_name = inputs["model_name"]

    if path_inputs:
        for path_input in path_inputs:
            job.inputs[path_input].path = (
                inputs[path_input]
                .replace('${{parent.inputs.environment}}', f"{env}")
                .replace('${{parent.inputs.model_name}}', f"{model_name}")
            )
    print("-------- Pipeline inputs: --------")
    for input_name, input_value in inputs.items():
        print(f"- {input_name}: {input_value}")

    ts = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H-%M-%S")

    if job.outputs.get("data_quality_report_folder") is not None:
        job.outputs["data_quality_report_folder"].path = (
            f"azureml://datastores/workspaceblobstore/paths/"
            f"{env}/data/quality/{ts}/"
        )

    if job.outputs.get("preprocessed_data_folder") is not None:
        job.outputs["preprocessed_data_folder"].path = (
            f"azureml://datastores/workspaceblobstore/paths/"
            f"{env}/data/{ts}/"
        )

    if job.outputs.get("trained_model_folder") is not None:
        job.outputs["trained_model_folder"].path = (
            f"azureml://datastores/workspaceblobstore/paths/"
            f"{env}/models/{model_name}/{ts}/"
        )

    if job.outputs.get("finetunned_model_folder") is not None:
        job.outputs["finetunned_model_folder"].path = (
            f"azureml://datastores/workspaceblobstore/paths/"
            f"{env}/models/finetunned/{model_name}/{ts}/"
        )

    if job.outputs.get("scoring_report_folder") is not None:
        job.outputs["scoring_report_folder"].path = (
            f"azureml://datastores/workspaceblobstore/paths/"
            f"{env}/reports/scoring/{model_name}/{ts}/"
        )

    if job.outputs.get("evaluation_report_folder") is not None:
        job.outputs["evaluation_report_folder"].path = (
            f"azureml://datastores/workspaceblobstore/paths/"
            f"{env}/reports/evaluation/{model_name}/{ts}/"
        )

    if job.outputs.get("inference_processed_data_folder") is not None:
        job.outputs["inference_processed_data_folder"].path = (
            f"azureml://datastores/workspaceblobstore/paths/"
            f"{env}/inference_data/{model_name}/"
        )

    if job.outputs.get("predictions_data_folder") is not None:
        job.outputs["predictions_data_folder"].path = (
            f"azureml://datastores/workspaceblobstore/paths/"
            f"{env}/predictions/{model_name}/"
        )

    ml_client.jobs.create_or_update(job)

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser("load_pipeline")
    parser.add_argument("--pipeline_path", type=str, required=True, help="Path to the pipeline YAML file.")
    parser.add_argument("--subscription_id", type=str, required=True, help="Azure subscription ID.")
    parser.add_argument("--resource_group", type=str, required=True, help="Azure resource group name.")
    parser.add_argument("--workspace_name", type=str, required=True, help="Azure ML workspace name.")
    parser.add_argument("--compute_clusters", type=str, required=True, help="Azure ML compute clusters.")
    parser.add_argument(
        "--force_rerun",
        type=str,
        default="false",
        help="Whether to force rerun (true/false).",
    )
    return parser.parse_args()

if __name__ == "__main__":
    args = parse_args()
    # For now there is only support for single compute cluster
    compute_cluster = args.compute_clusters.split(",")[0] if len(args.compute_clusters) > 0 else None
    force_rerun = args.force_rerun.strip().lower() == "true"

    load_pipeline(
        pipeline_path=args.pipeline_path,
        subscription_id=args.subscription_id,
        resource_group=args.resource_group,
        workspace_name=args.workspace_name,
        compute_cluster=compute_cluster,
        force_rerun=force_rerun,
    )
