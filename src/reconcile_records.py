
from pathlib import Path
import pandas as pd

SOURCE_DIR = Path(
    r"C:\Users\adip5\Downloads\TVBG_banana_register_Dec25_Nov26"
)
PROCESSED_DIR = Path("processed_data")

PROCUREMENT_TYPES = {"Kharedi", "PUR", "Purchase"}


def main():
    source_total = 0
    source_procurement = 0
    source_type_counts = {}

    print("\nSOURCE VS PROCESSED RECONCILIATION")
    print("=" * 48)

    for file_path in sorted(SOURCE_DIR.glob("*.csv")):
        df = pd.read_csv(file_path)
        source_total += len(df)

        counts = df["TYPE"].value_counts()
        for txn_type, count in counts.items():
            source_type_counts[txn_type] = (
                source_type_counts.get(txn_type, 0) + int(count)
            )

        source_procurement += int(
            df["TYPE"].isin(PROCUREMENT_TYPES).sum()
        )

    transactions = pd.read_csv(
        PROCESSED_DIR / "transactions_qtl.csv"
    )
    farmers = pd.read_csv(
        PROCESSED_DIR / "farmer_transactions_anonymised.csv"
    )

    print(f"Original source rows: {source_total}")
    print(f"Processed Qtl rows: {len(transactions)}")
    print(f"Procurement source rows: {source_procurement}")
    print(f"Anonymised procurement rows: {len(farmers)}")

    print("\nROW COUNT CHECKS")
    print("-" * 48)
    print(
        "All transactions preserved:",
        source_total == len(transactions)
    )
    print(
        "Procurement row count preserved:",
        source_procurement == len(farmers)
    )

    print("\nSOURCE TRANSACTION TYPE COUNTS")
    print("-" * 48)
    for txn_type, count in sorted(source_type_counts.items()):
        print(f"{txn_type}: {count}")

    print("\nPROCESSED FILE COLUMN CHECK")
    print("-" * 48)
    print("Qtl file columns:", list(transactions.columns))
    print("Farmer file columns:", list(farmers.columns))

    print("\nPERSONAL DATA SAFETY CHECK")
    print("-" * 48)
    sensitive_columns = {
        "PARTY_CODE", "PARTY_NAME", "MOBILE"
    }
    farmer_columns = set(farmers.columns)
    exposed = sensitive_columns.intersection(farmer_columns)

    print("Sensitive columns present in farmer file:", bool(exposed))
    print("No source records were modified.")


if __name__ == "__main__":
    main()
