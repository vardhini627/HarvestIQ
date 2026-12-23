
from pathlib import Path
import pandas as pd

DATA_FOLDER = (
    Path.home()
    / "Downloads"
    / "TVBG_banana_register_Dec25_Nov26"
)

OUTPUT_FOLDER = Path("processed_data")
OUTPUT_FILE = OUTPUT_FOLDER / "farmer_transactions_anonymised.csv"

procurement_types = {"kharedi", "pur", "purchase"}

frames = []

# Read procurement records from all monthly files
for file in sorted(DATA_FOLDER.glob("*.csv")):
    df = pd.read_csv(file, dtype=str, encoding="utf-8-sig")

    df["TYPE_CLEAN"] = df["TYPE"].str.strip().str.lower()
    df = df[df["TYPE_CLEAN"].isin(procurement_types)].copy()

    frames.append(df)

data = pd.concat(frames, ignore_index=True)

# Clean identifiers in memory only
data["PARTY_CODE"] = data["PARTY_CODE"].str.strip()
data["PARTY_NAME"] = data["PARTY_NAME"].str.strip()

valid = data[
    data["PARTY_CODE"].notna()
    & data["PARTY_CODE"].ne("")
    & data["PARTY_NAME"].notna()
    & data["PARTY_NAME"].ne("")
]

# Identify one-to-one mappings
names_per_code = valid.groupby("PARTY_CODE")["PARTY_NAME"].nunique()
codes_per_name = valid.groupby("PARTY_NAME")["PARTY_CODE"].nunique()

safe_codes = set(names_per_code[names_per_code == 1].index)
safe_names = set(codes_per_name[codes_per_name == 1].index)

safe_pairs = valid[
    valid["PARTY_CODE"].isin(safe_codes)
    & valid["PARTY_NAME"].isin(safe_names)
][["PARTY_CODE", "PARTY_NAME"]].drop_duplicates()

# Create temporary IDs without saving the mapping
safe_pairs = safe_pairs.sort_values("PARTY_CODE").reset_index(drop=True)

id_mapping = {
    (row.PARTY_CODE, row.PARTY_NAME): f"F{i:03d}"
    for i, row in enumerate(safe_pairs.itertuples(index=False), start=1)
}
# Assign anonymous IDs
data["FARMER_ID"] = data.apply(
    lambda row: id_mapping.get(
        (row["PARTY_CODE"], row["PARTY_NAME"]),
        "Needs Review"
    ),
    axis=1
)

# Standardise quantities to Qtl
qty = pd.to_numeric(data["QTY"], errors="coerce")
unit = data["UNIT"].str.strip().str.lower()

if qty.isna().any():
    raise ValueError("Invalid or missing quantities found.")

if unit.isna().any() or unit.eq("").any():
    raise ValueError("Missing units found.")

unknown_units = set(unit.unique()) - {"qtl", "kg", "cartons"}

if unknown_units:
    raise ValueError(f"Unknown units: {unknown_units}")

qty_qtl = qty.copy()
qty_qtl.loc[unit == "kg"] /= 100
qty_qtl.loc[unit == "cartons"] *= 13 / 100
qty_qtl = qty_qtl.round(6)

# Build output with no personal information
output = pd.DataFrame({
    "TXN_DATE": data["TXN_DATE"],
    "TYPE": data["TYPE"].str.strip(),
    "FARMER_ID": data["FARMER_ID"],
    "QTY_QTL": qty_qtl
})

if len(output) != len(data):
    raise ValueError("Input and output row counts do not match.")

OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)
output.to_csv(OUTPUT_FILE, index=False)

print("\nFARMER ANONYMISATION REPORT")
print("=" * 45)
print("Procurement records:", len(data))
print("Safe farmer IDs created:", len(id_mapping))
print("Records needing review:", int(
    (output["FARMER_ID"] == "Needs Review").sum()
))
print("Output rows:", len(output))
print("Personal columns included: 0")
print("Output file:", OUTPUT_FILE)
print("\nAnonymisation completed.")
