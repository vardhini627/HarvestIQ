

# HarvestIQ - Data Quality Findings



## 1. Numeric Field Validation



Total records inspected: 3,691



| Column | Missing | Invalid Numeric |
|---|---:|---:|
| RATE | 0 | 0 |
| AMOUNT | 0 | 0 |
| REJECT\_KG | 1,055 | 1,071 |



RATE and AMOUNT values passed numeric parsing.



## 2. REJECT\_KG Classification



| Value category | Records |
|---|---:|
| Missing | 1,055 |
| Percentage values | 1,071 |
| Numeric values | 1,565 |
| Other invalid values | 0 |



Percentage values identified:

\- 5%: 577 records

\- 2%: 494 records



## 3. Numeric Rejection Inspection



Numeric rejection values ranged from 0 to 120.



Zero rejection values: 505 records.



## 4. Transaction-Level Investigation



Five records initially flagged during row-level quantity comparison were investigated.



| Transaction ID | Type | Rows | Combined Quantity (kg) | Rejection Value |
|---|---|---:|---:|---:|
| TV10798 | Purchase | 2 | 2,013.05 | 120 |
| TV11868 | Kharedi | 3 | 10,100 | 120 |
| TV12275 | Kharedi | 2 | 4,001 | 120 |
| TV12322 | Purchase | 2 | 7,001 | 50 |
| TV13003 | Kharedi | 2 | 7,100 | 120 |



Source CSV values were checked and matched the Parquet values.



## 5. Pending Client Clarifications



1\. For multiple rows sharing the same TXN\_NO, should REJECT\_KG be treated as a transaction-level total?

2\. Should the 20% rejection rule use combined transaction quantity as its denominator?

3\. Should repeated rejection values be counted once per transaction?



## 6. Data Handling Decisions



\- No original source records were modified.

\- No records were deleted.

\- Missing rejection values were not replaced with zero.

\- Percentage values were not converted into kilograms.

\- Five investigated transactions remain subject to business-rule confirmation.



## 7. Conclusion



RATE and AMOUNT passed numeric validation.



REJECT\_KG requires business-rule clarification before financial calculations and rejection-margin analysis.
