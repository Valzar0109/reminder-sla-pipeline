import pandas as pd


def normalize_column_names(df: pd.DataFrame) -> pd.DataFrame:
    """Normalize column names while preserving readability."""
    df = df.copy()
    df.columns = [
        str(col)
        .replace("\u00a0", " ")
        .strip()
        .replace(" ", "_")
        .replace("#", "ID")
        .upper()
        for col in df.columns
    ]
    return df


def parse_mixed_date(series: pd.Series, excel_offset_days: int = 15) -> pd.Series:
    """
    Convert a date column that may contain Excel serials, strings, or datetimes.

    The Excel serial offset is included because some operational exports can store
    date-like codes that require a business-confirmed offset before conversion.
    Adjust or remove this argument based on the source system behavior.
    """
    if pd.api.types.is_datetime64_any_dtype(series):
        return pd.to_datetime(series, errors="coerce").dt.normalize()

    output = pd.Series(pd.NaT, index=series.index, dtype="datetime64[ns]")

    numeric_values = pd.to_numeric(series, errors="coerce")
    numeric_mask = numeric_values.notna()

    if numeric_mask.any():
        output.loc[numeric_mask] = (
            pd.to_datetime(
                numeric_values.loc[numeric_mask] + excel_offset_days,
                origin="1899-12-30",
                unit="D",
                errors="coerce",
            )
            .dt.normalize()
        )

    text_mask = ~numeric_mask
    if text_mask.any():
        cleaned = (
            series.loc[text_mask]
            .astype(str)
            .str.replace("\u00a0", " ", regex=False)
            .str.strip()
            .str.replace(r"\s+", " ", regex=True)
            .str.replace(r"(?i)a\.m\.|a\.?m\.?", "AM", regex=True)
            .str.replace(r"(?i)p\.m\.|p\.?m\.?", "PM", regex=True)
        )

        parsed = pd.Series(pd.NaT, index=cleaned.index, dtype="datetime64[ns]")
        date_formats = ["%d/%m/%Y %H:%M:%S %p", "%d/%m/%Y %H:%M:%S", "%d/%m/%Y"]

        remaining = cleaned.copy()
        for fmt in date_formats:
            attempted = pd.to_datetime(remaining, format=fmt, errors="coerce")
            parsed = parsed.where(parsed.notna(), attempted)
            remaining = remaining[parsed.isna()]
            if remaining.empty:
                break

        if parsed.isna().any():
            fallback = pd.to_datetime(cleaned, dayfirst=True, errors="coerce")
            parsed = parsed.where(parsed.notna(), fallback)

        output.loc[text_mask] = parsed.dt.normalize()

    return output


def convert_date_columns(df: pd.DataFrame, date_columns: list[str]) -> pd.DataFrame:
    """Convert configured date columns and create missing ones as NaT."""
    df = df.copy()
    for column in date_columns:
        if column in df.columns:
            df[column] = parse_mixed_date(df[column])
        else:
            df[column] = pd.NaT
    return df
