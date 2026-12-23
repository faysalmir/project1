# FastPayment harmonization and identification audit

19 December 2026 | Research decision: **hold causal estimation**

## Executive assessment

Claude's files improve observable outcome coverage but do not establish a publication-ready causal dataset. This audit freezes the existing four-specification provisional FPS master and retains both EMBIG-type series as separate, unresolved candidates. It does not overwrite original files, assume that missing treatment means never treated, or combine unlike outcomes. The sole data sources used were the project files; upstream data, source licenses, rating construction and individual operational launch dates have not been independently reverified.

| Outcome | Frequency | Countries | Observations | With five core controls |
|---|---|---:|---:|---:|
| Earlier EMBIG candidate | Monthly | 7 | 1,506 | 1,357 |
| Claude EMBIG candidate | Monthly | 7 | 1,518 | 1,369 |
| Local currency yield minus US 10-year yield | Monthly | 17 | 2,947 | 2,851 |
| Five-year USD CDS | Monthly | 0 | 0 | 0 |
| Earlier EMBIG candidate | Annual | 7 | 123 | 111 |
| Claude EMBIG candidate | Annual | 7 | 124 | 112 |
| Local currency yield minus US 10-year yield | Annual | 15 | 229 | 221 |
| Claude sovereign rating index | Annual | 45 | 902 | 851 |

Annual spread means require at least 9 observed monthly values. The 45-country, 2000–2025 monthly and annual skeletons contain 14,040 and 1,170 rows; Claude's annual data begin in 2005 (945 country-years). Missing values remain blank. The original monthly source extends through November 2026; all 2026 values are excluded from the harmonized analysis. Twenty-three countries have either EMBIG or local yield differential through 2025, not a homogeneous 23-country credit-spread outcome.

## 1. Outcome reconciliation

**EMBIG.** The new candidate includes the same 1,506 prior country-months plus 12 Chile observations from January–December 2016. Median absolute disagreement among shared months is 0.821 bp; 765 are within 1 bp. Argentina April 2020 differs by 666.74 bp (prior 3,803; Claude 3,136.26). The differences are concentrated in some high-volatility months, so do not infer that rounding is the sole explanation. The prior series was manually transcribed from BCRP tables; the new file lacks series-level provenance. Verify original index variant, quote definition and temporal aggregation for both; preserve raw observations and license. Neither series is selected as authoritative. `embig_reconciliation.csv` lists every overlapping or additional observation.

**Yield differential.** The arithmetic is internally consistent with 100 times (local yield percentage minus US 10-year percentage). The local maturity, security/benchmark definition, quotation frequency and source are not present in these files. The differential includes currency, inflation, interest-rate and sovereign premia, and 422 in-sample values are negative. It is not an EMBIG/CDS substitute. Treat it as a supplementary market outcome only after verifying tenor and provenance. Do not log negative values. Claude annual values reproduce available-month means, including 24 years with fewer than six months and 95 years with fewer than twelve. The inherited 9-month rule removes 54 of 283 available annual values; sensitivities requiring 6 or 12 months are provided, not used in the primary support audit.

**Rating index.** 902 of 945 Claude annual observations (95.45%) are populated; 43 are missing, although all countries have at least one value. There are 664 fractional values, and 528 nonzero adjacent annual changes out of 857 observed adjacent pairs. Do not interpret these as discrete rating notches, upgrades or downgrades until the originating agencies, scale direction, averaging convention, rating currency/issuer scope, date stamps, vintage and reuse rights are established. Raw ratings and exact mapping should be obtained from Claude's acquisition records. Use ordinal/transition models or an explicitly justified index-level model after establishing measurement; do not assume an interval scale automatically.

**CDS.** The previous CDS input was header-only. No CDS value is supplied in the new files. Keep source acquisition open. No outcome was imputed.

## 2. Treatment harmonization and macro controls

The original master treatment panel contains 60,840 country-specification-period rows. Its first, broad, narrow and bank-based event definitions, precision rules, launch/anticipation exclusions and comparison flags are preserved exactly. Original Claude treatment columns remain separately available for audit. Among 30 countries with both Claude effective primary year and master broad annual cohort, only eight agree, and 22 disagree. The dates can refer to different event definitions; discrepancy is not proof of which is wrong. Claude assigns `gvar_cs=0` despite missing primary year for Ecuador, Georgia, Iraq, Mongolia and Zambia; these assignments are not imported. Some may have qualifying modernization events in the master. No master country is a verified never-treated comparator.

The original macro controls are retained, including their year-1 timing. We compared them against Claude prior-year values without importing them: four WDI indicators (growth, real GDP per capita, inflation, current account) agree exactly where paired. IMF debt and balance differ by at most about 0.05 percentage point, consistent with but not proof of rounding. All 120 Claude variables are preserved in a separate decoded file. Additional series should enter only after source, unit, timing, duplicate concept, completeness and post-treatment status review. The diagnostic five-core-control screen is GDP growth, GDP per capita, inflation, current account and public debt. It checks presence, not exogeneity; rolling lagged covariates can themselves be affected by treatment, so the estimation plan should choose baseline/pre-treatment covariates deliberately rather than blindly conditioning on all controls.

## 3. Identification audit

Sample support uses the original comparison flags (not verified untreated). For each specification, group and target period: the baseline is the last common pre-event period eligible under the master comparison flag; later-event potential controls must be eligible at both baseline and target. Paired outcomes must be observed at both dates. The core version also requires all five controls at both dates for each country. Separate event-window screens require at least 24 clean pre and 24 post monthly observations, or 2 clean pre and 2 post annual observations. The fixed-window screen tests the last required clean pre periods and first required post periods; master exclusion buffers remain in place. Counts of cells are not independent observations and do not establish parallel trends, overlap, treatment validity, statistical power or design validity.

| Annual rating specification | Candidate event countries | Fixed-window with controls | Potential paired group-time cells with controls | Verified cells |
|---|---:|---:|---:|---:|
| First | 18 | 17 | 46 | 0 |
| Broad | 31 | 25 | 51 | 0 |
| Narrow | 22 | 17 | 21 | 0 |
| Bank-based | 28 | 22 | 51 | 0 |

| Monthly outcome, narrow specification | Fixed-window with controls | Potential paired group-time cells with controls | Verified cells |
|---|---:|---:|---:|
| Earlier EMBIG | 2 | 98 | 0 |
| Claude EMBIG | 2 | 98 | 0 |
| Local yield differential | 5 | 165 | 0 |
| USD 5-year CDS | 0 | 0 | 0 |

Ratings have the best *coverage*, not automatically the best construct validity. The broader specification has more potential support, but not necessarily a cleaner causal intervention. Narrow is a defensible conservative candidate for modern infrastructure if historical precedence can be verified; broad and bank-based remain sensitivity candidates, not treatments to choose based on significance. Initial adoption answers a different research question and should be kept distinct. No group-time cell has a verified comparator. No causal model was fitted.

## 4. Prioritized actions

1. Recover Claude's complete acquisition script, raw downloads, series identifiers and source manifest, particularly for sovereign ratings and local bond yields; resolve rating mapping and direction. Obtain permission/licensing before redistribution of proprietary source data. The raw candidate files in this audit are for the user's research review, not public replication release.
2. Verify the original-source EMBIG disagreements, beginning with Argentina and Ecuador crisis months, and Chile 2016. Freeze a single comparable aggregation definition only after adjudication.
3. Independently adjudicate eligible treatment histories and potential comparators. Narrow annual ratings: Colombia and Senegal each appear in 21 potential paired-support cells; Qatar 15; Morocco and South Africa 10 each. Broad: Colombia and Senegal each 51; Romania 42; Morocco, Paraguay and South Africa 34 each. These counts prioritize evidence review, not inclusion. Specifically document previous qualifying systems, anticipation, concurrent reforms and comparison-period eligibility. A selected future modernization does not imply no earlier FPS treatment.
4. Rebuild the support audit using verified comparator histories and a prespecified clean-window or repeated-treatment design if earlier reforms invalidate absorbing adoption. Check overlap, treatment heterogeneity, pre-trends and sensitivity, with few-country inference for EMBIG. Seek institutional CDS access in parallel. If verified supports remain inadequate, frame findings as descriptive rather than causal; revise the estimand before analysis.

## 5. Reproduction and file guide

Run with Python 3 (standard library only) from the FastPayment project: `python harmonization_audit_20261219/harmonize.py --root . --out harmonization_audit_rebuild`. Source hashes are recorded in `source_manifest.csv`. The original source ZIPs and three Claude files are needed; the audit ZIP is not a substitute for those inputs. The DTA parser is deliberately limited to the received Stata release 119, little endian, fixed-width strings and double numeric columns. It asserts supported format and exact record count; decoded text uses UTF-8 then CP1252 fallback. Original `.dta` remains authoritative for other metadata.

- `country_month_harmonized.csv` and `country_year_harmonized.csv`: unique country-period keys, separate candidate outcomes and existing economic controls. Period is `YYYY-MM` or `YYYY`. Annual outcomes include `_nmonths` plus `_min6` and `_min12` alternative aggregation fields. Only the main minimum-9 columns are audited in the primary specification.
- `treatment_panel.csv`: unchanged master candidates. Join by `iso3,period` within matching frequency, and filter to one specification before estimation. Do not treat stacked specification rows as independent observations.
- `claude_annual_original_decoded.csv`: audit-only 120-variable candidate, 2005–2025. Not an approved dataset or source manifest.
- `embig_reconciliation.csv`, `annual_aggregation_check.csv`, `treatment_crosswalk.csv`, `macro_crosswalk_audit.csv`: diagnostics described above.
- `outcome_coverage.csv`: country, outcome and frequency observations and ranges; `event_windows.csv`: candidate-event clean window screen.
- `cohort_time_support.csv`: paired country lists (semicolon-separated), potential and verified cell flags, including controlled versions. `identification_summary.csv`: collapsed support counts; `rating_comparator_priority.csv`: priorities based on potential core-supported cells only; `rating_measurement_diagnostics.csv`: rating coverage and observed adjacent changes.
- `run_status.json`: overall validation and estimation gate. `harmonize.py`: reproducible build.

### Variable definitions

| Column | Definition |
|---|---|
| `embig_prior_bp`, `embig_claude_bp` | Prior and Claude candidate EMBIG-type spreads in basis points, never coalesced |
| `local_yield_gap_bp` | Claude local bond yield minus US 10-year yield, in basis points |
| `cds_usd5y_bp` | Five-year USD sovereign CDS spread in basis points; all missing |
| `rating_claude_1_21` | Candidate annual rating index, raw supplied numeric scale |
| `claude_local_yield_pct`, `claude_ust10y_pct`, `claude_vix`, `claude_em_composite_bp` | Claude monthly fields retained as supplied; composite is not country outcome |
| `core_controls_complete` | 1 if five specified lagged macro variables present, otherwise 0 |
| `treatment_candidate`, `event_time_candidate`, `comparison_candidate`, `comparison_verified`, `state` | Unchanged master definitions; blank treatment means unresolved or excluded, not zero |
| `fixed_adjacent_window_pass`, `fixed_window_core_pass` | Required near-event pre/post coverage, with/without availability of five controls as indicated |
| `potential_support`, `potential_support_core` | At least one paired treated and potential comparator, with outcomes only or also core controls |
| `verified_support`, `verified_support_core` | Same support using verified comparators; all zero |

All inherited economic variables retain the previous pipeline's names and meanings; refer to its README and source data dictionary. All blanks in numeric candidate columns denote missing/unavailable values; zero represents a genuine observed value or an explicit indicator. No missing data or absent provenance were silently reconstructed.
