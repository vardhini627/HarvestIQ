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
Client decision D01 confirms Raver APMC as the primary market reference and Jalgaon APMC as the fallback only when Raver data is unavailable for the relevant date. Yawal records must not be used as a substitute.

Jalgaon fallback verification:
- All 14 records are for Banana, Local grade, Khandesh variety.
- Date range: 11 December 2025 to 13 January 2026.
- All 14 dates are unique; no duplicate dates were found.
- Modal price is 300 for all 14 records.
- Fallback prices must be matched only to their exact available dates. No price should be assumed for missing dates.

The price-gap measure has not yet been implemented. It still requires the correct Raver dataset and confirmation of the comparison formula.
