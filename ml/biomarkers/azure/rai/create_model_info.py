import argparse
import json
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--model_input", type=str, required=True)
    parser.add_argument("--model_name", type=str, required=True)
    parser.add_argument("--environment", type=str, default="")
    parser.add_argument("--model_info_output", type=str, required=True)
    args = parser.parse_args()

    output_dir = Path(args.model_info_output)
    output_dir.mkdir(parents=True, exist_ok=True)

    # Model registry id should be just the model name (version handled by registry).
    model_id = args.model_name.strip()

    model_info = {
        "id": model_id,
        "loader_module": "mlflow.xgboost",
        "loader_function": "load_model",
        "model_path": args.model_input,
    }
    if args.environment.strip():
        model_info["environment"] = args.environment.strip()

    model_info_path = output_dir / "model_info.json"
    model_info_path.write_text(json.dumps(model_info, indent=2), encoding="utf-8")

    print(f"Created model_info.json at {model_info_path}")
    print(json.dumps(model_info, indent=2))


if __name__ == "__main__":
    main()
