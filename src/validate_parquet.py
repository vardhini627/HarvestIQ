
import duckdb

FILE = "processed_data/transactions_clean.parquet"

con = duckdb.connect()

try:
    print("\nPARQUET SCHEMA")
    print("=" * 45)

    schema = con.execute(
        "DESCRIBE SELECT * FROM read_parquet(?)",
        [FILE]
    ).fetchdf()

    print(schema[["column_name", "column_type"]].to_string(index=False))

    print("\nDATA QUALITY CHECK")
    print("=" * 45)

    result = con.execute("""
        SELECT
            COUNT(*) AS total_rows,
            COUNT(QTY_QTL) AS valid_quantities,
            COUNT(*) - COUNT(QTY_QTL) AS missing_quantities,
            MIN(QTY_QTL) AS minimum_qtl,
            MAX(QTY_QTL) AS maximum_qtl,
            SUM(QTY_QTL) AS total_qtl
        FROM read_parquet(?)
    """, [FILE]).fetchone()

    print("Total rows:", result[0])
    print("Valid quantities:", result[1])
    print("Missing quantities:", result[2])
    print("Minimum Qtl:", result[3])
    print("Maximum Qtl:", result[4])
    print("Total Qtl:", result[5])

    print("\nTYPE COUNTS")
    print("=" * 45)

    types = con.execute("""
        SELECT TYPE, COUNT(*)
        FROM read_parquet(?)
        GROUP BY TYPE
        ORDER BY TYPE
    """, [FILE]).fetchall()

    for txn_type, count in types:
        print(f"{txn_type}: {count}")

finally:
    con.close()
