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
