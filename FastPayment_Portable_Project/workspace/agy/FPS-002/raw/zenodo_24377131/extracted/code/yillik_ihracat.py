import warnings; warnings.filterwarnings("ignore")
import importlib.util, sys, numpy as np, pandas as pd
spec = importlib.util.spec_from_file_location("s", "code/sac_saglamlik.py")
src = open("code/sac_saglamlik.py").read().split('vm = make_vars(df.loc["2008":"2023"], True)')[0]
ns = {}; exec(src, ns)
df, pes, hac, star, boot = ns["df"], ns["pesaran_bounds_f"], ns["hac"], ns["star"], ns["bootstrap_bounds"]
def mk(lo, hi, dep):
    d = df.loc[lo:hi]; o = pd.DataFrame(index=d.index)
    if dep == "HPI": o["HPI"] = ns["build_hpi"](d)
    elif dep == "EXP": o["HPI"] = np.log(d.real_export_USD)
    else: o["HPI"] = np.log(d.DWT_production)
    o["ln_CDS"] = np.log(d.CDS_Turkey_5Y_bps); o["GPR"] = d.GPR_Turkey; o["ln_REUSDTRY"] = np.log(d.REUSDTRY)
    return o.dropna()
X = ["ln_CDS", "GPR", "ln_REUSDTRY"]
for dep in ["HPI", "EXP", "DWT"]:
    v = mk("2008", "2023", dep); F, r, pi, _ = pes(v["HPI"], X, v); se, p = hac(r); P = dict(zip(r.params.index, p))
    Fs = boot(v, X); print(f"\nYillik 2008-2023, bagimli={dep}: F={F:.2f} boot p={(Fs>=F).mean():.3f} pi={pi:+.3f}")
    for c in X: print(f"   theta {c:12s} {-r.params[c+'_L1']/pi:+.4f} (p={P[c+'_L1']:.3f}{star(P[c+'_L1'])})")
