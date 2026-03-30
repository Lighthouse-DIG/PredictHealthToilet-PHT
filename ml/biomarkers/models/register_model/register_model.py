import argparse
import os
from azure.identity import DefaultAzureCredential
from azure.ai.ml.identity import AzureMLOnBehalfOfCredential
from azure.ai.ml import MLClient
from azure.ai.ml.entities import Model
from azure.ai.ml.constants import AssetTypes

DEFAULT_MODEL_NAME = "model_error_version"


def ws_from_env():
    sub = os.getenv("AZUREML_ARM_SUBSCRIPTION")
    rg  = os.getenv("AZUREML_ARM_RESOURCEGROUP")
    ws  = os.getenv("AZUREML_ARM_WORKSPACE_NAME")
    if not (sub and rg and ws):
        raise RuntimeError("Faltan AZUREML_ARM_SUBSCRIPTION / AZUREML_ARM_RESOURCEGROUP / AZUREML_ARM_WORKSPACE_NAME")
    return sub, rg, ws

def parse_args():
    p = argparse.ArgumentParser()
    p.add_argument("--model_folder", required=True)
    p.add_argument("--model_name", default="")
    p.add_argument("--model_version", default="")
    p.add_argument("--target_column", default="")
    p.add_argument("--environment", default="")
    p.add_argument("--append_env_suffix", default="false")
    p.add_argument("--description", default="")
    return p.parse_args()

def resolve_model_name(args) -> str:
    name = (args.model_name or "").strip()
    env = (args.environment or "").strip()
    append_env = str(getattr(args, "append_env_suffix", "false")).strip().lower() in {"true", "1", "yes", "y", "t"}
    if name:
        return f"{name}_{env}" if (env and append_env) else name
    target = (args.target_column or "").strip()
    if target:
        suffix = f"_{env}" if (env and append_env) else ""
        return f"{target}_model{suffix}"
    if env and append_env:
        return f"{DEFAULT_MODEL_NAME}_{env}"
    return DEFAULT_MODEL_NAME

def next_version(ml_client: MLClient, name: str) -> str:
    versions = []
    try:
        for model in ml_client.models.list(name=name):
            try:
                versions.append(int(str(model.version)))
            except (TypeError, ValueError):
                continue
    except Exception as exc:
        from azure.core.exceptions import ResourceNotFoundError
        if isinstance(exc, ResourceNotFoundError):
            return "1"
        raise
    return str(max(versions) + 1) if versions else "1"

def main():
    args = parse_args()
    sub, rg, ws = ws_from_env()
    # Prefer running on behalf of the submitting user when identity=user_identity is set on the job.
    try:
        cred = AzureMLOnBehalfOfCredential()
    except Exception:
        cred = DefaultAzureCredential()

    ml_client = MLClient(cred, sub, rg, ws)

    model_name = resolve_model_name(args)
    model_version = (args.model_version or "").strip()
    if not model_version:
        model_version = next_version(ml_client, model_name)

    m = Model(
        name=model_name,
        version=str(model_version),
        path=args.model_folder,              # folder with MLmodel
        type=AssetTypes.MLFLOW_MODEL,        # required if you do NOT use joblib
        description=args.description ,
    )
    created = ml_client.models.create_or_update(m)
    print(f"Registered: {created.name}:{created.version}")

if __name__ == "__main__":
    main()
