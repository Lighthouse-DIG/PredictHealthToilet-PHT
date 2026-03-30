import os
from pathlib import Path
import pandas as pd

def read_pandas(csv_path: Path,
                skip_rows: list[int] | None = None,
                quotechar: str | None = '"',
                sep: str | None = ",",
                dtype: dict | None = None,
                header: int | None = 1
                ) -> pd.DataFrame:
    csv_args = {}
    excel_args = {}

    if skip_rows is not None and len(skip_rows) > 0:
        csv_args["skiprows"] = skip_rows
        excel_args["skiprows"] = skip_rows
    if quotechar is not None:
        csv_args["quotechar"] = quotechar
    if sep is not None:
        csv_args["sep"] = sep
    if dtype is not None:
        csv_args["dtype"] = dtype
    if header is not None:
        excel_args["header"] = header

    if csv_path.suffix.lower() in (".xlsx", ".xls"):
        df = pd.read_excel(csv_path, **excel_args)
    else:
        df = pd.read_csv(csv_path, skipinitialspace=True, **csv_args)

    df.columns = [col.strip() for col in df.columns]

    return df

def read_internal_pandas(file_path: Path, sep: str=",", header: int=1, **kwargs) -> pd.DataFrame:
    if not file_path.exists():
        raise FileNotFoundError(f"Internal data not found: {file_path}")

    df = pd.read_csv(file_path, low_memory=False, sep=sep, **kwargs)

    if df.empty:
        raise ValueError("Internal dataset is empty; cannot proceed.")
    return df

def get_parameter_folder(folder_input: str, selected_parameter: str) -> Path:
    # e.g. pick a file with a specific name
    for root, dirs, _ in os.walk(folder_input):
        for dir_name in dirs:
            if dir_name == selected_parameter:
                return Path(root) / dir_name
    
    raise FileNotFoundError(f"{selected_parameter} not found in folder {folder_input}")

def concat_parameter_files(
    parameter_input_folder: Path, 
    skip_rows: list[int] | None = None,
    quotechar: str | None = '"',
    sep: str | None = ",",
    dtype: dict | None = None,
    header: int | None = 1
) -> pd.DataFrame:
        
    file_list = [
        file for ext in ('*.csv', '*.xls', '*.xlsx')
        for file in parameter_input_folder.glob(ext)
    ]
    if len(file_list) == 0:
        raise ValueError(f"No files found in folder: {parameter_input_folder}")
    
    merged_df = None
    for file_path in file_list:
        df = read_pandas(file_path, skip_rows=skip_rows, quotechar=quotechar, sep=sep, dtype=dtype, header=header)
        if merged_df is None:
            merged_df = df
        else:
            merged_df = pd.concat([merged_df, df], ignore_index=True)
    
    if merged_df is None:
        raise ValueError("No data files to concatenate...")
    return merged_df


def get_year_file(
    parameter_input_folder: Path,
    year: int,
    skip_rows: list[int] | None = None,
    quotechar: str | None = '"',
    sep: str | None = ",",
    dtype: dict | None = None,
    header: int | None = 1
) -> pd.DataFrame:
    """
    Obtiene el archivo que termina exactamente en _{year}.csv
    """

    target_pattern = f"*_{year}.csv"
    file_list = list(parameter_input_folder.glob(target_pattern))

    if not file_list:
        raise ValueError(f"No file found ending with _{year}.csv in {parameter_input_folder}")

    if len(file_list) > 1:
        raise ValueError(f"Multiple files found ending with _{year}.csv")

    file_path = file_list[0]

    return read_pandas(
        file_path,
        skip_rows=skip_rows,
        quotechar=quotechar,
        sep=sep,
        dtype=dtype,
        header=header
    )
