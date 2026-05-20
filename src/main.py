import pandas as pd

from config import ALLOWED_DELAY_DAYS, COLUMNS_TO_DROP, DATE_COLUMNS, INPUT_FILE, OUTPUT_FILE, OWNER_A_TARGET_SHARE
from date_utils import convert_date_columns, normalize_column_names
from export_utils import export_with_table
from owner_assignment import assign_task_owners
from reminder_logic import apply_allowed_delay_threshold, classify_reminder_stage, remove_completed_cases
from transformations import apply_business_filters, calculate_stage_gaps


def run_pipeline(input_file=INPUT_FILE, output_file=OUTPUT_FILE) -> pd.DataFrame:
    """Run the full operational reminder SLA pipeline."""
    df = pd.read_excel(input_file, engine="openpyxl")

    df = normalize_column_names(df)
    df = convert_date_columns(df, DATE_COLUMNS)
    df = apply_business_filters(df)
    df = calculate_stage_gaps(df)
    df = classify_reminder_stage(df)
    df = apply_allowed_delay_threshold(df, ALLOWED_DELAY_DAYS)
    df = remove_completed_cases(df)
    df = assign_task_owners(df, target_share=OWNER_A_TARGET_SHARE)

    df = df.drop(columns=COLUMNS_TO_DROP, errors="ignore")

    export_with_table(df, output_file, sheet_name="Data")
    print(f"✅ File exported: {output_file.resolve()}")
    return df


if __name__ == "__main__":
    run_pipeline()
