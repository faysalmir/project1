"""Rough planning power: MDE on log EMBIG if data for more countries were obtained.
Simulates country AR(1) residuals calibrated to the EMBIG series in hand. No real effect is estimated."""
from didlib import *
rng=np.random.default_rng(7)
E=np.log(mat('embig_spread_bp')).drop(index='CHL').dropna(how='all').dropna(axis=1); U=E.sub(E.mean(axis=1),axis=0).sub(E.mean(axis=0),axis=1)+E.values.mean()
x=U.values[:,:-1].ravel();y=U.values[:,1:].ravel(); rho=min((x*y).sum()/(x*x).sum()+0.15,.95)  # +0.15: rough small-T correction
sd_all=(U.values[:,1:]-rho*U.values[:,:-1]).std()*np.sqrt(6/5); k=~np.isin(U.index,['ARG','ECU']); sd_calm=(U.values[k,1:]-rho*U.values[k,:-1]).std()*np.sqrt(6/5)
print('rho %.2f innov sd all %.2f, without ARG and ECU %.2f'%(rho,sd_all,sd_calm)); yrs=list(range(2005,2026))
sw=gA[(gA>2005)&(gA<=2025)].index; ctrl=gA[(gA>2025)|(gA==0)].index
def mde(nt,nc,sd,B=400):
    o=[]
    for _ in range(B):
        ids=list(rng.choice(sw,nt,replace=False))+list(rng.choice(ctrl,nc,replace=False)); n=len(ids)
        A=np.zeros((n,21)); A[:,0]=rng.normal(0,sd/np.sqrt(1-rho**2),n)
        for t in range(1,21): A[:,t]=rho*A[:,t-1]+rng.normal(0,sd,n)
        a,w=fcs(A,yrs,gA[ids].values,[0,1,2,3,4,5]); o.append(np.nansum(a*w)/w.sum())
    m=2.8*np.std(o); return '%.2f log = -%.0f%%/+%.0f%%'%(m,100*(1-np.exp(-m)),100*(np.exp(m)-1))
for nt,nc in [(10,2),(15,3),(20,4),(25,2),(25,5),(30,5),(36,7)]: print(nt,'treated',nc,'late/never | volatile',mde(nt,nc,sd_all),'| calm',mde(nt,nc,sd_calm))
