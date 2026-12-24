import duckdb

connection = duckdb.connect()

query = """
SELECT
    TYPE,
    COUNT(*) AS numeric_rejection_records,

    COUNT(*) FILTER (
        WHERE TRY_CAST(TRIM(REJECT_KG) AS DOUBLE) = 0
    ) AS zero_rejections,

    COUNT(*) FILTER (
        WHERE TRY_CAST(TRIM(REJECT_KG) AS DOUBLE)
              > QTY_QTL * 100
    ) AS rejection_exceeds_transaction_kg

FROM read_parquet('processed_data/transactions_clean.parquet')

WHERE REJECT_KG IS NOT NULL
  AND TRIM(REJECT_KG) <> ''
  AND NOT CONTAINS(TRIM(REJECT_KG), '%')
  AND TRY_CAST(TRIM(REJECT_KG) AS DOUBLE) IS NOT NULL

GROUP BY TYPE
ORDER BY TYPE
"""

print("\nCORRECTED REJECTION VALIDATION")
print("=" * 60)

for row in connection.execute(query).fetchall():
    print(row)

connection.close()