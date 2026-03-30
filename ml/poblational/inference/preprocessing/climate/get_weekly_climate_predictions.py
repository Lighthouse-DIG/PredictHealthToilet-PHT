import argparse
from pathlib import Path
import time
from typing import Iterable, Sequence
import pandas as pd
import requests

from api.key_vault import APICredentials
from storage.writer import write_pandas_df
from storage.reader import get_parameter_folder, concat_parameter_files
from .column_utils import (
    GLOBAL_STATE_FIPS, GLOBAL_COUNTY_FIPS, GLOBAL_CMUN,
    GLOBAL_CMUN_AEMET, 
    AEMET_TMAX_COLUMN, GLOBAL_TMAX_COLUMN, 
    AEMET_TMIN_COLUMN, GLOBAL_TMIN_COLUMN, 
    AEMET_RHMIN_COLUMN, GLOBAL_RHMIN_COLUMN, 
    AEMET_RHMAX_COLUMN, GLOBAL_RHMAX_COLUMN, 
    AEMET_DATE_COLUMN, GLOBAL_WEEK,
    GLOBAL_TMEAN_COLUMN, GLOBAL_RH_COLUMN
    )

AEMET_BASE = "https://opendata.aemet.es/opendata"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser("request_aemet")

    parser.add_argument("--input_geographic_data_folder", type=str, required=True, help="Path to the geographic data.")
    parser.add_argument("--parameter_to_analyze", type=str, required=True, help="Name of the parameter to analyze (subfolder of geographic data).")
    parser.add_argument("--output_file", type=str, required=True, help="Path to the climate dataframe.")
    return parser.parse_args()


def aemet_get_json(url: str, timeout: int = 30) -> dict | list:
    try:
        r = requests.get(url, timeout=timeout)
        r.raise_for_status()
        return r.json()

    except requests.exceptions.HTTPError as e:
        status = e.response.status_code
        print("HTTP ERROR")
        print(f"URL: {url}")
        print(f"Status code: {status}")
        print(f"Response text: {e.response.text}")

        if status == 429:
            print("Too many requests: waiting 60 seconds after retry...")
            time.sleep(60)

        raise

    except requests.exceptions.RequestException as e:
        print("REQUEST ERROR")
        print(f"URL: {url}")
        print(f"Error: {e}")
        raise


def aemet_prediccion_municipio_diaria(api_key: str, cod_mun: str) -> list[dict]:
    
    url = f"{AEMET_BASE}/api/prediccion/especifica/municipio/diaria/{cod_mun}/?api_key={api_key}"
    meta = aemet_get_json(url)

    datos_url = meta.get("datos")
    if not datos_url:
        raise RuntimeError(f"No viene 'datos' en la respuesta AEMET: {meta}")
    
    data = aemet_get_json(datos_url)

    if isinstance(data, dict):
        data = [data]
    if isinstance(data, list):
        climate_data = data[0]
        prediction = (climate_data.get("prediccion") or {})
        dias = prediction.get("dia") or []

        df = pd.json_normalize(dias)
        if "fecha" in df.columns:
            df["fecha"] = pd.to_datetime(df["fecha"], errors="coerce")

        df[GLOBAL_CMUN_AEMET] = cod_mun
        df = df.rename(columns={
            AEMET_TMAX_COLUMN: GLOBAL_TMAX_COLUMN,
            AEMET_TMIN_COLUMN: GLOBAL_TMIN_COLUMN,
            AEMET_RHMIN_COLUMN: GLOBAL_RHMIN_COLUMN,
            AEMET_RHMAX_COLUMN: GLOBAL_RHMAX_COLUMN,
            AEMET_DATE_COLUMN: GLOBAL_WEEK,
        })
        columns = [GLOBAL_CMUN_AEMET, GLOBAL_WEEK, GLOBAL_TMAX_COLUMN, GLOBAL_TMIN_COLUMN, GLOBAL_RHMIN_COLUMN, GLOBAL_RHMAX_COLUMN]
        return df[columns]
    raise RuntimeError(f"Formato inesperado en datos AEMET: {type(data)}")


def run_batch(
    api_key: str,
    codigos_municipio: Sequence[str] | Iterable[str],
    max_retries_per_mun: int = 2,
    sleep_between_mun: float = 0,
    verbose: bool = True,
) -> pd.DataFrame:

    codes = list(codigos_municipio)
    total = len(codes)

    results: list[pd.DataFrame] = []
    failed: list[str] = []

    for i, cod_mun in enumerate(codes, start=1):
        for attempt in range(max_retries_per_mun + 1):
            try:
                df = aemet_prediccion_municipio_diaria(
                    api_key=api_key,
                    cod_mun=cod_mun,
                )
                results.append(df)
                break
            except Exception as e:
                print(
                    f"[ERROR] Municipio {cod_mun} | "
                    f"Intento {attempt + 1}/{max_retries_per_mun + 1} | "
                    f"{type(e).__name__}: {e}"
                )

                if attempt < max_retries_per_mun:
                    time.sleep(0.8 * (2 ** attempt))
                else:
                    failed.append(cod_mun)

        if verbose and i % 25 == 0:
            print(f"[{i}/{total}] processed")

        time.sleep(sleep_between_mun)
    
    if verbose:
        print(f"OK: {len(results)}")
        print(f"Failed: {len(failed)}")

    if not results:
        return pd.DataFrame(), failed

    df_final = pd.concat(results, ignore_index=True)

    return df_final, failed

def climate_prediction_request(region_codes: pd.DataFrame, max_retries: int = 5) -> pd.DataFrame:
    aemet_api_key = APICredentials().get_aemet_api_key()

    mun_cat = list(region_codes[GLOBAL_CMUN_AEMET].unique())
    final_df, failed = run_batch(aemet_api_key, mun_cat)

    for retry in range(max_retries):
        if not failed:
            break

        print(f"Retrying {len(failed)} cases (attempt {retry + 1})")

        df_retry, failed = run_batch(aemet_api_key, failed)

        if not df_retry.empty:
            final_df = pd.concat([final_df, df_retry], ignore_index=True)

    if failed:
        print(f"Municipalities still failing after retries: {len(failed)}")

    cod_cols = [GLOBAL_STATE_FIPS, GLOBAL_COUNTY_FIPS, GLOBAL_CMUN]
    date_col = [GLOBAL_WEEK]
    climate_cols = [GLOBAL_TMAX_COLUMN, GLOBAL_TMIN_COLUMN, GLOBAL_RHMIN_COLUMN, GLOBAL_RHMAX_COLUMN]
    df_climate_inference = final_df.merge(region_codes, how='inner', on=GLOBAL_CMUN_AEMET)[cod_cols + date_col + climate_cols]

    return df_climate_inference, failed


def group_by_county(df_climate_inference: pd.DataFrame) -> pd.DataFrame:
    out_df = df_climate_inference.copy()

    climate_cols = [GLOBAL_TMAX_COLUMN, GLOBAL_TMIN_COLUMN, GLOBAL_RHMIN_COLUMN, GLOBAL_RHMAX_COLUMN]

    out_df = (
        out_df
        .groupby([GLOBAL_STATE_FIPS, GLOBAL_COUNTY_FIPS, GLOBAL_WEEK])[climate_cols]
        .mean()
        .reset_index()
    )

    return out_df


def calculate_tmean(df_climate_inference: pd.DataFrame) -> pd.DataFrame:
    out_df = df_climate_inference.copy()
    print("Calculating mean temperature...")
    out_df[GLOBAL_TMEAN_COLUMN] = (out_df[GLOBAL_TMAX_COLUMN] + out_df[GLOBAL_TMIN_COLUMN]) / 2
    print("Calculation finished.")
    return out_df


def calculate_rhmean(df_climate_inference: pd.DataFrame) -> pd.DataFrame:
    out_df = df_climate_inference.copy()
    print("Calculating mean relative humidity...")
    out_df[GLOBAL_RH_COLUMN] = (out_df[GLOBAL_RHMIN_COLUMN] + out_df[GLOBAL_RHMAX_COLUMN]) / 2
    out_df = out_df.drop(columns=[GLOBAL_RHMIN_COLUMN, GLOBAL_RHMAX_COLUMN])
    print("Calculation finished.")
    return out_df


def format_date_column(df_climate_inference: pd.DataFrame) -> pd.DataFrame:
    out_df = df_climate_inference.copy()
    out_df[GLOBAL_WEEK] = pd.to_datetime(
        out_df[GLOBAL_WEEK],
        format="%Y-%m-%d",
        errors="coerce"
    )

    # Forzamos formato original fechas de la XEMA 01/01/2026 ("%d/%m/%Y")
    out_df_mod = out_df.copy()
    out_df_mod[GLOBAL_WEEK] = out_df_mod[GLOBAL_WEEK].dt.strftime("%d/%m/%Y")
    return out_df_mod


def main():
    args = parse_args()

    region_codes_folder_path = get_parameter_folder(args.input_geographic_data_folder, args.parameter_to_analyze)

    region_codes = concat_parameter_files(region_codes_folder_path, sep=",", dtype={GLOBAL_CMUN_AEMET: str})
    df_climate_inference, _ = climate_prediction_request(region_codes)
    df_climate_inference = group_by_county(df_climate_inference)
    df_climate_inference = calculate_tmean(df_climate_inference)
    df_climate_inference = calculate_rhmean(df_climate_inference)
    df_climate_inference = format_date_column(df_climate_inference)

    write_pandas_df(df_climate_inference, Path(args.output_file))
    

if __name__ == "__main__":
    main()
