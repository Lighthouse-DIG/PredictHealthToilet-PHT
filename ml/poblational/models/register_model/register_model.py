import argparse
import os
from azure.identity import DefaultAzureCredential
from azure.ai.ml.identity import AzureMLOnBehalfOfCredential
from azure.ai.ml import MLClient
from azure.ai.ml.entities import Model
from azure.ai.ml.constants import AssetTypes

DEFAULT_MODEL_NAME = "model_error_version"

MODEL_TYPES = {
    "mlflow": AssetTypes.MLFLOW_MODEL,
    "custom": AssetTypes.CUSTOM_MODEL,
    "triton": AssetTypes.TRITON_MODEL,
}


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
    p.add_argument("--model_type", 
                   choices=list(MODEL_TYPES.keys()), 
                   default="custom",
                   help="Tipo de modelo: mlflow, custom, o triton")
    p.add_argument("--target_column", default="")
    p.add_argument("--description", default="")
    p.add_argument("--environment", default="dev")
    return p.parse_args()


def resolve_model_name(args) -> str:
    name = (args.model_name or "").strip()
    env = (args.environment or "").strip()
    if name:
        return f"{name}_{env}" if env else name
    target = (args.target_column or "").strip()
    if target:
        suffix = f"_{env}" if env else ""
        return f"{target}_model{suffix}"
    if env:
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

    env = args.environment
    
    if env =="dev":
        cred = DefaultAzureCredential()
    else:
        try:
            cred = AzureMLOnBehalfOfCredential()
        except Exception:
            cred = DefaultAzureCredential()

    ml_client = MLClient(cred, sub, rg, ws)

    model_name = resolve_model_name(args)
    model_version = (args.model_version or "").strip()
    if not model_version:
        model_version = next_version(ml_client, model_name)

    model_type = MODEL_TYPES[args.model_type]

    model = Model(
        name=model_name,
        version=str(model_version),
        path=args.model_folder,
        type=model_type,        
        description=args.description or "Custom model (joblib)",
    )
    created = ml_client.models.create_or_update(model)
    print(f"Registered: {created.name}:{created.version}")

if __name__ == "__main__":
    main()