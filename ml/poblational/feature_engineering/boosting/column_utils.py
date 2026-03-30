TARGET_COLUMN = "weekly_county_tot_hri_agg"
GLOBAL_COUNTY_FIPS = "county_fips"
DATE_COLUMN = "week"
YEAR_COLUMN = "year"

GLOBAL_IS_HW_COLUMN = 'is_heat_wave'
GLOBAL_TMAX_COLUMN = "tmax"
GLOBAL_TMEAN_COLUMN = 'tmean'
GLOBAL_TMIN_COLUMN = 'tmin'
GLOBAL_RH_COLUMN = 'rh'
GLOBAL_MAX_TEMP_HEAT_DAYS_P95_COLUMN = 'max_tem_heat_day_rel_thr_95t_per'

# Feature engineering Variables:
SEASON_GAUSSIAN_COLUMN = "season_gaussian"
TMAX_X_RH_COLUMN = "tmax_x_rh"
P95_X_SEASON_COLUMN = "p95_x_season"

INTERACTION_STRING = "_x_"

CLIMATE_MAIN_COLUMNS = ["tmax", "tmin", "tmean", "rh"]
VULNERABILITY_POP_COLUMNS = ["DP05_0030E",
                             #"DP05_0031E", Incluir mujeres de las de 65 años
                             "DP05_0005E", "DP05_0014E", "DP05_0015E", "DP05_0016E", "DP05_0017E"]
VULNERABILITY_ECO_COLUMNS = ['construction', 'agriculture']

KERNEL_LAG_PREFIX = "hw_kernel_lag"
HW_X_SEASON_KERNEL_LAG_PREFIX= "hw_x_season_kernel_lag"
CUADRATIC_TERM_STRING = "2"
