import sys, warnings; warnings.filterwarnings('ignore'); from didlib import *
rng=np.random.default_rng(5); yrs=list(R.columns); post=[0,1,2,3,4,5]
def att(A,g,w=None,minc=2):
    a,n=fcs(A,yrs,g,post,w=w,minc=minc); return np.nansum(a*n)/n.sum() if n.sum() else np.nan
def size(A,g,P,B,minc):
    r=[];n=len(g)
    for _ in range(P):
        q=rng.permutation(g); x=att(A,q,minc=minc)
        b=[att(A,q,np.bincount(rng.integers(0,n,n),minlength=n).astype(float),minc) for _ in range(B)]
        r.append(abs(x)>1.96*np.nanstd(b))
    return np.mean(r)
g=gA.reindex(R.index).values
if sys.argv[1]=='r': print('rating bootstrap-t size',size(R.values,g,200,60,2))
if sys.argv[1]=='l':
    L=mat('lcy_yield_spread_vs_ust_bp').dropna(how='all'); L=L[(L.notna().sum(axis=1)>=8)&~L.index.isin(['MEX','KOR'])]; print('LCY size',size(L.values,gA.reindex(L.index).values,200,60,1))
    E=np.log(mat('embig_spread_bp').loc[['ARG','BRA','COL','ECU','PER']]); print('EMBIG size',size(E.values,gA.reindex(E.index).values,200,60,1))
if sys.argv[1]=='h':
    ge=p[p.year.between(2005,2010)].groupby('iso3').wgi_gov_eff.mean().reindex(R.index); hi=(ge>ge.median()).values; o=[]
    for _ in range(600):
        q=rng.permutation(g); 
        h=np.where((q>0)&~hi,np.nan,q); l=np.where((q>0)&hi,np.nan,q)
        c0=lambda z:att(R.values[~np.isnan(z)],z[~np.isnan(z)])
        o.append(c0(h)-c0(l))
    o=np.array(o); print('hi-lo diff placebo mean %.2f sd %.3f MDE80 %.2f'%(np.nanmean(o),np.nanstd(o),2.8*np.nanstd(o)))
    # share of 'coded 0' among controls-weight
