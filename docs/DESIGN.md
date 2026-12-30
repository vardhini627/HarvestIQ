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
Price gap is pending because the available market dataset does not contain Raver APMC records.
Market data verification:
- Total market records checked: 290.
- APMC Yawal records (including name variations): 276.
- Jalgaon APMC records: 14.
- Raver APMC records: 0.
The available Yawal and Jalgaon records must not be substituted for Raver APMC data. The price-gap measure has not been implemented. It requires the correct Raver APMC dataset and confirmation of the comparison formula.
