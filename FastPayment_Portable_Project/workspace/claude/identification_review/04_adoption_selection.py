import sys, warnings; warnings.filterwarnings('ignore'); from didlib import *
d=p.sort_values(['iso3','year']).copy(); d['lgdp']=np.log(d.gdppc_const); d['lpop']=np.log(d.population)
gp=d.groupby('iso3'); V=['lgdp','lpop','wgi_gov_eff','wgi_reg_quality','private_credit_gdp','internet_users_pct','gg_debt_gdp','gg_primary_bal_gdp','inflation_weo',Y]
for v in V: d['L_'+v]=gp[v].shift(1)
d['L_drat3']=gp[Y].shift(1)-gp[Y].shift(4); d['L_ddebt3']=gp['gg_debt_gdp'].shift(1)-gp['gg_debt_gdp'].shift(4); V+=['drat3','ddebt3']
print('Discrete-time hazard: LPM of adoption on lagged var (std), year FE, cluster by country; at-risk yrs 2008-2025')
def haz(gser,tag):
    e=d.merge(gser.rename('G'),left_on='iso3',right_index=True); e=e[(e.year>=2008)&((e.G==0)|(e.year<=e.G))&e.G.notna()]; e['A']=(e.year==e.G).astype(float); print(tag,'events',int(e.A.sum()),'risk',len(e),'base',e.A.mean().round(3))
    for v in V:
        q=e.dropna(subset=['L_'+v]); q=q[q.groupby('year').A.transform('count')>2]; x=q['L_'+v]; x=(x-x.mean())/x.std(); x=x-x.groupby(q.year).transform('mean'); a=q.A-q.A.groupby(q.year).transform('mean')
        b=(x*a).sum()/(x**2).sum(); u=(x*(a-b*x)).groupby(q.iso3).sum(); G=len(u); se=np.sqrt(G/(G-1)*(u**2).sum())/(x**2).sum(); print('  %-20s b=%+.3f se=%.3f t=%+.2f n=%d'%(v,b,se,b/se,len(q)))
haz(gA,'panel'); haz(cw.master_broad_cohort,'master broad')
b=d[d.year.between(2012,2014)].groupby('iso3')[['lgdp','wgi_gov_eff','private_credit_gdp','internet_users_pct','gg_debt_gdp',Y]].mean(); g=gA.reindex(b.index)
sw=(g>=2015)&(g<=2025); nv=g==0; o=pd.DataFrame({'switch 2015-25 (n=%d)'%sw.sum():b[sw].mean(),'coded never (n=%d)'%nv.sum():b[nv].mean(),'sd':b.std()}); o['std diff']=(o.iloc[:,0]-o.iloc[:,1])/o.sd; print(o.round(2).to_string())
print('raw mean 2015->2025 rating change: coded-0',(R[2025]-R[2015])[gA==0].round(2).to_dict())
