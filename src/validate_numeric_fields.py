import duckdb

connection = duckdb.connect()

file_path = "processed_data/transactions_clean.parquet"

columns = ["RATE", "AMOUNT", "REJECT_KG"]

print("\nNUMERIC FIELD QUALITY REPORT")
print("=" * 50)

for column in columns:
    query = f"""
    SELECT
        COUNT(*) AS total_rows,
        COUNT(*) FILTER (
            WHERE {column} IS NULL OR TRIM({column}) = ''
        ) AS missing_values,
        COUNT(*) FILTER (
            WHERE {column} IS NOT NULL
            AND TRIM({column}) <> ''
            AND TRY_CAST(TRIM({column}) AS DOUBLE) IS NULL
        ) AS invalid_numeric_values
    FROM read_parquet('{file_path}')
    """

    total, missing, invalid = connection.execute(query).fetchone()

    print(f"\nColumn: {column}")
    print(f"Total rows: {total}")
    print(f"Missing values: {missing}")
    print(f"Invalid numeric values: {invalid}")

connection.close()