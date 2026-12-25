# FPS-003 — Independent validation and intake preflight

**Date:** 25 December 2026  
**Status:** READY_FOR_REVIEW (preflight only; subsequent integration is BLOCKED)  
**Principal investigator:** Prof. Dr. Faisal Nawaz Mir  
**Decision required:** review this preflight and authorize a later validation round when FPS-001 and FPS-002 deliver evidence. Causal estimation remains prohibited.

## Scope and reproducibility

Read the root project instructions, research plan, task queue, full handover and 19 December harmonization audit, including `harmonize.py`. Independently checked the frozen audit using the original master CSVs, archived economic inputs and pandas 3.1.2 as a separate Stata reader. No upstream websites were consulted and no new observations were acquired. Existing rebuilds were compared, not overwritten or rerun. No model was fitted, no source file modified and no Git commit made.

The final run returned exit code 0: **47 checks passed, zero failed**. The intake self-test returned exit code 0: **five test methods passed**, including subtests for invalid inputs. These tests assess structure and reproducibility, not independent external source validity.

### Exact inputs and provenance

All ten byte lengths and SHA-256 hashes recorded in `harmonization_audit_20261219/source_manifest.csv` matched the local inputs. The manifest is the checksum register for these inputs; this review does not establish their upstream authenticity or reuse terms.

| Local input (relative to project root) | Role |
|---|---|
| `fps_master_research_package/fps_master_package/fps_master_country_status.csv` | Provisional 45-country treatment/cohort definitions |
| `fps_master_research_package/fps_master_package/fps_candidate_treatment_panel.csv` | Original treatment and comparator flags |
| `fps_sovereign_panel.dta` | Claude annual candidate; origin of ratings and fractional index unresolved |
| `sovereign_spreads_monthly.csv` | Claude monthly outcome candidate; series-level provenance missing |
| `spreads_coverage.csv` | Claude coverage summary, includes 2026; hash checked |
| `fps_spread_expanded.zip::fps_spread_expanded/inputs/embi_monthly.csv` | Earlier BCRP-based EMBIG-type transcription candidate |
| `fps_spread_expanded.zip::fps_spread_expanded/inputs/bcrp_sources.csv` | Inherited source register, not independently verified |
| `fps_spread_expanded.zip::fps_spread_expanded/outputs/country_month_economics.csv` | Existing economic panel and control fields |
| `fps_spread_expanded.zip::fps_spread_expanded/outputs/country_year_economics.csv` | Annual economic panel and control fields |
| `fps_cds_research_package.zip::fps_spread_expanded/cds/cds_monthly.csv` | Separate CDS template, header only |

Compared the 16 CSV/JSON outputs of `harmonization_audit_20261219/` with each of `workspace/codex/FPS-003/rebuild_20261224_030746/`, `rebuild_20261224_031507/`, and `rebuild_20261224_031652/`. In every rebuild, all 15 CSVs match byte-for-byte; `run_status.json` has identical parsed values but lacks the original final CRLF (404 instead of 406 bytes). This is a formatting difference, not a data discrepancy. No new rebuild was necessary for the assigned independent-check route.

The first validation run reported four failed assertions: three strict JSON byte comparisons and one overly strict literal `0` comparison with master values recorded as `0.0`. Both checks were corrected to use the appropriate semantic comparison, preserving the original run result. The final result has no failures; both the initial and final JSONs are retained to make this correction auditable.

## Findings

### Panel integrity and treatment missingness

| Check | Observed |
|---|---:|
| Target countries | 45 |
| Exact country-month keys, 2000–2025 | 14,040 |
| Exact country-year keys, 2000–2025 | 1,170 |
| Unique country/specification/frequency/period keys | 60,840 |
| Unresolved treatment rows | 29,250 |
| Launch/anticipation-excluded rows | 567 |
| Treatment rows with blank assignment | 29,817 |
| Potential pre-event, not verified comparison rows | 24,670 |
| Post-selected-event candidate rows | 6,353 |
| Verified comparator rows | 0 |
| Verified never-treated countries | 0 |

All treatment rows match the master by key and content. Unresolved rows remain blank and have no comparison flag. Claude's zero-group assignments accompanying missing primary years for ECU, GEO, IRQ, MNG and ZMB were not imported into the harmonized treatment panel. Country-month and country-year controls match the corresponding original economic fields; completeness flags were recalculated for GDP growth, GDP per capita, inflation, current account and public debt. This is an availability screen, not evidence of covariate exogeneity.

### Outcome coverage (actual nonmissing candidate values; not externally verified)

| Outcome | Frequency | Observations | Countries | With core controls |
|---|---|---:|---:|---:|
| Earlier EMBIG candidate | Monthly | 1,506 | 7 | 1,357 |
| Claude EMBIG candidate | Monthly | 1,518 | 7 | 1,369 |
| Local-currency yield differential | Monthly | 2,947 | 17 | 2,851 |
| Five-year USD CDS | Monthly | 0 | 0 | 0 |
| Earlier EMBIG candidate | Annual | 123 | 7 | 111 |
| Claude EMBIG candidate | Annual | 124 | 7 | 112 |
| Local-currency yield differential | Annual | 229 | 15 | 221 |
| Five-year USD CDS | Annual | 0 | 0 | 0 |
| Claude rating index | Annual | 902 | 45 | 851 |

The two monthly EMBIG candidates and local yield differential match their respective original supplied values at every panel key. Annual aggregation was independently recomputed at six-, nine- and twelve-month thresholds for all four spread columns. No annual mismatches occurred. The Stata file independently decoded as 945 rows and 120 columns; all decoded numeric fields matched and rating outcomes matched the original Stata values for all annual keys.

**EMBIG disagreement remains material.** The candidates share 1,506 months; Claude adds 12 Chile months in 2016. Median absolute difference is 0.82060425 bp; 765 shared months differ by at most 1 bp. Argentina in April 2020 differs by 666.742187 bp (Claude minus prior = -666.742187). The reconciliation rows reproduce. This does not resolve index variant, quote/aggregation, transcription or source authority. Neither candidate is selected.

**Ratings are not validated notches.** Of 902 populated values, 664 are fractional. There are 857 adjacent annual pairs and 528 nonzero changes. The scale falls within 1–21, but the agency mapping, scope, direction, timing and averaging remain unverified. Do not equate a fractional difference with an upgrade or downgrade.

**Local yields are not hard-currency credit spreads.** The supplied local-yield gap equals 100 times the difference between the quoted local yield and US 10-year yield. There are 422 negative values. The local instrument maturity, currency/benchmark specification and collection method remain unknown. Preserve as a distinct supplemental candidate; do not substitute it for CDS/EMBIG or log its negative values.

### Comparison support

Reconstructed all 23,783 candidate cohort-time cells independently from treatment flags, common pre-event baseline eligibility, paired observed outcomes and five-control completeness. The paired groups, comparator lists and summary counts matched. All individual event-window observation counts and minimum adjacent clean-window flags checked reproduced; the monthly threshold is 24 periods on either side and annual threshold is two years on either side. No paired treated country was included in the reconstructed rows without an active candidate treatment at target. There are zero verified paired-support cells under any outcome or specification. Potential support is not verified support, and the cells are not independent observations.

## FPS-001/FPS-002 intake preparation

`preflight_new_sources.py` defines a proposed normalized delivery schema. It is a staging contract, not a revision of the current master or the existing CDS integrator. Use it after explicit supervisor instruction only. The header requirements are intentionally strict; a source with unavailable metadata is not approved simply because the values are plausible. Preserve the original deliveries and raw originals. A later authorized adapter can map verified input into this schema without overwriting them.

- **CDS observations:** `iso3,source_id,source_record_id,date,cds_bps,tenor_years,currency,aggregation,contract_clause,reference_entity,seniority,quote_type,unit,source_frequency`. Requires five-year USD sovereign spread, finite nonnegative bp, quote type identified, explicit clause and separate `monthly_mean`/`month_end`. `date` is first day of the reference month, not the actual underlying quote date. Daily records must remain in the raw file. The script does not mislabel month-end data as means.
- **Rating observations:** `iso3,source_id,source_record_id,year,rating_value,agency,issuer,currency,rating_scope,scale_min,scale_max,scale_direction,aggregation,mapping_reference,observation_timing,source_frequency`. Requires numeric scale bounds, mapping, direction and annual construction. Raw agency letter ratings must be preserved separately, not discarded when constructing an index.
- **Source register:** `source_id,source_url,retrieval_date,series_id,raw_file,sha256,access_conditions,reuse_conditions,definition_reference,transform_reference`. The path must resolve within the register's directory. The validator checks raw-file hash, nonempty source metadata, date/URL format and source IDs. Original source URLs, observation dates, series definitions, acquisition dates, transformations and rights must be demonstrated by the delivering agent. One source ID should represent one documented series definition. Raw-file paths are relative to the register. Agent outputs remain untouched; if a raw export cannot be retained legally, this strict intake cannot pass until an authorized alternative is reviewed.
- Country-period-series duplicates are rejected; parallel providers or distinct contract/rating definitions must remain separate pending adjudication. Before a later integration, enforce one adjudicated definition and unique country-period keys per output. Header-only input fails intake. The program always reports `merge_approved=false` and `causal_estimation_approved=false`.

Self-tests exercised valid formats, invalid tenor/currency/unit-like quotation type, negative and nonfinite spreads, out-of-range dates/countries, missing clause, separate month-end aggregation, out-of-range rating, missing agency/scale/mapping and URL/date format. Fixtures exist only as synthetic in-memory test cases. They are not observed or saved research data. The source-register file/hash linkage and duplicate handling are implemented but were not exercised against a new agent delivery; that remains the next-stage task. A passing schema does not prove a source's authenticity, correctness of aggregation or legal reuse.

## Execution and outputs

Run from `C:\agy\Project1\FastPayment_Portable_Project`:

```powershell
python workspace/codex/FPS-003/validate_existing.py
python workspace/codex/FPS-003/preflight_new_sources.py --self-test
python workspace/codex/FPS-003/validate_existing.py --output validation_results_final.json
```

The first command was the initial check (exit 1); the second and third commands succeeded. The validation script requires a new output filename for reruns; use a fresh name to preserve prior results. Python 3.14.4 and pandas 3.1.2 were already installed. The source intake script requires Python 3 and uses only its standard library.

New files (all paths relative to the root):

- `workspace/codex/FPS-003/validate_existing.py` — independent computational validation.
- `workspace/codex/FPS-003/validation_results.json` — initial run, retained for audit (43 passes, four assertion failures subsequently explained above).
- `workspace/codex/FPS-003/validation_results_final.json` — authoritative final preflight results (47/47 checks passed).
- `workspace/codex/FPS-003/preflight_new_sources.py` — proposed future normalized intake and self-tests.
- `workspace/codex/FPS-003/REPORT.md` — this report.

## Next decision

FPS-003 preflight is ready for supervisor review. FPS-001 must deliver original rating and EMBIG provenance, including the crisis-month discrepancy and series definitions; FPS-002 must deliver actual admissible CDS observations or a documented acquisition failure. The PI must explicitly instruct the second validation round after those deliveries. Independently verify earlier FPS systems and comparator eligibility, starting with Colombia, Senegal, Qatar, Romania, Morocco, South Africa and Paraguay. Recompute support on validated outcomes and treatment histories before choosing an estimand. Do not approve causal estimation or a merged research master on the basis of these computational checks alone.
