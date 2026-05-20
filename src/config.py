from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
INPUT_FILE = BASE_DIR / "data" / "sample_input.xlsx"
OUTPUT_FILE = BASE_DIR / "output" / "processed_reminder_queue.xlsx"

DATE_COLUMNS = [
    "DUE_DATE",
    "REMINDER_1",
    "REMINDER_2",
    "REMINDER_3",
    "FINAL_STAGE_DATE",
]

# Business rule: stages after the first reminder have an allowed 15-day cushion.
ALLOWED_DELAY_DAYS = 15

# Example workload distribution rule.
# OWNER_A receives a target share of assignable cases; the remaining cases are split.
OWNER_A_TARGET_SHARE = 0.10
OWNERS = ["OWNER_A", "OWNER_B", "OWNER_C"]

COLUMNS_TO_DROP = [
    "SALES_CHANNEL_DESC",
    "CONTACT",
    "EMAIL",
    "PHONE",
    "EFFECTIVE_DATE",
    "EXPIRATION_DATE",
    "POLICY_TYPE",
    "PREMIUM",
    "ADDITIONAL_PREMIUM",
    "SEGMENT",
    "AGENT",
    "BROKERAGE_NAME",
    "CUSTOM_GRACE_PERIOD",
    "TOD_PERIODICITY",
    "PERIOD_NUMBER",
    "DUE_TO_FIRST",
    "FIRST_TO_SECOND",
    "SECOND_TO_THIRD",
    "THIRD_TO_FINAL",
]
