from pathlib import Path

import pandas as pd
from openpyxl import load_workbook
from openpyxl.worksheet.table import Table, TableStyleInfo
from openpyxl.utils import get_column_letter


def export_with_table(df: pd.DataFrame, output_path: Path, sheet_name: str = "Data") -> Path:
    """Export a dataframe to Excel and apply an Excel table style."""
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    temp_file = output_path.with_name(f"{output_path.stem}_temp.xlsx")
    df.to_excel(temp_file, index=False, sheet_name=sheet_name)

    wb = load_workbook(temp_file)
    ws = wb[sheet_name]

    if ws.max_row > 1 and ws.max_column > 1:
        table_ref = f"A1:{get_column_letter(ws.max_column)}{ws.max_row}"
        table = Table(displayName="AssignedTable", ref=table_ref)
        style = TableStyleInfo(
            name="TableStyleMedium4",
            showFirstColumn=False,
            showLastColumn=False,
            showRowStripes=True,
            showColumnStripes=False,
        )
        table.tableStyleInfo = style
        ws.add_table(table)

    for column_cells in ws.columns:
        max_length = max(len(str(cell.value)) if cell.value is not None else 0 for cell in column_cells)
        ws.column_dimensions[column_cells[0].column_letter].width = min(max_length + 2, 35)

    wb.save(output_path)

    try:
        temp_file.unlink()
    except FileNotFoundError:
        pass

    return output_path
