# HarvestIQ Design Document

## Work Division

| Area        | Owner | Support |
|-------------|-------|---------|
| Loading     |       |         |
| Validation  |       |         |
| Market data |       |         |
| Dashboard   |       |         |

## Week 3 - SQL Build

### Clean Transaction Table
- SQL file: `sql/01_clean_transactions.sql`
- Build script: `src/build_clean_transactions.py`
- Input: `processed_data/transactions_clean.parquet`
- Output: `processed_data/clean_transactions.parquet`
- Engine: DuckDB
- Verified records: 3,691
- SQL execution and Parquet verification: PASS

### Implemented Measures
- Rate unit classification and normalisation to Qtl.
- Rejected quantity in Kg and Qtl.
- Rejection status.
- Payment date status.
- Payment elapsed days.

### Single-Definition Check
A repository search found one occurrence of the `PAYMENT_ELAPSED_DAYS` definition. No `PRICE_GAP` definition was found.

### Pending Measure
Price gap is pending availability and validation of the required Raver APMC market data and confirmation of the comparison formula. It has not been implemented or reported as complete.
