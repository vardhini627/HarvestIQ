# HarvestIQ - Data Quality Findings



## 1\. Numeric Field Validation



**Total records inspected:** 3,691



| Column | Missing | Invalid Numeric |

|---|---:|---:|

| RATE | 0 | 0 |

| AMOUNT | 0 | 0 |

| REJECT\_KG | 1,055 | 1,071 |



RATE and AMOUNT values passed numeric parsing.



## 2\. REJECT\_KG Classification



| Value category | Records |

|---|---:|

| Missing | 1,055 |

| Percentage values | 1,071 |

| Numeric values | 1,565 |

| Other invalid values | 0 |



Percentage values identified:

\- 5%: 577 records

\- 2%: 494 records



## 3\. Numeric Rejection Inspection



Numeric rejection values ranged from 0 to 120.



Zero rejection values: 505 records.



## 4\. Transaction-Level Investigation



Five records initially flagged during row-level quantity comparison were investigated.



| Transaction ID | Type | Rows | Combined Quantity (kg) | Rejection Value |

|---|---|---:|---:|---:|

| TV10798 | Purchase | 2 | 2,013.05 | 120 |

| TV11868 | Kharedi | 3 | 10,100 | 120 |

| TV12275 | Kharedi | 2 | 4,001 | 120 |

| TV12322 | Purchase | 2 | 7,001 | 50 |

| TV13003 | Kharedi | 2 | 7,100 | 120 |



Source CSV values were checked and matched the Parquet values.



## 5\. PAY\_DATE Validation



**Total records inspected:** 3,691



| Validation | Records |

|---|---:|

| Missing payment dates | 287 |

| Invalid payment dates | 0 |

| Payment dates before transaction dates | 35 |



**Payment date range:**

\- Earliest: 02 December 2025

\- Latest: 21 December 2026



The 35 records with payment dates earlier than transaction dates were investigated against the original CSV files.



Findings:

\- All 35 flagged rows were present in the original source CSV files.

\- The dates were not caused by parsing errors.

\- All 35 payment dates were three days earlier than their corresponding transaction dates.

\- These records represented 32 distinct transaction numbers within their respective monthly files.

\- Some transaction numbers appeared in multiple rows.



The flagged records remain unresolved pending source/business clarification. No payment dates were automatically corrected.



## 6\. Pending Client Clarifications



1\. For multiple rows sharing the same TXN\_NO, should REJECT\_KG be treated as a transaction-level total?

2\. Should the 20% rejection rule use combined transaction quantity as its denominator?

3\. Should repeated rejection values be counted once per transaction?

4\. What is the correct business explanation for payment dates earlier than transaction dates?

5\. How should records with missing PAY\_DATE be handled in payment-related reporting?



## 7\. Data Handling Decisions



\- No original source records were modified.

\- No records were deleted.

\- Missing rejection values were not replaced with zero.

\- Percentage values were not converted into kilograms.

\- Five investigated transactions remain subject to business-rule confirmation.

\-Payment dates were parsed in Python using explicit date formats. The original PAY\_DATE column was retained, and the parsed PAY\_DATE\_PARSED column was added to the clean Parquet dataset. All 3,404 non-missing payment dates were parsed successfully.

\- The 35 payment-before-transaction records remain flagged for clarification.

\- Missing payment dates were preserved as missing.



## 8\. Conclusion



RATE and AMOUNT passed numeric validation.



REJECT\_KG requires business-rule clarification before financial calculations and rejection-margin analysis.



PAY\_DATE validation identified 287 missing values and 35 payment-before-transaction records. These findings require clarification before payment-related reporting.



The original source data remains unchanged. All identified issues are documented for further review.

## 9\. Quantity Standardisation

The standard quantity unit for cleaned transaction data is Quintal (Qtl), as specified in BRD Requirement R5.

The twelve monthly source files contained three quantity units: Qtl, Kg and Cartons.

The following conversion rules were applied:

* Qtl to Qtl: QTY multiplied by 1
* Kg to Qtl: QTY / 100
* Cartons to Qtl: QTY multiplied by 13 / 100 (one carton = 13 kg)

Validation results:

* Total transaction rows: 3,691
* Invalid quantity conversions: 0
* Standardised output column: QTY\_QTL
* Original source unit retained separately as SOURCE\_UNIT.
* Original source files were not modified.

All cleaned transaction quantities are standardised to Qtl.

## 10\. Farmer Anonymisation and Privacy Checks

Farmer procurement records were processed separately from the general transaction dataset.

An anonymised output was generated with the following columns:

* TXN\_DATE
* TYPE
* FARMER\_ID
* QTY\_QTL

Validation results:

* Procurement records: 3,009
* Unambiguous farmer mappings: 23
* Generated farmer identifiers: F001 to F023
* Records requiring further mapping review: 2,848
* Invalid farmer identifiers: 0
* Direct personal identifier columns in the anonymised output: None.

Records with ambiguous mappings were retained as Needs Review rather than being assigned to an unverified farmer.

Privacy checks:

* No direct farmer identity columns were found in the inspected cleaned Parquet schema.
* Exact-value searches identified only general project-location and Raver APMC references in the design documents, not evidence of individual farmer village exposure.
* Raw client files and processed outputs are excluded from Git tracking.
* Git tracking verification confirmed that raw and processed data files are not committed to the repository.
* The privacy scan covered selected text-based file types. It was not a complete content scan of every binary file or every possible indirect identifier.

Original client data remains unchanged. Farmer-level data must continue to be handled as confidential information. Unresolved mappings require authorised client clarification before member-wise reporting.



\## 11. SQL-Based Clean Transaction Table



A documented SQL transformation was implemented using DuckDB on the validated Parquet dataset.



SQL file:

\- `sql/01\_clean\_transactions.sql`



Build script:

\- `src/build\_clean\_transactions.py`



Output:

\- `processed\_data/clean\_transactions.parquet`



Validation results:



\- Total input records: 3,691

\- Total output records: 3,691

\- Row count verification: PASS



\### Rate Unit Classification



| Rate unit | Records |

|---|---:|

| Rs/Qtl | 2,990 |

| Rs/carton | 331 |

| Rs/kg | 370 |



Rate normalisation follows the BRD conversion rules.



\### Rejection Classification



| Rejection status | Records |

|---|---:|

| Direct Kg | 1,060 |

| Percentage | 1,576 |

| Missing or Invalid | 1,055 |



The client-confirmed classification rule was applied:

\- Values up to and including 20 are treated as percentages.

\- Values above 20 are treated as kilograms.



Transaction-level aggregation and unresolved rejection cases still require business clarification.



\### Payment Date Classification



| Payment status | Records |

|---|---:|

| Missing or Invalid | 287 |

| Payment Before Transaction | 35 |

| Valid Date Order | 3,369 |



Payment date parsing was verified independently. No parsing failures were found among non-missing source dates.



The 35 payment-before-transaction records remain flagged. No automatic date corrections were applied.



\### Data Preservation



\- Original PAY\_DATE values were retained.

\- PAY\_DATE\_PARSED was added as a separate parsed date column.

\- Original client CSV files were not modified.

\- The final clean transaction Parquet output contains 3,691 records.

\- SQL transformations are documented and reproducible.
