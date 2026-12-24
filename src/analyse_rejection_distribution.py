import duckdb

connection = duckdb.connect()

query = """
SELECT
    TYPE,
    COUNT(*) AS total_records,

    COUNT(*) FILTER (
        WHERE REJECT_KG IS NULL OR TRIM(REJECT_KG) = ''
    ) AS missing_values,

    COUNT(*) FILTER (
        WHERE CONTAINS(TRIM(REJECT_KG), '%')
    ) AS percentage_values,

    COUNT(*) FILTER (
        WHERE REJECT_KG IS NOT NULL
        AND TRIM(REJECT_KG) <> ''
        AND NOT CONTAINS(TRIM(REJECT_KG), '%')
        AND TRY_CAST(TRIM(REJECT_KG) AS DOUBLE) IS NOT NULL
    ) AS numeric_values,

    COUNT(*) FILTER (
        WHERE REJECT_KG IS NOT NULL
        AND TRIM(REJECT_KG) <> ''
        AND NOT CONTAINS(TRIM(REJECT_KG), '%')
        AND TRY_CAST(TRIM(REJECT_KG) AS DOUBLE) IS NULL
    ) AS other_invalid_values

FROM read_parquet('processed_data/transactions_clean.parquet')
GROUP BY TYPE
ORDER BY TYPE
"""

results = connection.execute(query).fetchall()

print("\nREJECTION DISTRIBUTION BY TRANSACTION TYPE")
print("=" * 75)

for row in results:
    print(row)

connection.close()