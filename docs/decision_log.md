# HarvestIQ – Business Decision Log



## Purpose



Record client-confirmed business rules, proposed assumptions, pending clarifications, and their status.



## 1. Client-Confirmed Decisions



| ID | Decision | Confirmed Rule | Status |

|---|---|---|---|

| D01 | Market reference | Raver APMC is primary. Use Jalgaon only when Raver data is unavailable for that date. | Confirmed by client |

| D02 | Rejection classification | Values up to and including 20 are percentages. Values above 20 are kilograms. | Confirmed by client |



## 2. Proposed Assumptions and Their Status



| ID | Assumption | Proposed Handling | Status |

|---|---|---|---|

| A01 | Rate normalisation | Below 50: Rs/kg; 50–600: Rs/13 kg carton; above 600: Rs/Qtl, following BRD conversions. | OPEN – Awaiting written confirmation |

| A02 | Payment dates | Preserve original dates. Flag missing dates and payment-before-transaction records. Do not automatically correct them. | OPEN – Awaiting written confirmation |

| A03 | Party-code mapping | Retain only verified one-to-one mappings. Keep ambiguous or missing mappings as Needs Review until checked against the official member master. | OPEN – Awaiting written confirmation |

| A04 | Pack-house cost and rejected fruit | Refer to the latest client decision. Earlier proposed treatments are retained as historical records. | SETTLED – Client response dated 31 December 2026 |



## 3. Party-Code Review Plan



1\. Group records by party code and count distinct associated names.

2\. Flag every record for a party code associated with multiple names as Needs Review.

3\. Identify names associated with multiple party codes and flag those records for review.

4\. Retain only verified one-to-one mappings for anonymised farmer IDs.

5\. Do not merge, delete, or automatically assign IDs to ambiguous records.

6\. Reconcile unresolved records against the official member master when received.

7\. Document every confirmed mapping change.



Current project figures:



- 23 safe mappings identified.

- 2,848 records marked Needs Review.



These figures were verified against the source and anonymisation outputs on 29 December 2026. See Section 6 for the reconciled breakdown.



## 4. AGM Statement Delivery



- January 12, 2027 release remains unchanged.

- AGM statement is a separate deliverable.

- Delivery rule: 7 working days after both the complete official member master and required APMC data are received and validated.

- Earlier calendar dates were conditional proposed scenarios, not fixed delivery commitments.

- The actual delivery date depends on the validation date of both required inputs.



## 5. Open Items



- A01: Rate interpretation and BRD conversion rules require written client confirmation.

- A02: Payment-date preservation and exception handling require written client confirmation.

- A03: Party-code mapping rules require written client confirmation.

- P01–P04: Four price-comparison rules remain open until written confirmation.

- Official member master required for unresolved party-code mapping.

- Required APMC data required for AGM analysis.

- A04: SETTLED as per the client's 31 December 2026 response.

- AGM statement: NOT ACCEPTED yet.



## 6. Verified Party-Code Review Breakdown



Source verification date: 29 December 2026



| Review reason | Records |

|---|---:|

| Missing party code or name | 124 |

| Both ambiguity types | 174 |

| Code linked to multiple names only | 15 |

| Name linked to multiple codes only | 2,535 |

| Total Needs Review | 2,848 |

| Safe records | 161 |

| Total procurement records | 3,009 |



Additional verification:



- Missing party names: 0

- Unique safe farmer IDs: 23

- Safe farmer ID transaction records: 161

- Personal identifier columns in anonymised output: 0



The review categories above are mutually exclusive and their counts reconcile to the anonymisation output.



Action:



- Hold all 2,848 unresolved records as Needs Review.

- Do not automatically merge or assign farmer IDs to ambiguous records.

- Reconcile against the official member master when received.

- Record each verified correction and its evidence.



## 7. Client Clarifications and Historical Scenarios – 29 December 2026



This section preserves earlier proposed scenarios and project-side interpretations for historical reference. Their status is superseded wherever it conflicts with the latest client response dated 31 December 2026.



### 7.1 AGM Delivery Commitment Scenario



- January 12, 2027 release remains unchanged.

- AGM statement is a separate deliverable.

- If both the complete official member master and required APMC data are received and validated by January 20, 2027, the proposed delivery commitment was February 1, 2027.

- This allowed seven working days after validation, excluding the January 26 public holiday.

- If validation occurred later, the delivery date would move accordingly, based on seven working days after both inputs were validated.

- This was a conditional scenario, not an unconditional calendar commitment.



### 7.2 Open Assumptions – Historical Record



- A01 – Rate normalisation: Below 50 as Rs/kg; 50–600 as Rs/13 kg carton; above 600 as Rs/Qtl, following BRD conversions.

- A02 – Payment dates: Preserve original dates; flag missing dates and payment-before-transaction records; do not automatically correct them.

- A03 – Party-code mapping: Assign anonymised farmer IDs only to verified one-to-one mappings. Keep ambiguous or missing mappings as Needs Review until checked against the official member master.

- A04 – Earlier proposed interpretation: Apply Rs 3/kg only to rejected export fruit and deduct it once from the same-day Local B price valuation. This was an earlier proposed interpretation and is retained as historical information.

- The current SQL cleaning pipeline does not apply the Rs 3/kg handling-cost deduction.



### 7.3 Multiple-Name Party-Code Review



- Party codes associated with multiple distinct names: 20.

- Procurement records associated with these codes: 189.

- Of these, 174 records also have the reverse ambiguity (one name linked to multiple codes).

- 15 records have the multiple-names-for-one-code issue only.

- All 189 affected records remain Needs Review.

- No automatic merging, deletion, or farmer-ID assignment will be performed for these records.

- Reconciliation requires the official member master.



### 7.4 Confirmed Client Decisions



- D01: Raver APMC is primary; Jalgaon is used only when Raver data is unavailable for the relevant date.

- D02: Rejection values up to and including 20 are percentages; values above 20 are kilograms.



### 7.5 Revised AGM Scenario – 29 December 2026



- If both the complete official member master and required APMC data are received and validated on January 21, 2027, the proposed AGM statement delivery date was February 2, 2027.

- This was seven working days after validation, excluding January 26, 2027.

- Compared with the January 20 scenario (February 1 delivery), this was one calendar day later.

- If either input was validated later, the delivery date would be recalculated as seven working days after both inputs were validated.

- January 12, 2027 release remained unchanged.



### 7.6 A04 – Earlier Explicit Proposed Treatment



- Earlier proposed treatment: Apply Rs 3/kg handling cost only to rejected export fruit quantity, not to all pack-house quantity.

- Deduct it once from the rejected fruit's same-day Local B price valuation.

- The current SQL transaction-cleaning pipeline does not apply this deduction.

- No Rs 3/kg deduction had been applied elsewhere in the current cleaning pipeline according to the earlier project review.

- This was an earlier proposed interpretation. A04 is now SETTLED according to the latest client response dated 31 December 2026.



### 7.7 Party-Code Multiple-Name Count – Explicit Breakdown



- 20 party codes are associated with multiple distinct names.

- 189 procurement records are associated with these codes and remain Needs Review.

- 174 of these records also have reverse ambiguity (one name linked to multiple codes).

- 15 records have only the multiple-names-for-one-code issue.

- The 2,535 name-only ambiguity records are a separate category and are not included in the 189 records.

- No ambiguous records will be merged or assigned farmer IDs without verification against the official member master.



### 7.8 A01–A03 – Confirmation Requested



- A01: Confirm or reject the proposed rate interpretation and BRD conversion rules.

- A02: Confirm or reject preserving original payment dates and flagging missing or payment-before-transaction dates without automatic correction.

- A03: Confirm or reject assigning anonymised IDs only to verified one-to-one party-code/name mappings.



These were open assumptions pending written client confirmation.



### 7.9 Additional AGM Delivery Scenario – 22 January 2027



- If both the complete official member master and required APMC data were received and validated on January 22, 2027, the proposed AGM statement delivery date was February 3, 2027.

- This allowed seven working days after validation, excluding January 26, 2027.

- Compared with the January 20 scenario (February 1 delivery), this was two calendar days later.

- The actual delivery date was to be calculated as seven working days after both required inputs were received and validated.

- This was a conditional delivery scenario, not an unconditional date.



### 7.10 Latest Client Follow-up – 29 December 2026, 9:05 PM



#### AGM Delivery – Later Arrival Scenario



- If both the complete official member master and required APMC data were received and validated on January 27, 2027, the proposed delivery commitment was February 5, 2027.

- This allowed seven working days after validation, excluding January 26, 2027.

- Compared with the January 22 scenario (February 3 delivery), this was two calendar days later.

- The actual delivery date was to be calculated as seven working days after both required inputs were received and validated.

- January 12 release remained unchanged.



#### A04 – Earlier Project-Side Proposed Decision



- Earlier proposed treatment: Rs 3/kg applies only to rejected export fruit quantity, not to all pack-house quantity.

- Deduct the cost once from the rejected fruit's same-day Local B price valuation.

- The Rs 3/kg deduction was not implemented in the current SQL cleaning pipeline.

- Earlier source-code reviews did not establish a confirmed financial deduction elsewhere.

- This was an earlier proposed treatment. A04 is now SETTLED according to the latest client response.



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



A01–A03 remained pending client decisions in the 29 December correspondence.



## 8. Latest Client Response – 31 December 2026



**Status precedence:** This client response supersedes earlier proposed assumptions and delivery scenarios wherever their status differs.



- Earlier A04 clarification requests and proposed treatments are historical records. A04 is now SETTLED as per the latest client response.

- Earlier calendar delivery dates (February 1, February 2, February 3 and February 5) were conditional examples, not fixed commitments. The settled rule is 7 working days after both required inputs are validated.

- The 189-record count remains SETTLED. The separate 2,535 name-only ambiguity category is not part of this count.



### 8.1 Open Decisions



- A01 – Rate interpretation and BRD conversion rules: OPEN.

- A02 – Payment-date preservation and exception handling: OPEN.

- A03 – Anonymised party ID mapping rules: OPEN.

- P01 – Pack-house weighted average: OPEN.

- P02 – Raver Modal Price first; Jalgaon Modal Price as fallback: OPEN.

- P03 – Pack-house weighted average minus APMC Modal Price: OPEN.

- P04 – Convert both prices to Rs/Qtl: OPEN.



The client will provide written responses for A01 to A03.



All four price rules remain OPEN until written confirmation.



### 8.2 Settled Decisions



- A04: SETTLED.

- 189-record count: SETTLED.

- Delivery rule: SETTLED – 7 working days after both required inputs are validated.



### 8.3 AGM Statement Acceptance



The AGM statement is NOT ACCEPTED yet.

No open decision will be treated as approved until written confirmation is received.

## 9. Latest Client Response - 1 January 2027

### 9.1 Client Confirmation on Available Market Data

- The client confirmed that the team should work with the twelve monthly registers covering December 2025 to November 2026.
- The client has no additional historical price or arrivals data for Raver APMC or Jalgaon APMC.
- Do not request additional historical registers from the client.
- Use only market data that can be reliably sourced.
- Record all unavailable market data and source limitations in this decision log.

### 9.2 Market Data Source Investigation

- Agmarknet: Website access error encountered during the team's attempt.
- Data.gov.in: Variety-wise Daily Market Prices data downloaded for the selected period. The dataset provides price information but does not contain daily arrivals quantity.
- MSAMB app: A test for Banana at Raver APMC for 1 January 2027 returned "No data available".
- Raver APMC historical price and arrivals coverage remains unresolved.
- Complete daily price and arrivals coverage for both Raver and Jalgaon has not been established.
- Do not substitute Yawal or Raver (Sauda) records for Raver APMC without client confirmation.

### 9.3 Current Status and Impact

- Market data availability: OPEN - source coverage gap.
- Continue using verified available market records.
- Do not fabricate missing prices or arrivals quantities.
- Do not treat unavailable records as zero.
- Preserve raw downloaded files unchanged and record their storage locations.
- The AGM statement remains NOT ACCEPTED.

### 9.4 Existing Client Decisions - Status Unchanged

- A01, A02 and A03: OPEN.
- P01, P02, P03 and P04: OPEN.
- A04: SETTLED.
- 189-record count: SETTLED.
- Delivery rule: SETTLED - 7 working days after both required inputs are validated.