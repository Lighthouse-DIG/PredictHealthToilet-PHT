import argparse
import requests
from pathlib import Path
import pandas as pd
from datetime import datetime, timedelta
import time

from storage.reader import get_parameter_folder, get_year_file
from .column_utils import (
    CODI_VARIABLE,
    DATE_COLUMN,
    HORA_TU_API, HORA_TU_STATIC,
    ESTAT_API, ESTAT_STATIC
    )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser("normalize")

    parser.add_argument("--input_climate_data_folder", type=str, required=True, help="Path to the climate data.")
    parser.add_argument("--climate_parameter_to_analyze", type=str, required=True, help="Name of the climate parameter to analyze.")
    parser.add_argument("--updated_climate_folder", type=str, required=True, help="Path to the climate dataframe.")
    return parser.parse_args()


def safe_get(url, params, retries=3, timeout=(5, 30)):
    for attempt in range(retries):
        try:
            response = requests.get(url, params=params, timeout=timeout)
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            if attempt == retries - 1:
                raise RuntimeError(f"Failed after {retries} retries: {e}") from e
            time.sleep(2 ** attempt)


def get_last_week_climate_data(dataset_id: str = "7bvh-jvq2"):

  DOMAIN = "https://analisi.transparenciacatalunya.cat"
  BASE_URL = f"{DOMAIN}/resource/{dataset_id}.json"

  LIMIT = 50000

  # Extraemos clima semana anterior
  today = datetime.today()
  this_monday = today - timedelta(days=today.weekday())
  last_monday = this_monday - timedelta(days=7)
  last_sunday = last_monday + timedelta(days=6)

  start_date = last_monday.replace(hour=0, minute=0, second=0, microsecond=0)
  end_date = last_sunday.replace(hour=23, minute=45, second=0, microsecond=0)

  start_str = start_date.strftime("%Y-%m-%dT%H:%M:%S")
  end_str = end_date.strftime("%Y-%m-%dT%H:%M:%S")
  print(f"Downloading climate data from {start_str} to {end_str}")

  offset = 0
  all_rows = []

  while True:
      params = {
          "$where": f"data_lectura BETWEEN '{start_str}' AND '{end_str}'",
          "$limit": LIMIT,
          "$offset": offset,
          "$order": "data_lectura ASC"
      }

      rows = safe_get(url=BASE_URL, params=params)
      
      if not rows:
          break
      
      all_rows.extend(rows)
      offset += LIMIT
      time.sleep(0.2)

  print(f"Number of rows downloaded: {len(all_rows)}")

  return  pd.DataFrame(all_rows)


def format_columns(new_climate_data: pd.DataFrame) -> pd.DataFrame:
    df_out = new_climate_data.copy()
    df_out.columns = df_out.columns.str.upper()
    df_out = df_out.rename(columns={HORA_TU_API: HORA_TU_STATIC, ESTAT_API: ESTAT_STATIC})

    # Aqui DATE_COLUMN viene así: 2026-02-16T00:00:00.000 como dtype: str
    df_out[DATE_COLUMN] = pd.to_datetime(df_out[DATE_COLUMN],
                                         format="%Y-%m-%dT%H:%M:%S.%f",
                                         errors="coerce"
                                         )
    
    print("Formatting column to numeric...")
    df_out[CODI_VARIABLE] = pd.to_numeric(df_out[CODI_VARIABLE].str.replace(",", "."), errors="coerce").astype(float)
    print("Columns formatted correctly.")
    return df_out


def append_week_split_by_year(
    climate_folder_path: Path,
    updated_climate_folder: Path,
    climate_parameter_to_analyze: str,
    new_climate_data: pd.DataFrame,
    base_name:str = "Dades_meteorològiques_diàries_de_la_XEMA",
    skip_rows: list[int] | None = None,
    quotechar: str | None = '"',
    sep: str | None = ",",
    dtype: dict | None = None,
    header: int | None = 1
) -> None:
    df = new_climate_data.copy()

    # Divide por el año
    for year, chunk in df.groupby(df[DATE_COLUMN].dt.year):
        
        try:
            year_df = get_year_file(climate_folder_path,
                                    year=year,
                                    skip_rows=skip_rows,
                                    quotechar=quotechar,
                                    sep=sep,
                                    dtype=dtype,
                                    header=header
                                    )

            # Aqui DATE_COLUMN viene así: 01/01/2026 como dtype: str
            year_df[DATE_COLUMN] = pd.to_datetime(year_df[DATE_COLUMN],
                                                  format="%d/%m/%Y",
                                                  errors="coerce"
                                                  )
        except:
            year_df = pd.DataFrame(columns=chunk.columns)

        # Concatena new climate data
        merged = pd.concat([year_df, chunk], ignore_index=True)
        merged = merged[merged[DATE_COLUMN].dt.year == year]
        merged = merged.drop_duplicates()
        # Forzamos formato original fechas de la XEMA "%d/%m/%Y"
        merged_out = merged.copy()
        merged_out[DATE_COLUMN] = merged_out[DATE_COLUMN].dt.strftime("%d/%m/%Y")

        out_dir = Path(updated_climate_folder) / climate_parameter_to_analyze
        file_path = out_dir / f"{base_name}_{year}.csv"
        merged.to_csv(file_path, index=False, sep=sep)


def main():
    args = parse_args()

    climate_parameter_to_analyze = args.climate_parameter_to_analyze 
    climate_folder_path = get_parameter_folder(args.input_climate_data_folder, climate_parameter_to_analyze)
    new_climate_data = get_last_week_climate_data()
    new_climate_data = format_columns(new_climate_data)
    updated_climate_folder = args.updated_climate_folder
    append_week_split_by_year(climate_folder_path,
                              updated_climate_folder,
                              climate_parameter_to_analyze,
                              new_climate_data)
    

if __name__ == "__main__":
    main()

