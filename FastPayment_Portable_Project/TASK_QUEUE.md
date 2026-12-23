# Research task queue

The PI or ChatGPT supervisor maintains this file. Agents record their own status in their task-specific REPORT.md; do not edit other task folders or this queue. Start the first three tasks in separate terminals; FPS-003 has a preflight and a later validation stage. No agent output is approved merely because it exists.

| ID | Owner | Status | Task | Output |
|---|---|---|---|---|
| FPS-001 | Claude | Ready | Recover source provenance for Claude candidate annual ratings and spread data | workspace/claude/FPS-001/ |
| FPS-002 | Antigravity | Ready | Independent search for original five-year USD sovereign CDS series and replication files | workspace/agy/FPS-002/ |
| FPS-003 | Codex | Ready (preflight); data integration blocked until inputs arrive | Independently validate existing candidate files; design validation checks for new data | workspace/codex/FPS-003/ |
| FPS-004 | ChatGPT supervisor | Waiting for review inputs | Adjudicate source evidence and assign treatment/control verification | PI review |

## FPS-001 — Claude
Read `FastPayment_Research_Chat_Handover.md`, `harmonization_audit_20261219/README.md`, `fps_sovereign_panel.dta`, `sovereign_spreads_monthly.csv`, `spreads_coverage.csv`. Recover original acquisition scripts, raw data, provenance and exact construction of `sov_rating_index_1_21` including fractional values, rating agencies, direction, scale, frequency, issuer/currency and aggregation. Verify EMBIG series and the local bond yield maturity, source, unit and aggregation. If past-chat scripts or raw inputs are not accessible, state that explicitly and identify the necessary evidence. Return source_register.csv, reproducible scripts where possible, raw files where legally permitted, and REPORT.md. Do not reconstruct unsupported data.

## FPS-002 — Antigravity
Read the handover, latest audit, and `fps_cds_research_package.zip` source leads. Independently search original central-bank sources, academic replication repositories, IMF and public datasets for actual historical five-year USD sovereign CDS in the target 45-country list. Prioritize free downloadable observations, 2000–2025, retaining original frequency and source. Inspect actual bytes, tenor, currency, contract clause, dates, units, country coverage and reuse rights before claiming data. Distinguish month-end and monthly means. Return source_register.csv, raw files where permitted, an observations CSV with provenance only if verified, and REPORT.md. If inaccessible, present blockers and verified leads, not fabricated spreads.

## FPS-003 — Codex
Read `harmonization_audit_20261219/README.md`, `harmonize.py` and audit outputs. Independently reproduce or check hashes, row counts, keys, treatment missingness, rating fractional values, both EMBIG candidates, annual aggregation and the separation of unlike outcomes. Write and run tests in your own folder; preserve original master files. In the initial preflight prepare schema validation checks for new rating/CDS sources without claiming new data. After FPS-001 and FPS-002 produce outputs, wait for explicit follow-up before validating those outputs. Return validation script, results and REPORT.md. Do not fit causal models.
