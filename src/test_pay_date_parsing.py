from pathlib import Path
import duckdb
from datetime import datetime

ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = ROOT / "processed_data" / "transactions_clean.parquet"

if not DATA_FILE.exists():
    raise FileNotFoundError(f"Data file not found: {DATA_FILE}")

formats = [
    "%Y-%m-%d",
    "%d-%m-%Y",
    "%d/%m/%Y",
    "%d/%m/%y",
    "%d-%m-%y",
    "%d-%b-%y",
    "%d-%b-%Y",
]


def parse_date(value):
    if value is None or not str(value).strip():
        return None

    value = str(value).strip()

    for fmt in formats:
        try:
            return datetime.strptime(value, fmt).date()
        except ValueError:
            continue

    return None


con = duckdb.connect()

try:
    rows = con.execute(
        """
        SELECT PAY_DATE, TXN_DATE
        FROM read_parquet(?)
        """,
        [str(DATA_FILE)]
    ).fetchall()

finally:
    con.close()


total = len(rows)
missing = 0
parse_failed = 0
before = 0
valid = 0
examples = []

for pay_date, txn_date in rows:
    if pay_date is None or not str(pay_date).strip():
        missing += 1
        continue

    parsed = parse_date(pay_date)

    if parsed is None:
        parse_failed += 1
        continue

    txn_date = txn_date.date() if hasattr(txn_date, "date") else txn_date

    if parsed < txn_date:
        before += 1
        if len(examples) < 10:
            examples.append((pay_date, txn_date, parsed))
    else:
        valid += 1


print("\nPAYMENT DATE VERIFICATION")
print("=" * 40)
print("Total rows:", total)
print("Missing dates:", missing)
print("Parse failures:", parse_failed)
print("Before transaction:", before)
print("Valid date order:", valid)

print("\nOVERALL RESULT:", "PASS" if parse_failed == 0 else "FAIL")

print("\nSample before-transaction records:")
for item in examples:
    print(item)