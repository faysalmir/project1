import hashlib
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(r"C:\agy\Project1\FastPayment_Portable_Project")
RAW = ROOT / "workspace/agy/FPS-002/raw"

# 1. Load each candidate dataset
# (a) Zenodo 19952672 TUR monthly
z19 = pd.read_stata(RAW / "zenodo_19952672/extracted/Data_Turk.dta")
z19["month"] = pd.to_datetime(z19["mdate"]).dt.to_period("M").dt.to_timestamp()
z19 = z19[["month", "CDS"]].rename(columns={"CDS": "z19_tur"})

# (b) Zenodo 24377131 TUR annual mean
z24 = pd.read_csv(RAW / "zenodo_24377131/extracted/data/master_dataset.csv")
z24 = z24[["year", "CDS_Turkey_5Y_bps"]].dropna()

# (c) GitHub AliAltintas64 TUR weekly
aa = pd.read_csv(RAW / "github_AliAltintas64/Turkiye_CDS_Veriseti.csv")
aa["Date"] = pd.to_datetime(aa["Date"])
aa["month"] = aa["Date"].dt.to_period("M").dt.to_timestamp()
print("=== AliAltintas64 TUR weekly ===")
print(f"Shape: {aa.shape}, Range: {aa['Date'].min()}..{aa['Date'].max()}, Null CDS: {aa['CDS'].isna().sum()}, Neg CDS: {(aa['CDS']<0).sum()}, Dup dates: {aa['Date'].duplicated().sum()}")
aa_m = aa.groupby("month").agg(aa_mean=("CDS", "mean"), aa_last=("CDS", "last"), aa_n=("CDS", "count")).reset_index()

# (d) Mendeley vkpwndz8wr daily (2008-08-08..2018-12-07)
mv = pd.read_excel(RAW / "mendeley_vkpwndz8wr/1-ARCH Equations.xlsx", sheet_name="1-Raw Data", header=[0, 1])
mv_df = pd.DataFrame({
    "date": pd.to_datetime(mv.iloc[:, 0]),
    "TUR": pd.to_numeric(mv.iloc[:, 1], errors="coerce"),
    "BRA": pd.to_numeric(mv.iloc[:, 2], errors="coerce"),
    "IND": pd.to_numeric(mv.iloc[:, 3], errors="coerce"),
    "RUS": pd.to_numeric(mv.iloc[:, 4], errors="coerce"),
    "ZAF": pd.to_numeric(mv.iloc[:, 5], errors="coerce"),
    "CHN": pd.to_numeric(mv.iloc[:, 6], errors="coerce"),
})
mv_df["month"] = mv_df["date"].dt.to_period("M").dt.to_timestamp()
mv_tur_m = mv_df.groupby("month").agg(mv_mean=("TUR", "mean"), mv_last=("TUR", "last"), mv_n=("TUR", "count")).reset_index()

# (e) GitHub JFernandoGR/CDS5Y
jg_path = RAW / "github_CDS5Y/Sovereign_Bonds_Ratings.xlsx"
jg = pd.read_excel(jg_path, sheet_name="CDS-5Y")
jg["Date"] = pd.to_datetime(jg["Date"])
jg["month"] = jg["Date"].dt.to_period("M").dt.to_timestamp()
jg_y = pd.read_excel(jg_path, sheet_name="CDS - Sovereign Bond Yields")
jg_y["Fecha"] = pd.to_datetime(jg_y["Fecha"])
jg_y["month"] = jg_y["Fecha"].dt.to_period("M").dt.to_timestamp()

# Check if YNK == Colombia!
col_chk = pd.merge(jg[["Date", "Colombia"]], jg_y[["Fecha", "CDS 5Y YNK"]], left_on="Date", right_on="Fecha", how="inner").dropna()
diff_ynk = (col_chk["Colombia"] - col_chk["CDS 5Y YNK"]).abs()
print(f"\n=== YNK vs Colombia check (n={len(col_chk)}) ===")
print(f"Max abs diff: {diff_ynk.max():.6f}, Median abs diff: {diff_ynk.median():.6f}, Exact zero: {(diff_ynk<1e-6).sum()}")

# Check TUR in jg vs mv daily!
tur_daily = pd.merge(mv_df[["date", "TUR"]].rename(columns={"TUR": "mv_tur"}), jg[["Date", "Turkey"]].rename(columns={"Date": "date", "Turkey": "jg_tur"}), on="date", how="inner").dropna()
td = (tur_daily["mv_tur"] - tur_daily["jg_tur"]).abs()
print(f"\n=== TUR daily: Mendeley vkpwndz8wr vs GitHub CDS5Y (n={len(tur_daily)}) ===")
print(f"Corr: {tur_daily['mv_tur'].corr(tur_daily['jg_tur']):.6f}, Median abs diff: {td.median():.2f}, Mean abs diff: {td.mean():.2f}, Max abs diff: {td.max():.2f}")
print(f"Note: Mendeley integer? {(mv_df['TUR'] % 1 == 0).all()} | CDS5Y integer? {(jg['Turkey'].dropna() % 1 == 0).all()}")

# Check BRA, CHN, ZAF daily: mv vs jg
for iso, mcol, jcol in [("BRA", "BRA", "Brazil"), ("CHN", "CHN", "China"), ("ZAF", "ZAF", "SouthAfrica")]:
    dd = pd.merge(mv_df[["date", mcol]].rename(columns={mcol: "mv"}), jg[["Date", jcol]].rename(columns={"Date": "date", jcol: "jg"}), on="date", how="inner").dropna()
    ad = (dd["mv"] - dd["jg"]).abs()
    print(f"  {iso} daily mv vs jg (n={len(dd)}): corr={dd['mv'].corr(dd['jg']):.6f}, med_abs_diff={ad.median():.2f}, max_abs_diff={ad.max():.2f}")

# Check TUR monthly: Zenodo 19952672 vs mv_mean vs mv_last vs aa_mean vs aa_last vs jg_mean vs jg_last
jg_tur_m = jg.groupby("month").agg(jg_mean=("Turkey", "mean"), jg_last=("Turkey", "last"), jg_n=("Turkey", "count")).reset_index()
mt = z19.merge(mv_tur_m, on="month", how="left").merge(aa_m, on="month", how="left").merge(jg_tur_m, on="month", how="left")
print("\n=== TUR monthly: Zenodo 19952672 aggregation test ===")
for col in ["mv_mean", "mv_last", "aa_mean", "aa_last", "jg_mean", "jg_last"]:
    sub = mt[["z19_tur", col]].dropna()
    ad = (sub["z19_tur"] - sub[col]).abs()
    print(f"  z19 vs {col:8s} (n={len(sub):3d}): corr={sub['z19_tur'].corr(sub[col]):.6f}, med_abs={ad.median():.2f}, mean_abs={ad.mean():.2f}, max_abs={ad.max():.2f}, exact(<0.05)={(ad<0.05).sum()}")

print("\nFirst 6 overlapping months (z19 vs aa_last vs aa_mean vs mv_last vs mv_mean):")
print(mt[mt["month"].between("2010-01-01", "2010-06-01")][["month", "z19_tur", "aa_last", "aa_mean", "mv_last", "mv_mean"]].to_string(index=False))
print("\nLast 6 months of z19 (vs aa_last vs aa_mean):")
print(mt.tail(6)[["month", "z19_tur", "aa_last", "aa_mean"]].to_string(index=False))

# Check TUR annual: z24 vs z19 mean vs aa mean vs mv mean
print("\n=== TUR annual: Zenodo 24377131 vs other sources ===")
z19["year"] = z19["month"].dt.year
aa["year"] = aa["Date"].dt.year
mv_df["year"] = mv_df["date"].dt.year
ann = z24.merge(z19.groupby("year")["z19_tur"].mean().rename("z19_ann"), on="year", how="left")
ann = ann.merge(aa.groupby("year")["CDS"].mean().rename("aa_ann"), on="year", how="left")
ann = ann.merge(mv_df.groupby("year")["TUR"].mean().rename("mv_ann"), on="year", how="left")
print(ann.to_string(index=False))

# Check MEX monthly: Mendeley 5j2xtjv7mt vs GitHub CDS5Y (mean vs last!)
dm = pd.read_stata(RAW / "mendeley_5j2xtjv7mt/cds_mex_cleaned.dta")
dm["month"] = pd.to_datetime(dm["time"]).dt.to_period("M").dt.to_timestamp()
jg_mex_m = jg.groupby("month").agg(jg_mean=("Mexico", "mean"), jg_last=("Mexico", "last"), jg_n=("Mexico", "count")).reset_index()
jgy_mex_m = jg_y.groupby("month").agg(jgy_mean=("CDS 5Y MEXICO", "mean"), jgy_last=("CDS 5Y MEXICO", "last")).reset_index()
mm = dm[["month", "sovereign"]].merge(jg_mex_m, on="month", how="left").merge(jgy_mex_m, on="month", how="left")
print("\n=== MEX monthly: Mendeley 5j2xtjv7mt aggregation test ===")
for col in ["jg_mean", "jg_last", "jgy_mean", "jgy_last"]:
    sub = mm[["sovereign", col]].dropna()
    ad = (sub["sovereign"] - sub[col]).abs()
    print(f"  mex_dta vs {col:8s} (n={len(sub):3d}): corr={sub['sovereign'].corr(sub[col]):.6f}, med_abs={ad.median():.2f}, mean_abs={ad.mean():.2f}, max_abs={ad.max():.2f}")
print("\nFirst 6 non-null rows of cds_mex_cleaned.dta vs jgy:")
print(mm[mm["sovereign"].notna() & mm["month"].between("2007-09-01", "2008-03-01")].to_string(index=False))
print("Early rows (2001-2003):")
print(dm.head(18)[["time", "sovereign"]].to_string(index=False))
print("Missing sovereign months in cds_mex_cleaned.dta:")
print(dm[dm["sovereign"].isna()][["time", "sovereign"]].to_string(index=False))
