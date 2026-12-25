"""
T11 — GPR tek-vintage testi (ON KAYIT, 15 Kasim 2026, kosmadan once yazildi)

Hipotez (H3): Makalenin ana sonucu (HPI ~ CDS, GPR, RER; 2008-2023) GPR serisinin
  surumune bagli degildir: GPR, guncel tek surumden (GPRC_TUR, data_gpr_export.xls,
  aylik -> yillik ortalama) alindiginda da GPR'in uzun donem katsayisi negatif ve anlamlidir.
Tek birincil test: ana model, 2008-2023, k=3, ayni yontem (Case III, HAC, 2000 bootstrap),
  GPR = guncel GPRC_TUR yillik ortalamasi. Sabit bir carpanla (2008-2021 ortalamasi makale
  serisine esitlenerek) olceklenir; carpan p-degerlerini etkilemez.
Karar kurali: theta_GPR < 0, HAC p < 0.05 VE bootstrap sinir testi p < 0.05  -> H3 desteklenir.
Ikincil (raporlanir, karar vermez): (a) iki surumun 2003-2021 korelasyonu (duzey, fark);
  (b) CDS'siz 2004-2023 modeli ayni seriyle; (c) diger katsayilar.
Tum sonuclar raporlanir; sonuca bakip pencere/degisken degistirilmez.
"""
import warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd

src = open("code/sac_saglamlik.py").read().split('vm = make_vars(df.loc["2008":"2023"], True)')[0]
ns = {}; exec(src, ns)
df, pes, hac, star, boot = ns["df"], ns["pesaran_bounds_f"], ns["hac"], ns["star"], ns["bootstrap_bounds"]

new = pd.read_csv("data/gpr_current_release_annual.csv", index_col="year")["GPRC_TUR_current_release_annual_mean"]  # Caldara-Iacoviello data_gpr_export.xls, GPRC_TUR monthly -> annual mean
old = df["GPR_Turkey"]
k = old.loc["2008":"2021"].mean() / new.loc[2008:2021].mean()
df["GPR_new"] = new.reindex(df.index.year).values * k

o, n = old.loc["2003":"2021"], df["GPR_new"].loc["2003":"2021"]
print(f"(a) iki surum 2003-2021: duzey r={np.corrcoef(o, n)[0,1]:.3f}  yillik fark r={np.corrcoef(o.diff().dropna(), n.diff().dropna())[0,1]:.3f}")
o, n = old.loc["2008":"2021"], df["GPR_new"].loc["2008":"2021"]
print(f"    2008-2021: duzey r={np.corrcoef(o, n)[0,1]:.3f}  yillik fark r={np.corrcoef(o.diff().dropna(), n.diff().dropna())[0,1]:.3f}")
print(pd.DataFrame({"makale": old, "guncel_olcekli": df["GPR_new"]}).loc["2008":"2023"].round(1).T.to_string())


def mk(lo, hi, col, cds):
    d = df.loc[str(lo):str(hi)]; out = pd.DataFrame(index=d.index)
    out["HPI"] = ns["build_hpi"](d)
    if cds: out["ln_CDS"] = np.log(d.CDS_Turkey_5Y_bps)
    out["GPR"] = d[col]; out["ln_REUSDTRY"] = np.log(d.REUSDTRY)
    return out.dropna()


def run(name, lo, hi, col, cds):
    X = (["ln_CDS"] if cds else []) + ["GPR", "ln_REUSDTRY"]
    v = mk(lo, hi, col, cds); F, r, pi, _ = pes(v["HPI"], X, v); se, p = hac(r); P = dict(zip(r.params.index, p))
    Fs = boot(v, X); bp = (Fs >= F).mean()
    print(f"\n{name}: n={len(v)} F={F:.2f} boot p={bp:.3f} pi={pi:+.3f}")
    for c in X: print(f"   theta {c:12s} {-r.params[c+'_L1']/pi:+.4f} (p={P[c+'_L1']:.3f}{star(P[c+'_L1'])})")
    return -r.params["GPR_L1"] / pi, P["GPR_L1"], bp


run("Referans: makale serisi, 2008-2023", 2008, 2023, "GPR_Turkey", True)
th, p, bp = run("BIRINCIL: guncel tek surum, 2008-2023", 2008, 2023, "GPR_new", True)
print(f"\nKARAR: H3 {'DESTEKLENDI' if (th < 0 and p < .05 and bp < .05) else 'DESTEKLENMEDI'}  (theta={th:+.4f}, p={p:.3f}, bounds boot p={bp:.3f})")
run("(b) referans: makale serisi, 2004-2023 CDS'siz", 2004, 2023, "GPR_Turkey", False)
run("(b) guncel tek surum, 2004-2023 CDS'siz", 2004, 2023, "GPR_new", False)
