import pandas as pd


def apply_business_filters(df: pd.DataFrame) -> pd.DataFrame:
    """Keep only records relevant for the operational reminder queue."""
    df = df.copy()

    if "CGS" in df.columns:
        df = df[df["CGS"].astype(str).str.upper().eq("NO")]

    sales_col = None
    for candidate in ["SALES_CHANNEL_DESC", "SALES_CHANNEL_DESC_"]:
        if candidate in df.columns:
            sales_col = candidate
            break

    if sales_col is not None:
        allowed_channels = ["DMO", "DS", "FINANCIAL PARTNER"]
        df = df[df[sales_col].astype(str).str.upper().isin(allowed_channels)]

    if "TOD_PERIODICITY" in df.columns:
        df = df[df["TOD_PERIODICITY"].astype(str).str.upper().eq("MONTHLY")]

    return df.reset_index(drop=True)


def calculate_stage_gaps(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate calendar-day gaps between reminder workflow stages."""
    df = df.copy()
    today = pd.Timestamp.today().normalize()

    df["DUE_TO_FIRST"] = (df["REMINDER_1"].fillna(today) - df["DUE_DATE"]).dt.days
    df["FIRST_TO_SECOND"] = (df["REMINDER_2"].fillna(today) - df["REMINDER_1"]).dt.days
    df["SECOND_TO_THIRD"] = (df["REMINDER_3"].fillna(today) - df["REMINDER_2"]).dt.days
    df["THIRD_TO_FINAL"] = (df["FINAL_STAGE_DATE"].fillna(today) - df["REMINDER_3"]).dt.days

    df["DAYS_LATE"] = (
        df["THIRD_TO_FINAL"]
        .fillna(df["SECOND_TO_THIRD"])
        .fillna(df["FIRST_TO_SECOND"])
        .fillna(df["DUE_TO_FIRST"])
    )

    return df
