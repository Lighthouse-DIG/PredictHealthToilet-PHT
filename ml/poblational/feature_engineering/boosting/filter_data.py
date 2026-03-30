import pandas as pd

from column_utils import DATE_COLUMN

def filter_data_by_month(
    df: pd.DataFrame,
    start_month: int,
    end_month: int) -> pd.DataFrame:

    df_filtered = df.copy()

    df_filtered[DATE_COLUMN] = pd.to_datetime(
        df_filtered[DATE_COLUMN],
        format="%Y-%m-%d",
        errors="coerce"
    )

    mask = df_filtered[DATE_COLUMN].dt.month.between(start_month, end_month)

    return df_filtered.loc[mask].reset_index(drop=True)


def get_last_week_for_inference(df_inference: pd.DataFrame) -> pd.DataFrame:
    out = df_inference.copy()

    # Asegurar datetime
    out[DATE_COLUMN] = pd.to_datetime(
        out[DATE_COLUMN],
        format="%Y-%m-%d",
        errors="coerce"
    )
    out = out.dropna(subset=[DATE_COLUMN])

    # last week
    last_week = out[DATE_COLUMN].max()

    # current monday
    today = pd.Timestamp.today().normalize()
    current_week = today - pd.Timedelta(days=today.weekday())

    # Si la última semana es la siguiente a la actual -> coger la anterior
    if last_week == current_week + pd.Timedelta(days=7):
        target_week = out[DATE_COLUMN].sort_values().unique()[-2]
    else:
        target_week = last_week

    return out[out[DATE_COLUMN] == target_week].copy()