import pandas as pd
from pathlib import Path

data_folder = Path(
    r"C:\Users\adip5\Downloads\TVBG_banana_register_Dec25_Nov26"
)

exception_ids = {
    "TV10798",
    "TV11868",
    "TV12322",
    "TV12275",
    "TV13003"
}

print("\nSOURCE CSV VERIFICATION")
print("=" * 70)

for file in sorted(data_folder.glob("*.csv")):
    df = pd.read_csv(file, dtype=str)

    if "TXN_NO" not in df.columns:
        continue

    matched = df[df["TXN_NO"].isin(exception_ids)]

    if not matched.empty:
        columns = [
            "TXN_NO",
            "TXN_DATE",
            "TYPE",
            "QTY",
            "UNIT",
            "REJECT_KG"
        ]

        print(f"\nFile: {file.name}")
        print(matched[columns].to_string(index=False))

print("\nSource verification completed.")