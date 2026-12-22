# HarvestIQ Phase 1 — Design Document

**Status:** Revised Design Document  
**Date:** 22 December 2026  
**Project:** Banana Procurement and Export Analytics  
**Client:** Tapi Valley Banana Growers Cooperative Society Ltd., Raver (Jalgaon)

## 1. Quantity Standardisation

**Standard Quantity Unit: Quintal (Qtl)**

As specified in BRD Requirement R5, all cleaned transaction quantities will be standardised to Quintal (Qtl).

### Original Units Found

Inspection of all twelve monthly client CSV files identified the following quantity units:

- Qtl (Quintal)
- Kg (Kilogram)
- Cartons

### Quantity Conversion Rules

All transaction quantities will be converted into Qtl using these rules:

- Qtl: Quantity × 1
- Kg: Quantity ÷ 100
- Cartons: Quantity × 13 ÷ 100

### Assumptions

- 1 Quintal = 100 kg.
- 1 Carton = 13 kg.
- Original quantity and unit values will be retained for audit and reconciliation.
- All cleaned transaction quantity fields will use Qtl consistently.
- Original client CSV files will never be edited manually.

## 2. Data Privacy and Farmer Identification

The client files contain personal information, including farmer names and mobile numbers.

The following rules will be followed:

- Farmer names and mobile numbers must not appear in clean tables, dashboard outputs, reports, logs, screenshots or repository files.
- Farmer identifiers in clean tables will use codes such as F001, F002 and F003 instead of names.
- Raw client CSV files will remain outside version control.
- Personal information will not be printed in terminal logs or validation error messages.
- Privacy checks will be performed before deliverables are shared.

## 3. Data Flow

### Input Files

- Twelve monthly cooperative register CSV files covering December 2025 to November 2026.
- Daily public market benchmark prices for Raver APMC and Jalgaon APMC from Agmarknet.

### Cleaning Steps

1. Load all twelve monthly CSV files without manually editing the originals.
2. Standardise transaction date formats.
3. Preserve original transaction quantities and units.
4. Convert all transaction quantities into Qtl.
5. Normalise unlabeled purchase and sale rates into Rs/Qtl using the documented rate thresholds.
6. Standardise transaction types using documented mappings, with ambiguous values flagged for review.
7. Convert rejection values into a consistent quantity unit.
8. Replace farmer names with anonymised farmer codes in clean outputs.
9. Record every correction, validation issue and row reconciliation.
10. Join daily Raver APMC prices, using Jalgaon APMC only as a fallback when Raver data is unavailable.
11. Prepare cleaned tables and analytics-ready datasets.

### Output Tables

- Cleaned Parquet and DuckDB staging tables (`stg_registers`, `stg_apmc_prices`).
- Audit log (`audit_row_reconciliation`).
- Analytics-ready fact and mart tables (`fact_procurement_exports`, `mart_export_profitability`).

## 4. Tables Overview and Row Accounting

1. **`stg_registers`**: Stores the twelve monthly register records with transaction quantities standardised to Qtl and rates normalised to Rs/Qtl. Original quantity and unit values are retained for audit and reconciliation. Every source row is preserved with a unique `row_id` and status flag.

2. **`stg_apmc_prices`**: Stores daily Raver APMC modal and maximum prices, supplemented with Jalgaon APMC prices strictly on dates where Raver has no trading data. Public market prices are maintained in Rs/Qtl.

3. **`fact_procurement_exports`**: Stores transaction-level procurement and export information, converted rejection quantities, daily purchase reference prices and Raver maximum export benchmarks.

4. **`mart_export_profitability`**: Stores aggregated monthly measures evaluating export performance against local-sale alternatives and market benchmarks.

5. **`audit_row_reconciliation`**: Tracks total input rows against valid, flagged, adjusted and set-aside rows for each monthly register. Every source row must be accounted for.

## 5. Key Measures and Business Rules

### 5.1 Normalised Unit Rate (Rs/Qtl)

The source register does not consistently label the rate unit. Therefore, the BRD rate thresholds will be applied:

- Rate below 50: treated as Rs/kg and multiplied by 100.
- Rate from 50 to 600: treated as Rs/carton and converted using the 13 kg carton weight.
- Rate above 600: treated as Rs/Qtl and retained unchanged.

Conversion formulas:

- Rs/kg to Rs/Qtl = Rate × 100
- Rs/carton to Rs/Qtl = (Rate ÷ 13) × 100
- Rs/Qtl to Rs/Qtl = Rate

Rows that cannot be classified confidently will be flagged for review instead of being silently converted.

### 5.2 Rejection Quantity Conversion

The source `REJECT_KG` field may contain rejection in kilograms, percentage values or blanks.

Based on the documented design decision:

- Values up to and including 20 are interpreted as a percentage of the procured lot weight.
- Values above 20 are treated as direct rejection weight in kg.
- Percentage-based rejection is calculated using:

  Rejected kg = (Rejection Value ÷ 100) × Procured Lot Weight (kg)

- Direct kg rejection remains unchanged.
- Rejected kg is converted into Qtl by dividing by 100.
- Original rejection values are retained for audit.
- Blank or ambiguous rejection entries are flagged for review.

This conversion is performed before rejection value calculations.

### 5.3 Purchase Reference Price

Purchases are benchmarked against the Raver APMC daily modal price.

Jalgaon APMC daily modal price is used only as a fallback on dates when Raver APMC has no available data.

The market source used for each comparison will be recorded.

### 5.4 Export Sale Benchmark

Export sales are compared exclusively against the Raver APMC maximum price.

Export sales will not be compared against local prices before the rejection step.

### 5.5 Rejected Fruit Valuation

Rejected export fruit is sold in the local market.

Its valuation uses the Local B price of the day, less the applicable Rs 3/kg handling cost, as documented in the approved design decision.

All quantity and value calculations will use clearly labelled units.

### 5.6 Net Export Margin

The analysis will compare:

- Export revenue.
- Net realisation from rejected fruit sold locally.
- Total procurement cost.
- Applicable pack house handling cost.

**Accounting clarification:** The Rs 3/kg handling deduction must not be counted twice. The final calculation must distinguish whether the handling cost is already deducted when calculating net rejection realisation and whether the pack house cost applies to export-packed quantity. This treatment must be confirmed and documented before final profitability calculations.

## 6. Export Value Reporting Clarification — 21 December 2026

Based on the client's clarification:

- Export Value per kg Bought (Rs/kg) will be the primary reporting view.
- Export Value per Carton (Rs/carton) will be the secondary reporting view.
- Standard carton weight is 13 kg.
- Each dashboard KPI, chart and report must clearly identify its unit and calculation basis.

### Reporting Formulas

Export Value per kg Bought:

Total Export Value ÷ Total Quantity Bought (kg)

Export Value per Carton:

Export Value per kg Bought × 13

The per-kg view supports comparison with member payments and the Raver market average. The per-carton view provides the additional presentation requested by the Chairman.

The BRD's Net Value per Quintal Bought measure will also retain its Qtl basis.

## 7. Validation Checks

Validation will be implemented using Pandera or the selected validation framework.

### Schema and Null Checks

- Confirm required columns exist in every monthly file.
- Check transaction dates, quantities, units and required rate fields.
- Validate data types and required values.
- Flag missing or invalid values with clear error messages.

### Quantity and Unit Checks

- Confirm all cleaned transaction quantities use Qtl.
- Verify Kg, Cartons and Qtl conversions.
- Confirm 1 Carton = 13 kg and 1 Qtl = 100 kg.
- Retain original quantity and unit fields for reconciliation.

### Rate Checks

- Verify rate conversion using the documented thresholds.
- Check converted Rs/Qtl rates against realistic bounds.
- Flag ambiguous and unclassified rates for review.

### Rejection Checks

- Verify converted rejection Qtl does not exceed total procured Qtl.
- Flag ambiguous, missing and boundary rejection values.
- Ensure rejection conversion is completed before rejection valuation.

### Market Fallback Integrity

- Verify every transaction date joins to Raver APMC first.
- Use Jalgaon APMC only when Raver data is missing.
- Record an explicit market-source flag when Jalgaon is used.

### Row and Weight Reconciliation

- Confirm that every source row is accounted for.
- Ensure valid, adjusted, flagged and set-aside row counts reconcile with the input count.
- Verify that exported Qtl plus rejected Qtl does not exceed total procured Qtl.
- Record all corrections and reasons in the audit table.

### Privacy Validation

- Search clean outputs, logs, screenshots and repository files for farmer names, phone numbers and addresses.
- Confirm that farmer identifiers use anonymised codes.
- Confirm raw client files are excluded from version control.

## 8. Public Market Data Source and Risks

### Public Data Source

Daily Raver APMC modal and maximum prices and Jalgaon APMC benchmark prices will be retrieved from Agmarknet, Government of India.

Public market data will be retained with source information and download dates.

### Risk 1 — Ambiguous Unit and Rejection Thresholds

Values near conversion thresholds may be misclassified.

**Mitigation:** Flag boundary values in `audit_row_reconciliation` for manual review.

### Risk 2 — Missing APMC Data on Holidays

Both Raver and Jalgaon markets may have missing entries on non-trading days.

**Mitigation:** Report missing dates. Any agreed nearest-prior-trading-day treatment must be documented and flagged rather than silently imputed.

### Risk 3 — Register Schema Drift

Column names or layouts may vary across monthly files.

**Mitigation:** Enforce strict schema mapping and row-count checks for each file.

### Risk 4 — Personal Data Exposure

Raw files contain farmer personal information.

**Mitigation:** Keep raw files outside version control and perform privacy checks on all clean outputs and deliverables.

## 9. Decision Log

- **DL-01 — Rejection Unit Cutoff and Order:** Values up to and including 20 represent a percentage of the procured lot weight. Values above 20 represent direct rejection weight in kg. Conversion to kg is performed before rejection valuation.
- **DL-02 — APMC Reference Hierarchy:** Raver APMC is the primary benchmark for purchase evaluation. Jalgaon APMC is used only when Raver data is absent on that date.
- **DL-03 — Export Benchmark Separation:** Export sales are compared exclusively against Raver APMC maximum prices.
- **DL-04 — Rejection Valuation Basis:** Rejected fruit is valued at the Local B sale price less Rs 3/kg handling.
- **DL-05 — Quantity Standardisation:** All cleaned transaction quantities are standardised to Qtl. One Qtl equals 100 kg and one carton equals 13 kg.
- **DL-06 — Export Value Reporting:** Export Value per kg Bought is the primary reporting view; Export Value per Carton is the secondary view, using 13 kg per carton.

## 10. Reproducibility and Working Practice

- The raw client files will never be edited manually.
- All corrections will be implemented as documented rules in code.
- One command should rebuild the pipeline from the original input files and downloaded public market data.
- All code changes will be committed through reviewed pull requests.
- Automated tests will run for validation rules and key measures.
- A decision log will be maintained in the repository.
- Farmer personal data will never be committed to GitHub.

## 11. Deliverables

The Release 1.0 deliverables include:

- Cleaned transaction and public market tables.
- Data quality note with row-level reconciliation counts.
- Reproducible loading and validation pipeline.
- Streamlit dashboard.
- Findings report of no more than six pages.
- Design document and decision log.
- Release note.
- Run logs for all twelve months, containing no personal data.
- Demo video of no more than eight minutes.

## 12. Pending Clarifications

The following points must be resolved or explicitly documented before the relevant calculations are finalised:

1. Confirm the handling-cost accounting treatment to prevent double counting.
2. Confirm how missing or ambiguous rejection values will be handled.
3. Confirm how ambiguous rate values or values near the thresholds will be reviewed.
4. Confirm transaction-type mappings for `Purchase`, `PUR` and `Kharedi` before standardising them.
5. Confirm any missing APMC date treatment with the client.

