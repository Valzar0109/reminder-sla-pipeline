import numpy as np
import pandas as pd


def assign_task_owners(
    df: pd.DataFrame,
    target_share: float = 0.10,
    seed: int = 42,
) -> pd.DataFrame:
    """
    Assign unowned cases across a small operations team.

    Portfolio-safe version of a workload balancing rule:
    - Preassign records from ACCOUNT_MANAGER_A to OWNER_C.
    - Assign a target share of total work to OWNER_B.
    - Assign additional cases to OWNER_C so OWNER_B and OWNER_C remain balanced.
    - Assign the remaining free cases to OWNER_A.
    """
    df = df.copy()
    rng = np.random.default_rng(seed)

    if "TASK_OWNER" not in df.columns:
        df["TASK_OWNER"] = pd.Series(pd.NA, index=df.index, dtype="string")
    else:
        df["TASK_OWNER"] = df["TASK_OWNER"].astype("string")

    if "ACCOUNT_MANAGER" in df.columns:
        account_manager_mask = (
            df["ACCOUNT_MANAGER"]
            .fillna("")
            .astype(str)
            .str.upper()
            .eq("ACCOUNT_MANAGER_A")
        )
        df.loc[account_manager_mask, "TASK_OWNER"] = "OWNER_C"

    total_cases = len(df)
    preassigned_owner_c = int((df["TASK_OWNER"] == "OWNER_C").sum())
    target_cases = int(round(target_share * total_cases))

    target_cases = max(target_cases, min(total_cases, total_cases // 2))
    free_index = df.index[df["TASK_OWNER"].isna()]

    owner_c_needed = max(0, target_cases - preassigned_owner_c)

    if target_cases + owner_c_needed > len(free_index):
        target_cases = min(target_cases, (len(free_index) + preassigned_owner_c) // 2)
        owner_c_needed = max(0, target_cases - preassigned_owner_c)

    if target_cases > 0 and len(free_index) > 0:
        owner_b_take = min(target_cases, len(free_index))
        owner_b_idx = rng.choice(free_index.to_numpy(), size=owner_b_take, replace=False)
        df.loc[owner_b_idx, "TASK_OWNER"] = "OWNER_B"
        free_index = free_index.difference(owner_b_idx)

    if owner_c_needed > 0 and len(free_index) > 0:
        owner_c_take = min(owner_c_needed, len(free_index))
        owner_c_idx = rng.choice(free_index.to_numpy(), size=owner_c_take, replace=False)
        df.loc[owner_c_idx, "TASK_OWNER"] = "OWNER_C"
        free_index = free_index.difference(owner_c_idx)

    if len(free_index) > 0:
        df.loc[free_index, "TASK_OWNER"] = "OWNER_A"

    df["ASSIGNED_TO"] = df["TASK_OWNER"]
    return df
