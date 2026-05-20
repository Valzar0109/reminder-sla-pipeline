import numpy as np
import pandas as pd


def classify_reminder_stage(df: pd.DataFrame) -> pd.DataFrame:
    """Classify each record according to the latest available workflow stage."""
    df = df.copy()

    conditions = [
        df["FINAL_STAGE_DATE"].notna(),
        df["REMINDER_3"].notna(),
        df["REMINDER_2"].notna(),
        df["REMINDER_1"].notna(),
    ]
    choices = ["Completed", "Shutdown", "Third", "Second"]

    df["CATEGORY_REMINDER"] = np.select(conditions, choices, default="First")
    df["STATUS"] = np.where(df["DAYS_LATE"].fillna(-1).eq(0), "Completed", "Pending")
    return df


def apply_allowed_delay_threshold(df: pd.DataFrame, allowed_delay_days: int) -> pd.DataFrame:
    """Subtract allowed delay threshold for stages that have a grace period."""
    df = df.copy()
    df["DAYS_LATE"] = pd.to_numeric(df["DAYS_LATE"], errors="coerce")

    grace_mask = df["CATEGORY_REMINDER"].astype(str).str.lower().isin(
        ["second", "third", "shutdown"]
    )
    df.loc[grace_mask, "DAYS_LATE"] = df.loc[grace_mask, "DAYS_LATE"] - allowed_delay_days
    df["DAYS_LATE"] = df["DAYS_LATE"].clip(lower=0)
    return df


def remove_completed_cases(df: pd.DataFrame) -> pd.DataFrame:
    """Remove cases already completed after final stage date is available."""
    df = df.copy()
    if {"STATUS", "FINAL_STAGE_DATE"}.issubset(df.columns):
        df.loc[
            df["FINAL_STAGE_DATE"].notna() & df["STATUS"].ne(""),
            "STATUS",
        ] = "Completed"
        df = df[df["STATUS"].astype(str).str.lower().ne("completed")]
    return df.reset_index(drop=True)
