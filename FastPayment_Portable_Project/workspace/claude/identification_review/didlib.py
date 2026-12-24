"""Shared code for the identification review. Reads project files; writes nothing."""
import pandas as pd, numpy as np
import os
P=os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))+'/'
p=pd.read_stata(P+'fps_sovereign_panel.dta')
p['year']=p.year.astype(int)
cw=pd.read_csv(P+'harmonization_audit_20261219/treatment_crosswalk.csv').set_index('iso3')
Y='sov_rating_index_1_21'
gA=p.groupby('iso3').gvar_cs.first().astype(float)          # panel coding (0=never)
def mat(v,d=p): return d.pivot(index='iso3',columns='year',values=v)
R=mat(Y)
def cs(Ym,g,ctrl_ok=None,emin=-6,emax=0,base='uni',mincontrols=1,anticip=0):
    """Callaway-Sant'Anna unadjusted 2x2s, not-yet-treated controls.
    base='uni': long differences vs g-1-anticip. returns list of (g,t,e,att,n1,n0)"""
    out=[];yrs=list(Ym.columns);A=Ym.values;idx=Ym.index;gv=g.reindex(idx).values
    for G in sorted(set(gv[~np.isnan(gv)])):
        if G==0 or G not in yrs or (G-1-anticip) not in yrs: continue
        b=G-1-anticip; ib=yrs.index(int(b))
        for t in yrs:
            e=t-G
            if t==b or e<emin or e>emax: continue
            it=yrs.index(t)
            d=A[:,it]-A[:,ib]
            tr=(gv==G)&~np.isnan(d)
            c=((gv==0)|(gv>max(t,b)+anticip))&(gv!=G)&~np.isnan(d)&~np.isnan(gv)
            if ctrl_ok is not None: c&=np.isin(idx,ctrl_ok)
            if tr.sum()and c.sum()>=mincontrols: out.append((G,t,e,d[tr].mean()-d[c].mean(),tr.sum(),c.sum()))
    return pd.DataFrame(out,columns=['g','t','e','att','n1','n0'])
def agg(o): return o.groupby('e').apply(lambda x:np.average(x.att,weights=x.n1),include_groups=False)
def fcs(A,yrs,gv,es,bshift=1,w=None,nevermask=None,minc=2):
    """returns dict e-> weighted att, for list es. A (n,T); gv float w/ nan=drop, 0=never. w: bootstrap multiplicities"""
    n=len(gv); w=np.ones(n) if w is None else w
    num=dict.fromkeys(es,0.);den=dict.fromkeys(es,0.)
    y0=yrs[0];T=len(yrs);ob=~np.isnan(A)
    ctrl0=(gv==0) if nevermask is None else nevermask
    for G in np.unique(gv[(gv>0)]):
        b=int(G)-bshift-y0
        if b<0 or b>=T: continue
        tr0=gv==G
        for e in es:
            t=int(G)+e-y0
            if t<0 or t>=T or t==b: continue
            o=ob[:,t]&ob[:,b]
            tr=tr0&o; c=(ctrl0|(gv>max(t,b)+y0))&o&~tr0
            wt=w[tr].sum(); wc=w[c]
            if wt==0 or (wc>0).sum()<minc: continue
            d=A[:,t]-A[:,b]
            att=np.average(d[tr],weights=w[tr]) if wt>0 else 0
            att-=np.average(d[c],weights=wc)
            num[e]+=wt*att;den[e]+=wt
    return np.array([num[e]/den[e] if den[e]>0 else np.nan for e in es]),np.array([den[e] for e in es])
