import argparse
from pathlib import Path

from storage.reader import concat_parameter_files
from storage.writer import write_pandas_df


FEATURE_COLUMNS = [
    "F0", "F1", "F2", "F3", "F4", "F5", "F6", "F7",
    "conductivity", "condValue",
]

# Accept target_column in any casing; we compare in lower-case
ALLOWED_TARGETS = {"gold_usg", "gold_conductivity", "gold_volume"}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser("read_files")
    parser.add_argument(
        "--input_urine_data_folder",
        type=str,
        required=True,
        help="Path to the raw pickle urine data folder.",
    )
    parser.add_argument(
        "--output_urine_data_file",
        type=str,
        required=True,
        help="Path to the output urine data file (csv).",
    )

    parser.add_argument(
        "--target_column",
        type=str,
        required=True,
        help="Target column for this run (Gold_USG | Gold_Conductivity | Gold_Volume).",
    )
    return parser.parse_args()


def _strip_cols(df):
    df.columns = [str(c).strip().strip('"') for c in df.columns]
    return df


def _validate_required(df, cols, label):
    missing = [c for c in cols if c not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns ({label}): {missing}")


def main():
    args = parse_args()
    input_folder = Path(args.input_urine_data_folder)
    output_file = Path(args.output_urine_data_file)
    target_arg = args.target_column.strip()
    target = target_arg.lower()

    if target not in ALLOWED_TARGETS:
        raise ValueError(
            f"Invalid target_column: {target_arg}. Allowed: {sorted(ALLOWED_TARGETS)}"
        )

    # 1) Read PKLs (concat)
    df = concat_parameter_files(input_folder)
    df = _strip_cols(df)

    # 2) Validate and select: fixed features + chosen target
    required_features = FEATURE_COLUMNS

    # build a case-insensitive column map
    col_map = {c.lower(): c for c in df.columns}

    # validate features
    missing_features = [c for c in required_features if c.lower() not in col_map]
    if missing_features:
        raise ValueError(f"Missing required columns (features): {missing_features}")

    # validate target
    if target not in col_map:
        raise ValueError(
            f"Target column '{target_arg}' not found (case-insensitive). Available: {list(df.columns)}"
        )

    selected_cols = [col_map[c.lower()] for c in required_features] + [col_map[target]]
    df = df.loc[:, selected_cols]
    df.columns = [str(c).strip().strip('"').lower() for c in df.columns]

    # 3) Write (CSV)
    write_pandas_df(df, output_file)


if __name__ == "__main__":
    main()
