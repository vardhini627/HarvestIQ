import duckdb

connection = duckdb.connect()

query = """
DESCRIBE
SELECT *
FROM read_parquet('processed_data/transactions_clean.parquet')
"""

result = connection.execute(query).fetchall()

print("\nPARQUET COLUMN DETAILS")
print("=" * 50)

for column in result:
    print(f"Column: {column[0]} | Data type: {column[1]}")

connection.close()