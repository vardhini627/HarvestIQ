
from pathlib import Path
import pandas as pd

DATA_FOLDER = (
    Path.home()
    / "Downloads"
    / "TVBG_banana_register_Dec25_Nov26"
)


def main():
    files = sorted(DATA_FOLDER.glob("*.csv"))

    if not files:
        raise FileNotFoundError("No monthly CSV files found.")

    total_rows = 0
    total_duplicate_rows = 0
    total_duplicate_groups = 0

    print("\nDUPLICATE TRANSACTION ANALYSIS")
    print("=" * 45)

    for file in files:
        df = pd.read_csv(file)

        total_rows += len(df)

        duplicate_mask = df.duplicated(keep=False)
        duplicate_rows = int(df.duplicated().sum())

        duplicate_groups = int(
            df.loc[duplicate_mask]
            .drop_duplicates()
            .shape[0]
        )

        total_duplicate_rows += duplicate_rows
        total_duplicate_groups += duplicate_groups

        print(f"\nFile: {file.name}")
        print("Total records:", len(df))
        print("Potential duplicate rows:", duplicate_rows)
        print("Distinct repeated row patterns:", duplicate_groups)

    print("\nOVERALL SUMMARY")
    print("=" * 45)
    print("Total records:", total_rows)
    print("Potential duplicate rows:", total_duplicate_rows)
    print("Distinct repeated row patterns:", total_duplicate_groups)

    print("\nIMPORTANT:")
    print("These are exact full-row duplicate checks.")
    print("They are not confirmed duplicate transactions.")
    print("No records were deleted.")

    print("\nDUPLICATE ANALYSIS COMPLETED")


if __name__ == "__main__":
    main()
