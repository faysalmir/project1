import sys, warnings; warnings.filterwarnings('ignore'); from didlib import *
from itertools import permutations
rng=np.random.default_rng(2); yrs=list(R.columns)
post=[0,1,2,3,4,5]
def placebo(A,g,B,minc=2):
    out=[]
    for _ in range(B):
        a,n=fcs(A,yrs,rng.permutation(g),post,minc=minc); out.append(np.nansum(a*n)/n.sum())
    return np.array(out)
def rep(n,x,exp=False):
    s=x.std(); q=np.quantile(abs(x-x.mean()),.95); m=2.8*s
    print(n,'placebo mean %.3f sd %.3f 95%%|.| %.3f  MDE80 %.3f'%(x.mean(),s,q,m), '=> %+.0f%% / %+.0f%%'%(100*(np.exp(m)-1),100*(np.exp(-m)-1)) if exp else '')
g=gA.reindex(R.index).values
rep('rating panel coding e0-5',placebo(R.values,g,1000))
b=cw.master_broad_cohort.reindex(R.index); k=b.notna().values
rep('rating master broad',placebo(R.values[k],b.values[k],1000))
# excl. sovereign default cases
ex=~np.isin(R.index,['ARG','GHA','LKA','ZMB','ECU'])
rep('rating excl 5 defaulters',placebo(R.values[ex],g[ex],1000))
# log EMBIG annual, exact enumeration: 5 countries ex MEX,CHL (already treated)
E=mat('embig_spread_bp').loc[['ARG','BRA','COL','ECU','PER']]; ge=gA.reindex(E.index).values
al=sorted(set(permutations(ge))); x=[]
for q in al:
    a,n=fcs(np.log(E.values),yrs,np.array(q),post,minc=1); x.append(np.nansum(a*n)/n.sum())
x=np.array(x); print('n distinct assignments',len(al),'min two-sided p',1/len(al)); rep('log EMBIG',x,True); print(np.sort(x).round(2))
L=mat('lcy_yield_spread_vs_ust_bp').dropna(how='all'); L=L[(L.notna().sum(axis=1)>=8)&~L.index.isin(['MEX','KOR'])]; gl=gA.reindex(L.index).values
print(list(L.index),gl); rep('LCY gap bp',placebo(L.values,gl,1000,1))
# support by event time under panel coding
for nm,M in [('rating',R),('embig',mat('embig_spread_bp')),('lcy',mat('lcy_yield_spread_vs_ust_bp'))]:
    o=cs(M,gA,emin=-6,emax=10); t=o.groupby('e').agg(ncountry=('n1','sum'),medctrl=('n0','median'),minctrl=('n0','min')); print(nm,'\n',t.T.to_string())
# TWFE weights (dCDH) rating sample
d=p[p[Y].notna()].copy(); d['D']=((d.gvar_cs>0)&(d.year>=d.gvar_cs)).astype(float)
X=pd.concat([pd.get_dummies(d.iso3),pd.get_dummies(d.year).iloc[:,1:]],axis=1).astype(float).values
r=d.D.values-X@np.linalg.lstsq(X,d.D.values,rcond=None)[0]; w=r*d.D.values; w=w[d.D.values==1]/w.sum(); print('TWFE treated cells',len(w),'neg share cells',(w<0).mean().round(3),'sum neg',w[w<0].sum().round(3))
