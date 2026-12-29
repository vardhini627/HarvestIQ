
-- HarvestIQ Week 3
-- Purpose: Build a clean transaction table from the validated Parquet dataset.
-- Standard quantity unit: Qtl.
-- Original source values are retained for audit and reconciliation.

CREATE OR REPLACE TABLE clean_transactions AS

WITH source_data AS (
    SELECT
        *,
        TRY_CAST(NULLIF(TRIM(RATE), '') AS DOUBLE) AS RATE_NUMERIC,
        TRY_CAST(
            NULLIF(REPLACE(TRIM(REJECT_KG), '%', ''), '')
            AS DOUBLE
        ) AS REJECTION_VALUE_NUMERIC,
        CAST(PAY_DATE_PARSED AS DATE) AS PAY_DATE_PARSED
    FROM read_parquet('processed_data/transactions_clean.parquet')
),

rate_calculation AS (
    SELECT
        *,
        CASE
            WHEN RATE_NUMERIC < 50
                THEN 'Rs/kg'
            WHEN RATE_NUMERIC BETWEEN 50 AND 600
                THEN 'Rs/carton'
            WHEN RATE_NUMERIC > 600
                THEN 'Rs/Qtl'
            ELSE 'Needs Review'
        END AS RATE_UNIT_STATUS,

        CASE
            WHEN RATE_NUMERIC < 50
                THEN RATE_NUMERIC * 100
            WHEN RATE_NUMERIC BETWEEN 50 AND 600
                THEN (RATE_NUMERIC / 13) * 100
            WHEN RATE_NUMERIC > 600
                THEN RATE_NUMERIC
            ELSE NULL
        END AS NORMALISED_RATE_QTL

    FROM source_data
),

rejection_calculation AS (
    SELECT
        *,
        CASE
            WHEN REJECTION_VALUE_NUMERIC >= 0
                 AND REJECTION_VALUE_NUMERIC <= 20
                THEN (REJECTION_VALUE_NUMERIC / 100)
                     * (QTY_QTL * 100)

            WHEN REJECTION_VALUE_NUMERIC > 20
                THEN REJECTION_VALUE_NUMERIC

            ELSE NULL
        END AS REJECTED_QTY_KG,

        CASE
            WHEN REJECTION_VALUE_NUMERIC IS NULL
                THEN 'Missing or Invalid'
            WHEN REJECTION_VALUE_NUMERIC < 0
                THEN 'Needs Review'
            WHEN REJECTION_VALUE_NUMERIC <= 20
                THEN 'Percentage'
            ELSE 'Direct Kg'
        END AS REJECTION_STATUS

    FROM rate_calculation
)

SELECT
    *,
    REJECTED_QTY_KG / 100 AS REJECTED_QTY_QTL,

    CASE
        WHEN PAY_DATE_PARSED IS NULL
            THEN 'Missing or Invalid'
        WHEN PAY_DATE_PARSED < CAST(TXN_DATE AS DATE)
            THEN 'Payment Before Transaction'
        ELSE 'Valid Date Order'
    END AS PAYMENT_DATE_STATUS,

    CASE
        WHEN PAY_DATE_PARSED IS NOT NULL
            THEN DATE_DIFF(
                'day',
                CAST(TXN_DATE AS DATE),
                PAY_DATE_PARSED
            )
        ELSE NULL
    END AS PAYMENT_ELAPSED_DAYS

FROM rejection_calculation;
