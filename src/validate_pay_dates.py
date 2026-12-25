
from pathlib import Path
import pandas as pd

DATA_FOLDER = (
    Path.home()
    / "Downloads"
    / "TVBG_banana_register_Dec25_Nov26"
)


def parse_dates(values):
    raw = values.astype("string").str.strip()

    parsed = pd.Series(
        pd.NaT,
        index=raw.index,
        dtype="datetime64[ns]"
    )

    iso_mask = raw.str.match(
        r"^\d{4}-\d{2}-\d{2}$",
        na=False
    )

    parsed.loc[iso_mask] = pd.to_datetime(
        raw.loc[iso_mask],
        format="%Y-%m-%d",
        errors="coerce"
    )

    other_mask = raw.notna() & ~iso_mask

    parsed.loc[other_mask] = pd.to_datetime(
        raw.loc[other_mask],
        format="mixed",
        dayfirst=True,
        errors="coerce"
    )

    return parsed


def main():
    total_rows = 0
    total_missing = 0
    total_invalid = 0
    total_before_transaction = 0
    all_payment_dates = []

    print("\nCORRECTED PAYMENT DATE VALIDATION")
    print("=" * 60)

    for file in sorted(DATA_FOLDER.glob("*.csv")):
        df = pd.read_csv(file)

        payment_raw = df["PAY_DATE"].astype("string").str.strip()
        missing = payment_raw.isna() | payment_raw.eq("")

        payment_dates = parse_dates(df["PAY_DATE"])
        transaction_dates = parse_dates(df["TXN_DATE"])

        invalid = ~missing & payment_dates.isna()

        before_transaction = (
            payment_dates.notna()
            & transaction_dates.notna()
            & (payment_dates < transaction_dates)
        )

        total_rows += len(df)
        total_missing += int(missing.sum())
        total_invalid += int(invalid.sum())
        total_before_transaction += int(
            before_transaction.sum()
        )

        all_payment_dates.extend(
            payment_dates.dropna().tolist()
        )

        print(f"\nFile: {file.name}")
        print("Rows:", len(df))
        print("Missing payment dates:", int(missing.sum()))
        print("Invalid payment dates:", int(invalid.sum()))
        print(
            "Payment before transaction:",
            int(before_transaction.sum())
        )

    print("\nOVERALL SUMMARY")
    print("=" * 60)
    print("Total rows:", total_rows)
    print("Missing payment dates:", total_missing)
    print("Invalid payment dates:", total_invalid)
    print(
        "Payment before transaction:",
        total_before_transaction
    )

    if all_payment_dates:
        print(
            "Earliest payment date:",
            min(all_payment_dates).date()
        )
        print(
            "Latest payment date:",
            max(all_payment_dates).date()
        )


if __name__ == "__main__":
    main()
