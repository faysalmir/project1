import sys, warnings; warnings.filterwarnings('ignore'); from didlib import *
nev=['ECU','GEO','IRQ','MNG','ZMB']
print('cohort counts',gA.value_counts().sort_index().to_dict())
prim=p.groupby('iso3').fps_primary_year.first()
print('primary 2018-25',prim.between(2018,2025).sum(),'2020-23',prim.between(2020,2023).sum(),'dated',prim.notna().sum())
sw=gA[(gA>2005)&(gA<=2025)]; print('switchers in window',len(sw), 'switch 2020-22',sw.between(2020,2022).sum())
conf=p.groupby('iso3').fps_date_confidence.first(); print(conf.value_counts().to_dict()); print('missing month',p.groupby('iso3').fps_primary_month.first().isna().sum(), [c for c in sw.index if p[p.iso3==c].fps_primary_month.isna().all()])
# coding agreement
m=cw.join(gA.rename('gA'))
for k in ['first','broad','narrow','bank']:
    x=m[f'master_{k}_cohort']; b=x.notna()&(m.gA>0); print(k,'master cohorts',x.notna().sum(),'both',b.sum(),'agree',(x[b]==m.gA[b]).sum(),'|diff|<=1',((x[b]-m.gA[b]).abs()<=1).sum(),'>=3',((x[b]-m.gA[b]).abs()>=3).sum())
fy=m.master_first_year; my=m.claude_primary_year
print('earlier FPS >=2y before panel primary per master:',[(c,int(fy[c]),int(my[c])) for c in m.index if fy[c]<=my[c]-2])
print('never coded 0 w/ master first year:',m.loc[nev,['master_first_year','master_modern_year','master_control_status']])
# comparison availability per year by outcome
E=mat('embig_spread_bp'); L=mat('lcy_yield_spread_vs_ust_bp')
for n,M in [('rating',R),('embig',E),('lcy',L)]:
    rows=[]
    for t in range(2010,2026):
        ob=M[t].notna(); un=(gA==0)|(gA>t); u=[c for c in M.index if ob[c] and un[c]]
        rows.append((t,len(u),len([c for c in u if c in nev]), ','.join(u) if len(u)<=9 else ''))
    print(n); print(pd.DataFrame(rows,columns=['t','untreated','of_which_coded0','who']).to_string())
# treated countries per outcome w/ >=2 pre and >=2 post
for n,M in [('rating',R),('embig',E),('lcy',L)]:
    for k in (2,3):
        ok=[c for c in M.index if gA[c]>2005 and M.loc[c,[y for y in M.columns if y<gA[c]]].notna().sum()>=k and M.loc[c,[y for y in M.columns if y>=gA[c]]].notna().sum()>=k]
        print(n,k,len(ok),ok if len(ok)<15 else '')
# rating variance
d=R.diff(axis=1); d=d.values[~np.isnan(d.values)]; print('zero changes share',(abs(d)<1e-9).mean(), 'sd',d.std(), 'n',len(d))
D=R.diff(axis=1).stack(); t=D.abs().sort_values(ascending=False).head(15); print(D[t.index])
v=(D**2).groupby(level=0).sum().sort_values(ascending=False); print('share of sum sq changes top5',(v/v.sum()).head(8).round(3).to_dict())
print('missing rating',R.isna().sum(axis=1)[lambda s:s>0].to_dict())
# common factor in spreads monthly
s=pd.read_csv(P+'sovereign_spreads_monthly.csv'); s['d']=s.year*12+s.month
W=np.log(s[s.year<=2025].pivot(index='d',columns='iso3',values='embig_spread_bp').dropna(axis=1,how='all'))
def pc(X): 
    X=X.dropna(); Z=(X-X.mean())/X.std(); w=np.linalg.eigvalsh(np.corrcoef(Z.T.values)); return len(X),w[::-1]/w.sum()
print('PC embig levels ex CHL',pc(W.drop(columns='CHL'))); print('PC monthly dlog',pc(W.drop(columns='CHL').diff()))
print('corr dlog\n',W.diff().corr().round(2))
