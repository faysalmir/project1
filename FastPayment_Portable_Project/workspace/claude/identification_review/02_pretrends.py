import sys, warnings; warnings.filterwarnings('ignore'); from didlib import *
rng=np.random.default_rng(1); A=R.values; yrs=list(R.columns); iso=R.index
gm=lambda k: cw[f'master_{k}_cohort'].reindex(iso)
specs={'panel(gvar_cs)':gA.reindex(iso).values,
 'panel, no coded-0':gA.reindex(iso).replace(0,np.nan).values,
 'panel, high-conf dates':gA.reindex(iso).where(p.groupby('iso3').fps_date_confidence.first().reindex(iso).eq('high')|gA.reindex(iso).eq(0)).values,
 **{'master '+k:gm(k).values for k in['first','broad','narrow','bank']}}
es=[-6,-5,-4,-3,-2]; B=400
for n,gv in specs.items():
    gv=gv.astype(float); k=~np.isnan(gv); a=A[k]; g=gv[k]; i2=np.array(iso)[k]
    pt,nt=fcs(a,yrs,g,es)
    bs=np.array([fcs(a,yrs,g,es,w=np.bincount(rng.integers(0,len(g),len(g)),minlength=len(g)).astype(float))[0] for _ in range(B)])
    se=np.nanstd(bs,axis=0)
    # permutation of cohort labels across countries
    perm=np.array([fcs(a,yrs,rng.permutation(g),es)[0] for _ in range(B)])
    sd=np.nanstd(perm,axis=0); st=np.nanmax(abs(pt/sd)); pj=np.mean(np.nanmax(abs(perm/sd),axis=1)>=st)
    # slope of pre-path (through 0 at e=-1)
    x=np.array(es)+1; sl=lambda v:np.nansum(v*x)/np.sum(x[~np.isnan(v)]**2)
    s0=sl(pt); ps=np.mean(np.abs([sl(v) for v in perm])>=abs(s0)); sbs=np.std([sl(v) for v in bs])
    print(n,'N',len(g),'\n  pre',pt.round(2),'\n  se ',se.round(2),'n_tr',nt,'perm joint p',round(pj,3),'slope/yr',round(s0,3),'se',round(sbs,3),'perm p',round(ps,3))
    if n in('panel(gvar_cs)','master broad'):
        lo={c:sl(fcs(np.delete(a,j,0),yrs,np.delete(g,j),es)[0]) for j,c in enumerate(i2)}
        lo=pd.Series(lo).sort_values(); print('  LOO slope range',lo.head(2).round(3).to_dict(),lo.tail(2).round(3).to_dict())
