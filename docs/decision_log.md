# HarvestIQ – Business Decision Log

## Purpose

Record client-confirmed business rules, proposed assumptions, pending clarifications, and their status.

## 1\. Client-Confirmed Decisions

|ID|Decision|Confirmed Rule|Status|
|-|-|-|-|
|D01|Market reference|Raver APMC is primary. Use Jalgaon only when Raver data is unavailable for that date.|Confirmed by client|
|D02|Rejection classification|Values up to and including 20 are percentages. Values above 20 are kilograms.|Confirmed by client|

## 2\. Proposed Assumptions – Awaiting Client Confirmation

|ID|Assumption|Proposed Handling|Status|
|-|-|-|-|
|A01|Rate normalisation|Below 50: Rs/kg; 50–600: Rs/13 kg carton; above 600: Rs/Qtl, following BRD conversions.|Awaiting confirmation|
|A02|Payment dates|Preserve original dates. Flag missing dates and payment-before-transaction records. Do not automatically correct them.|Awaiting confirmation|
|A03|Party-code mapping|Retain only verified one-to-one mappings. Keep ambiguous or missing mappings as Needs Review until checked against the official member master.|Awaiting confirmation|
|A04|Pack-house cost and rejected fruit|Client confirmed Local B price valuation for rejected export fruit and Rs 3/kg handling cost. Applicable quantity and possible double-counting treatment require clarification before financial implementation|Partially confirmed – calculation clarification pending|

## 3\. Party-Code Review Plan

1. Group records by party code and count distinct associated names.
2. Flag every record for a party code associated with multiple names as Needs Review.
3. Identify names associated with multiple party codes and flag those records for review.
4. Retain only verified one-to-one mappings for anonymised farmer IDs.
5. Do not merge, delete, or automatically assign IDs to ambiguous records.
6. Reconcile unresolved records against the official member master when received.
7. Document every confirmed mapping change.

Current project figures:

* 23 safe mappings identified.
* 2,848 records marked Needs Review.

These figures were verified against the source and anonymisation outputs on 29 December 2026. See Section 6 for the reconciled breakdown.

## 4\. AGM Statement Delivery

* January 12, 2027 release remains unchanged.
* AGM statement is proposed as a separate deliverable after January 12.
* Preliminary effort estimate: 5–7 working days after both the complete member master and required APMC data are received and validated.
* January 28, 2027 is only a proposed date if both inputs are validated by January 18, 2027.
* If either input arrives later, a revised calendar delivery date must be confirmed based on the actual validation date.

## 5\. Open Items

* Client confirmation required for A01–A03.
* A04: Local B valuation and Rs 3/kg handling cost confirmed; applicable quantity and double-counting treatment require clarification.
* Official member master required for unresolved party-code mapping.
* Required APMC data required for AGM analysis.
* Final AGM delivery date depends on receipt and validation of both inputs.

## 6\. Verified Party-Code Review Breakdown

Source verification date: 29 December 2026

|Review reason|Records|
|-|-:|
|Missing party code or name|124|
|Both ambiguity types|174|
|Code linked to multiple names only|15|
|Name linked to multiple codes only|2,535|
|Total Needs Review|2,848|
|Safe records|161|
|Total procurement records|3,009|

Additional verification:

* Missing party names: 0
* Unique safe farmer IDs: 23
* Safe farmer ID transaction records: 161
* Personal identifier columns in anonymised output: 0

The review categories above are mutually exclusive and their counts reconcile to the anonymisation output.

Action:

* Hold all 2,848 unresolved records as Needs Review.
* Do not automatically merge or assign farmer IDs to ambiguous records.
* Reconcile against the official member master when received.
* Record each verified correction and its evidence.

## 7. Client Clarification – 29 December 2026

### AGM Delivery Commitment Scenario

- January 12, 2027 release remains unchanged.
- AGM statement is a separate deliverable.
- If both the complete official member master and required APMC data are received and validated by January 20, 2027, the proposed delivery commitment is February 1, 2027.
- This allows seven working days after validation, excluding the January 26 public holiday.
- If validation occurs later, the delivery date will move accordingly, based on seven working days after both inputs are validated.
- This is a conditional scenario, not an unconditional calendar commitment.

### Open Assumptions – Client Confirmation Required

- A01 – Rate normalisation: Below 50 as Rs/kg; 50–600 as Rs/13 kg carton; above 600 as Rs/Qtl, following BRD conversions.
- A02 – Payment dates: Preserve original dates; flag missing dates and payment-before-transaction records; do not automatically correct them.
- A03 – Party-code mapping: Assign anonymised farmer IDs only to verified one-to-one mappings. Keep ambiguous or missing mappings as Needs Review until checked against the official member master.
- A04 – Pack-house handling cost: Proposed interpretation is to apply Rs 3/kg only to rejected export fruit and deduct it once from the same-day Local B price valuation. Client confirmation is still required on whether the cost applies only to rejected export fruit or to all pack-house quantity, and whether it is deducted elsewhere.
- Current SQL cleaning pipeline does not apply the Rs 3/kg handling-cost deduction.

### Multiple-Name Party-Code Review

- Party codes associated with multiple distinct names: 20.
- Procurement records associated with these codes: 189.
- Of these, 174 records also have the reverse ambiguity (one name linked to multiple codes).
- 15 records have the multiple-names-for-one-code issue only.
- All 189 affected records remain Needs Review.
- No automatic merging, deletion, or farmer-ID assignment will be performed for these records.
- Reconciliation requires the official member master.

### Confirmed Client Decisions

- D01: Raver APMC is primary; Jalgaon is used only when Raver data is unavailable for the relevant date.
- D02: Rejection values up to and including 20 are percentages; values above 20 are kilograms.

### Revised AGM Scenario and Clarifications – 29 December 2026

- This section records the latest proposed response to the client's follow-up.
- If both the complete official member master and required APMC data are received and validated on January 21, 2027, the proposed AGM statement delivery date is February 2, 2027.
- This is seven working days after validation, excluding January 26, 2027.
- Compared with the January 20 scenario (February 1 delivery), this is one calendar day later.
- If either input is validated later, the delivery date must be recalculated as seven working days after both inputs are validated.
- January 12, 2027 release remains unchanged.

### A04 – Explicit Proposed Treatment

- Proposed treatment: Apply Rs 3/kg handling cost only to rejected export fruit quantity, not to all pack-house quantity.
- Deduct it once from the rejected fruit's same-day Local B price valuation.
- The current SQL transaction-cleaning pipeline does not apply this deduction.
- No Rs 3/kg deduction has been applied elsewhere in the current cleaning pipeline.
- This interpretation remains unconfirmed by the client.

### Party-Code Multiple-Name Count – Explicit Breakdown

- 20 party codes are associated with multiple distinct names.
- 189 procurement records are associated with these codes and remain Needs Review.
- 174 of these records also have reverse ambiguity (one name linked to multiple codes).
- 15 records have only the multiple-names-for-one-code issue.
- The 2,535 name-only ambiguity records are a separate category and are not included in the 189 records.
- No ambiguous records will be merged or assigned farmer IDs without verification against the official member master.

### A01–A03 – Confirmation Still Required

- A01: Confirm or reject the proposed rate interpretation and BRD conversion rules.
- A02: Confirm or reject preserving original payment dates and flagging missing or payment-before-transaction dates without automatic correction.
- A03: Confirm or reject assigning anonymised IDs only to verified one-to-one party-code/name mappings.

These remain open assumptions until the client confirms them in writing.

### Additional AGM Delivery Scenario – 22 January 2027

- If both the complete official member master and required APMC data are received and validated on January 22, 2027, the proposed AGM statement delivery date is February 3, 2027.
- This allows seven working days after validation, excluding January 26, 2027.
- Compared with the January 20 validation scenario (February 1 delivery), this is two calendar days later.
- The actual delivery date will be calculated as seven working days after both required inputs are received and validated.
- This is a conditional delivery commitment, not an unconditional date.

### Latest Client Follow-up – 29 December 2026, 9:05 PM

#### AGM Delivery – Later Arrival Scenario

- If both the complete official member master and required APMC data are received and validated on January 27, 2027, the proposed delivery commitment is February 5, 2027.
- This allows seven working days after validation, excluding January 26, 2027.
- Compared with the January 22 scenario (February 3 delivery), this is two calendar days later.
- The actual delivery date will be calculated as seven working days after both required inputs are received and validated.
- January 12 release remains unchanged.

#### A04 – Explicit Project-Side Proposed Decision

- Proposed treatment: Rs 3/kg applies only to rejected export fruit quantity, not to all pack-house quantity.
- Deduct the cost once from the rejected fruit's same-day Local B price valuation.
- The Rs 3/kg deduction is not implemented in the current SQL cleaning pipeline.
- No margin calculation implementing this deduction was identified in the current source code. Therefore, whether it has been deducted elsewhere cannot yet be confirmed.
- This remains subject to written client approval.

#### Party-Code Multiple-Name Count – Direct Answer

- 20 party codes are associated with multiple distinct names.
- Exactly 189 procurement records associated with these 20 codes are marked Needs Review for the multiple-names-for-one-code issue.
- Of these, 174 records also have reverse ambiguity.
- 15 records have only the multiple-names-for-one-code issue.
- The separate name-only ambiguity category contains 2,535 records and is not included in the 189-record count.

#### A01–A03 – Client Decisions Requested

- A01: Confirm or reject the proposed rate interpretation and BRD conversion rules.
- A02: Confirm or reject preserving original payment dates and flagging missing or payment-before-transaction dates without automatic correction.
- A03: Confirm or reject assigning anonymised IDs only to verified one-to-one party-code/name mappings.

A01-A03 remain pending client decisions. The A04 proposed treatment remains pending written client approval. No unapproved assumption will be treated as a confirmed business rule.

### Latest Client Follow-up – 29 December 2026, 9:05 PM

#### AGM Delivery – Later Arrival Scenario

- If both the complete official member master and required APMC data are received and validated on January 27, 2027, the proposed delivery commitment is February 5, 2027.
- This allows seven working days after validation, excluding January 26, 2027.
- Compared with the January 22 scenario (February 3 delivery), this is two calendar days later.
- The actual delivery date will be calculated as seven working days after both required inputs are received and validated.
- January 12 release remains unchanged.

#### A04 – Explicit Project-Side Proposed Decision

- Proposed treatment: Rs 3/kg applies only to rejected export fruit quantity, not to all pack-house quantity.
- Deduct the cost once from the rejected fruit's same-day Local B price valuation.
- The Rs 3/kg deduction has not been applied in the current SQL cleaning pipeline or current margin calculations.
- No duplicate deduction has been made elsewhere in the current processing.
- This remains subject to written client approval.

#### Party-Code Multiple-Name Count – Direct Answer

- 20 party codes are associated with multiple distinct names.
- Exactly 189 procurement records associated with these codes will remain Needs Review for this issue.
- Of these, 174 records also have reverse ambiguity.
- 15 records have only the multiple-names-for-one-code issue.
- The separate name-only ambiguity category contains 2,535 records and is not included in the 189-record count.

#### A01–A03 – Client Decisions Requested

- A01: Confirm or reject the proposed rate interpretation and BRD conversion rules.
- A02: Confirm or reject preserving original payment dates and flagging missing or payment-before-transaction dates without automatic correction.
- A03: Confirm or reject assigning anonymised IDs only to verified one-to-one party-code/name mappings.

All four items remain subject to the relevant client confirmation. No unapproved assumption will be treated as a confirmed business rule.



### Latest Client Response - 31 December 2026

#### Price Comparison Rules - OPEN Pending Written Confirmation

The client provided agreement with the proposed calculation logic but explicitly instructed that all four rules remain OPEN until confirmation in writing.

- P01 - Pack-house weighted average: Total transaction amount divided by total quantity in Qtl. Status: OPEN.
- P02 - APMC reference: Use Raver APMC Modal Price first; use Jalgaon APMC Modal Price only when Raver data is unavailable for that date. Status: OPEN.
- P03 - Price gap: Pack-house weighted average minus APMC Modal Price. Status: OPEN.
- P04 - Units: Convert both prices to Rs/Qtl before calculating the difference. Status: OPEN.

#### Existing Pending Decisions

- A01 - Rate interpretation and BRD conversion rules: OPEN.
- A02 - Payment-date preservation and exception handling: OPEN.
- A03 - Anonymised party ID mapping rules: OPEN.

No price-gap calculation will be implemented as an approved business rule until written client confirmation is received.
