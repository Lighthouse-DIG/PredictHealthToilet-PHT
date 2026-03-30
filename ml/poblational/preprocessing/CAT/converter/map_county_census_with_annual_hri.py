import itertools
import argparse
from pathlib import Path
import pandas as pd
from pandas.core.groupby import DataFrameGroupBy

from storage.reader import read_internal_pandas
from storage.writer import write_pandas_df
from .column_utils import (
    TOTAL_POPULATION_DEMOGRAPHIC_COLUMN, CENSUS_MAPPING_TO_HRI_COLUMNS, CENSUS_TO_HRI_RESULT_NAME,
    TOTAL_HRI_COLUMNS,
    TOTAL_MALE_UNDER_18_HRI_COLUMNS, TOTAL_FEMALE_UNDER_18_HRI_COLUMNS,
    TOTAL_MALE_18_TO_65_HRI_COLUMNS, TOTAL_FEMALE_18_TO_65_HRI_COLUMNS, TOTAL_MALE_OVER_65_HRI_COLUMNS, TOTAL_FEMALE_OVER_65_HRI_COLUMNS,
    TOTAL_MALE_POPULATION_DEMOGRAPHIC_COLUMN, TOTAL_FEMALE_POPULATION_DEMOGRAPHIC_COLUMN,
    TOTAL_MALE_OVER_18_POPULATION_DEMOGRAPHIC_COLUMN, TOTAL_FEMALE_OVER_18_POPULATION_DEMOGRAPHIC_COLUMN,
    COUNTY_TOTAL_HRI_COLUMN, COUNTY_TOTAL_FEMALE_HRI_COLUMN, COUNTY_TOTAL_MALE_HRI_COLUMN,
    COUNTY_UNDER_18_MALE_HRI_COLUMN, COUNTY_UNDER_18_FEMALE_HRI_COLUMN,
    COUNTY_18_TO_65_MALE_HRI_COLUMN, COUNTY_18_TO_65_FEMALE_HRI_COLUMN,
    COUNTY_OVER_65_MALE_HRI_COLUMN, COUNTY_OVER_65_FEMALE_HRI_COLUMN,
    YEAR_COLUMN, STATE_FIPS_COLUMN, STATE_PREFIX
)

# Mapping of state columns -> county columns
HRI_MAPPINGS = [
    (TOTAL_HRI_COLUMNS, COUNTY_TOTAL_HRI_COLUMN),
    (TOTAL_MALE_UNDER_18_HRI_COLUMNS + TOTAL_MALE_18_TO_65_HRI_COLUMNS + TOTAL_MALE_OVER_65_HRI_COLUMNS, 
        COUNTY_TOTAL_MALE_HRI_COLUMN),
    (TOTAL_FEMALE_UNDER_18_HRI_COLUMNS + TOTAL_FEMALE_18_TO_65_HRI_COLUMNS + TOTAL_FEMALE_OVER_65_HRI_COLUMNS, 
        COUNTY_TOTAL_FEMALE_HRI_COLUMN),
    (TOTAL_MALE_UNDER_18_HRI_COLUMNS, COUNTY_UNDER_18_MALE_HRI_COLUMN),
    (TOTAL_FEMALE_UNDER_18_HRI_COLUMNS, COUNTY_UNDER_18_FEMALE_HRI_COLUMN),
    (TOTAL_MALE_OVER_65_HRI_COLUMNS, COUNTY_OVER_65_MALE_HRI_COLUMN),
    (TOTAL_FEMALE_OVER_65_HRI_COLUMNS, COUNTY_OVER_65_FEMALE_HRI_COLUMN),
]

MUTUAL_COMMON_COLUMNS = [YEAR_COLUMN, STATE_FIPS_COLUMN]
STATE_TOTAL_POPULATION_COLUMN = "state_total_population"

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser("normalize")

    parser.add_argument("--merged_hri_and_census_df", type=str, required=True, help="Path to merged full data file with HRI and demographic information.")
    parser.add_argument("--output_file", type=str, required=True, help="Path to the final merged dataframe.")
    return parser.parse_args()


def columns_to_numeric(merged_hri_and_census_df: pd.DataFrame) -> pd.DataFrame:
    cols_obj = merged_hri_and_census_df.select_dtypes(include="object").columns

    for obj_column in cols_obj:
        merged_hri_and_census_df[obj_column] = pd.to_numeric(merged_hri_and_census_df[obj_column].str.replace(",", ".", regex=False))

    return merged_hri_and_census_df


def compute_over_18_hri_per_county(
    merged_hri_and_census_df: pd.DataFrame,
    state_groupedby_df: DataFrameGroupBy,
    hri_columns: list[list[str]], census_column: str
) -> pd.Series:
    # Convert matrix of columns into flattened list
    hri_column_list = list(itertools.chain.from_iterable(hri_columns))
    # Compute specific demographic census attribute from county level to state level
    state_total_census = state_groupedby_df[census_column].sum().rename(STATE_TOTAL_POPULATION_COLUMN)

    # Add state-level column to full dataframe for easier access
    merged_hri_and_census_with_total_df = pd.merge(
        merged_hri_and_census_df,
        state_total_census,
        on=MUTUAL_COMMON_COLUMNS,
        how="inner"
    )

    # Compute county HRI based on proportion with ratio (county census / state census)
    return merged_hri_and_census_with_total_df.apply(
        lambda row: row[hri_column_list].sum() * (row[census_column]/row[STATE_TOTAL_POPULATION_COLUMN]), axis=1
    ).astype(int)

def compute_under_18_hri_per_county(
    merged_hri_and_census_df: pd.DataFrame,
    state_groupedby_df: DataFrameGroupBy,
    hri_columns: list[str], total_census_columns: list[str],
    over_18_census_columns: list[str]
) -> pd.Series:   
    # Compute specific demographic census attribute from county level to state level
    state_total_census = state_groupedby_df[total_census_columns].sum()
    state_over_18_total_census = state_groupedby_df[over_18_census_columns].sum()
    
    # Rename columns with sufix "state_"
    for column in state_total_census.columns:
        state_column = f"{STATE_PREFIX}{column}"
        state_total_census = state_total_census.rename(columns={column: state_column})
    for column in state_over_18_total_census.columns:
        state_column = f"{STATE_PREFIX}{column}"
        state_over_18_total_census = state_over_18_total_census.rename(columns={column: state_column})

    state_census_df = pd.merge(
        state_total_census,
        state_over_18_total_census,
        on=MUTUAL_COMMON_COLUMNS,
        how="inner"
    )

    state_total_census_columns = list(state_total_census.columns)
    state_over_18_total_census_columns = list(state_over_18_total_census)

    # Add state-level column to full dataframe for easier access
    merged_hri_and_census_with_total_df = pd.merge(
        merged_hri_and_census_df,
        state_census_df,
        on=MUTUAL_COMMON_COLUMNS,
        how="inner"
    )

    # Compute county HRI based on proportion with ratio (total - over 18 county census / total - over 18 state census)
    return merged_hri_and_census_with_total_df.apply(
        lambda row: row[hri_columns].sum() * (
            (row[total_census_columns].sum() - row[over_18_census_columns].sum())
            /
            (row[state_total_census_columns].sum() - row[state_over_18_total_census_columns].sum())
        ), axis=1
    ).astype(int)


def adjust_hri_to_state_totals(df: pd.DataFrame) -> pd.DataFrame:
    for (year, state), group_df in df.groupby(MUTUAL_COMMON_COLUMNS):
        state_indices = group_df.index
        
       # Find the county with the largest population in this state
        largest_county_idx = group_df[TOTAL_POPULATION_DEMOGRAPHIC_COLUMN].idxmax()
        
        for state_hri_columns, county_hri_column in HRI_MAPPINGS:
            # Total HRI count in this state
            state_total_hri = group_df[state_hri_columns].iloc[0].sum()
            
            # Total HRI count aggregated from counties in this state
            county_total_hri = df.loc[state_indices, county_hri_column].sum()
            
            # Compute the difference
            diff = int(state_total_hri - county_total_hri)
            
            # If there is a difference, adjust it in the largest county
            if diff != 0:
                df.loc[largest_county_idx, county_hri_column] += diff
    
    return df


def correct_distribution_differences(df: pd.DataFrame):
    # 1. We validate that male + female HRIs = total HRIs:
    diff_total_hri = df[COUNTY_TOTAL_HRI_COLUMN] - (df[COUNTY_TOTAL_FEMALE_HRI_COLUMN] + df[COUNTY_TOTAL_MALE_HRI_COLUMN])
    # - If there is deviation, add to male population, which tends to have more HRIs
    df[COUNTY_TOTAL_MALE_HRI_COLUMN] += diff_total_hri

    # 2. We validate that all age male ranges = male total HRIs:
    diff_male_hri = df[COUNTY_TOTAL_MALE_HRI_COLUMN] - (df[COUNTY_UNDER_18_MALE_HRI_COLUMN] + df[COUNTY_OVER_65_MALE_HRI_COLUMN])
    # - If there is deviation, add to 18 to_65 male population, which tends to have more HRIs
    df[COUNTY_18_TO_65_MALE_HRI_COLUMN] = diff_male_hri

    # 3. We validate that all age female ranges = female total HRIs:
    diff_female_hri = df[COUNTY_TOTAL_FEMALE_HRI_COLUMN] - (df[COUNTY_UNDER_18_FEMALE_HRI_COLUMN] + df[COUNTY_OVER_65_FEMALE_HRI_COLUMN])
    # - If there is deviation, add to 18 to_65 female population, which tends to have more HRIs
    df[COUNTY_18_TO_65_FEMALE_HRI_COLUMN] = diff_female_hri

    return df


def main():
    args = parse_args()

    merged_full_data_df = read_internal_pandas(Path(args.merged_hri_and_census_df), sep=",")
    
    merged_full_data_df = columns_to_numeric(merged_full_data_df)

    state_groupedby_df = merged_full_data_df.groupby(
        MUTUAL_COMMON_COLUMNS
    )

    # -------------------- TOTAL AND OVER 65 YEARS OLD MEASUREMENTS ----------------------
    for census_mapping_key, result_name in CENSUS_TO_HRI_RESULT_NAME.items():
        merged_full_data_df[result_name] = compute_over_18_hri_per_county(
            merged_full_data_df,
            state_groupedby_df,
            CENSUS_MAPPING_TO_HRI_COLUMNS[census_mapping_key],
            census_mapping_key
        )
    
    # -------------------- UNDER 18 YEARS OLD MEASUREMENTS --------------------
    merged_full_data_df[COUNTY_UNDER_18_MALE_HRI_COLUMN] = compute_under_18_hri_per_county(
        merged_full_data_df,
        state_groupedby_df,
        TOTAL_MALE_UNDER_18_HRI_COLUMNS,
        [TOTAL_MALE_POPULATION_DEMOGRAPHIC_COLUMN],
        [TOTAL_MALE_OVER_18_POPULATION_DEMOGRAPHIC_COLUMN]
    )
    merged_full_data_df[COUNTY_UNDER_18_FEMALE_HRI_COLUMN] = compute_under_18_hri_per_county(
        merged_full_data_df,
        state_groupedby_df,
        TOTAL_FEMALE_UNDER_18_HRI_COLUMNS,
        [TOTAL_FEMALE_POPULATION_DEMOGRAPHIC_COLUMN],
        [TOTAL_FEMALE_OVER_18_POPULATION_DEMOGRAPHIC_COLUMN]
    )

    merged_full_data_df = adjust_hri_to_state_totals(merged_full_data_df)

    merged_full_data_df = correct_distribution_differences(merged_full_data_df)

    # Save merged dataframe
    write_pandas_df(merged_full_data_df, Path(args.output_file))


if __name__ == "__main__":
    main()
