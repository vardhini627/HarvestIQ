import duckdb

connection = duckdb.connect()

query = """
SELECT
    TRIM(REJECT_KG) AS reject_value,
    COUNT(*) AS occurrences
FROM read_parquet('processed_data/transactions_clean.parquet')
WHERE REJECT_KG IS NOT NULL
  AND TRIM(REJECT_KG) <> ''
  AND TRY_CAST(TRIM(REJECT_KG) AS DOUBLE) IS NULL
GROUP BY TRIM(REJECT_KG)
ORDER BY occurrences DESC
LIMIT 30
"""

results = connection.execute(query).fetchall()

print("\nREJECT_KG NON-NUMERIC VALUE REPORT")
print("=" * 50)

for value, count in results:
    print(f"Value: {value!r} | Count: {count}")

connection.close()