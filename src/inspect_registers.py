
from pathlib import Path
import pandas as pd

DATA_FOLDER = Path.home() / "Downloads" / "TVBG_banana_register_Dec25_Nov26"

csv_files = sorted(DATA_FOLDER.glob("*.csv"))

all_types = {}
total_rows = 0
missing_qty = 0
invalid_qty = 0
unknown_units = 0

allowed_units = {"qtl", "kg", "cartons"}

for file in csv_files:
    df = pd.read_csv(file, dtype=str, encoding="utf-8-sig")
    total_rows += len(df)

    # Check transaction types without displaying personal information
    if "TYPE" in df.columns:
        counts = df["TYPE"].fillna("MISSING").str.strip().value_counts()
        for name, count in counts.items():
            all_types[name] = all_types.get(name, 0) + int(count)

    # Check quantity values
    qty = df["QTY"].str.strip()
    missing_qty += int(qty.isna().sum() + qty.eq("").sum())

    numeric_qty = pd.to_numeric(qty, errors="coerce")
    invalid_qty += int((numeric_qty.isna() & qty.notna() & qty.ne("")).sum())

    # Check units
    units = df["UNIT"].str.strip().str.lower()
    unknown_units += int((~units.isin(allowed_units) & units.notna() & units.ne("")).sum())

print("\nHARVESTIQ - DATA QUALITY PROFILE")
print("=" * 45)

print(f"Total rows: {total_rows}")
print(f"Missing quantity values: {missing_qty}")
print(f"Invalid numeric quantity values: {invalid_qty}")
print(f"Unknown quantity units: {unknown_units}")

print("\nTransaction type counts:")
for name, count in sorted(all_types.items()):
    print(f"{name}: {count}")

print("\nInspection completed.")
