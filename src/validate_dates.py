
from pathlib import Path
import pandas as pd

DATA_FOLDER = (
    Path.home()
    / "Downloads"
    / "TVBG_banana_register_Dec25_Nov26"
)

START_DATE = pd.Timestamp("2025-12-01")
END_DATE = pd.Timestamp("2026-11-30")


def parse_transaction_dates(raw_dates):
    raw_dates = raw_dates.astype("string").str.strip()

    parsed = pd.Series(
        pd.NaT,
        index=raw_dates.index,
        dtype="datetime64[ns]"
    )

    # ISO format: YYYY-MM-DD
    iso_mask = raw_dates.str.match(
        r"^\d{4}-\d{2}-\d{2}$",
        na=False
    )

    parsed.loc[iso_mask] = pd.to_datetime(
        raw_dates.loc[iso_mask],
        format="%Y-%m-%d",
        errors="coerce"
    )

    # Other formats: DD-MM-YYYY, DD/MM/YY, DD-MMM-YY
    other_mask = raw_dates.notna() & ~iso_mask

    parsed.loc[other_mask] = pd.to_datetime(
        raw_dates.loc[other_mask],
        format="mixed",
        dayfirst=True,
        errors="coerce"
    )

    return parsed


def main():
    files = sorted(DATA_FOLDER.glob("*.csv"))

    if not files:
        raise FileNotFoundError("No monthly CSV files found.")

    total_rows = 0
    total_missing = 0
    total_invalid = 0
    total_outside_period = 0
    total_duplicates = 0

    all_dates = []

    print("\nTRANSACTION DATE QUALITY REPORT")
    print("=" * 45)

    for file in files:
        df = pd.read_csv(file)

        if "TXN_DATE" not in df.columns:
            print(f"{file.name}: TXN_DATE column missing")
            continue

        raw_dates = df["TXN_DATE"].astype("string").str.strip()

        dates = parse_transaction_dates(raw_dates)

        missing_mask = raw_dates.isna() | raw_dates.eq("")
        invalid_mask = ~missing_mask & dates.isna()

        outside_mask = (
            dates.notna()
            & (
                (dates < START_DATE)
                | (dates > END_DATE)
            )
        )

        missing = int(missing_mask.sum())
        invalid = int(invalid_mask.sum())
        outside_period = int(outside_mask.sum())
        duplicates = int(df.duplicated().sum())

        valid_dates = dates.dropna()

        total_rows += len(df)
        total_missing += missing
        total_invalid += invalid
        total_outside_period += outside_period
        total_duplicates += duplicates

        all_dates.extend(valid_dates.tolist())

        print(f"\nFile: {file.name}")
        print("Rows:", len(df))
        print("Missing dates:", missing)
        print("Invalid dates:", invalid)
        print("Dates outside expected period:", outside_period)
        print("Potential duplicate rows:", duplicates)

    print("\nOVERALL SUMMARY")
    print("=" * 45)
    print("Total rows:", total_rows)
    print("Missing dates:", total_missing)
    print("Invalid dates:", total_invalid)
    print("Dates outside expected period:", total_outside_period)
    print("Potential duplicate rows:", total_duplicates)

    if all_dates:
        print("Earliest transaction date:", min(all_dates).date())
        print("Latest transaction date:", max(all_dates).date())

    print("\nDATE QUALITY CHECK COMPLETED")


if __name__ == "__main__":
    main()
