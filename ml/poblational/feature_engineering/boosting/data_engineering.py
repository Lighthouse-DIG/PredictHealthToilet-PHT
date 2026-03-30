import pandas as pd
import numpy as np

from column_utils import (GLOBAL_COUNTY_FIPS, DATE_COLUMN, YEAR_COLUMN,
                           GLOBAL_IS_HW_COLUMN, CLIMATE_MAIN_COLUMNS, GLOBAL_MAX_TEMP_HEAT_DAYS_P95_COLUMN,
                           GLOBAL_TMEAN_COLUMN, GLOBAL_TMIN_COLUMN, GLOBAL_TMAX_COLUMN, GLOBAL_RH_COLUMN,
                           VULNERABILITY_POP_COLUMNS, VULNERABILITY_ECO_COLUMNS,                           
                           SEASON_GAUSSIAN_COLUMN, TMAX_X_RH_COLUMN, P95_X_SEASON_COLUMN,
                           KERNEL_LAG_PREFIX, HW_X_SEASON_KERNEL_LAG_PREFIX,
                           INTERACTION_STRING, CUADRATIC_TERM_STRING
                           )

def add_season_kernels_and_interactions(df: pd.DataFrame,
                                        mu_doy: float = 212.0,
                                        sigma_doy: float = 35.0,  
                                        max_lag: int = 2,
                                        decay: float = 0.7) -> pd.DataFrame:
    """Adds seasonality-modulated exposure features for heat-related risk modeling.
    Parameters
    ----------
    df : pd.DataFrame
        Input dataframe containing at least the columns:
        ['county_fips', 'week', 'is_heat_wave', 'p95'].
    mu_doy : float, default=212.0
        Center of the seasonal Gaussian (day of year), e.g. 212 = July 31.
    sigma_doy : float, default=35.0
        Spread of the seasonal Gaussian, controlling how sharply risk is
        concentrated around peak summer.
    max_lag : int, default=2
        Maximum lag (in weeks) for the causal heat-wave kernels.
    decay : float, default=0.7
        Exponential decay rate applied to lagged heat-wave indicators.

    Returns
    -------
    pd.DataFrame
        DataFrame with added seasonal, kernel, and interaction features.
    """

    df_featured = df.sort_values([GLOBAL_COUNTY_FIPS, DATE_COLUMN]).copy()

    # Season gaussian
    d = pd.to_datetime(
        df_featured[DATE_COLUMN],
        format="%Y-%m-%d",
        errors="coerce"
    )
    doy = d.dt.dayofyear.to_numpy()
    df_featured[SEASON_GAUSSIAN_COLUMN] = np.exp(-0.5 * ((doy - mu_doy) / sigma_doy) ** 2)

    # Esto tiene en cuenta el peso de dias consecutivos por temporada, no pesa lo mismo en Junio que en Agosto (aclimatación)
    df_featured[P95_X_SEASON_COLUMN] = df_featured[GLOBAL_MAX_TEMP_HEAT_DAYS_P95_COLUMN] * df_featured[SEASON_GAUSSIAN_COLUMN]

    # Causal kernels
    for lag in range(max_lag + 1):
        w = np.exp(-decay * lag)

        df_featured[f"{KERNEL_LAG_PREFIX}{lag}"] = (
            df_featured.groupby(GLOBAL_COUNTY_FIPS)[GLOBAL_IS_HW_COLUMN]
               .shift(lag)
               .fillna(0)
               .astype(float) * w
        )
         # Interactions
        df_featured[f"{HW_X_SEASON_KERNEL_LAG_PREFIX}{lag}"] = df_featured[SEASON_GAUSSIAN_COLUMN] * df_featured[f"{KERNEL_LAG_PREFIX}{lag}"]         

    return df_featured

def vulnerability_interactions(max_lag: int=2):
    """
    Interactions:
      - Heat exposure (tmax/tmin/tmean, rh, is_heat_wave) x vulnerability
      - Sectors interact with is_heat_wave and tmax (outdoor work)
    """
    kernel_features = [f"{KERNEL_LAG_PREFIX}{lag}" for lag in range(max_lag + 1)]
    climate_interaction = CLIMATE_MAIN_COLUMNS + kernel_features
    sector_climate_interaction = [GLOBAL_TMAX_COLUMN] + kernel_features

    pairs = []

    # Heat x census vulnerability
    for col in climate_interaction:
        for v in VULNERABILITY_POP_COLUMNS:
            pairs.append((col, v))

    # Outdoor/sector structure: tmax and is_heat_wave x sectors
    for col in sector_climate_interaction:
        for s in VULNERABILITY_ECO_COLUMNS:
            pairs.append((col, s))

    # Humidity amplification in vulnerable groups: (tmax*rh) x (some vulnerability)
    for v in VULNERABILITY_POP_COLUMNS:
        pairs.append((TMAX_X_RH_COLUMN, v))

    return pairs


def prepare_model_data(df: pd.DataFrame,
                       mu_doy: float = 212.0,
                       sigma_doy: float = 35.0,
                       max_lag: int = 2,
                       decay: float = 0.7) -> pd.DataFrame:

    df_featured = add_season_kernels_and_interactions(df, mu_doy, sigma_doy, max_lag, decay)
    
    # Nonlinear terms: quadratic heat terms
    for c in [GLOBAL_TMAX_COLUMN, GLOBAL_TMEAN_COLUMN, GLOBAL_TMIN_COLUMN]:
        if c in df_featured.columns:
            df_featured[f"{c}{CUADRATIC_TERM_STRING}"] = df_featured[c] ** 2

    # Heat-humidity interaction (proxy for heat index effect)
    if GLOBAL_TMAX_COLUMN in df_featured.columns and GLOBAL_RH_COLUMN in df_featured.columns:
        df_featured[TMAX_X_RH_COLUMN] = df_featured[GLOBAL_TMAX_COLUMN] * df_featured[GLOBAL_RH_COLUMN]

    # Vulnerability interactions
    for a, b in vulnerability_interactions(max_lag=max_lag):
        if a in df_featured.columns and b in df_featured.columns:
            df_featured[f"{a}{INTERACTION_STRING}{b}"] = df_featured[a] * df_featured[b]

    # Year column
    df_featured[YEAR_COLUMN] = pd.to_datetime(df_featured[DATE_COLUMN]).dt.year

    return df_featured
