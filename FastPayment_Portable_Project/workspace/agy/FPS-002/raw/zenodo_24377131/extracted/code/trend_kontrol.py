"""KESIF (on kayitli DEGIL): Makalenin kur/GPR bulgusu ortak trendden mi geliyor?
(a) serilerin zamanla korelasyonu, (b) trendden arindirilmis korelasyon,
(c) makale modeli + dogrusal trend (PSS Case V benzeri: trend iki modelde de deterministik)."""
import warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
src = open("code/sac_saglamlik.py").read().split('vm = make_vars(df.loc["2008":"2023"], True)')[0]
ns = {}; exec(src, ns); df, pes, hac, star = ns["df"], ns["pesaran_bounds_f"], ns["hac"], ns["star"]
d = df.loc["2008":"2023"].copy(); t = np.arange(len(d))
S = pd.DataFrame({"ln_DWT": np.log(d.DWT_production.values), "ln_EXP": np.log(d.real_export_USD.values),
                  "HPI": ns["build_hpi"](d).values, "ln_RER": np.log(d.REUSDTRY.values),
                  "ln_CDS": np.log(d.CDS_Turkey_5Y_bps.values), "GPR": d.GPR_Turkey.values}, index=d.index)
print("(a) zamanla korelasyon, 2008-2023:"); print(S.corrwith(pd.Series(t, index=S.index)).round(3).to_string())
det = S.apply(lambda c: c - np.polyval(np.polyfit(t, c, 1), t))
print("\n(b) korelasyonlar  [ham | trendden arindirilmis]:")
for a in ["ln_DWT", "ln_EXP", "HPI"]:
    for b in ["ln_RER", "GPR", "ln_CDS"]:
        print(f"   {a:7s}~{b:7s}  {S[a].corr(S[b]):+.2f} | {det[a].corr(det[b]):+.2f}")
print("\n(c) makale modeli + dogrusal trend:")
v = S[["HPI", "ln_CDS", "GPR"]].copy(); v["ln_REUSDTRY"] = S.ln_RER
TR = pd.DataFrame({"trend": t.astype(float)}, index=v.index)
X = ["ln_CDS", "GPR", "ln_REUSDTRY"]
for lab, det_ in [("trendsiz (makale)", None), ("trendli", TR)]:
    F, r, pi, _ = pes(v["HPI"], X, v, det=det_); se, p = hac(r); P = dict(zip(r.params.index, p))
    print(f"   {lab:18s} F={F:.2f} df={int(r.df_resid)} pi={pi:+.3f} | " +
          "  ".join(f"{c} {-r.params[c+'_L1']/pi:+.3f}(p={P[c+'_L1']:.3f}{star(P[c+'_L1'])})" for c in X) +
          (f" | trend p={P['trend']:.3f}" if det_ is not None else ""))
