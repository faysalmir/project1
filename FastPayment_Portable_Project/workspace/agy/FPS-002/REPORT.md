# FPS-002 Independent Sovereign CDS Acquisition Report

**Task:** FPS-002 (Independent search for original five-year USD sovereign CDS series and replication files)  
**Agent:** Antigravity  
**Date:** 2026-12-25  
**Status:** **READY_FOR_REVIEW**  
**Workspace:** `workspace/agy/FPS-002/` (no root files, queue files, or other agents' folders modified)

---

## 1. Executive Summary

Unlike the prior pass (0 downloaded CDS observations), this independent search **located, downloaded, extracted, checksummed, and forensically audited real historical five-year sovereign CDS observations covering 19 of the 45 target countries**, including **4 of the 7 priority countries** (`COL`, `QAT`, `ROU`, `ZAF`).

However, **strict gate compliance leaves `verified_5y_usd_for_master_panel = 0`** across all 45 countries. None of the freely downloadable repositories explicitly documents **all** required master-panel metadata simultaneously—specifically: (a) USD currency denomination, (b) ISDA restructuring clause (`CR`/`CR14`/`MR`/`MM`), (c) original underlying vendor & ticker, and (d) legal redistribution rights for third-party commercial data (Bloomberg, Refinitiv/LSEG, CMA, or Investing.com).

**Do not merge these candidate files directly into `cds_monthly.csv` or fit causal models yet.** They are preserved separately by verified frequency and aggregation so the PI/supervisor (FPS-004) and Codex (FPS-003) can inspect and adjudicate metadata and licensing.

| Metric | Prior Audit (2026-12-19) | FPS-002 Acquired Candidates | Strictly Verified (`integrate_cds.py`-ready) |
|---|---:|---:|---:|
| Target countries covered | 0 / 45 | **19 / 45** | **0 / 45** |
| Priority-7 covered (`COL,SEN,QAT,ROU,MAR,ZAF,PRY`) | 0 / 7 | **4 / 7** (`COL, QAT, ROU, ZAF`) | **0 / 7** |
| Daily CDS observations (raw long CSV) | 0 | **58,309** (19 countries, 2 sources) | 0 |
| Derived `monthly_mean` candidate rows | 0 | **2,785** (19 countries; source-separated) | 0 |
| `month_end` candidate rows | 0 | **2,988** (19 countries; incl. `zenodo_19952672`) | 0 |
| Other-frequency rows (`first_of_month`, weekly, annual) | 0 | **1,063** (`MEX`, `TUR`) | 0 |
| Raw files downloaded & SHA-256 hashed | 0 | **123 files** | — |
| Sources logged in `source_register.csv` | 9 leads | **16 sources** (6 acquired, 3 excluded, 7 blocked/lead-only) | — |

---

## 2. Exact Output Paths

All outputs reside inside `workspace/agy/FPS-002/`:

- [source_register.csv](file:///C:/agy/Project1/FastPayment_Portable_Project/workspace/agy/FPS-002/source_register.csv) — 16 sources with URLs, DOIs, retrieval dates, access status, contract/clause/currency verification, vendor & license status, SHA-256 hashes, and notes.
- [raw_daily_cds_candidates.csv](file:///C:/agy/Project1/FastPayment_Portable_Project/workspace/agy/FPS-002/raw_daily_cds_candidates.csv) — 58,309 daily observations across 19 target countries from `github_CDS5Y` and `mendeley_vkpwndz8wr` (uncoalesced by source and sheet).
- [cds_monthly_mean_candidates.csv](file:///C:/agy/Project1/FastPayment_Portable_Project/workspace/agy/FPS-002/cds_monthly_mean_candidates.csv) — 2,785 monthly arithmetic means derived strictly from daily series, retaining `n_daily_obs`, `cds_min_bps`, `cds_max_bps`, `first_obs_date`, and `last_obs_date`.
- [cds_month_end_candidates.csv](file:///C:/agy/Project1/FastPayment_Portable_Project/workspace/agy/FPS-002/cds_month_end_candidates.csv) — 2,988 month-end observations (derived from daily sources + `zenodo_19952672` `TUR` 2009-01 to 2025-11). **Kept separate from monthly means.**
- [cds_other_freq_candidates.csv](file:///C:/agy/Project1/FastPayment_Portable_Project/workspace/agy/FPS-002/cds_other_freq_candidates.csv) — 1,063 rows: `mendeley_5j2xtjv7mt` (`MEX`, 211 `first_of_month` obs), `github_AliAltintas64` (`TUR`, 835 weekly Friday obs), and `zenodo_24377131` (`TUR`, 17 annual calendar-mean obs).
- [country_coverage_summary.csv](file:///C:/agy/Project1/FastPayment_Portable_Project/workspace/agy/FPS-002/country_coverage_summary.csv) — Full 45-country coverage table.
- [cross_source_reconciliation.csv](file:///C:/agy/Project1/FastPayment_Portable_Project/workspace/agy/FPS-002/cross_source_reconciliation.csv) — 18 quantitative cross-source verification checks.
- [raw_sha256_manifest.csv](file:///C:/agy/Project1/FastPayment_Portable_Project/workspace/agy/FPS-002/raw_sha256_manifest.csv) — Byte sizes and SHA-256 checksums for all 123 files in `raw/`.
- [scripts/probe_sources.py](file:///C:/agy/Project1/FastPayment_Portable_Project/workspace/agy/FPS-002/scripts/probe_sources.py), [scripts/inspect_downloads.py](file:///C:/agy/Project1/FastPayment_Portable_Project/workspace/agy/FPS-002/scripts/inspect_downloads.py), [scripts/deep_audit.py](file:///C:/agy/Project1/FastPayment_Portable_Project/workspace/agy/FPS-002/scripts/deep_audit.py), [scripts/reconcile_cds.py](file:///C:/agy/Project1/FastPayment_Portable_Project/workspace/agy/FPS-002/scripts/reconcile_cds.py), [scripts/build_fps002_outputs.py](file:///C:/agy/Project1/FastPayment_Portable_Project/workspace/agy/FPS-002/scripts/build_fps002_outputs.py).
- Pre-existing file retained untouched: [fps_sovereign_risk_literature_review.md](file:///C:/agy/Project1/FastPayment_Portable_Project/workspace/agy/FPS-002/fps_sovereign_risk_literature_review.md).

**Input provenance:**
- Read-only target ISO3 list: `harmonization_audit_20261219/country_month_harmonized.csv` (45 countries).
- Prior source leads: `fps_cds_research_package.zip::fps_spread_expanded/cds/source_leads.csv`.
- Raw external downloads stored under `workspace/agy/FPS-002/raw/` (retrieved `2026-12-25`).

**Reproduction command:**
```powershell
python workspace/agy/FPS-002/scripts/build_fps002_outputs.py
```

---

## 3. Acquired Candidate Sources (6)

1. **`github_CDS5Y`** ([JFernandoGR/CDS5Y](https://github.com/JFernandoGR/CDS5Y), `Sovereign Bonds Ratings.xlsx`, 18 target countries, daily, 2007-09-10 to 2017-05-12)
   - `CDS-5Y` sheet: 15 target countries (`ARG`, `BRA`, `CHL`, `CHN`, `COL`, `IDN`, `KOR`, `MEX`, `MYS`, `PER`, `PHL`, `QAT`, `THA`, `TUR`, `ZAF`), 2008-09-29 to 2017-05-12 (1,895–2,250 obs/country).
   - `Classification Test` sheet: 3 additional target countries (`HUN`: 216 obs, `POL`: 205 obs, `ROU`: 112 obs), short window Jul 2012–May 2013 (`ROU` ends Jan 2013).
   - `CDS - Sovereign Bond Yields` sheet: extends 5 target countries (`COL` labeled `YNK`, `PER`, `BRA`, `MEX`, `CHL`) back to 2007-09-10.
   - **Gaps:** No currency, ISDA clause, underlying vendor, or software/data license specified in the repository.

2. **`mendeley_vkpwndz8wr`** ([10.17632/vkpwndz8wr.2](https://data.mendeley.com/datasets/vkpwndz8wr/2), `1-ARCH Equations.xlsx::1-Raw Data`, 5 target countries, daily, 2008-08-08 to 2018-12-07)
   - `BRA`, `CHN`, `IND`, `TUR`, `ZAF`: 2,696 daily observations each, zero missing, zero duplicates, **integer-rounded** bps.
   - Dataset metadata states **5-year daily CDS from Bloomberg**. Repository license is CC BY 4.0 with an explicit third-party content disclaimer.
   - **Gaps:** Currency and ISDA clause not stated; underlying Bloomberg redistribution rights unresolved.

3. **`zenodo_19952672`** ([10.5281/zenodo.19952672](https://zenodo.org/records/19952672), `Data_Turk.dta`, `TUR`, 203 monthly obs, 2009-01 to 2025-11)
   - **Prior pass failed DNS;** downloaded cleanly via Zenodo API + `curl.exe`.
   - **CRITICAL:** Empirically verified as **`month_end`**, **NOT** `monthly_mean` (see Section 4). Placed in `cds_month_end_candidates.csv` only.
   - **Gaps:** Currency, clause, and vendor not explicitly stated; CC BY 4.0 repository license does not resolve underlying vendor rights.

4. **`github_AliAltintas64`** ([Empirical-Analysis-of-Turkeys-Sovereign-CDS-Spreads](https://github.com/AliAltintas64/Empirical-Analysis-of-Turkeys-Sovereign-CDS-Spreads), `Turkiye_CDS_Veriseti.csv`, `TUR`, 835 weekly Friday obs, 2010-01-01 to 2025-12-26)
   - Source documented as **Investing.com** in `data_dictionary.md`. Zero missing, zero gaps.
   - Documents one manual author correction: `2021-03-26` invalid `-2.17` replaced with `2021-03-25` High–Low average `451.335`.
   - **Gaps:** Weekly Friday (not daily/monthly mean), currency/clause not stated, no repo license, Investing.com redistribution rights unresolved.

5. **`zenodo_24377131`** ([10.5281/zenodo.24377131](https://zenodo.org/records/24377131), `master_dataset.csv`, `TUR`, 17 annual obs, 2008–2024)
   - Explicitly documents Investing.com / Refinitiv RIC **`TRGV5YUSAC=R`** (Turkey 5Y USD sovereign CDS), calendar-year mean of daily closing quotes (2008 is partial: 94 daily obs starting 2008-01-04).
   - **Notable licensing evidence:** Authors explicitly **withheld daily quotes** stating provider ToS prohibits redistribution. Useful cross-validation anchor for `TUR`.

6. **`mendeley_5j2xtjv7mt`** ([10.17632/5j2xtjv7mt.3](https://data.mendeley.com/datasets/5j2xtjv7mt/3), `cds_mex_cleaned.dta`, `MEX`, 211 non-null monthly obs, 2001-04 to 2019-02)
   - Updated to v3 (`2026-05-29`). `README.txt` states Bloomberg origin. Four missing months: `2001-08`, `2001-09`, `2002-01`, `2006-01`.
   - **CRITICAL:** Empirically verified as **`first_of_month`**, **NOT** `monthly_mean` or `month_end` (see Section 4). Placed in `cds_other_freq_candidates.csv` only.
   - **Important sibling-file warnings:** `cds_cleaned.dta` (2.7 MB) contains **129 corporate energy firms** (NOT sovereigns). `cleaned_r04_data.dta` is explicitly **synthetic/pseudo** per `pseudo_data_notice.txt` (irrelevant to CDS and never used).

---

## 4. Key Forensic Discrepancies & Findings

All statistics are reproduced in [cross_source_reconciliation.csv](file:///C:/agy/Project1/FastPayment_Portable_Project/workspace/agy/FPS-002/cross_source_reconciliation.csv).

1. **`YNK` = Colombia (`COL`):** In `github_CDS5Y`, `BondYields::CDS 5Y YNK` matches `CDS-5Y::Colombia` **identically** across all 2,246 overlapping trading days (`pearson_r = 1.0`, `max_abs_diff_bps = 0.0`), extending `COL` back to `2007-09-10`.
2. **`zenodo_19952672` (`TUR`) is `month_end`, NOT `monthly_mean`:**
   - vs `github_CDS5Y` month-end (`n=101`): **`r = 0.998708`**, median abs diff **`1.85 bps`** (vs monthly mean: `r = 0.968878`, median abs diff **`9.23 bps`**).
   - vs `github_AliAltintas64` month-end Friday (`n=191`): **`r = 0.995968`**, median abs diff **`2.66 bps`**, **48 matches within 0.5 bps** (vs monthly mean: median abs diff **`10.75 bps`**).
   - vs `mendeley_vkpwndz8wr` month-end (`n=120`): **`r = 0.993081`**, median abs diff **`3.25 bps`** (vs monthly mean: median abs diff **`9.33 bps`**).
3. **`mendeley_5j2xtjv7mt` (`MEX`) is `first_of_month`, NOT `monthly_mean` or `month_end`:**
   - `sovereign(t)` vs `CDS5Y::BondYields::MEX first_of_month(t)` (`n=117`): **`r = 0.999815`**, median abs diff **`0.65 bps`**, max **`5.43 bps`**, 51 matches within 0.5 bps.
   - vs `month_end(t-1)` (`n=116`): `r = 0.994808`, median abs diff `1.93 bps`.
   - vs `month_end(t)` (`n=117`): `r = 0.888084`, median abs diff **`12.10 bps`**.
   - vs `monthly_mean(t)` (`n=117`): `r = 0.926688`, median abs diff **`8.05 bps`**.
   - Using `cds_mex_cleaned.dta` as a monthly mean or month-end series would introduce a ~1-month timing misalignment in an event study.
4. **Cross-vendor consistency of daily 5Y sovereign CDS (`vkpwndz8wr` vs `CDS5Y`):**
   - `TUR` (`n=2,233`): `r = 0.993195`, median abs diff `2.66 bps` (max `169.48 bps` in high-volatility day).
   - `BRA` (`n=2,249`): `r = 0.995531`, median abs diff `2.81 bps` (max `165.37 bps`).
   - `CHN` (`n=1,968`): `r = 0.995821`, median abs diff `0.67 bps` (max `47.41 bps`).
   - `ZAF` (`n=2,134`): `r = 0.994175`, median abs diff `2.56 bps` (max `109.72 bps`).
   - Rounding explains part of the median gap (`vkpwndz8wr` is integer-rounded), while large tail-day diffs likely reflect quote-snap timing (NY vs London close), vendor composites, or ISDA clause differences.
5. **Annual cross-check (`TUR`):** `zenodo_24377131` (TRGV5YUSAC=R annual mean) matches `AliAltintas64` weekly mean at **`r = 0.999964`** (median abs diff `0.72 bps`, 2010–2024) and `vkpwndz8wr` daily mean at **`r = 0.999607`** (median abs diff `1.34 bps`, 2008–2018), strongly confirming they track the same 5Y USD Turkey sovereign CDS contract.

---

## 5. Downloaded & Excluded Sources (3)

- **`damodaran_ctryprem`** (`ctryprem.xlsx`, NYU Stern): Sheet `10-year CDS Spreads` is **10-year tenor** (not 5Y) and a single `2025-12-31` snapshot. Excluded.
- **`zenodo_17140316`** (`10.5281/zenodo.17140316`, 2025): `return.csv`, `volatility.csv`, `skewness.csv`, `kurtosis.csv` contain **weekly % returns and higher-order moments** (2010–2022), not spread levels in bps. Excluded.
- **`mendeley_r4d8dcnwyn`** (`10.17632/r4d8dcnwyn.1`, Banco de la República authors): `DATA_FXI_COL.xlsx` and `DATA_FXI_MEX.xlsx` contain FX/macro series only; Bloomberg CDS series were omitted from the deposit. Excluded.

---

## 6. Blocked, Dead, or Lead-Only Sources (7)

- **`aea_longstaff2011` (`https://doi.org/10.3886/E114221V1`):** Legacy AEA ZIP redirects to OpenICPSR, which returned a **Cloudflare anti-bot challenge** (`"Just a moment..."`). **Not bypassed** per rules. High-priority **manual browser download lead** for the PI (paper covers 26 countries, Oct 2000–Jan 2010, 5Y USD sovereign CDS from CMA Datavision).
- **`jrfm_19050347` (`10.3390/jrfm19050347`):** 14 target EM countries, Mar 2008–Feb 2026, monthly last observed; raw data not attached. High-value **author request lead** (clarify month-end vs mean, currency, and vendor rights).
- **`mendeley_two_roads_fed`:** Mendeley listing explicitly excludes raw LSEG/Refinitiv and Investing.com series; event-level FOMC changes only.
- **`imf_wp19266`:** Returns `HTTP 404 Not Found` (`curl.exe`) / `HTTP 403 Forbidden` (`urllib` WAF).
- **`imf_wp14017`:** Working paper text only; no dataset attached; European sample only.
- **`banxico_cds_table`:** Returns header-only HTML (11,676 B) with explicit notice that data are produced by Bloomberg & Refinitiv, not Banxico.
- **`institutional_markit_bloomberg_lseg`:** S&P Global/Markit (WRDS), Bloomberg, or LSEG/Refinitiv remain the **only** path that cleanly guarantees 5Y tenor, USD denomination, Senior Tier, ISDA restructuring clause (`CR`/`CR14`), continuous 2001–2025 coverage, and lawful academic licensing.

---

## 7. Coverage Summary (45 Target Countries)

### Priority-7 Countries (from `RESEARCH_PLAN.md`)
| ISO3 | Candidate Sources | Date Span | `monthly_mean` months (`≥15` daily obs) | Status |
|---|---|---|---:|---|
| `COL` | `github_CDS5Y` | 2007-09 to 2017-05 | 116 | Candidate acquired (`YNK` = `COL`) |
| `QAT` | `github_CDS5Y` | 2008-09 to 2017-05 | 103 | Candidate acquired |
| `ROU` | `github_CDS5Y` | 2012-07 to 2013-01 | 5 | Short window only (`Classification Test`) |
| `ZAF` | `github_CDS5Y`; `mendeley_vkpwndz8wr` | 2008-08 to 2018-12 | 124 | Dual daily candidate coverage |
| `MAR` | — | — | 0 | **Missing — no public downloadable 5Y CDS found** |
| `PRY` | — | — | 0 | **Missing — no public downloadable 5Y CDS found** |
| `SEN` | — | — | 0 | **Missing — no public downloadable 5Y CDS found** |

### Other 15 Countries with Acquired Candidates
`ARG` (87m, 2008–2017), `BRA` (135m, 2007–2018), `CHL` (116m, 2007–2017), `CHN` (124m, 2008–2018), `HUN` (10m, 2012–2013), `IDN` (91m, 2008–2017), `IND` (124m, 2008–2018), `KOR` (89m, 2008–2017), `MEX` (116m daily 2007–2017 + 211 `first_of_month` 2001–2019), `MYS` (92m, 2008–2017), `PER` (116m, 2007–2017), `PHL` (94m, 2008–2017), `POL` (9m, 2012–2013), `THA` (86m, 2008–2017), `TUR` (124m daily 2008–2018; 208 unique `month_end` months 2008–2025; 835 weekly Friday 2010–2025; 17 annual 2008–2024).

### 26 Target Countries with Zero Public Downloadable 5Y CDS Found
`ARE`, `ARM`, `BHR`, `CRI`, `ECU`, `EGY`, `GEO`, `GHA`, `IRQ`, `JOR`, `KAZ`, `KEN`, `LKA`, `MAR`, `MDV`, `MNG`, `NGA`, `OMN`, `PAK`, `PRY`, `SAU`, `SEN`, `URY`, `UZB`, `VNM`, `ZMB`.

*(Note: Several frontier economies—e.g., `MDV`, `UZB`, `ARM`, `GEO`, `SEN`, `PRY`—may have sparse or nonexistent liquid 5Y USD sovereign CDS quotes even in Markit/Bloomberg.)*

---

## 8. Licensing, Missing Evidence & Next Decision

1. **Redistribution / ToS warning:** Every acquired candidate series originates from or matches commercial market data (Bloomberg, Refinitiv/Investing.com, or unspecified vendor). Repository CC BY 4.0 licenses **do not** confer rights to redistribute third-party financial vendor quotes. Treat `raw/` and candidate CSVs as **internal research review files only**, not public replication releases.
2. **Contract metadata gap:** Neither `github_CDS5Y` nor `mendeley_vkpwndz8wr` explicitly documents USD currency or ISDA restructuring clause (`CR`/`CR14`). Notice also that most candidate daily series **end in 2017–2018** (only `TUR` reaches Dec 2025 via `zenodo_19952672` and `github_AliAltintas64`), which limits post-treatment coverage for 2019–2025 FPS launches (e.g., Brazil Pix Nov 2020!).
3. **Recommended PI / Supervisor Decision (FPS-004):**
   - **Option A (Recommended for publication):** Obtain institutional access to **S&P Global/Markit (via WRDS)**, **Bloomberg**, or **LSEG/Refinitiv** to pull verified 5Y USD Senior `CR`/`CR14` daily sovereign CDS (2001–2025) for all liquid target sovereigns, directly solving currency, clause, post-2018 coverage, and licensing.
   - **Option B (Parallel manual step):** Manually download **Longstaff et al. (2011)** from OpenICPSR ([10.3886/E114221V1](https://doi.org/10.3886/E114221V1)) to inspect 2000–2010 CMA coverage (including possible `PAK` observations), and contact the authors of `jrfm_19050347` (2008–2026, 14 EMs) and `github_CDS5Y` (`jairo.gudino@correounivalle.edu.co`) for contract metadata confirmation.
   - **Option C (Codex FPS-003 follow-up):** Authorize Codex to independently validate `raw_sha256_manifest.csv`, `cross_source_reconciliation.csv`, and aggregation integrity of `workspace/agy/FPS-002/` outputs. Keep `cds_usd5y_bp` in the master panel blank until metadata and legal rights are formally adjudicated.
