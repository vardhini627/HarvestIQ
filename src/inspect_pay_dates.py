from pathlib import Path
import pandas as pd

DATA_FOLDER = (
    Path.home()
    / "Downloads"
    / "TVBG_banana_register_Dec25_Nov26"
)


def main():
    files = sorted(DATA_FOLDER.glob("*.csv"))

    print("\nPAYMENT DATE INITIAL INSPECTION")
    print("=" * 55)

    total_rows = 0
    total_missing = 0

    for file in files:
        df = pd.read_csv(file)

        if "PAY_DATE" not in df.columns:
            print(f"Missing PAY_DATE column: {file.name}")
            continue

        dates = df["PAY_DATE"].astype("string").str.strip()

        missing = dates.isna() | dates.eq("")
        valid_values = dates[~missing]

        total_rows += len(df)
        total_missing += int(missing.sum())

        print(f"\nFile: {file.name}")
        print("Rows:", len(df))
        print("Missing payment dates:", int(missing.sum()))
        print("Distinct non-empty values:", valid_values.nunique())
        print("Sample values:")

        for value in valid_values.drop_duplicates().head(10):
            print(value)

    print("\nSUMMARY")
    print("Total rows:", total_rows)
    print("Missing payment dates:", total_missing)


if __name__ == "__main__":
    main()