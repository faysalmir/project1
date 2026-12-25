"""Sac (kalin sac ithalat birim degeri) ile saglamlik testleri.
Fonksiyonlar ardl_analysis.py ile birebir ayni (build_hpi, pesaran_bounds_f, bootstrap_bounds).
Test 1: 2008-2023, k=4 [CDS,GPR,RER,X], X = IRON vs SAC  (+ AIC secimi)
Test 2: 2004-2023, [GPR,RER,SAC] + kirilma kuklasi D(t>=b) + SAC_L1*D, b in {2008,2009,2010}
Test 3: 2004-2023, k=3 [GPR,RER,X], X = IRON vs SAC
"""
import warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
from statsmodels.regression.linear_model import OLS
from statsmodels.tools.tools import add_constant
from statsmodels.stats.sandwich_covariance import cov_hac
from statsmodels.stats.diagnostic import acorr_breusch_godfrey
from statsmodels.tsa.ardl import ardl_select_order
from scipy.stats import t as t_dist

B = "data/"
df = pd.read_csv(B + "master_dataset.csv", index_col="year")
cpi = pd.read_csv(B + "cpi_wb_2010base.csv", index_col="year")
df["US_CPI"], df["TR_CPI"] = cpi["US_CPI"], cpi["TR_CPI"]
df["REUSDTRY"] = df["USDTRY"] * (df["US_CPI"] / df["TR_CPI"])
df["real_iron_usdT"] = df["iron_ore_usdT"] / (df["US_CPI"] / 100)
df["real_export_USD"] = df["shipbuild_export_USD"] / (df["US_CPI"] / 100)
# Sac: aylik Comtrade'den yillik toplam (2018 yillik dosyada agirlik 0 hatasi var)
s = pd.read_csv(B + "plate_import_annual.csv", index_col="year")  # UN Comtrade HS 720851+720852, Turkey imports, monthly records summed by year
df["sac_usdT"] = s.plate_import_value_usd / (s.plate_import_net_weight_kg / 1000)
df["real_sac_usdT"] = df["sac_usdT"] / (df["US_CPI"] / 100)
df.index = pd.PeriodIndex(df.index, freq="Y")

def build_hpi(data):
    sub = data[["DWT_production", "real_export_USD"]].dropna()
    a, b = np.log(sub.DWT_production), np.log(sub.real_export_USD)
    return pd.Series((((a - a.mean()) / a.std()) + ((b - b.mean()) / b.std())).values / 2, index=sub.index)

def make_vars(data, with_cds):
    h = build_hpi(data); d = pd.DataFrame(index=h.index); d["HPI"] = h
    d["ln_REUSDTRY"] = np.log(data.loc[h.index, "REUSDTRY"])
    d["ln_IRON"] = np.log(data.loc[h.index, "real_iron_usdT"])
    d["ln_SAC"] = np.log(data.loc[h.index, "real_sac_usdT"])
    d["GPR"] = data.loc[h.index, "GPR_Turkey"]
    if with_cds: d["ln_CDS"] = np.log(data.loc[h.index, "CDS_Turkey_5Y_bps"])
    return d.dropna()

def pesaran_bounds_f(y, exog_cols, data, det=None, extra_lev=None):
    """det: deterministik (her iki modelde), extra_lev: test edilen ek seviye terimleri."""
    dy = data["HPI"].diff().dropna()
    parts = [data["HPI"].shift(1),
             data[exog_cols].shift(1).rename(columns={c: f"{c}_L1" for c in exog_cols}),
             data[exog_cols].diff().rename(columns={c: f"D_{c}" for c in exog_cols})]
    if extra_lev is not None: parts.append(extra_lev)
    if det is not None: parts.append(det)
    ecm = pd.concat(parts, axis=1).dropna(); dyy = dy.loc[ecm.index]
    rcols = [f"D_{c}" for c in exog_cols] + (list(det.columns) if det is not None else [])
    ru = OLS(dyy, add_constant(ecm)).fit(); rr = OLS(dyy, add_constant(ecm[rcols])).fit()
    k = ecm.shape[1] - len(rcols); n = len(dyy); p = ru.model.exog.shape[1]
    F = ((rr.ssr - ru.ssr) / k) / (ru.ssr / (n - p))
    return F, ru, ru.params["HPI"], ru.bse["HPI"]

def bootstrap_bounds(data, exog_cols, B=2000, seed=20260731):
    rng = np.random.default_rng(seed)
    dy = data["HPI"].diff().dropna()
    ecm = pd.concat([data["HPI"].shift(1),
                     data[exog_cols].shift(1).rename(columns={c: f"{c}_L1" for c in exog_cols}),
                     data[exog_cols].diff().rename(columns={c: f"D_{c}" for c in exog_cols})], axis=1).dropna()
    dy_o = dy.loc[ecm.index]; dcols = [f"D_{c}" for c in exog_cols]
    res_r = OLS(dy_o, add_constant(ecm[dcols])).fit(); resid = res_r.resid.values
    dX = data[exog_cols].diff().dropna(); X0 = data[exog_cols].iloc[0].values
    H0v = data["HPI"].iloc[0]; nT = len(data); Fs = []
    for _ in range(B):
        dXb = dX.values[rng.integers(0, len(dX), size=nT - 1)]
        Xb = np.vstack([X0, X0 + np.cumsum(dXb, axis=0)])
        eb = rng.choice(resid, size=len(resid), replace=True)
        dXu = np.diff(Xb, axis=0)[-len(resid):]
        dH = res_r.params["const"] + dXu @ np.array([res_r.params[c] for c in dcols]) + eb
        Hb = np.concatenate([[H0v], H0v + np.cumsum(dH)])
        if len(Hb) != len(Xb): Xb = Xb[-len(Hb):]
        sim = pd.DataFrame(Xb, columns=exog_cols); sim["HPI"] = Hb; sim.index = data.index[-len(sim):]
        try:
            Fb, *_ = pesaran_bounds_f(sim["HPI"], exog_cols, sim[["HPI"] + exog_cols])
            if np.isfinite(Fb): Fs.append(Fb)
        except Exception: pass
    return np.array(Fs)

def hac(res):
    se = np.sqrt(np.diag(cov_hac(res))); t = res.params / se
    return se, 2 * t_dist.sf(np.abs(t), df=res.df_resid)

def star(p): return "***" if p < .01 else "**" if p < .05 else "*" if p < .10 else ""

def report(name, data, exog, boot=True):
    F, r, pi, _ = pesaran_bounds_f(data["HPI"], exog, data)
    se, p = hac(r); P = dict(zip(r.params.index, p)); SE = dict(zip(r.params.index, se))
    bg = acorr_breusch_godfrey(r, nlags=1)[1]
    line = f"{name}\n  n_ecm={int(r.nobs)}  df={int(r.df_resid)}  F={F:.2f}"
    if boot:
        Fs = bootstrap_bounds(data, exog); line += f"  boot p={(Fs >= F).mean():.3f} (5% cv={np.percentile(Fs,95):.2f})"
    line += f"  pi={pi:+.3f} (p={P['HPI']:.3f})  BG p={bg:.3f}\n  Uzun donem theta (HAC p, gamma'nin):"
    for c in exog:
        g = r.params[f"{c}_L1"]; line += f"\n    {c:12s} {-g/pi:+8.3f}  (p={P[f'{c}_L1']:.3f}{star(P[f'{c}_L1'])})"
    print(line)
    return F, r

def aic_select(name, data, exog):
    sel = ardl_select_order(data["HPI"], maxlag=1, exog=data[exog], maxorder={c: 1 for c in exog}, ic="aic", trend="c")
    kept = {c: v for c, v in (sel.dl_lags or {}).items()}
    print(f"  AIC secimi ({name}): AR={sel.ar_lags}, DL={kept}  -> dusurulen: {[c for c in exog if c not in kept]}")

vm = make_vars(df.loc["2008":"2023"], True)
vr = make_vars(df.loc["2004":"2023"], False)

print("=" * 72); print("KONTROL: makaledeki ana model (k=3) yeniden uretiliyor"); print("=" * 72)
report("Ana model [CDS,GPR,RER]  (makale: F=11.88, boot p=0.015)", vm, ["ln_CDS", "GPR", "ln_REUSDTRY"])

print("\n" + "=" * 72); print("TEST 1 — SONRASI: 2008-2023, k=4"); print("=" * 72)
report("1a  [CDS,GPR,RER,IRON]  (makale eski model: F=6.21, boot p=0.114)", vm, ["ln_CDS", "GPR", "ln_REUSDTRY", "ln_IRON"])
report("1b  [CDS,GPR,RER,SAC]", vm, ["ln_CDS", "GPR", "ln_REUSDTRY", "ln_SAC"])
aic_select("IRON", vm, ["ln_CDS", "GPR", "ln_REUSDTRY", "ln_IRON"])
aic_select("SAC", vm, ["ln_CDS", "GPR", "ln_REUSDTRY", "ln_SAC"])

print("\n" + "=" * 72); print("TEST 3 — TUM SERI: 2004-2023, CDS'siz"); print("=" * 72)
report("3o  [GPR,RER] (makale robust, referans)", vr, ["GPR", "ln_REUSDTRY"])
report("3a  [GPR,RER,IRON]", vr, ["GPR", "ln_REUSDTRY", "ln_IRON"])
report("3b  [GPR,RER,SAC]", vr, ["GPR", "ln_REUSDTRY", "ln_SAC"])
aic_select("IRON", vr, ["GPR", "ln_REUSDTRY", "ln_IRON"])
aic_select("SAC", vr, ["GPR", "ln_REUSDTRY", "ln_SAC"])

print("\n" + "=" * 72); print("TEST 2 — ONCESI/SONRASI: 2004-2023, kirilma kuklasi + SAC_L1 x D"); print("=" * 72)
print("Asimptotik PSS degerleri kukla icerince tam gecerli degil; F yalniz bilgi icin.")
exog = ["GPR", "ln_REUSDTRY", "ln_SAC"]
for b in [2008, 2009, 2010]:
    D = pd.DataFrame({"D": (vr.index.year >= b).astype(float)}, index=vr.index)
    inter = pd.DataFrame({"SACxD_L1": (vr["ln_SAC"] * D["D"]).shift(1)}, index=vr.index)
    F, r, pi, _ = pesaran_bounds_f(vr["HPI"], exog, vr, det=D, extra_lev=inter)
    se, p = hac(r); P = dict(zip(r.params.index, p))
    g, dlt = r.params["ln_SAC_L1"], r.params["SACxD_L1"]
    # sonrasi gamma+delta icin HAC p (dogrusal kombinasyon)
    V = cov_hac(r); idx = list(r.params.index); w = np.zeros(len(idx)); w[idx.index("ln_SAC_L1")] = 1; w[idx.index("SACxD_L1")] = 1
    sp = 2 * t_dist.sf(abs((g + dlt) / np.sqrt(w @ V @ w)), df=r.df_resid)
    pre = (vr.index.year < b).sum()
    print(f"\nKirilma {b}  (oncesi {pre} yil, sonrasi {len(vr)-pre} yil)  n_ecm={int(r.nobs)} df={int(r.df_resid)}  F={F:.2f}  pi={pi:+.3f} (p={P['HPI']:.3f})")
    print(f"  SAC uzun donem ONCESI  theta={-g/pi:+.3f}  (p={P['ln_SAC_L1']:.3f}{star(P['ln_SAC_L1'])})")
    print(f"  SAC uzun donem SONRASI theta={-(g+dlt)/pi:+.3f}  (p={sp:.3f}{star(sp)})")
    print(f"  Fark (delta=0 testi)   p={P['SACxD_L1']:.3f}{star(P['SACxD_L1'])}   kukla D p={P['D']:.3f}")
    print(f"  GPR theta={-r.params['GPR_L1']/pi:+.4f} (p={P['GPR_L1']:.3f})  RER theta={-r.params['ln_REUSDTRY_L1']/pi:+.3f} (p={P['ln_REUSDTRY_L1']:.3f})")
