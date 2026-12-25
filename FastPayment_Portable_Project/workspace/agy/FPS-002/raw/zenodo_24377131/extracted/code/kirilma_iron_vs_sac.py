"""T4 tasarimi aynen, demir cevheri ve sac yan yana (2004-2023, kirilma kuklasi + girdi x kukla)."""
import warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
from statsmodels.stats.sandwich_covariance import cov_hac
from scipy.stats import t as t_dist
src = open("code/sac_saglamlik.py").read().split('vm = make_vars(df.loc["2008":"2023"], True)')[0]
ns = {}; exec(src, ns); pes, hac, star = ns["pesaran_bounds_f"], ns["hac"], ns["star"]
vr = ns["make_vars"](ns["df"].loc["2004":"2023"], False)
for inp in ["ln_IRON", "ln_SAC"]:
    exog = ["GPR", "ln_REUSDTRY", inp]
    for b in [2008, 2009, 2010]:
        D = pd.DataFrame({"D": (vr.index.year >= b).astype(float)}, index=vr.index)
        I = pd.DataFrame({"IxD_L1": (vr[inp] * D["D"]).shift(1)}, index=vr.index)
        F, r, pi, _ = pes(vr["HPI"], exog, vr, det=D, extra_lev=I); se, p = hac(r); P = dict(zip(r.params.index, p))
        g, dl = r.params[f"{inp}_L1"], r.params["IxD_L1"]; V = cov_hac(r); ix = list(r.params.index)
        w = np.zeros(len(ix)); w[ix.index(f"{inp}_L1")] = 1; w[ix.index("IxD_L1")] = 1
        sp = 2 * t_dist.sf(abs((g + dl) / np.sqrt(w @ V @ w)), df=r.df_resid)
        print(f"{inp:8s} kirilma {b}: oncesi θ={-g/pi:+.2f} (p={P[f'{inp}_L1']:.2f})  sonrasi θ={-(g+dl)/pi:+.2f} (p={sp:.2f})  fark p={P['IxD_L1']:.3f}  kukla p={P['D']:.3f}")
