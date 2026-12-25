# Replication data and code

**Article:** Uğurlu, A. and Güneş, Ü. *Macroeconomic Shocks and Geopolitical Risks in the Turkish Shipbuilding Industry: A Hybrid Performance Metric Approach.* Submitted to *Ships and Offshore Structures* (ICSOS 2026 Special Issue).

**DOI of this dataset:** 10.5281/zenodo.24377131
**Licence:** CC BY 4.0 (see `LICENSE`). Please cite the article and this dataset.
**Contact:** Abdulkadir Uğurlu, Yıldız Technical University (abdulkadir.ugurlu@std.yildiz.edu.tr)

## Contents

```
data/
  master_dataset.csv              annual series, 2003-2024 (all model variables)
  cpi_wb_2010base.csv             US and Turkish CPI, 2010 = 100
  plate_import_annual.csv         Turkish imports of heavy steel plate (HS 720851 + 720852)
  gpr_current_release_annual.csv  current release of the Turkey GPR index, annual mean
code/
  ardl_analysis.py                main results: Tables 1-9 and Figures (2008-2023 and 2004-2023 samples)
  sac_saglamlik.py                shared functions + steel-plate robustness checks (Section 4.7)
  yillik_ihracat.py               Table 10: main specification by dependent variable (HPI, exports, DWT)
  trend_kontrol.py                Section 4.7: main model with a linear trend
  gpr_vintage_testi.py            Section 4.7: main model with the current GPR release only
  kirilma_iron_vs_sac.py          Section 4.7: structural-break check, iron ore vs steel plate
output/                           logs and figures produced by the scripts (for comparison)
```

Script comments are partly in Turkish; variable names and printed results are self-explanatory.

## Variables (`data/master_dataset.csv`)

| Column | Definition | Source |
|---|---|---|
| `year` | calendar year | |
| `USDTRY` | USD/TRY exchange rate, annual average | Yahoo Finance (`TRY=X`) |
| `iron_ore_usdT` | iron ore price, USD per tonne, annual average | World Bank Commodity Price Data (Pink Sheet) |
| `shipbuild_export_USD` | Turkish exports of HS chapter 89 (ships, boats and floating structures), current USD | UN Comtrade |
| `DWT_production` | deadweight tonnage of ships delivered by Turkish shipyards | Clarkson Research Services, as published in Turkish Chamber of Shipping, *Maritime Sector Report 2023* (June 2024), p. 76 |
| `CDS_Turkey_5Y_bps` | Turkey 5-year sovereign CDS spread, basis points, calendar-year mean of daily closing quotes | computed by the authors from daily data on Investing.com (series TRGV5YUSAC=R) |
| `GPR_Turkey` | Geopolitical Risk index for Turkey, annual | Caldara and Iacoviello (2022), country index; see note on the splice |
| `GPR_source` | which GPR file the value comes from | |

`cpi_wb_2010base.csv`: consumer price indices of the United States and Turkey (World Bank, World Development Indicators, `FP.CPI.TOTL`, 2010 = 100). They are used to build the real exchange rate and real export revenues.

`plate_import_annual.csv`: value (USD) and net weight (kg) of Turkish imports of HS 720851 and 720852 (UN Comtrade, monthly records summed by year). The ratio is used as the steel-plate unit value in Section 4.7.

`gpr_current_release_annual.csv`: annual mean of the monthly `GPRC_TUR` series in the current release of the Caldara and Iacoviello country file (`data_gpr_export.xls`, downloaded 4 August 2026), on the index's own scale. `gpr_vintage_testi.py` rescales it to the level of the article series; the rescaling does not affect p-values.

## Notes on the data

- **GPR splice.** In `master_dataset.csv`, values up to 2021 come from the country index file released in November 2021; 2022-2024 (`GPRC_TUR_spliced`) come from a later release brought to the level of the earlier file. The two releases are not identical (annual correlation 0.82 over 2008-2021). Section 4.7 of the article re-estimates the model using the current release alone (`gpr_vintage_testi.py`).
- **CDS.** The daily series starts on 4 January 2008, and the 2008 mean is based on 94 daily observations (other years: about 255-260). Only the annual means used in the estimation are included. The daily quotes are not redistributed, because the provider's terms of use do not allow it; they can be viewed free of charge on Investing.com.
- **DWT.** The annual figures are as published in the Turkish Chamber of Shipping report, which is freely available. They were obtained through Statista (statistic ID 900292). The Statista file itself is not redistributed.

## How to run

Python 3.11 or later with `pandas`, `numpy`, `statsmodels`, `scipy` and `matplotlib`. The results in `output/` were produced with Python 3.14, pandas 2.x and statsmodels 0.14.6.

Run every script **from the top folder of this package**, for example:

```
python code/ardl_analysis.py
python code/yillik_ihracat.py
python code/gpr_vintage_testi.py
```

The bootstrap procedures use a fixed seed (20260731), so the reported bootstrap p-values are reproduced exactly.

## Key results to check against the article

- Main model, 2008-2023: bounds F = 11.88, bootstrap p = 0.015; long-run θ for ln CDS +0.950 (p = 0.032), GPR −0.0115 (p = 0.008), ln RER −1.652 (p = 0.011).
- Current GPR release only: F = 5.18, bootstrap p = 0.142; θ for GPR −0.0081 (p = 0.005).
- Main model with a linear trend: θ for ln RER −1.761 (p = 0.572).
