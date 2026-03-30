import argparse
from pathlib import Path
from typing import Dict

import numpy as np
import pandas as pd

from column_utils import (GLOBAL_YEAR, GLOBAL_WEEK, MONTH_OF_YEAR, TOTAL_MONTHS_COLUMN,  GLOBAL_COUNTY_FIPS,
                          SIMILIAR_CLIMATE_COLUMN, CLIMATE_COMPARISON_COLUMNS, PRCP_COLUMN,
                          USA_SUFIX, CAT_SUFIX, MEAN_SUFIX, STD_SUFIX, SIMILAR_SUFIX,
                          TOTAL_POPULATION_COLUMN, CENSUS_COLUMNS
                          )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser("filter_final_data")
    parser.add_argument("--usa_full_data_df", type=str, required=True, help="Path to the raw sample csv.")
    parser.add_argument("--cat_full_data_df", type=str, required=True, help="Path to the raw sample csv.")
    parser.add_argument("--beta", type=float, required=True, help="Tolerance factor (in standard deviations) used to determine whether two climate variables are considered similar.")
    parser.add_argument("--k_fail", type=float, required=True, help="Maximum number of climate variables allowed to fail the similarity criterion while still considering a month as climatically similar.")
    parser.add_argument("--processed_usa_full_data", type=str, required=True, help="Path to save the filtered usa csv.")
    parser.add_argument("--processed_cat_full_data", type=str, required=True, help="Path to save the filtered cat csv.")
    return parser.parse_args()


def load_dataframe(csv_path: Path) -> pd.DataFrame:
    if not csv_path.exists():
        raise FileNotFoundError(f"Input data not found: {csv_path}")
    df = pd.read_csv(csv_path, quotechar='"', skipinitialspace=True)
    df.columns = [col.strip().strip('"') for col in df.columns]
    
    return df

def persist_dataframe(df: pd.DataFrame, output_path: Path | str) -> None:
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_path, index=False)
    print(f"Wrote normalized dataset with shape {df.shape} to {output_path}")


def calculate_population_percentage(df: pd.DataFrame) -> pd.DataFrame:
    df_percentage = df.copy()

    for column in CENSUS_COLUMNS:
        df_percentage[column] = (df_percentage[column] / df[TOTAL_POPULATION_COLUMN]) * 100

    return df_percentage


def calculate_climate_stats(df: pd.DataFrame) -> pd.DataFrame:

    df[GLOBAL_WEEK] = pd.to_datetime(df[GLOBAL_WEEK])
    df[MONTH_OF_YEAR] = df[GLOBAL_WEEK].dt.month
    df[GLOBAL_YEAR] = df[GLOBAL_WEEK].dt.year

    year_month_climate_stats = df.groupby([GLOBAL_COUNTY_FIPS, GLOBAL_YEAR, MONTH_OF_YEAR])\
        .agg({variable: "mean" if variable != PRCP_COLUMN else "sum" for variable in CLIMATE_COMPARISON_COLUMNS})\
            .reset_index()
    
    results = []
    for (county, month), group in year_month_climate_stats.groupby(by=[GLOBAL_COUNTY_FIPS, MONTH_OF_YEAR]):
    
        result = {GLOBAL_COUNTY_FIPS: county,
                  MONTH_OF_YEAR: month
                 }
        
        for col in CLIMATE_COMPARISON_COLUMNS:
            result[f"{col}{MEAN_SUFIX}"] = group[col].mean()
            result[f"{col}{STD_SUFIX}"] = group[col].std()

        results.append(result)

    return pd.DataFrame(results).set_index([GLOBAL_COUNTY_FIPS, MONTH_OF_YEAR])


def calculate_climate_similarities(df_1: pd.DataFrame,
                                   df_2: pd.DataFrame,
                                   beta: float = 3,
                                   k_fail: int = 2,
                                   suffix_1: str = USA_SUFIX,
                                   suffix_2: str = CAT_SUFIX
                                   ) -> pd.DataFrame:
    
    similar_climate_counties = df_1.reset_index().merge(
        df_2.reset_index(),
        on=MONTH_OF_YEAR,
        suffixes=(suffix_1, suffix_2),
        how="inner"
    )

    for col in CLIMATE_COMPARISON_COLUMNS:
        sigma = np.sqrt(
            similar_climate_counties[f"{col}{STD_SUFIX}{suffix_1}"]**2 +
            similar_climate_counties[f"{col}{STD_SUFIX}{suffix_2}"]**2
        )

        similar_climate_counties[f"{col}{SIMILAR_SUFIX}"] = (
            (similar_climate_counties[f"{col}{MEAN_SUFIX}{suffix_2}"] - similar_climate_counties[f"{col}{MEAN_SUFIX}{suffix_1}"]).abs()
            <= beta * sigma
        )

    cols = [f"{col}{SIMILAR_SUFIX}" for col in CLIMATE_COMPARISON_COLUMNS]

    if k_fail > len(cols):
        print("The number if greater than the available variables. Setting it the the max value...")
        k_fail = len(cols) - 1

    similar_climate_counties[SIMILIAR_CLIMATE_COLUMN] = (
    similar_climate_counties[cols].sum(axis=1) >= len(cols) - k_fail
)
    similar_counties_data = (
        similar_climate_counties
        .groupby([f"{GLOBAL_COUNTY_FIPS}{suffix_1}", f"{GLOBAL_COUNTY_FIPS}{suffix_2}"])
        .agg(
            similar_climate=(SIMILIAR_CLIMATE_COLUMN, "sum"),
            total_months=(MONTH_OF_YEAR, "nunique")
        )
        .reset_index()
    )

    similar_counties = similar_counties_data[similar_counties_data[SIMILIAR_CLIMATE_COLUMN] == similar_counties_data[TOTAL_MONTHS_COLUMN]]\
        [[f"{GLOBAL_COUNTY_FIPS}{suffix_1}", f"{GLOBAL_COUNTY_FIPS}{suffix_2}"]]

    return similar_climate_counties, similar_counties



def main() -> None:
    args = parse_args()
    usa_source_path = Path(args.usa_full_data_df)
    cat_source_path = Path(args.cat_full_data_df)

    usa_raw_df = load_dataframe(usa_source_path)
    cat_raw_df = load_dataframe(cat_source_path)

    usa_raw_df_filtered = calculate_population_percentage(usa_raw_df)
    cat_raw_df_filtered = calculate_population_percentage(cat_raw_df)

    usa_climate_stats_data = calculate_climate_stats(usa_raw_df_filtered)
    cat_climate_stats_data = calculate_climate_stats(cat_raw_df_filtered)

    _, similar_counties = calculate_climate_similarities(usa_climate_stats_data,
                                                        cat_climate_stats_data,
                                                        beta=args.beta,
                                                        k_fail=args.k_fail)
    
    usa_raw_df_filtered = usa_raw_df_filtered[usa_raw_df_filtered[GLOBAL_COUNTY_FIPS].isin(similar_counties[F"{GLOBAL_COUNTY_FIPS}{USA_SUFIX}"].unique())]

    persist_dataframe(usa_raw_df_filtered, args.processed_usa_full_data)
    persist_dataframe(cat_raw_df_filtered, args.processed_cat_full_data)


if __name__ == "__main__":
    main()
