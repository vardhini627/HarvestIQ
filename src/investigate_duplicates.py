from pathlib import Path
import pandas as pd

DATA_DIR = Path(
    r"C:\Users\adip5\Downloads\TVBG_banana_register_Dec25_Nov26"
)

KEY_COLUMNS = [
    "TXN_DATE",
    "TYPE",
    "VARIETY",
    "GRADE",
    "QTY",
    "UNIT",
    "RATE",
    "AMOUNT",
    "MARKET",
    "PAY_DATE",
    "REJECT_KG",
    "CONTAINER",
]


def main():
    total_rows = 0
    total_exact_duplicates = 0
    total_business_key_duplicates = 0

    print("\nDUPLICATE INVESTIGATION REPORT")
    print("=" * 45)

    for file_path in sorted(DATA_DIR.glob("*.csv")):
        df = pd.read_csv(file_path)
        total_rows += len(df)

        # Exact duplicate rows across all columns
        exact_count = int(df.duplicated(keep="first").sum())

        # Duplicate transaction details using selected columns
        available_keys = [
            col for col in KEY_COLUMNS if col in df.columns
        ]

        business_count = 0
        if available_keys:
            business_count = int(
                df.duplicated(
                    subset=available_keys,
                    keep="first"
                ).sum()
            )

        total_exact_duplicates += exact_count
        total_business_key_duplicates += business_count

        print(f"\nFile: {file_path.name}")
        print(f"Rows: {len(df)}")
        print(f"Exact duplicate rows: {exact_count}")
        print(f"Repeated transaction-detail rows: {business_count}")

    print("\n" + "=" * 45)
    print("OVERALL SUMMARY")
    print("=" * 45)
    print(f"Total rows: {total_rows}")
    print(f"Exact duplicate rows: {total_exact_duplicates}")
    print(
        "Repeated transaction-detail rows: "
        f"{total_business_key_duplicates}"
    )

    print("\nNo records were deleted or modified.")
    print("No personal details were displayed.")


if __name__ == "__main__":
    main()