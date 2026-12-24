# ECB FM Codelist Review — Non-CDS Credit Series as Sovereign-Risk Proxies

**Date:** 24 December 2026
**Question:** Does the ECB Data Portal's Financial Market (FM) dataflow contain non-CDS credit series that could proxy sovereign credit risk for the Fast Payment Systems study?
**Method:** Full FM structure (`ECB_FMD2`) downloaded with all codelists; `CL_INSTRUMENT_FM` (257 codes) and `CL_DATA_TYPE_FM` (4,262 codes) filtered for credit/sovereign/spread/rating terms; live FM series inventory (`/service/data/FM?lastNObservations=1`, 115 series) tabulated by instrument code.

## 1. Codelist candidates

| Code | Name | Proxy potential |
|---|---|---|
| `CR` | Credit | Direct credit instrument class; no live series (see §2) |
| `BG` | Government bond | Sovereign debt instrument; no live series |
| `BT` | Bond (government and corporate) | Mixed sovereign/corporate; no live series |
| `BB` | Benchmark bond | Benchmark government yields; live for U2, US, JP |
| `BZ` | Zero-coupon yield bond | Zero-coupon government yields; live for US, JP |
| `SP` | Spread | Spread series; live only as 10Y-vs-1Y yield-curve spreads |
| `G_N_X` | Government bond, nominal, national spread to euro area triple A rate | The ideal sovereign-vs-Bund spread code — but no live series |
| `G_N_Y` | Government bond, nominal, national spread to all euro area rate | Same; no live series |
| `G_F_*` / `G_N_*` / `G_R_*` / `G_Z_*` | Government bonds by rating bucket (AAA … B, investment grade, below investment grade) | Rating-bucket sovereign yields; no live series |
| `C_F_*` / `C_N_*` / `C_R_*` / `C_Z_*` | Corporate bonds by rating bucket (AAA … D) | Corporate credit-risk proxy only, not sovereign; no live series |

## 2. Live in FM (115 series, latest observation)

Instrument counter: `EI` 42, `MM` 32, `KR` 17, `BB` 10, `CY` 7, `BZ` 5, `SP` 2. **No `CR`, `BG`, `BT`, `BA`, `BI` series are served.**

- `BB` (10): monthly benchmark yields — `U2_2Y/3Y/5Y/7Y/10Y` (euro area), `US10YT_RR`, `R_US10YT_RR`, `JP10YT_RR`, `R_JP10YT_RR`.
- `BZ` (5): `USD10YZ_R` (US, A/M/Q), `JPY10YZ_R` (JP, A/M).
- `SP` (2): `GB10YT_GB1YT` (UK, monthly) and `US10YT_US1YT` (US, monthly) — both are **10-year minus 1-year yield-curve slopes**, not sovereign-vs-Bund spreads.

## 3. Verdict

FM is thin on sovereign credit: the codelist defines the right codes (`G_N_X`, `G_N_Y`, `CR`, `BG`, rating-bucket government bonds) but the API serves none of them. The only live sovereign-related series are benchmark government yields for the euro area, US and Japan, plus two domestic yield-curve spreads — none is a cross-country sovereign risk spread.

**Recommendation:** do not use FM as a CDS proxy. Use the outside-FM ECB series already retrieved for v4 — CISS sovereign stress (`SOV_CIN` daily, 11 countries, 2000-01-05 → 2026-12-18; `SOV_CI` monthly, 17 countries, 2000-09 → 2025-04) and CLIFS (`CLIFS_CI` monthly, 28 countries, to 2026-11) — as the ECB-based sovereign-risk proxy. The standard non-CDS market proxy, the 10-year government bond yield spread over Bund, is **not** carried by FM; it would have to be constructed from another source (e.g. ECB YC dataflow or national central banks).
