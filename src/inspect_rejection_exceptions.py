import duckdb

connection = duckdb.connect()

query = """
SELECT
    TXN_NO,
    TYPE,
    SOURCE_QTY,
    SOURCE_UNIT,
    QTY_QTL,
    QTY_QTL * 100 AS TRANSACTION_KG,
    TRY_CAST(TRIM(REJECT_KG) AS DOUBLE) AS REJECT_KG,
    SOURCE_FILE
FROM read_parquet('processed_data/transactions_clean.parquet')
WHERE REJECT_KG IS NOT NULL
  AND TRIM(REJECT_KG) <> ''
  AND NOT CONTAINS(TRIM(REJECT_KG), '%')
  AND TRY_CAST(TRIM(REJECT_KG) AS DOUBLE) > QTY_QTL * 100
ORDER BY SOURCE_FILE
"""

results = connection.execute(query).fetchall()

print("\nCORRECTED REJECTION EXCEPTIONS")
print("=" * 75)

for row in results:
    print(row)

print(f"\nTotal exceptions: {len(results)}")

connection.close()