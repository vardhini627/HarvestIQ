
from pathlib import Path
import pandas as pd

DATA_FOLDER = (
    Path.home()
    / "Downloads"
    / "TVBG_banana_register_Dec25_Nov26"
)

REQUIRED_COLUMNS = {
    "TXN_NO",
    "TXN_DATE",
    "TYPE",
    "PARTY_CODE",
    "PARTY_NAME",
    "MOBILE",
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
    "VILLAGE",
    "REMARKS",
}

EXPECTED_COLUMN_COUNT = 18


def main():
    files = sorted(DATA_FOLDER.glob("*.csv"))

    print("\nREQUIRED SOURCE COLUMNS VALIDATION")
    print("=" * 48)

    if not files:
        print("ERROR: No CSV files found.")
        return

    reference_columns = None
    all_passed = True

    for file in files:
        df = pd.read_csv(
            file,
            dtype=str,
            encoding="utf-8-sig",
            nrows=0
        )

        columns = set(df.columns)

        missing = REQUIRED_COLUMNS - columns
        extra = columns - REQUIRED_COLUMNS

        if reference_columns is None:
            reference_columns = columns

        consistent = columns == reference_columns
        count_ok = len(df.columns) == EXPECTED_COLUMN_COUNT

        passed = (
            not missing
            and not extra
            and consistent
            and count_ok
        )

        all_passed = all_passed and passed

        print(f"\nFile: {file.name}")
        print(f"Column count: {len(df.columns)}")
        print(f"Required columns missing: {len(missing)}")
        print(f"Unexpected columns: {len(extra)}")
        print(f"Matches first file structure: {consistent}")
        print(f"Validation: {'PASS' if passed else 'REVIEW'}")

        if missing:
            print("Missing column names:", sorted(missing))

        if extra:
            print("Unexpected column names:", sorted(extra))

    print("\n" + "=" * 48)
    print("OVERALL RESULT:", "PASS" if all_passed else "REVIEW")
    print(f"Files checked: {len(files)}")
    print("Source files were not modified.")


if __name__ == "__main__":
    main()
