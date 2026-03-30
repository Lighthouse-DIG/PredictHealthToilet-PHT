import argparse
from pathlib import Path
import pandas as pd
import numpy as np

from storage.reader import read_internal_pandas
from storage.writer import write_pandas_df
from .column_utils import (
    YEAR_COLUMN, WEEK_COLUMN, STATE_FIPS_COLUMN, COUNTY_FIPS_COLUMN, WEEKLY_PREFIX,
    MAX_TEMP_HEAT_DAYS_P90_COLUMN, IS_HW_EVENT_COLUMN, TMAX_COLUMN,
    COUNTY_TOTAL_HRI_COLUMN, COUNTY_TOTAL_MALE_HRI_COLUMN, COUNTY_TOTAL_FEMALE_HRI_COLUMN,
    COUNTY_UNDER_18_MALE_HRI_COLUMN, COUNTY_UNDER_18_FEMALE_HRI_COLUMN,
    COUNTY_18_TO_65_MALE_HRI_COLUMN, COUNTY_18_TO_65_FEMALE_HRI_COLUMN,
    COUNTY_OVER_65_MALE_HRI_COLUMN, COUNTY_OVER_65_FEMALE_HRI_COLUMN,
    MANDATORY_HRI_COLUMNS, MANDATORY_DEMOGRAPHIC_COLUMNS
)

LOCAL_DATE_COLUMN = "date"
LOCAL_AGG_COLUMN = "agg_d"
LOCAL_MALE_AGG_COLUMN = "male_d"
LOCAL_FEMALE_AGG_COLUMN = "fem_d"
LOCAL_MALE_UNDER_18_AGG_COLUMN = "m_u18_d"
LOCAL_MALE_18_TO_65_AGG_COLUMN = "m_18_65_d"
LOCAL_MALE_OVER_65_AGG_COLUMN = "m_o65_d"
LOCAL_FEMALE_UNDER_18_AGG_COLUMN = "f_u18_d"
LOCAL_FEMALE_18_TO_65_AGG_COLUMN = "f_18_65_d"
LOCAL_FEMALE_OVER_65_AGG_COLUMN = "f_o65_d"

GAUSSIAN_WEIGHTS_COLUMN = "w"
MALE_TOTAL_TARGET_COLUMN = "male_total_target"
MALE_UNDER_18_TARGET_COLUMN = "m_u18_target"
MALE_18_TO_65_TARGET_COLUMN = "m_18_65_target"
FEMALE_UNDER_18_TARGET_COLUMN = "f_u18_target"
FEMALE_18_TO_65_TARGET_COLUMN = "f_18_65_target"
MALE_REM_CAP_COLUMN = "m_rem_cap"
FEMALE_REM_CAP_COLUMN = "f_rem_cap"

REF_COLUMNS = [STATE_FIPS_COLUMN, COUNTY_FIPS_COLUMN, YEAR_COLUMN]
METRIC_COLS = [
    LOCAL_AGG_COLUMN, LOCAL_MALE_AGG_COLUMN, LOCAL_FEMALE_AGG_COLUMN,
    LOCAL_MALE_UNDER_18_AGG_COLUMN, LOCAL_MALE_18_TO_65_AGG_COLUMN, LOCAL_MALE_OVER_65_AGG_COLUMN,
    LOCAL_FEMALE_UNDER_18_AGG_COLUMN, LOCAL_FEMALE_18_TO_65_AGG_COLUMN, LOCAL_FEMALE_OVER_65_AGG_COLUMN,
]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser("normalize")

    parser.add_argument("--merged_data_with_county_hri", type=str, required=True, help="Path to merged full data file with county-level HRI.")
    parser.add_argument("--climate_data", type=str, required=True, help="Path to weekly climate data.")
    parser.add_argument("--output_file", type=str, required=True, help="Path to the final merged dataframe.")
    return parser.parse_args()

def format_date_columns(dataset: pd.DataFrame) -> pd.DataFrame:
    print("Formating date column...")
    dataset[WEEK_COLUMN] = pd.to_datetime(dataset[WEEK_COLUMN])
    print("Date column formatted successfully.")
    return dataset

def columns_to_numeric(dataset: pd.DataFrame) -> pd.DataFrame:
    cols_obj = dataset.select_dtypes(include="object").columns

    for obj_column in cols_obj:
        dataset[obj_column] = pd.to_numeric(dataset[obj_column].str.replace(",", ".", regex=False))

    return dataset


def _hybrid_climate_weights_group(
    g: pd.DataFrame,
    peak_month=7,
    peak_day=31,
    sigma_days=45,
    sigma_hw=10,
    baseline=0.02,
    alpha_hw=0.6,
    beta_intensity=0.4,
):
    """
    Compute normalized daily climate weights for ONE (county_fips, year) group.
    Returns a Series aligned to g.index whose sum is exactly 1.
    """
    # --- Guard: missing climate data ---
    required_cols = [
        IS_HW_EVENT_COLUMN,
        TMAX_COLUMN,
        MAX_TEMP_HEAT_DAYS_P90_COLUMN,
    ]

    d = pd.to_datetime(g[LOCAL_DATE_COLUMN])
    # get year vector
    if isinstance(d, pd.Series):
        y = d.dt.year.to_numpy()
        dvals = d.to_numpy()
    else:  # DatetimeIndex/ndarray-like
        y = d.year.astype(int)
        dvals = d.values

    # --- Seasonal background (shared timing, county-independent shape) ---
    peak = pd.to_datetime(
        {"year": y, "month": peak_month, "day": peak_day}
    ).to_numpy()
    x = (dvals - peak) / np.timedelta64(1, "D")
    g_season = np.exp(-0.5 * (x / sigma_days) ** 2)

    if g[required_cols].isna().any().any():
        print(f"- Missing values in {g}")
        # Fallback: pure seasonal Gaussian
        w = baseline + g_season
        w /= w.sum()
        return pd.Series(w, index=g.index)

    # --- Event-driven heat-wave kernels (county-specific) ---
    hw_mask = g[IS_HW_EVENT_COLUMN].astype(bool).to_numpy()
    hw_dates = dvals[hw_mask]

    g_hw = np.zeros_like(g_season)
    for hw_date in hw_dates:
        dx = (dvals - hw_date) / np.timedelta64(1, "D")
        g_hw += np.exp(-0.5 * (dx / sigma_hw) ** 2)

    # Scale by persistence (mean number of extreme days in HW weeks)
    hw_strength = g[MAX_TEMP_HEAT_DAYS_P90_COLUMN].to_numpy()
    if hw_strength.any():
        g_hw *= hw_strength.mean()

    # --- Continuous intensity modulation (county-local) ---
    tmax = g[TMAX_COLUMN].to_numpy()
    if np.std(tmax) > 0:
        tmax_norm = (tmax - tmax.mean()) / tmax.std()
        intensity = 1 + beta_intensity / (1 + np.exp(-tmax_norm))
    else:
        intensity = np.ones_like(tmax)

    # --- Combine components ---
    w = baseline + g_season * intensity + alpha_hw * g_hw

    # --- Strict normalization within (county, year) ---
    w_sum = w.sum()
    if w_sum <= 0:
        raise ValueError("Non-positive weight sum encountered in climate weights.")
    w /= w_sum

    return pd.Series(w, index=g.index)

def _gaussian_daily_weights(dates, peak_month=7, peak_day=31, sigma_days=35, baseline=0.02):
    """
    Robust seasonal weights aligned to input order.
    - dates: Series/Index/array-like of dates
    - returns: np.ndarray of weights (sum to 1 within each year)
    """
    d = pd.to_datetime(dates)
    # get year vector
    if isinstance(d, pd.Series):
        y = d.dt.year.to_numpy()
        dvals = d.to_numpy()
    else:  # DatetimeIndex/ndarray-like
        y = d.year.astype(int)
        dvals = d.values

    # peak date per element (same year)
    peak = pd.to_datetime(y.astype(str) + f"-{peak_month:02d}-{peak_day:02d}").to_numpy()

    # days from peak
    x = (dvals - peak) / np.timedelta64(1, "D")
    g = np.exp(-0.5 * (x / float(sigma_days)) ** 2)
    w = baseline + g

    # normalize within each year (vectorized)
    df_norm = pd.DataFrame({"y": y, "w": w})
    denom = df_norm.groupby("y")["w"].transform("sum").to_numpy()
    w = w / denom
    return w

def _largest_remainder_allocate(
    df: pd.DataFrame,
    total_col: str,
    weight_col: str,
    cap_col: str | None = None,
    out_col: str | None = None,
    group_keys=[STATE_FIPS_COLUMN, COUNTY_FIPS_COLUMN, YEAR_COLUMN],
):
    if out_col is None:
        out_col = total_col + "_alloc"

    df = df.copy()

    # Expected float allocation
    expected = df[total_col].astype(float) * df[weight_col].astype(float)
    base = np.floor(expected).astype(int)
    frac = (expected - base).astype(float)

    if cap_col is not None:
        cap = df[cap_col].astype(int)
        base = np.minimum(base, cap)

    df[out_col] = base

    # Group totals and remainder
    grp = df.groupby(list(group_keys), sort=False)
    tgt = grp[total_col].transform("first").astype(int)       # target repeated per row in group
    cur = grp[out_col].transform("sum").astype(int)           # current group sum repeated per row
    remain = (tgt - cur).astype(int)                          # remaining units needed per row's group

    if (remain < 0).any():
        # Shouldn't happen with floor(), but guard anyway.
        raise ValueError(f"Negative remainder detected for {out_col}. Check inputs / rounding.")

    if cap_col is None:
        # Uncapped: distributing remain only needs +1 per row max (since base is floor(expected)),
        # but we'll still do it robustly via ranks.
        rank = frac.groupby([df[k] for k in group_keys]).rank(method="first", ascending=False).astype(int)
        df[out_col] = df[out_col] + (rank <= remain).astype(int)

    else:
        cap = df[cap_col].astype(int)
        slack = (cap - df[out_col]).clip(lower=0).astype(int)

        # Feasibility check: per-group target must be <= sum of caps
        cap_sum = grp[cap_col].transform("sum").astype(int)
        if (tgt > cap_sum).any():
            bad = df.loc[tgt > cap_sum, list(group_keys)].drop_duplicates().head(10)
            raise ValueError(
                f"Infeasible allocation for {out_col}: target > sum(cap) in some groups.\nExamples:\n{bad}"
            )

        # Priority for filling: high frac first; rows with slack=0 get -inf
        df["_priority"] = np.where(slack.to_numpy() > 0, frac.to_numpy(), -np.inf)

        def _fill_group(g: pd.DataFrame) -> pd.DataFrame:
            need = int(g[total_col].iloc[0] - g[out_col].sum())
            if need <= 0:
                return g

            slack_g = (g[cap_col].astype(int) - g[out_col]).clip(lower=0).astype(int)
            if slack_g.sum() < need:
                # Should not happen due to feasibility check
                raise ValueError("Not enough slack inside a group to satisfy target.")

            order = np.argsort(-g["_priority"].to_numpy(), kind="mergesort")  # stable desc
            add = np.zeros(len(g), dtype=int)

            remaining = need
            for pos in order:
                if remaining == 0:
                    break
                s = int(slack_g.iloc[pos])
                if s <= 0:
                    continue
                take = s if s < remaining else remaining
                add[pos] = take
                remaining -= take

            g[out_col] = g[out_col].to_numpy() + add
            return g

        df = df.groupby(list(group_keys), group_keys=False, sort=False).apply(_fill_group)
        df = df.drop(columns=["_priority"])

    # Final strict validation (this is the check you were failing)
    chk = df.groupby(list(group_keys))[out_col].sum().astype(int)
    tgt_final = df.groupby(list(group_keys))[total_col].first().astype(int)
    if not chk.equals(tgt_final):
        # Helpful debug info
        diff = (tgt_final - chk).sort_values(ascending=False)
        raise ValueError(
            f"Allocation failed for {out_col}: sums don't match annual totals.\n"
            f"Top diffs (target - chk):\n{diff.head(20)}"
        )

    if cap_col is not None and (df[out_col] > df[cap_col].astype(int)).any():
        raise ValueError(f"Allocation failed for {out_col}: cap exceeded.")

    return df


def annual_to_weekly_synthetic_resample(
    df_annual: pd.DataFrame,
    climate_df: pd.DataFrame,
    week_rule: str = "W-MON",
    peak_month: int = 7,
    peak_day: int = 31,
    sigma_days: int = 35,
    baseline: float = 0.02,
):
    # --- Validation ---
    required = (
        [STATE_FIPS_COLUMN, COUNTY_FIPS_COLUMN, YEAR_COLUMN]
        + MANDATORY_HRI_COLUMNS
        + MANDATORY_DEMOGRAPHIC_COLUMNS
    )
    missing = [c for c in required if c not in df_annual.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    # --- Daily scaffold per year ---
    years = np.sort(df_annual[YEAR_COLUMN].astype(int).unique())
    dates = pd.DatetimeIndex(
        np.concatenate([
            pd.date_range(f"{y}-01-01", f"{y}-12-31", freq="D").values
            for y in years
        ])
    )
    day_scaffold = pd.DataFrame({LOCAL_DATE_COLUMN: dates})
    day_scaffold[YEAR_COLUMN] = day_scaffold[LOCAL_DATE_COLUMN].dt.year

    # --- Expand weekly climate data to daily ---
    climate_df[WEEK_COLUMN] = pd.to_datetime(climate_df[WEEK_COLUMN])

    daily_climate_df = climate_df[
        [
            COUNTY_FIPS_COLUMN,
            YEAR_COLUMN,
            WEEK_COLUMN,
            MAX_TEMP_HEAT_DAYS_P90_COLUMN,
            IS_HW_EVENT_COLUMN,
            TMAX_COLUMN,
        ]
    ].loc[climate_df.index.repeat(7)].reset_index(drop=True)

    daily_climate_df[LOCAL_DATE_COLUMN] = (
        daily_climate_df
        .groupby(daily_climate_df.index // 7)[WEEK_COLUMN]
        .transform(lambda x: x.iloc[0] + pd.to_timedelta(range(7), unit="D"))
    )

    # --- Cartesian merge: (state, county, year) × days ---
    keys = df_annual[
        [STATE_FIPS_COLUMN, COUNTY_FIPS_COLUMN, YEAR_COLUMN]
    ].drop_duplicates()

    daily = keys.merge(day_scaffold, on=YEAR_COLUMN, how="inner")

    # --- Merge county-specific climate data ---
    daily = daily.merge(
        daily_climate_df,
        on=[COUNTY_FIPS_COLUMN, LOCAL_DATE_COLUMN, YEAR_COLUMN],
        how="inner",
    )

    # --- Compute county–year climate weights ---
    daily[GAUSSIAN_WEIGHTS_COLUMN] = (
        daily.groupby(
            [COUNTY_FIPS_COLUMN, YEAR_COLUMN],
            sort=False,
            group_keys=False,
            observed=True,
        ).apply(
            _hybrid_climate_weights_group,
            include_groups=False,
            peak_month=peak_month,
            peak_day=peak_day,
            sigma_days=sigma_days,
            baseline=baseline,
        )
    )

    # attach annual totals to every daily row
    annual = df_annual.set_index([STATE_FIPS_COLUMN, COUNTY_FIPS_COLUMN, YEAR_COLUMN])
    metric_cols = [c for c in required if c not in [STATE_FIPS_COLUMN, COUNTY_FIPS_COLUMN, YEAR_COLUMN]]
    for c in metric_cols:
        daily[c] = daily.set_index([STATE_FIPS_COLUMN, COUNTY_FIPS_COLUMN, YEAR_COLUMN]).index.map(annual[c]).astype(int)

    daily = daily.set_index(LOCAL_DATE_COLUMN).sort_index()

    # 1) allocate daily agg
    daily = _largest_remainder_allocate(
        daily.reset_index(),
        total_col=COUNTY_TOTAL_HRI_COLUMN,
        weight_col=GAUSSIAN_WEIGHTS_COLUMN,
        out_col=LOCAL_AGG_COLUMN
    ).set_index(LOCAL_DATE_COLUMN)

    # 2) allocate daily male with cap=agg_d, female is remainder
    daily[MALE_TOTAL_TARGET_COLUMN] = daily[COUNTY_TOTAL_MALE_HRI_COLUMN]
    daily = _largest_remainder_allocate(
        daily.reset_index(),
        total_col=MALE_TOTAL_TARGET_COLUMN,
        weight_col=GAUSSIAN_WEIGHTS_COLUMN,
        cap_col=LOCAL_AGG_COLUMN,
        out_col=LOCAL_MALE_AGG_COLUMN
    ).set_index(LOCAL_DATE_COLUMN)
    daily[LOCAL_FEMALE_AGG_COLUMN] = daily[LOCAL_AGG_COLUMN] - daily[LOCAL_MALE_AGG_COLUMN]

    # 3) age splits (sequential, cap-aware)

    # male
    daily[MALE_UNDER_18_TARGET_COLUMN] = daily[COUNTY_UNDER_18_MALE_HRI_COLUMN]
    daily = _largest_remainder_allocate(
        daily.reset_index(), MALE_UNDER_18_TARGET_COLUMN, GAUSSIAN_WEIGHTS_COLUMN, cap_col=LOCAL_MALE_AGG_COLUMN, out_col=LOCAL_MALE_UNDER_18_AGG_COLUMN
    ).set_index(LOCAL_DATE_COLUMN)

    daily[MALE_REM_CAP_COLUMN] = daily[LOCAL_MALE_AGG_COLUMN] - daily[LOCAL_MALE_UNDER_18_AGG_COLUMN]
    daily[MALE_18_TO_65_TARGET_COLUMN] = daily[COUNTY_18_TO_65_MALE_HRI_COLUMN]
    daily = _largest_remainder_allocate(
        daily.reset_index(), MALE_18_TO_65_TARGET_COLUMN, GAUSSIAN_WEIGHTS_COLUMN, cap_col=MALE_REM_CAP_COLUMN, out_col=LOCAL_MALE_18_TO_65_AGG_COLUMN
    ).set_index(LOCAL_DATE_COLUMN)
    daily[LOCAL_MALE_OVER_65_AGG_COLUMN] = daily[LOCAL_MALE_AGG_COLUMN] - daily[LOCAL_MALE_UNDER_18_AGG_COLUMN] - daily[LOCAL_MALE_18_TO_65_AGG_COLUMN]

    # female
    daily[FEMALE_UNDER_18_TARGET_COLUMN] = daily[COUNTY_UNDER_18_FEMALE_HRI_COLUMN]
    daily = _largest_remainder_allocate(
        daily.reset_index(), FEMALE_UNDER_18_TARGET_COLUMN, GAUSSIAN_WEIGHTS_COLUMN, cap_col=LOCAL_FEMALE_AGG_COLUMN, out_col=LOCAL_FEMALE_UNDER_18_AGG_COLUMN
    ).set_index(LOCAL_DATE_COLUMN)

    daily[FEMALE_REM_CAP_COLUMN] = daily[LOCAL_FEMALE_AGG_COLUMN] - daily[LOCAL_FEMALE_UNDER_18_AGG_COLUMN]
    daily[FEMALE_18_TO_65_TARGET_COLUMN] = daily[COUNTY_18_TO_65_FEMALE_HRI_COLUMN]
    daily = _largest_remainder_allocate(
        daily.reset_index(), FEMALE_18_TO_65_TARGET_COLUMN, GAUSSIAN_WEIGHTS_COLUMN, cap_col=FEMALE_REM_CAP_COLUMN, out_col=LOCAL_FEMALE_18_TO_65_AGG_COLUMN
    ).set_index(LOCAL_DATE_COLUMN)
    daily[LOCAL_FEMALE_OVER_65_AGG_COLUMN] = daily[LOCAL_FEMALE_AGG_COLUMN] - daily[LOCAL_FEMALE_UNDER_18_AGG_COLUMN] - daily[LOCAL_FEMALE_18_TO_65_AGG_COLUMN]

    # 4) resample to weekly with multi-key groupby
    # Put keys as columns (not index) for grouping, and ensure date is index for resample
    if daily.index.name != LOCAL_DATE_COLUMN:
        daily = daily.set_index(LOCAL_DATE_COLUMN)

    weekly = (
        daily[REF_COLUMNS + METRIC_COLS]                # keep keys + metrics only
        .reset_index()                           # make date a column temporarily
        .set_index(LOCAL_DATE_COLUMN)                       # required for resample
        .groupby(REF_COLUMNS)[METRIC_COLS]              # group keys, but sum ONLY metric cols
        .resample(week_rule)
        .sum()
        .reset_index()
        .rename(columns={LOCAL_DATE_COLUMN: WEEK_COLUMN})
    )

    out = weekly[[WEEK_COLUMN] + REF_COLUMNS + METRIC_COLS].rename(columns={
        LOCAL_AGG_COLUMN: f"{WEEKLY_PREFIX}{COUNTY_TOTAL_HRI_COLUMN}",
        LOCAL_MALE_AGG_COLUMN: f"{WEEKLY_PREFIX}{COUNTY_TOTAL_MALE_HRI_COLUMN}",
        LOCAL_FEMALE_AGG_COLUMN: f"{WEEKLY_PREFIX}{COUNTY_TOTAL_FEMALE_HRI_COLUMN}",
        LOCAL_MALE_UNDER_18_AGG_COLUMN: f"{WEEKLY_PREFIX}{COUNTY_UNDER_18_MALE_HRI_COLUMN}",
        LOCAL_MALE_18_TO_65_AGG_COLUMN: f"{WEEKLY_PREFIX}{COUNTY_18_TO_65_MALE_HRI_COLUMN}",
        LOCAL_MALE_OVER_65_AGG_COLUMN: f"{WEEKLY_PREFIX}{COUNTY_OVER_65_MALE_HRI_COLUMN}",
        LOCAL_FEMALE_UNDER_18_AGG_COLUMN: f"{WEEKLY_PREFIX}{COUNTY_UNDER_18_FEMALE_HRI_COLUMN}",
        LOCAL_FEMALE_18_TO_65_AGG_COLUMN: f"{WEEKLY_PREFIX}{COUNTY_18_TO_65_FEMALE_HRI_COLUMN}",
        LOCAL_FEMALE_OVER_65_AGG_COLUMN: f"{WEEKLY_PREFIX}{COUNTY_OVER_65_FEMALE_HRI_COLUMN}",
    })

    return out


def main():
    args = parse_args()

    merged_full_annual_data_df = read_internal_pandas(Path(args.merged_data_with_county_hri), sep=",")
    merged_full_annual_data_df = columns_to_numeric(merged_full_annual_data_df)
    climate_df = read_internal_pandas(Path(args.climate_data), sep=",")
    climate_df = format_date_columns(climate_df)
    climate_df = columns_to_numeric(climate_df)

    weekly_converted_df = annual_to_weekly_synthetic_resample(merged_full_annual_data_df, climate_df, week_rule="W-MON", sigma_days=35)

    # Save merged dataframe
    write_pandas_df(
        pd.merge(
            merged_full_annual_data_df,
            weekly_converted_df,
            on=REF_COLUMNS,
            how="inner"
        ), Path(args.output_file)
    )

if __name__ == "__main__":
    main()