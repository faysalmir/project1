"""Independent structural checks of generated master CSVs."""
from pathlib import Path
import argparse
import pandas as pd
p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=Path('.'));q=p.parse_args().output
f=pd.read_csv(q/'fps_master_country_status.csv');e=pd.read_csv(q/'fps_master_evidence.csv');a=pd.read_csv(q/'fps_eligibility_audit.csv');l=pd.read_csv(q/'fps_evidence_links.csv');t=pd.read_csv(q/'fps_candidate_treatment_panel.csv');s=pd.read_csv(q/'fps_comparison_support.csv')
assert f.iso3.nunique()==len(f)==45 and e.evidence_id.nunique()==len(e)==273
assert len(a)==90 and not a.duplicated(['iso3','event_role']).any()
assert l.merge(e[['evidence_id','iso3']],on=['evidence_id','iso3'],how='left',indicator=True)._merge.eq('both').all()
assert len(t)==45*4*(312+26) and not t.duplicated(['iso3','specification','frequency','period']).any()
assert t.loc[t.state.eq('unresolved'),'treatment_candidate'].isna().all()
assert t.loc[t.state.eq('launch_or_anticipation_excluded'),'treatment_candidate'].isna().all()
assert t.loc[t.comparison_candidate.eq(1),'treatment_candidate'].eq(0).all()
assert t.comparison_verified.eq(0).all() and f.final_estimation_approved.eq(0).all()
for role,n in [('first',6),('modern',7)]:
    eligible=f[f[f'{role}_gate_annual'].eq(1)]
    assert eligible[[f'{role}_E{i}' for i in range(1,n+1)]].eq(1).all().all()
    assert (eligible[f'{role}_cohort_year']==eligible[f'{role}_year']+1).all()
for spec in ['broad','narrow','bank']:
    assert (f[f'{spec}_include_monthly_candidate']<=f.broad_include_monthly_candidate).all()
    assert f.loc[f[f'{spec}_include_monthly_candidate'].eq(0),f'{spec}_cohort_month'].isna().all()
counts=t.groupby(['specification','frequency','period']).agg(candidate_treated=('treatment_candidate',lambda x:x.eq(1).sum()),potential_later_event_controls=('comparison_candidate','sum')).reset_index()
z=counts.merge(s,on=['specification','frequency','period'],validate='one_to_one',suffixes=('_calc','_report'))
for c in ['candidate_treated','potential_later_event_controls']: assert z[f'{c}_calc'].eq(z[f'{c}_report']).all()
print('PASS: master key, evidence integrity, eligibility, missingness, panel grain and independently recomputed support counts.')
