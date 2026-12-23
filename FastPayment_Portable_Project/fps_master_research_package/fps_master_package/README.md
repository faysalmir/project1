# FPS 45-country master research database (provisional), 2026-12-16

## Scope and status
This package consolidates the five supplied batch pairs and their recorded source summaries. It is a structural and methodological harmonization audit, not a fresh independent review of every linked primary document. No country is approved for final estimation. Original source records and flags are retained; new gates standardize them. A flag of zero for event eligibility is not evidence of non-treatment at country level. Blank values denote unavailable, inapplicable or unresolved information as specified in the dictionary. No unknown history is assigned as a never-treated control.

## Reproduce
Python 3 and pandas are required. From the extracted package directory:

```
python -m pip install pandas
python build_master.py --input original_batches --output rebuilt
python validate_master.py --output rebuilt
```

The validation script checks structural consistency, not factual truth. Original files are preserved with SHA-256 hashes in source_manifest.csv. The 273 evidence records refer to 216 distinct URLs, not 273 independent sources. Original access dates are inherited from the batch files. No live URL or full-document re-verification is claimed.

## Files
- fps_master_country_status.csv: 45 country rows, source fields plus harmonized flags, candidate cohorts, classification reasons and calendar windows.
- fps_master_evidence.csv: source-level evidence summaries and original identifiers, with batch provenance.
- fps_evidence_links.csv: explicit country/event/source join table. Sources may legitimately support both event roles.
- fps_eligibility_audit.csv: 90 event-role rows, mandatory criteria gaps and original notes.
- fps_candidate_treatment_panel.csv: four specifications, annual and monthly, 2000–2025. This is a calendar treatment skeleton, NOT a sovereign-risk dataset. No outcome or macroeconomic observations were supplied.
- fps_comparison_support.csv: period-specific counts and country codes of potential later-selected-event comparisons. Not verified controls.
- fps_audit_summary.csv: candidate events, calendar window checks and last period with simultaneous candidate treated and potential controls.
- data_dictionary.csv: variable definitions for all generated CSV files.
- source_manifest.csv: input hashes and shapes.

## Coding rules
E1 immediate recipient funds; E2 continuous operation; E3 interoperability; E4 retail access; E5 national accessibility; E6 public commercial operation; E7 substantive modernization (not applicable to initial adoption). Every mandatory criterion must be positive and the inherited eligibility flag and date precision must pass. Even six or seven positives are not sufficient when historical precedence or timing remains unresolved. All decisions remain provisional.

The broad specification uses the recorded selected modernization event; narrow restricts it to new/replacement platforms or major network-level interoperability; bank restricts it to documented interoperable bank-account services. These are manual second-pass classifications of the existing event, not a search for the earliest event qualifying under each specification. A narrow=0 event is excluded, not coded as an untreated country. Bank-based does not mean bank-only: mixed services can qualify. India UPI is treated as overlay under the conservative narrow definition; this is a contestable coding decision requiring explicit adjudication. Argentina's network-wide QR interoperability is distinguished from single-service overlays. Prior reforms are listed for review, not resolved. There is no new causal identification claim.

Annual cohort = launch year + 1. Monthly cohort = first full calendar month, including launch month if exact launch day is the first; for month-only dates, next month. Annual-only events have no monthly cohort. Comparison screen excludes the launch period and preceding 3 months or 1 year (analyst-selected buffer). Candidate post periods begin at cohort. Calendar-window flag requires 24 monthly or 2 annual candidate pre and post periods; it does NOT check observed EMBIG coverage or cohort-specific matched control support. Candidate zeros mean only before the selected event outside the buffer, not verified untreated. All comparison_verified flags are zero. The final sample must verify earlier reforms, anticipation, concurrent policies, actual outcome coverage and conditional parallel trends. Late cohorts Colombia and Senegal have 2026 annual treatment, outside sample; they are not verified never-treated countries.

## Before estimation
Resolve earlier qualifying reform dates (especially Argentina, Paraguay, Bahrain, Romania, Mexico and Sri Lanka), conduct independent source-level second coding, archive documents, verify negative histories (Georgia is a priority candidate), merge licensed sovereign spread data, and assess group-time support at the actual outcome grain. The selected-event design may require a clean-window or repeated-treatment framework instead of absorbing first-adoption DiD. Freeze the definition and analysis plan before looking at outcome effects.

Methodological references: https://www.bis.org/publications/qr-202403/fast-payments-design-and-adoption ; https://fastpayments.worldbank.org/data ; https://arxiv.org/abs/1803.09015 .
