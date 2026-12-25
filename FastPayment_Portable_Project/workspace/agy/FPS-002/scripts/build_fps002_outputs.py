"""Reproducible builder for FPS-002 candidate 5-year sovereign CDS outputs.

Reads only downloaded raw files in workspace/agy/FPS-002/raw/ and the read-only
target country list from harmonization_audit_20261219/country_month_harmonized.csv.
Never fabricates missing observations, never mixes aggregations, never relabels
unverified currency/ISDA clause metadata as verified.
"""
from __future__ import annotations

import hashlib
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(r"C:\agy\Project1\FastPayment_Portable_Project")
OUT = ROOT / "workspace/agy/FPS-002"
RAW = OUT / "raw"
RETRIEVAL_DATE = "2026-12-25"
PRIORITY_7 = {"COL", "SEN", "QAT", "ROU", "MAR", "ZAF", "PRY"}

def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def build_raw_manifest() -> pd.DataFrame:
    rows = []
    for p in sorted(RAW.rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(OUT).as_posix()
        rows.append({
            "local_path": rel,
            "bytes": p.stat().st_size,
            "sha256": sha256_file(p),
            "retrieval_date": RETRIEVAL_DATE,
        })
    df = pd.DataFrame(rows)
    df.to_csv(OUT / "raw_sha256_manifest.csv", index=False)
    return df

def extract_daily_candidates(target_iso3: set[str]) -> pd.DataFrame:
    records = []

    # 1. Mendeley vkpwndz8wr: 1-ARCH Equations.xlsx, sheet '1-Raw Data'
    mv_path = RAW / "mendeley_vkpwndz8wr/1-ARCH Equations.xlsx"
    mv = pd.read_excel(mv_path, sheet_name="1-Raw Data", header=[0, 1])
    mv_map = {
        1: ("TUR", "Turkey CDS"),
        2: ("BRA", "Brazil"),
        3: ("IND", "India"),
        5: ("ZAF", "South Africa"),
        6: ("CHN", "China"),
    }
    dates_mv = pd.to_datetime(mv.iloc[:, 0], errors="coerce")
    for idx, (iso3, label) in mv_map.items():
        vals = pd.to_numeric(mv.iloc[:, idx], errors="coerce")
        for d, v in zip(dates_mv, vals):
            if pd.notna(d) and pd.notna(v):
                records.append({
                    "source_id": "mendeley_vkpwndz8wr",
                    "sheet_or_series": "1-ARCH Equations.xlsx::1-Raw Data",
                    "iso3": iso3,
                    "country_raw": label,
                    "obs_date": d.strftime("%Y-%m-%d"),
                    "cds_bps": float(v),
                    "tenor_years": 5,
                    "currency_status": "UNVERIFIED_NOT_STATED",
                    "contract_clause_status": "UNVERIFIED_NOT_STATED",
                    "underlying_vendor": "Bloomberg (integer-rounded)",
                    "verification_status": "CANDIDATE_UNVERIFIED_CURRENCY_CLAUSE_RIGHTS",
                })

    # 2. GitHub JFernandoGR/CDS5Y: Sovereign_Bonds_Ratings.xlsx
    jg_path = RAW / "github_CDS5Y/Sovereign_Bonds_Ratings.xlsx"

    # (2a) CDS-5Y sheet
    jg1 = pd.read_excel(jg_path, sheet_name="CDS-5Y")
    jg1["Date"] = pd.to_datetime(jg1["Date"], errors="coerce")
    jg1_map = {
        "Colombia": "COL", "Peru": "PER", "Brazil": "BRA", "Mexico": "MEX",
        "Chile": "CHL", "Argentina": "ARG", "Turkey": "TUR", "China": "CHN",
        "Indonesia": "IDN", "Malaysia": "MYS", "Phillipines": "PHL",
        "SouthAfrica": "ZAF", "SouthKorea": "KOR", "Thailand": "THA", "Qatar": "QAT",
    }
    for col, iso3 in jg1_map.items():
        assert iso3 in target_iso3
        s = pd.to_numeric(jg1[col], errors="coerce")
        for d, v in zip(jg1["Date"], s):
            if pd.notna(d) and pd.notna(v):
                records.append({
                    "source_id": "github_CDS5Y",
                    "sheet_or_series": "Sovereign_Bonds_Ratings.xlsx::CDS-5Y",
                    "iso3": iso3,
                    "country_raw": col,
                    "obs_date": d.strftime("%Y-%m-%d"),
                    "cds_bps": float(v),
                    "tenor_years": 5,
                    "currency_status": "UNVERIFIED_NOT_STATED",
                    "contract_clause_status": "UNVERIFIED_NOT_STATED",
                    "underlying_vendor": "UNSPECIFIED_COMMERCIAL_LIKELY_CMA_OR_BLOOMBERG",
                    "verification_status": "CANDIDATE_UNVERIFIED_CURRENCY_CLAUSE_VENDOR_RIGHTS",
                })

    # (2b) Classification Test sheet
    jg2 = pd.read_excel(jg_path, sheet_name="Classification Test")
    jg2["Date"] = pd.to_datetime(jg2["Date"], errors="coerce")
    jg2_map = {"Romania": "ROU", "Poland": "POL", "Hungary": "HUN"}
    for col, iso3 in jg2_map.items():
        assert iso3 in target_iso3
        s = pd.to_numeric(jg2[col], errors="coerce")
        for d, v in zip(jg2["Date"], s):
            if pd.notna(d) and pd.notna(v):
                records.append({
                    "source_id": "github_CDS5Y",
                    "sheet_or_series": "Sovereign_Bonds_Ratings.xlsx::Classification Test",
                    "iso3": iso3,
                    "country_raw": col,
                    "obs_date": d.strftime("%Y-%m-%d"),
                    "cds_bps": float(v),
                    "tenor_years": 5,
                    "currency_status": "UNVERIFIED_NOT_STATED",
                    "contract_clause_status": "UNVERIFIED_NOT_STATED",
                    "underlying_vendor": "UNSPECIFIED_COMMERCIAL_LIKELY_CMA_OR_BLOOMBERG",
                    "verification_status": "CANDIDATE_UNVERIFIED_CURRENCY_CLAUSE_VENDOR_RIGHTS",
                })

    # (2c) CDS - Sovereign Bond Yields sheet (extends COL/PER/BRA/MEX/CHL back to 2007-09-10)
    jg3 = pd.read_excel(jg_path, sheet_name="CDS - Sovereign Bond Yields")
    jg3["Fecha"] = pd.to_datetime(jg3["Fecha"], errors="coerce")
    jg3_map = {
        "CDS 5Y YNK": ("COL", "CDS 5Y YNK (matched COL exactly on 2246/2246 overlap days)"),
        "CDS 5Y PERU": ("PER", "CDS 5Y PERU"),
        "CDS 5Y BRAZIL": ("BRA", "CDS 5Y BRAZIL"),
        "CDS 5Y MEXICO": ("MEX", "CDS 5Y MEXICO"),
        "CDS 5Y CHILE": ("CHL", "CDS 5Y CHILE"),
    }
    for col, (iso3, label) in jg3_map.items():
        assert iso3 in target_iso3
        s = pd.to_numeric(jg3[col], errors="coerce")
        for d, v in zip(jg3["Fecha"], s):
            if pd.notna(d) and pd.notna(v):
                records.append({
                    "source_id": "github_CDS5Y",
                    "sheet_or_series": "Sovereign_Bonds_Ratings.xlsx::CDS - Sovereign Bond Yields",
                    "iso3": iso3,
                    "country_raw": label,
                    "obs_date": d.strftime("%Y-%m-%d"),
                    "cds_bps": float(v),
                    "tenor_years": 5,
                    "currency_status": "UNVERIFIED_NOT_STATED",
                    "contract_clause_status": "UNVERIFIED_NOT_STATED",
                    "underlying_vendor": "UNSPECIFIED_COMMERCIAL_LIKELY_CMA_OR_BLOOMBERG",
                    "verification_status": "CANDIDATE_UNVERIFIED_CURRENCY_CLAUSE_VENDOR_RIGHTS",
                })

    daily = pd.DataFrame(records)
    # Sanity checks
    assert daily["iso3"].isin(target_iso3).all()
    assert np.isfinite(daily["cds_bps"]).all()
    assert (daily["cds_bps"] >= 0).all()
    assert not daily.duplicated(["source_id", "sheet_or_series", "iso3", "obs_date"]).any()
    daily = daily.sort_values(["source_id", "sheet_or_series", "iso3", "obs_date"]).reset_index(drop=True)
    daily.to_csv(OUT / "raw_daily_cds_candidates.csv", index=False)
    return daily

def build_monthly_aggregates(daily: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    d = daily.copy()
    d["dt"] = pd.to_datetime(d["obs_date"])
    d["month"] = d["dt"].dt.to_period("M").dt.to_timestamp().dt.strftime("%Y-%m-%d")

    grp_cols = [
        "source_id", "sheet_or_series", "iso3", "month",
        "tenor_years", "currency_status", "contract_clause_status",
        "underlying_vendor", "verification_status",
    ]
    g = d.groupby(grp_cols, as_index=False).agg(
        cds_mean_bps=("cds_bps", "mean"),
        cds_last_bps=("cds_bps", "last"),
        cds_min_bps=("cds_bps", "min"),
        cds_max_bps=("cds_bps", "max"),
        n_daily_obs=("cds_bps", "count"),
        first_obs_date=("obs_date", "min"),
        last_obs_date=("obs_date", "max"),
    )

    m_mean = g.rename(columns={"month": "date", "cds_mean_bps": "cds_bps"})[
        ["iso3", "date", "cds_bps", "n_daily_obs", "cds_min_bps", "cds_max_bps",
         "first_obs_date", "last_obs_date", "source_id", "sheet_or_series",
         "tenor_years", "currency_status", "contract_clause_status",
         "underlying_vendor", "verification_status"]
    ].copy()
    m_mean["aggregation"] = "monthly_mean_from_daily"
    m_mean["cds_bps"] = m_mean["cds_bps"].round(4)
    m_mean = m_mean.sort_values(["source_id", "sheet_or_series", "iso3", "date"]).reset_index(drop=True)
    m_mean.to_csv(OUT / "cds_monthly_mean_candidates.csv", index=False)

    # Month-end from daily
    me_daily = g.rename(columns={"month": "date", "cds_last_bps": "cds_bps"})[
        ["iso3", "date", "cds_bps", "last_obs_date", "n_daily_obs", "source_id",
         "sheet_or_series", "tenor_years", "currency_status", "contract_clause_status",
         "underlying_vendor", "verification_status"]
    ].copy()
    me_daily["aggregation"] = "month_end_from_daily"
    me_daily["cds_bps"] = me_daily["cds_bps"].round(4)

    # Zenodo 19952672 Turkey monthly (empirically verified month-end: r=0.9987 vs jg_last, r=0.9960 vs aa_last)
    z19 = pd.read_stata(RAW / "zenodo_19952672/extracted/Data_Turk.dta")
    z19_rows = pd.DataFrame({
        "iso3": "TUR",
        "date": pd.to_datetime(z19["mdate"]).dt.to_period("M").dt.to_timestamp().dt.strftime("%Y-%m-%d"),
        "cds_bps": z19["CDS"].astype(float).round(4),
        "last_obs_date": "",
        "n_daily_obs": np.nan,
        "source_id": "zenodo_19952672",
        "sheet_or_series": "Data_Turk.dta::CDS",
        "tenor_years": 5,
        "currency_status": "UNVERIFIED_LIKELY_USD_MATCHES_TRGV5YUSAC",
        "contract_clause_status": "UNVERIFIED_NOT_STATED",
        "underlying_vendor": "UNSPECIFIED_MATCHES_INVESTING_REF_TRGV5YUSAC",
        "verification_status": "CANDIDATE_MONTH_END_UNVERIFIED_CURRENCY_CLAUSE_RIGHTS",
        "aggregation": "month_end_empirical_match",
    })
    me = pd.concat([me_daily, z19_rows], ignore_index=True)
    me = me.sort_values(["source_id", "sheet_or_series", "iso3", "date"]).reset_index(drop=True)
    me.to_csv(OUT / "cds_month_end_candidates.csv", index=False)

    return m_mean, me

def build_other_freq() -> pd.DataFrame:
    parts = []

    # 1. Mendeley 5j2xtjv7mt: cds_mex_cleaned.dta (empirically first_of_month, r=0.999815 vs jgy_first)
    dm = pd.read_stata(RAW / "mendeley_5j2xtjv7mt/cds_mex_cleaned.dta")
    dm_ok = dm[dm["sovereign"].notna()].copy()
    parts.append(pd.DataFrame({
        "iso3": "MEX",
        "date": pd.to_datetime(dm_ok["time"]).dt.strftime("%Y-%m-%d"),
        "cds_bps": dm_ok["sovereign"].astype(float).round(4),
        "frequency": "monthly_first_of_month_empirical",
        "source_id": "mendeley_5j2xtjv7mt",
        "sheet_or_series": "cds_mex_cleaned.dta::sovereign",
        "tenor_years": 5,
        "currency_status": "UNVERIFIED_NOT_STATED",
        "contract_clause_status": "UNVERIFIED_NOT_STATED",
        "underlying_vendor": "Bloomberg (per README.txt)",
        "notes": "Matches first trading day of month (r=0.999815 vs CDS5Y first-of-month, med abs diff 0.65 bps); NOT monthly mean or month-end",
    }))

    # 2. GitHub AliAltintas64: weekly Friday TUR CDS (Investing.com)
    aa = pd.read_csv(RAW / "github_AliAltintas64/Turkiye_CDS_Veriseti.csv")
    aa["date"] = pd.to_datetime(aa["Date"]).dt.strftime("%Y-%m-%d")
    parts.append(pd.DataFrame({
        "iso3": "TUR",
        "date": aa["date"],
        "cds_bps": aa["CDS"].astype(float).round(4),
        "frequency": "weekly_friday",
        "source_id": "github_AliAltintas64",
        "sheet_or_series": "Turkiye_CDS_Veriseti.csv::CDS",
        "tenor_years": 5,
        "currency_status": "UNVERIFIED_LIKELY_USD_INVESTING_COM",
        "contract_clause_status": "UNVERIFIED_NOT_STATED",
        "underlying_vendor": "Investing.com (per data_dictionary.md)",
        "notes": np.where(
            aa["date"].eq("2021-03-26"),
            "Author replaced invalid -2.17 with 2021-03-25 High-Low avg 451.335",
            "",
        ),
    }))

    # 3. Zenodo 24377131: annual calendar-year mean TUR CDS (TRGV5YUSAC=R on Investing.com)
    z24 = pd.read_csv(RAW / "zenodo_24377131/extracted/data/master_dataset.csv")
    z24_ok = z24[z24["CDS_Turkey_5Y_bps"].notna()].copy()
    parts.append(pd.DataFrame({
        "iso3": "TUR",
        "date": z24_ok["year"].astype(int).astype(str) + "-01-01",
        "cds_bps": z24_ok["CDS_Turkey_5Y_bps"].astype(float).round(4),
        "frequency": "annual_calendar_mean",
        "source_id": "zenodo_24377131",
        "sheet_or_series": "master_dataset.csv::CDS_Turkey_5Y_bps",
        "tenor_years": 5,
        "currency_status": "USD_IMPLIED_BY_RIC_TRGV5YUSAC=R",
        "contract_clause_status": "UNVERIFIED_NOT_STATED",
        "underlying_vendor": "Investing.com / Refinitiv RIC TRGV5YUSAC=R (per README.md)",
        "notes": np.where(
            z24_ok["year"].eq(2008),
            "Partial year: 94 daily obs starting 2008-01-04 (per README.md)",
            "Full year (~255-260 daily obs per README.md)",
        ),
    }))

    other = pd.concat(parts, ignore_index=True)
    other.to_csv(OUT / "cds_other_freq_candidates.csv", index=False)
    return other

def build_reconciliation() -> pd.DataFrame:
    rows = []

    mv = pd.read_excel(RAW / "mendeley_vkpwndz8wr/1-ARCH Equations.xlsx", sheet_name="1-Raw Data", header=[0, 1])
    mv_df = pd.DataFrame({
        "date": pd.to_datetime(mv.iloc[:, 0]),
        "TUR": pd.to_numeric(mv.iloc[:, 1], errors="coerce"),
        "BRA": pd.to_numeric(mv.iloc[:, 2], errors="coerce"),
        "ZAF": pd.to_numeric(mv.iloc[:, 5], errors="coerce"),
        "CHN": pd.to_numeric(mv.iloc[:, 6], errors="coerce"),
    })
    jg_path = RAW / "github_CDS5Y/Sovereign_Bonds_Ratings.xlsx"
    jg = pd.read_excel(jg_path, sheet_name="CDS-5Y")
    jg["date"] = pd.to_datetime(jg["Date"])
    jgy = pd.read_excel(jg_path, sheet_name="CDS - Sovereign Bond Yields")
    jgy["date"] = pd.to_datetime(jgy["Fecha"])

    def add_cmp(check_id, iso3, freq, series_a, series_b, a, b, note=""):
        ok = a.notna() & b.notna()
        sa, sb = a[ok].astype(float), b[ok].astype(float)
        ad = (sa - sb).abs()
        rows.append({
            "check_id": check_id,
            "iso3": iso3,
            "frequency": freq,
            "series_a": series_a,
            "series_b": series_b,
            "n_overlap": int(ok.sum()),
            "pearson_r": round(float(sa.corr(sb)), 6),
            "median_abs_diff_bps": round(float(ad.median()), 4),
            "mean_abs_diff_bps": round(float(ad.mean()), 4),
            "max_abs_diff_bps": round(float(ad.max()), 4),
            "exact_within_0_5_bps": int((ad <= 0.5).sum()),
            "note": note,
        })

    # YNK == Colombia
    c = jg[["date", "Colombia"]].merge(jgy[["date", "CDS 5Y YNK"]], on="date", how="inner")
    add_cmp("YNK_EQ_COL", "COL", "daily", "CDS5Y::CDS-5Y::Colombia", "CDS5Y::BondYields::CDS 5Y YNK",
            c["Colombia"], c["CDS 5Y YNK"], "Exact identity confirms YNK = Colombia")

    # Daily overlap: Mendeley vkpwndz8wr vs GitHub CDS5Y
    for iso3, jcol in [("TUR", "Turkey"), ("BRA", "Brazil"), ("CHN", "China"), ("ZAF", "SouthAfrica")]:
        m = mv_df[["date", iso3]].merge(jg[["date", jcol]], on="date", how="inner")
        add_cmp(f"DAILY_{iso3}_MV_VS_JG", iso3, "daily",
                f"vkpwndz8wr::{iso3}", f"CDS5Y::CDS-5Y::{jcol}",
                m[iso3], m[jcol], "vkpwndz8wr integer-rounded; CDS5Y decimal")

    # TUR monthly: Zenodo 19952672 vs mean/last of daily/weekly sources
    z19 = pd.read_stata(RAW / "zenodo_19952672/extracted/Data_Turk.dta")
    z19["month"] = pd.to_datetime(z19["mdate"]).dt.to_period("M").dt.to_timestamp()
    aa = pd.read_csv(RAW / "github_AliAltintas64/Turkiye_CDS_Veriseti.csv")
    aa["month"] = pd.to_datetime(aa["Date"]).dt.to_period("M").dt.to_timestamp()
    mv_df["month"] = mv_df["date"].dt.to_period("M").dt.to_timestamp()
    jg["month"] = jg["date"].dt.to_period("M").dt.to_timestamp()

    t_all = (
        z19[["month", "CDS"]].rename(columns={"CDS": "z19"})
        .merge(jg.groupby("month").agg(jg_mean=("Turkey", "mean"), jg_last=("Turkey", "last")).reset_index(), on="month", how="left")
        .merge(mv_df.groupby("month").agg(mv_mean=("TUR", "mean"), mv_last=("TUR", "last")).reset_index(), on="month", how="left")
        .merge(aa.groupby("month").agg(aa_mean=("CDS", "mean"), aa_last=("CDS", "last")).reset_index(), on="month", how="left")
    )
    for col, lbl in [
        ("jg_last", "CDS5Y::TUR month_end"), ("jg_mean", "CDS5Y::TUR monthly_mean"),
        ("mv_last", "vkpwndz8wr::TUR month_end"), ("mv_mean", "vkpwndz8wr::TUR monthly_mean"),
        ("aa_last", "AliAltintas64::TUR month_end_fri"), ("aa_mean", "AliAltintas64::TUR monthly_mean_fri"),
    ]:
        add_cmp(f"TUR_Z19_VS_{col.upper()}", "TUR", "monthly", "zenodo_19952672::Data_Turk.dta", lbl,
                t_all["z19"], t_all[col], "Tests month-end vs monthly-mean")

    # MEX monthly: Mendeley 5j2xtjv7mt vs first/last/mean of BondYields
    dm = pd.read_stata(RAW / "mendeley_5j2xtjv7mt/cds_mex_cleaned.dta")
    dm["month"] = pd.to_datetime(dm["time"]).dt.to_period("M").dt.to_timestamp()
    jgy["month"] = jgy["date"].dt.to_period("M").dt.to_timestamp()
    m_all = dm[["month", "sovereign"]].merge(
        jgy.groupby("month").agg(
            jgy_first=("CDS 5Y MEXICO", "first"),
            jgy_last=("CDS 5Y MEXICO", "last"),
            jgy_mean=("CDS 5Y MEXICO", "mean"),
        ).reset_index(), on="month", how="inner"
    ).sort_values("month")
    for col, lag, lbl in [
        ("jgy_first", 0, "CDS5Y::BondYields::MEX first_of_month (t)"),
        ("jgy_last", 1, "CDS5Y::BondYields::MEX month_end (t-1)"),
        ("jgy_last", 0, "CDS5Y::BondYields::MEX month_end (t)"),
        ("jgy_mean", 0, "CDS5Y::BondYields::MEX monthly_mean (t)"),
    ]:
        add_cmp(f"MEX_DTA_VS_{col.upper()}_LAG{lag}", "MEX", "monthly",
                "5j2xtjv7mt::cds_mex_cleaned.dta::sovereign", lbl,
                m_all["sovereign"], m_all[col].shift(lag),
                "Tests first-of-month vs lagged month-end vs mean")

    # TUR annual: Zenodo 24377131 vs annual means of aa, z19, mv
    z24 = pd.read_csv(RAW / "zenodo_24377131/extracted/data/master_dataset.csv")[["year", "CDS_Turkey_5Y_bps"]]
    z19["year"] = z19["month"].dt.year
    aa["year"] = aa["month"].dt.year
    mv_df["year"] = mv_df["month"].dt.year
    ann = (
        z24.merge(aa.groupby("year")["CDS"].mean().rename("aa_ann"), on="year", how="left")
        .merge(z19.groupby("year")["CDS"].mean().rename("z19_ann"), on="year", how="left")
        .merge(mv_df.groupby("year")["TUR"].mean().rename("mv_ann"), on="year", how="left")
    )
    add_cmp("TUR_ANN_Z24_VS_AA", "TUR", "annual", "zenodo_24377131::annual_mean", "AliAltintas64::annual_mean_of_weekly",
            ann["CDS_Turkey_5Y_bps"], ann["aa_ann"], "Both from Investing.com (2010-2024)")
    add_cmp("TUR_ANN_Z24_VS_Z19", "TUR", "annual", "zenodo_24377131::annual_mean", "zenodo_19952672::annual_mean_of_monthend",
            ann["CDS_Turkey_5Y_bps"], ann["z19_ann"], "2009-2024")
    add_cmp("TUR_ANN_Z24_VS_MV", "TUR", "annual", "zenodo_24377131::annual_mean", "vkpwndz8wr::annual_mean_of_daily",
            ann["CDS_Turkey_5Y_bps"], ann["mv_ann"], "2008-2018")

    rec = pd.DataFrame(rows)
    rec.to_csv(OUT / "cross_source_reconciliation.csv", index=False)
    return rec

def build_country_coverage(target_iso3: list[str], daily: pd.DataFrame, m_mean: pd.DataFrame, me: pd.DataFrame, other: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for iso in target_iso3:
        d_sub = daily[daily["iso3"] == iso]
        mm_sub = m_mean[m_mean["iso3"] == iso]
        me_sub = me[me["iso3"] == iso]
        o_sub = other[other["iso3"] == iso]

        sources = sorted(set(d_sub["source_id"]).union(me_sub["source_id"]).union(o_sub["source_id"]))
        all_dates = []
        if len(d_sub): all_dates.extend([d_sub["obs_date"].min(), d_sub["obs_date"].max()])
        if len(me_sub): all_dates.extend([me_sub["date"].min(), me_sub["date"].max()])
        if len(o_sub): all_dates.extend([o_sub["date"].min(), o_sub["date"].max()])

        # Unique months across daily-derived monthly means (with >=15 trading days)
        mm_ge15_months = int(mm_sub.loc[mm_sub["n_daily_obs"] >= 15, "date"].nunique()) if len(mm_sub) else 0
        mm_all_months = int(mm_sub["date"].nunique()) if len(mm_sub) else 0
        me_months = int(me_sub["date"].nunique()) if len(me_sub) else 0

        note = ""
        if not sources:
            note = "NO_PUBLIC_DOWNLOADABLE_5Y_CDS_FOUND"
        elif iso in {"HUN", "POL", "ROU"}:
            note = "Short window only (Classification Test sheet, Jul 2012-May 2013)"
        elif iso == "QAT":
            note = "Priority-7; 2250 daily obs (Sep 2008-May 2017); currency/clause/vendor unverified"
        elif iso == "COL":
            note = "Priority-7; BondYields YNK matches COL exactly, extending back to Sep 2007"
        elif iso == "ZAF":
            note = "Priority-7; dual daily coverage (CDS5Y + vkpwndz8wr, r=0.9942)"
        elif iso == "TUR":
            note = "Longest candidate coverage: daily 2008-2018 + weekly 2010-2025 + month-end 2009-2025"
        elif iso == "MEX":
            note = "Earliest start: Apr 2001 (5j2xtjv7mt first-of-month) + daily Sep 2007-May 2017"

        rows.append({
            "iso3": iso,
            "priority_7": int(iso in PRIORITY_7),
            "n_candidate_sources": len(sources),
            "candidate_sources": ";".join(sources),
            "earliest_date": min(all_dates) if all_dates else "",
            "latest_date": max(all_dates) if all_dates else "",
            "daily_obs_total_across_sources": int(len(d_sub)),
            "daily_unique_dates": int(d_sub["obs_date"].nunique()) if len(d_sub) else 0,
            "monthly_mean_unique_months_all": mm_all_months,
            "monthly_mean_unique_months_ge15d": mm_ge15_months,
            "month_end_unique_months": me_months,
            "other_freq_obs": int(len(o_sub)),
            "verified_5y_usd_for_master_panel": 0,
            "notes": note,
        })
    cov = pd.DataFrame(rows)
    cov.to_csv(OUT / "country_coverage_summary.csv", index=False)
    return cov

def build_source_register(manifest: pd.DataFrame) -> pd.DataFrame:
    def h(prefix: str) -> str:
        m = manifest[manifest["local_path"] == prefix]
        return m["sha256"].iloc[0] if len(m) else ""

    records = [
        {
            "source_id": "github_CDS5Y",
            "source_name": "JFernandoGR/CDS5Y (Sovereign Bonds Ratings.xlsx)",
            "url": "https://github.com/JFernandoGR/CDS5Y",
            "doi": "",
            "retrieval_date": RETRIEVAL_DATE,
            "access_status": "DOWNLOADED_INSPECTED",
            "target_iso3_overlap": "ARG;BRA;CHL;CHN;COL;HUN;IDN;KOR;MEX;MYS;PER;PHL;POL;QAT;ROU;THA;TUR;ZAF",
            "n_target_countries": 18,
            "raw_frequency": "daily",
            "date_start": "2007-09-10",
            "date_end": "2017-05-12",
            "tenor_years": "5",
            "currency": "UNVERIFIED (not stated in repo/workbook)",
            "contract_clause": "UNVERIFIED (not stated)",
            "aggregation_verified": "daily_closing_or_mid_unverified (monthly means & month-ends derived separately)",
            "unit": "bps (verified by level range)",
            "underlying_vendor": "UNSPECIFIED commercial (likely Bloomberg/CMA; correlates r>0.993 with vkpwndz8wr)",
            "repository_license": "NONE_SPECIFIED",
            "redistribution_status": "RESTRICTED_OR_UNKNOWN_DO_NOT_REDISTRIBUTE",
            "verification_tier": "CANDIDATE_DATA_ACQUIRED_NEEDS_METADATA_RIGHTS_REVIEW",
            "sha256": h("raw/github_CDS5Y/Sovereign_Bonds_Ratings.xlsx"),
            "local_raw_path": "raw/github_CDS5Y/Sovereign_Bonds_Ratings.xlsx",
            "notes": "15 target countries in CDS-5Y (2008-09-29..2017-05-12), 3 in Classification Test (HUN/POL/ROU, 2012-07-16..2013-05-30), 5 in Bond Yields (2007-09-10..2017-05-12; YNK==COL exact match 2246/2246). Author contact: jairo.gudino@correounivalle.edu.co.",
        },
        {
            "source_id": "mendeley_vkpwndz8wr",
            "source_name": "Mendeley Data — Cross Correlation Function (CCF) Data Set (Ozparlak, v2)",
            "url": "https://data.mendeley.com/datasets/vkpwndz8wr/2",
            "doi": "10.17632/vkpwndz8wr.2",
            "retrieval_date": RETRIEVAL_DATE,
            "access_status": "DOWNLOADED_INSPECTED",
            "target_iso3_overlap": "BRA;CHN;IND;TUR;ZAF",
            "n_target_countries": 5,
            "raw_frequency": "daily",
            "date_start": "2008-08-08",
            "date_end": "2018-12-07",
            "tenor_years": "5",
            "currency": "UNVERIFIED (not stated)",
            "contract_clause": "UNVERIFIED (not stated)",
            "aggregation_verified": "daily_integer_rounded (monthly means & month-ends derived separately)",
            "unit": "bps (integer-rounded)",
            "underlying_vendor": "Bloomberg (stated in dataset Method field)",
            "repository_license": "CC BY 4.0 (with third-party content disclaimer)",
            "redistribution_status": "THIRD_PARTY_BLOOMBERG_RIGHTS_UNRESOLVED",
            "verification_tier": "CANDIDATE_DATA_ACQUIRED_NEEDS_CURRENCY_CLAUSE_RIGHTS_REVIEW",
            "sha256": h("raw/mendeley_vkpwndz8wr/1-ARCH Equations.xlsx"),
            "local_raw_path": "raw/mendeley_vkpwndz8wr/1-ARCH Equations.xlsx",
            "notes": "2,696 daily obs per country, zero missing values, zero duplicates. Integer-rounded values. Also includes Russia and 5 EU countries (outside target 45). Metadata states 5-year daily from Bloomberg.",
        },
        {
            "source_id": "zenodo_19952672",
            "source_name": "Zenodo — Real Economic Activity & Financial Stress, Türkiye (Türk, 2026)",
            "url": "https://zenodo.org/records/19952672",
            "doi": "10.5281/zenodo.19952672",
            "retrieval_date": RETRIEVAL_DATE,
            "access_status": "DOWNLOADED_INSPECTED",
            "target_iso3_overlap": "TUR",
            "n_target_countries": 1,
            "raw_frequency": "monthly",
            "date_start": "2009-01-01",
            "date_end": "2025-11-01",
            "tenor_years": "5 (inferred by level match)",
            "currency": "UNVERIFIED_LIKELY_USD (r=0.9987 vs CDS5Y month-end; r=0.9960 vs AliAltintas64)",
            "contract_clause": "UNVERIFIED (not stated)",
            "aggregation_verified": "month_end (EMPIRICALLY VERIFIED: NOT monthly mean!)",
            "unit": "bps",
            "underlying_vendor": "UNSPECIFIED (matches TRGV5YUSAC=R / Investing.com)",
            "repository_license": "CC BY 4.0",
            "redistribution_status": "UNDERLYING_VENDOR_RIGHTS_UNRESOLVED",
            "verification_tier": "CANDIDATE_MONTH_END_DO_NOT_PUT_IN_MONTHLY_MEAN",
            "sha256": h("raw/zenodo_19952672/Replication_Package.zip"),
            "local_raw_path": "raw/zenodo_19952672/extracted/Data_Turk.dta",
            "notes": "203 monthly obs (2009M01-2025M11). Prior pass failed DNS; succeeded via Zenodo API + curl. Empirically matches month-end (med abs diff 1.85 bps vs CDS5Y last, 25 exact matches vs AliAltintas64 last), NOT monthly mean (med abs diff 9.33-10.75 bps). Excluded from monthly_mean schema.",
        },
        {
            "source_id": "github_AliAltintas64",
            "source_name": "GitHub — Empirical Analysis of Turkey's Sovereign CDS Spreads (Altıntaş)",
            "url": "https://github.com/AliAltintas64/Empirical-Analysis-of-Turkeys-Sovereign-CDS-Spreads",
            "doi": "",
            "retrieval_date": RETRIEVAL_DATE,
            "access_status": "DOWNLOADED_INSPECTED",
            "target_iso3_overlap": "TUR",
            "n_target_countries": 1,
            "raw_frequency": "weekly (Friday)",
            "date_start": "2010-01-01",
            "date_end": "2025-12-26",
            "tenor_years": "5",
            "currency": "UNVERIFIED_LIKELY_USD (Investing.com; matches zenodo_24377131 r=0.9999+)",
            "contract_clause": "UNVERIFIED (not stated)",
            "aggregation_verified": "weekly_friday",
            "unit": "bps",
            "underlying_vendor": "Investing.com (per data_dictionary.md)",
            "repository_license": "NONE_SPECIFIED",
            "redistribution_status": "THIRD_PARTY_INVESTING_COM_RIGHTS_UNRESOLVED",
            "verification_tier": "CANDIDATE_WEEKLY_ONLY_SEPARATE_TABLE",
            "sha256": h("raw/github_AliAltintas64/Turkiye_CDS_Veriseti.csv"),
            "local_raw_path": "raw/github_AliAltintas64/Turkiye_CDS_Veriseti.csv",
            "notes": "835 weekly Friday obs, 0 missing, 0 gaps. Documented fix on 2021-03-26 (invalid -2.17 replaced by 2021-03-25 High-Low avg 451.335).",
        },
        {
            "source_id": "zenodo_24377131",
            "source_name": "Zenodo — Macroeconomic Shocks & Geopolitical Risks, Turkish Shipbuilding (Uğurlu & Güneş, 2026)",
            "url": "https://zenodo.org/records/24377131",
            "doi": "10.5281/zenodo.24377131",
            "retrieval_date": RETRIEVAL_DATE,
            "access_status": "DOWNLOADED_INSPECTED",
            "target_iso3_overlap": "TUR",
            "n_target_countries": 1,
            "raw_frequency": "annual",
            "date_start": "2008-01-01",
            "date_end": "2024-01-01",
            "tenor_years": "5",
            "currency": "USD (implied by RIC TRGV5YUSAC=R)",
            "contract_clause": "UNVERIFIED (RIC suffix =R, Refinitiv composite)",
            "aggregation_verified": "annual_calendar_mean_of_daily_close",
            "unit": "bps",
            "underlying_vendor": "Investing.com / Refinitiv RIC TRGV5YUSAC=R",
            "repository_license": "CC BY 4.0",
            "redistribution_status": "AUTHORS_EXPLICITLY_WITHHELD_DAILY_QUOTES_DUE_TO_TOS",
            "verification_tier": "CANDIDATE_ANNUAL_MEAN_VALIDATION_BENCHMARK",
            "sha256": h("raw/zenodo_24377131/replication_package.zip"),
            "local_raw_path": "raw/zenodo_24377131/extracted/data/master_dataset.csv",
            "notes": "17 annual observations (2008-2024; 2008 mean based on 94 daily obs starting 2008-01-04). Great cross-validation anchor for TUR.",
        },
        {
            "source_id": "mendeley_5j2xtjv7mt",
            "source_name": "Mendeley Data — Related Exposures to Distressed Borrowers (Agarwal et al., JFE, v3)",
            "url": "https://data.mendeley.com/datasets/5j2xtjv7mt/3",
            "doi": "10.17632/5j2xtjv7mt.3",
            "retrieval_date": RETRIEVAL_DATE,
            "access_status": "DOWNLOADED_INSPECTED",
            "target_iso3_overlap": "MEX",
            "n_target_countries": 1,
            "raw_frequency": "monthly",
            "date_start": "2001-04-01",
            "date_end": "2019-02-01",
            "tenor_years": "5 (inferred; matches CDS5Y 5Y MEX)",
            "currency": "UNVERIFIED (not stated)",
            "contract_clause": "UNVERIFIED (not stated)",
            "aggregation_verified": "first_of_month (EMPIRICALLY VERIFIED r=0.999815 vs CDS5Y first trading day!)",
            "unit": "bps",
            "underlying_vendor": "Bloomberg (per README.txt)",
            "repository_license": "CC BY 4.0 (with third-party disclaimer)",
            "redistribution_status": "THIRD_PARTY_BLOOMBERG_RIGHTS_UNRESOLVED",
            "verification_tier": "CANDIDATE_FIRST_OF_MONTH_DO_NOT_PUT_IN_MONTHLY_MEAN",
            "sha256": h("raw/mendeley_5j2xtjv7mt/cds_mex_cleaned.dta"),
            "local_raw_path": "raw/mendeley_5j2xtjv7mt/cds_mex_cleaned.dta",
            "notes": "211 non-null monthly obs (4 missing: 2001-08, 2001-09, 2002-01, 2006-01). WARNING: Empirically matches first-of-month, NOT monthly mean or month-end! Note sibling file cds_cleaned.dta is 129 corporate energy firms (NOT sovereigns); cleaned_r04_data.dta is PSEUDO/SYNTHETIC per pseudo_data_notice.txt.",
        },
        {
            "source_id": "damodaran_ctryprem",
            "source_name": "NYU Stern (Damodaran) — Country Default Spreads & Risk Premiums (ctryprem.xlsx)",
            "url": "https://www.stern.nyu.edu/~adamodar/pc/datasets/ctryprem.xlsx",
            "doi": "",
            "retrieval_date": RETRIEVAL_DATE,
            "access_status": "DOWNLOADED_EXCLUDED",
            "target_iso3_overlap": "partial (snapshot only)",
            "n_target_countries": 0,
            "raw_frequency": "annual snapshot (12/31/25)",
            "date_start": "2025-12-31",
            "date_end": "2025-12-31",
            "tenor_years": "10",
            "currency": "UNVERIFIED",
            "contract_clause": "UNVERIFIED",
            "aggregation_verified": "single_snapshot_10y",
            "unit": "decimal (not bps)",
            "underlying_vendor": "Commercial quote netted against Swiss CDS",
            "repository_license": "Academic website (check terms)",
            "redistribution_status": "NOT_APPLICABLE_WRONG_TENOR",
            "verification_tier": "EXCLUDED_WRONG_TENOR_10Y_AND_SNAPSHOT",
            "sha256": h("raw/damodaran/ctryprem.xlsx"),
            "local_raw_path": "raw/damodaran/ctryprem.xlsx",
            "notes": "Sheet '10-year CDS Spreads' is 10-year tenor (NOT 5-year) and a single year-end snapshot. Do not confuse rating-based default spreads with actual CDS.",
        },
        {
            "source_id": "zenodo_17140316",
            "source_name": "Zenodo — Higher-order moment risk spillovers in sovereign CDS markets (2025)",
            "url": "https://zenodo.org/records/17140316",
            "doi": "10.5281/zenodo.17140316",
            "retrieval_date": RETRIEVAL_DATE,
            "access_status": "DOWNLOADED_EXCLUDED",
            "target_iso3_overlap": "BRA;CHN;ZAF",
            "n_target_countries": 0,
            "raw_frequency": "weekly",
            "date_start": "2010-01-24",
            "date_end": "2022-05-29",
            "tenor_years": "UNVERIFIED",
            "currency": "UNVERIFIED",
            "contract_clause": "UNVERIFIED",
            "aggregation_verified": "returns_and_higher_moments_NOT_levels",
            "unit": "percent returns / variance / skew / kurtosis",
            "underlying_vendor": "UNSPECIFIED",
            "repository_license": "CC BY 4.0",
            "redistribution_status": "NOT_APPLICABLE_NOT_LEVELS",
            "verification_tier": "EXCLUDED_TRANSFORMED_RETURNS_NOT_BPS_LEVELS",
            "sha256": h("raw/zenodo_17140316/data_and_code.zip"),
            "local_raw_path": "raw/zenodo_17140316/extracted/data and code/original_data/return.csv",
            "notes": "645 weekly rows (2010-2022). Contains CDS returns, volatility, skewness, kurtosis—NOT raw spread levels in bps.",
        },
        {
            "source_id": "mendeley_r4d8dcnwyn",
            "source_name": "Mendeley Data — Are FX Communications Effective? (Parra-Polania et al., 2024)",
            "url": "https://data.mendeley.com/datasets/r4d8dcnwyn/1",
            "doi": "10.17632/r4d8dcnwyn.1",
            "retrieval_date": RETRIEVAL_DATE,
            "access_status": "DOWNLOADED_EXCLUDED",
            "target_iso3_overlap": "COL;MEX",
            "n_target_countries": 0,
            "raw_frequency": "daily",
            "date_start": "2000-01-03",
            "date_end": "2018-12-28",
            "tenor_years": "",
            "currency": "",
            "contract_clause": "",
            "aggregation_verified": "NO_CDS_COLUMNS_PRESENT",
            "unit": "",
            "underlying_vendor": "Bloomberg (referenced in description, NOT included in files)",
            "repository_license": "CC BY 4.0",
            "redistribution_status": "BLOOMBERG_DATA_OMITTED",
            "verification_tier": "EXCLUDED_NO_CDS_DATA_IN_FILES",
            "sha256": h("raw/mendeley_r4d8dcnwyn/DATA_FXI_COL.xlsx"),
            "local_raw_path": "raw/mendeley_r4d8dcnwyn/DATA_FXI_COL.xlsx",
            "notes": "Inspected DATA_FXI_COL.xlsx and DATA_FXI_MEX.xlsx: contain ER, int_oral_dum_2/3, PR, INT, LATAM, EFFR only; no CDS series included.",
        },
        {
            "source_id": "aea_longstaff2011",
            "source_name": "OpenICPSR / AEA — Longstaff, Pan, Pedersen & Singleton (2011) AEJ: Macro",
            "url": "https://doi.org/10.3886/E114221V1",
            "doi": "10.3886/E114221V1",
            "retrieval_date": RETRIEVAL_DATE,
            "access_status": "BLOCKED_CLOUDFLARE_CHALLENGE",
            "target_iso3_overlap": "26 countries (incl. BRA, CHL, CHN, COL, HUN, KOR, MEX, MYS, PAK, PER, PHL, POL, ROU, THA, TUR, ZAF — verify after download)",
            "n_target_countries": 0,
            "raw_frequency": "monthly (paper: Oct 2000-Jan 2010)",
            "date_start": "2000-10-01",
            "date_end": "2010-01-01",
            "tenor_years": "5 (paper)",
            "currency": "USD (paper)",
            "contract_clause": "verify after download",
            "aggregation_verified": "NOT_INSPECTED",
            "unit": "bps (verify)",
            "underlying_vendor": "CMA Datavision (paper)",
            "repository_license": "OpenICPSR (account/terms required)",
            "redistribution_status": "CHECK_AFTER_MANUAL_DOWNLOAD",
            "verification_tier": "HIGH_PRIORITY_MANUAL_BROWSER_LEAD",
            "sha256": "",
            "local_raw_path": "",
            "notes": "Legacy AEA URL 2009-0159_data.zip redirects to doi.org/10.3886/E114221V1, which returned Cloudflare 'Just a moment...' challenge. Not bypassed per research rules. PI should download manually via browser.",
        },
        {
            "source_id": "jrfm_19050347",
            "source_name": "MDPI JRFM — Global Monetary Conditions & Sovereign CDS Connectedness (2026)",
            "url": "https://doi.org/10.3390/jrfm19050347",
            "doi": "10.3390/jrfm19050347",
            "retrieval_date": RETRIEVAL_DATE,
            "access_status": "LEAD_ONLY_NO_RAW_DATA",
            "target_iso3_overlap": "BRA;CHL;COL;HUN;IDN;MEX;MYS;PER;PHL;POL;ROU;THA;TUR;ZAF",
            "n_target_countries": 0,
            "raw_frequency": "monthly last observed",
            "date_start": "2008-03-01",
            "date_end": "2026-02-01",
            "tenor_years": "5 (paper)",
            "currency": "verify via author",
            "contract_clause": "verify via author",
            "aggregation_verified": "month_end (per paper, NOT monthly mean)",
            "unit": "bps",
            "underlying_vendor": "Commercial provider (check author request terms)",
            "repository_license": "Article CC BY; raw data not attached",
            "redistribution_status": "AUTHOR_REQUEST_AND_VENDOR_RIGHTS",
            "verification_tier": "HIGH_VALUE_AUTHOR_REQUEST_LEAD",
            "sha256": "",
            "local_raw_path": "",
            "notes": "14 target EM countries across Mar 2008-Feb 2026 (15th series in paper is advanced/other). Request exact definitions/vendor rights from Peña-Vargas, Gómez-Daza & Joaqui-Barandica.",
        },
        {
            "source_id": "mendeley_two_roads_fed",
            "source_name": "Mendeley Data — Two roads to decoupling from the Fed (18 EMs, 2011-2026)",
            "url": "https://data.mendeley.com/",
            "doi": "",
            "retrieval_date": RETRIEVAL_DATE,
            "access_status": "LEAD_ONLY_RAW_OMITTED_PER_LISTING",
            "target_iso3_overlap": "TUR + 17 peer EMs (exact list not verified)",
            "n_target_countries": 0,
            "raw_frequency": "event-level (127 FOMC announcements)",
            "date_start": "2011-01-01",
            "date_end": "2026-09-01",
            "tenor_years": "5",
            "currency": "UNVERIFIED",
            "contract_clause": "UNVERIFIED",
            "aggregation_verified": "event_level_changes_NOT_monthly_panel",
            "unit": "bps",
            "underlying_vendor": "LSEG/Refinitiv and Investing.com (raw excluded per listing)",
            "repository_license": "Unknown",
            "redistribution_status": "RAW_EXCLUDED_BY_AUTHORS",
            "verification_tier": "LOW_PRIORITY_EVENT_LEVEL_ONLY",
            "sha256": "",
            "local_raw_path": "",
            "notes": "Search snippet confirms raw third-party source data from LSEG/Refinitiv and Investing.com are excluded due to licensing; only event-level data and Python code deposited.",
        },
        {
            "source_id": "imf_wp19266",
            "source_name": "IMF WP/19/266 stress-testing dataset",
            "url": "https://www.imf.org/-/media/Files/Publications/WP/2019/datasets/wp19266.ashx",
            "doi": "",
            "retrieval_date": RETRIEVAL_DATE,
            "access_status": "HTTP_404_NOT_FOUND",
            "target_iso3_overlap": "",
            "n_target_countries": 0,
            "raw_frequency": "",
            "date_start": "",
            "date_end": "",
            "tenor_years": "",
            "currency": "",
            "contract_clause": "",
            "aggregation_verified": "",
            "unit": "",
            "underlying_vendor": "",
            "repository_license": "",
            "redistribution_status": "",
            "verification_tier": "DEAD_LINK_OR_403_WAF",
            "sha256": "",
            "local_raw_path": "",
            "notes": "curl returned HTTP 404 Not Found; Python urllib returned HTTP 403 Forbidden (Akamai WAF). Previously noted as template only.",
        },
        {
            "source_id": "imf_wp14017",
            "source_name": "IMF WP/14/17 — Sovereign CDS Spreads in Europe (Heinz & Sun, 2014)",
            "url": "https://www.elibrary.imf.org/view/journals/001/2014/017/article-A001-en.xml",
            "doi": "10.5089/9781484369883.001",
            "retrieval_date": RETRIEVAL_DATE,
            "access_status": "NO_DATASET_ATTACHED",
            "target_iso3_overlap": "European sample only",
            "n_target_countries": 0,
            "raw_frequency": "monthly average (paper)",
            "date_start": "2007-01-01",
            "date_end": "2012-12-01",
            "tenor_years": "5",
            "currency": "UNVERIFIED",
            "contract_clause": "UNVERIFIED",
            "aggregation_verified": "",
            "unit": "bps",
            "underlying_vendor": "Commercial vendors (paper)",
            "repository_license": "IMF eLibrary",
            "redistribution_status": "NO_PUBLIC_DOWNLOAD",
            "verification_tier": "LEAD_ONLY_NO_RAW_DATA",
            "sha256": "",
            "local_raw_path": "",
            "notes": "Working paper text only; no downloadable spreadsheet attached.",
        },
        {
            "source_id": "banxico_cds_table",
            "source_name": "Banco de México — Informe Trimestral Apr-Jun 2021 CDS table",
            "url": "https://www.banxico.org.mx/TablasWeb/informes-trimestrales/abril-junio-2021/17CAD279-D121-499B-B07D-1105955AB9DC.html",
            "doi": "",
            "retrieval_date": RETRIEVAL_DATE,
            "access_status": "TABLE_HEADER_ONLY_EMPTY_HTML",
            "target_iso3_overlap": "BRA;CHL;COL;MEX;PER;URY",
            "n_target_countries": 0,
            "raw_frequency": "unverified",
            "date_start": "",
            "date_end": "",
            "tenor_years": "5",
            "currency": "UNVERIFIED",
            "contract_clause": "UNVERIFIED",
            "aggregation_verified": "",
            "unit": "bps (Puntos base)",
            "underlying_vendor": "Bloomberg and Refinitiv (explicit disclaimer: not produced by Banxico)",
            "repository_license": "Banxico software notice; underlying data proprietary",
            "redistribution_status": "THIRD_PARTY_BLOOMBERG_REFINITIV_RIGHTS",
            "verification_tier": "DEAD_OR_DYNAMIC_HEADER_ONLY",
            "sha256": "",
            "local_raw_path": "",
            "notes": "HTML (11,676 B) contains header only (Brasil, Chile, Colombia, México, Perú, Uruguay) with empty body and explicit notice that data are produced by Bloomberg & Refinitiv, not Banxico.",
        },
        {
            "source_id": "institutional_markit_bloomberg_lseg",
            "source_name": "Institutional terminals — S&P Global/Markit (WRDS), Bloomberg, LSEG/Refinitiv",
            "url": "https://libguides.princeton.edu/econ-finance/cds",
            "doi": "",
            "retrieval_date": RETRIEVAL_DATE,
            "access_status": "SUBSCRIPTION_REQUIRED",
            "target_iso3_overlap": "Most liquid EM sovereigns (verify per country; frontier gaps remain for MDV, UZB, ARM, GEO, etc.)",
            "n_target_countries": 0,
            "raw_frequency": "daily",
            "date_start": "2001-01-01",
            "date_end": "2025-12-31",
            "tenor_years": "5",
            "currency": "USD (filterable)",
            "contract_clause": "CR/CR14/MR/MM (explicitly filterable)",
            "aggregation_verified": "Exact primary source",
            "unit": "bps",
            "underlying_vendor": "S&P Global Market Intelligence (Markit) / Bloomberg / LSEG",
            "repository_license": "Commercial subscription",
            "redistribution_status": "LICENSED_INSTITUTIONAL_USE_ONLY",
            "verification_tier": "GOLD_STANDARD_FOR_PUBLICATION",
            "sha256": "",
            "local_raw_path": "",
            "notes": "Only path that definitively establishes 5Y tenor, USD currency, Senior Tier, ISDA restructuring clause (CR/CR14), exact trading-day dates, and clean legal terms across 2001-2025 for a multi-country panel.",
        },
    ]
    sr = pd.DataFrame(records)
    sr.to_csv(OUT / "source_register.csv", index=False)
    return sr

def main() -> None:
    cm = pd.read_csv(ROOT / "harmonization_audit_20261219/country_month_harmonized.csv", usecols=["iso3"])
    target_iso3 = sorted(cm["iso3"].unique().tolist())
    assert len(target_iso3) == 45

    manifest = build_raw_manifest()
    daily = extract_daily_candidates(set(target_iso3))
    m_mean, me = build_monthly_aggregates(daily)
    other = build_other_freq()
    rec = build_reconciliation()
    cov = build_country_coverage(target_iso3, daily, m_mean, me, other)
    sr = build_source_register(manifest)

    print("=== BUILD COMPLETE ===")
    print(f"raw_sha256_manifest.csv:          {len(manifest)} files")
    print(f"raw_daily_cds_candidates.csv:     {len(daily)} rows, {daily['iso3'].nunique()} countries")
    print(f"cds_monthly_mean_candidates.csv:  {len(m_mean)} rows, {m_mean['iso3'].nunique()} countries")
    print(f"cds_month_end_candidates.csv:     {len(me)} rows, {me['iso3'].nunique()} countries")
    print(f"cds_other_freq_candidates.csv:    {len(other)} rows, {other['iso3'].nunique()} countries")
    print(f"cross_source_reconciliation.csv:  {len(rec)} checks")
    print(f"country_coverage_summary.csv:     {len(cov)} target countries; with >=1 candidate source: {(cov['n_candidate_sources']>0).sum()}")
    print(f"source_register.csv:              {len(sr)} sources")
    print("\nPriority-7 coverage:")
    print(cov[cov["priority_7"] == 1][["iso3", "n_candidate_sources", "earliest_date", "latest_date", "monthly_mean_unique_months_ge15d", "candidate_sources"]].to_string(index=False))

if __name__ == "__main__":
    main()
