
from pathlib import Path
import duckdb

ROOT = Path(__file__).resolve().parent.parent

SQL_FILE = ROOT / "sql" / "01_clean_transactions.sql"
OUTPUT_FILE = ROOT / "processed_data" / "clean_transactions.parquet"

def main():
    if not SQL_FILE.exists():
        raise FileNotFoundError(f"SQL file not found: {SQL_FILE}")

    if not (ROOT / "processed_data" / "transactions_clean.parquet").exists():
        raise FileNotFoundError("Source Parquet file not found.")

    sql = SQL_FILE.read_text(encoding="utf-8")

    con = duckdb.connect()

    try:
        con.execute(sql)

        OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

        output_path = OUTPUT_FILE.as_posix().replace("'", "''")

        con.execute(
            f"COPY clean_transactions TO '{output_path}' "
            "(FORMAT PARQUET, COMPRESSION ZSTD)"
        )

        row_count = con.execute(
            "SELECT COUNT(*) FROM read_parquet(?)",
            [str(OUTPUT_FILE)]
        ).fetchone()[0]

        print("\nHARVESTIQ CLEAN TABLE BUILD")
        print("=" * 40)
        print("SQL execution: PASS")
        print("Rows saved:", row_count)
        print("Output file:", OUTPUT_FILE)
        print("Parquet verification: PASS" if row_count == 3691 else "FAIL")

        if row_count != 3691:
            raise ValueError("Unexpected output row count.")

    finally:
        con.close()


if __name__ == "__main__":
    main()
