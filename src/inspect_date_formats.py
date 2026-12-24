from pathlib import Path
import pandas as pd

DATA_FOLDER = (
    Path.home()
    / "Downloads"
    / "TVBG_banana_register_Dec25_Nov26"
)

for file in sorted(DATA_FOLDER.glob("*.csv")):
    df = pd.read_csv(file)

    if "TXN_DATE" not in df.columns:
        continue

    raw_dates = df["TXN_DATE"].dropna().astype(str).str.strip()

    print(f"\nFILE: {file.name}")
    print("-" * 40)
    print("Sample date values:")

    for value in raw_dates.drop_duplicates().head(10):
        print(value)

    print("Total distinct date values:", raw_dates.nunique())