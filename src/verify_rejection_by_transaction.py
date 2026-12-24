import pandas as pd
from pathlib import Path

data_folder = Path(
    r"C:\Users\adip5\Downloads\TVBG_banana_register_Dec25_Nov26"
)

exception_ids = {
    "TV10798",
    "TV11868",
    "TV12275",
    "TV12322",
    "TV13003"
}

unit_factors = {
    "kg": 1,
    "qtl": 100,
    "cartons": 13
}

print("\nTRANSACTION-LEVEL REJECTION REVIEW")
print("=" * 75)

for file in sorted(data_folder.glob("*.csv")):
    df = pd.read_csv(file, dtype=str)

    matched = df[df["TXN_NO"].isin(exception_ids)].copy()

    if matched.empty:
        continue

    matched["QTY_NUMERIC"] = pd.to_numeric(
        matched["QTY"], errors="coerce"
    )

    matched["UNIT_FACTOR"] = (
        matched["UNIT"].str.strip().str.lower()
        .map(unit_factors)
    )

    matched["QUANTITY_KG"] = (
        matched["QTY_NUMERIC"] * matched["UNIT_FACTOR"]
    )

    print(f"\nFile: {file.name}")

    summary = matched.groupby(
        ["TXN_NO", "TYPE"], dropna=False
    ).agg(
        row_count=("TXN_NO", "size"),
        total_quantity_kg=("QUANTITY_KG", "sum"),
        rejection_values=("REJECT_KG", "nunique"),
        rejection_value=("REJECT_KG", "first")
    ).reset_index()

    print(summary.to_string(index=False))

print("\nTransaction-level review completed.")