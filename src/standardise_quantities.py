
from pathlib import Path
import pandas as pd

DATA_FOLDER = (
    Path.home()
    / "Downloads"
    / "TVBG_banana_register_Dec25_Nov26"
)

OUTPUT_FOLDER = Path("processed_data")
OUTPUT_FILE = OUTPUT_FOLDER / "transactions_qtl.csv"

frames = []
total_input_rows = 0

if not DATA_FOLDER.exists():
    raise FileNotFoundError(f"Data folder not found: {DATA_FOLDER}")

csv_files = sorted(DATA_FOLDER.glob("*.csv"))

if not csv_files:
    raise FileNotFoundError("No monthly CSV files found.")

for file in csv_files:
    df = pd.read_csv(file, dtype=str, encoding="utf-8-sig")

    required_columns = {"QTY", "UNIT", "TYPE"}
    missing_columns = required_columns - set(df.columns)

    if missing_columns:
        raise ValueError(
            f"{file.name}: Missing columns {missing_columns}"
        )

    total_input_rows += len(df)

    qty = pd.to_numeric(df["QTY"], errors="coerce")
    unit = df["UNIT"].str.strip().str.lower()

    if qty.isna().any():
        raise ValueError(f"{file.name}: Invalid or missing quantities found.")

    if unit.isna().any() or unit.eq("").any():
        raise ValueError(f"{file.name}: Missing units found.")

    unknown_units = sorted(set(unit.unique()) - {"qtl", "kg", "cartons"})

    if unknown_units:
        raise ValueError(
            f"{file.name}: Unknown units found: {unknown_units}"
        )

    qty_qtl = qty.copy()
    qty_qtl.loc[unit == "kg"] /= 100
    qty_qtl.loc[unit == "cartons"] *= 13 / 100
    qty_qtl = qty_qtl.round(6)

    clean_df = pd.DataFrame({
        "TYPE": df["TYPE"].str.strip(),
        "SOURCE_UNIT": unit,
        "QTY_QTL": qty_qtl
    })

    frames.append(clean_df)

data = pd.concat(frames, ignore_index=True)

if len(data) != total_input_rows:
    raise ValueError("Input and output row counts do not match.")

if data["QTY_QTL"].isna().any():
    raise ValueError("Converted quantities contain missing values.")

OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)
data.to_csv(OUTPUT_FILE, index=False)

print("\nQUANTITY STANDARDISATION REPORT")
print("=" * 45)
print("Monthly files processed:", len(csv_files))
print("Input rows:", total_input_rows)
print("Output rows:", len(data))
print("Standard quantity unit: Qtl")
print("Source units:", sorted(data["SOURCE_UNIT"].unique()))
print("Invalid converted quantities:", int(data["QTY_QTL"].isna().sum()))
print("Negative quantities:", int((data["QTY_QTL"] < 0).sum()))
print("Zero quantities:", int((data["QTY_QTL"] == 0).sum()))
print("Output file:", OUTPUT_FILE)
print("\nQuantity standardisation completed.")
