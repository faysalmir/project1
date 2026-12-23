"""Rebuild the FastPayment harmonization; Python 3 standard library only.
Run: python harmonize.py --root PATH_TO_FASTPAYMENT --out PATH_TO_OUTPUT
No source files modified. No causal estimates.
"""
import argparse,csv,collections as C,hashlib,io,json,math,pathlib,statistics as S,struct,zipfile
P=pathlib.Path
ap=argparse.ArgumentParser();ap.add_argument('--root',type=P,required=True);ap.add_argument('--out',type=P,required=True);a=ap.parse_args();root=a.root;out=a.out;out.mkdir(parents=True,exist_ok=True)
manifest=[]
def record(path,raw,notes=''):
    manifest.append(dict(source=path,sha256=hashlib.sha256(raw).hexdigest(),bytes=len(raw),notes=notes));return raw
def local(path,notes=''):return record(str(path), (root/path).read_bytes(),notes)
def csvbytes(raw):return list(csv.DictReader(io.StringIO(raw.decode('utf-8-sig'))))
def read(path,notes=''):return csvbytes(local(path,notes))
def save(name,rows):
    assert rows,name
    with (out/name).open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def num(x):
    if x in ('',None):return None
    v=float(x);assert math.isfinite(v);return v
def unique(rows,key):
    d={key(r):r for r in rows};assert len(d)==len(rows),'duplicate key';return d
def avg(v):return S.mean(v) if v else None
def key(r):return (r['iso3'],r['period'])
def dtaread(raw):
    def tag(t):
        start=raw.index(b'<'+t+b'>')+len(t)+2;return raw[start:raw.index(b'</'+t+b'>',start)]
    assert tag(b'release')==b'119' and tag(b'byteorder')==b'LSF'
    k=struct.unpack('<I',tag(b'K'))[0];n=struct.unpack('<Q',tag(b'N'))[0];nb=tag(b'varnames')
    names=[nb[i*129:(i+1)*129].split(b'\0')[0].decode() for i in range(k)]
    types=struct.unpack('<'+'H'*k,tag(b'variable_types'));assert all(t<=2045 or t==65526 for t in types)
    fmt='<'+''.join(f'{t}s' if t<=2045 else 'd' for t in types);data=tag(b'data');assert len(data)==n*struct.calcsize(fmt)
    def clean(v):
        if isinstance(v,bytes):
            v=v.split(b'\0')[0]
            try:return v.decode('utf-8')
            except UnicodeDecodeError:return v.decode('cp1252',errors='replace')
        return None if v>=8.98846567431158e307 else v
    return [dict(zip(names,map(clean,r))) for r in struct.iter_unpack(fmt,data)]
base='fps_master_research_package/fps_master_package/'
master=unique(read(base+'fps_master_country_status.csv','Existing provisional treatment register'),lambda r:r['iso3']);countries=sorted(master);assert len(countries)==45
tr=read(base+'fps_candidate_treatment_panel.csv','Existing treatment candidates; retain original flags including unresolved and excluded periods');assert len(tr)==60840
T=unique(tr,lambda r:(r['specification'],r['frequency'],r['iso3'],r['period']));assert all(r['comparison_verified']=='0' for r in tr)
cl=dtaread(local('fps_sovereign_panel.dta','Claude annual candidate; upstream rating/other sources not independently verified'));A=unique(cl,lambda r:(r['iso3'],str(int(r['year']))));assert len(A)==945 and set(r['iso3'] for r in cl)==set(countries)
new=read('sovereign_spreads_monthly.csv','Claude monthly candidate; no series-level source/tenor/aggregation manifest supplied');rawnew=unique(new,lambda r:(r['iso3'],f"{int(r['year']):04d}-{int(r['month']):02d}"));assert all(k[0] in master and 1<=int(k[1][-2:])<=12 for k in rawnew)
coverage=read('spreads_coverage.csv','Claude supplied summary includes 2026');assert len(coverage)==23
zpath='fps_spread_expanded.zip';z=zipfile.ZipFile(root/zpath)
def zread(path,notes=''):
    name='fps_spread_expanded/'+path;return csvbytes(record(zpath+'::'+name,z.read(name),notes))
old=unique(zread('inputs/embi_monthly.csv','Previous BCRP-based transcription; not independently validated'),lambda r:(r['iso3'],r['date'][:7]));zread('inputs/bcrp_sources.csv','Inherited source register');ecoM=unique(zread('outputs/country_month_economics.csv','Prior economic panel, lagged macro covariates'),lambda r:(r['iso3'],r['date'][:7]));ecoA=unique(zread('outputs/country_year_economics.csv','Prior annual economic panel, lagged macro covariates'),lambda r:(r['iso3'],r['year']));assert len(ecoM)==14040 and len(ecoA)==1170
cz='fps_cds_research_package.zip';czip=zipfile.ZipFile(root/cz);cds=csvbytes(record(cz+'::fps_spread_expanded/cds/cds_monthly.csv',czip.read('fps_spread_expanded/cds/cds_monthly.csv'),'Existing separate five-year USD CDS input'));assert not cds
core=['gdp_growth','gdp_pc','inflation','current_account','public_debt'];mo=['embig_prior_bp','embig_claude_bp','local_yield_gap_bp','cds_usd5y_bp'];annual=mo+['rating_claude_1_21'];monthtimes=[f'{y:04d}-{m:02d}' for y in range(2000,2026) for m in range(1,13)];yeartimes=[str(y) for y in range(2000,2026)]
monthly=[];diff=[];group=C.defaultdict(list)
for (c,p),e in sorted(ecoM.items()):
    n=rawnew.get((c,p),{});o=old.get((c,p),{});x=num(o.get('embi_bps'));y=num(n.get('embig_spread_bp'));l=num(n.get('lcy_yield_spread_vs_ust_bp'));yld=num(n.get('gov_bond_yield_lcy'));ust=num(n.get('ust10y'))
    assert x is None or x>=0;assert y is None or y>=0
    if l is not None:assert yld is not None and ust is not None and abs(l-100*(yld-ust))<1e-5
    m=dict(iso3=c,period=p,embig_prior_bp=x,embig_claude_bp=y,local_yield_gap_bp=l,cds_usd5y_bp=None,claude_local_yield_pct=yld,claude_ust10y_pct=ust,claude_vix=num(n.get('vix')),claude_em_composite_bp=num(n.get('embig_em_composite_bp')),**{k:v for k,v in e.items() if k not in ('iso3','date','embi_bps','ln_embi','spread_change')})
    m['core_controls_complete']=int(all(num(e.get(k)) is not None for k in core));monthly.append(m)
    if x is not None or y is not None:diff.append(dict(iso3=c,period=p,prior_bp=x,claude_bp=y,difference_claude_minus_prior_bp=y-x if x is not None and y is not None else None,abs_difference_bp=abs(y-x) if x is not None and y is not None else None,status='overlap' if x is not None and y is not None else 'prior_only' if x is not None else 'claude_only'))
    group[c,p[:4]].append(m)
Y=[];annual_check=[]
for (c,y),e in sorted(ecoA.items()):
    b=A.get((c,y),{});r=dict(iso3=c,period=y,**{k:v for k,v in e.items() if k not in ('iso3','year','embi_bps','embi_months','ln_embi')});r['core_controls_complete']=int(all(num(e.get(k)) is not None for k in core))
    for v in mo:
        obs=[m[v] for m in group[c,y] if m[v] is not None];r[v]=avg(obs) if len(obs)>=9 else None;r[v+'_nmonths']=len(obs);r[v+'_min6']=avg(obs) if len(obs)>=6 else None;r[v+'_min12']=avg(obs) if len(obs)==12 else None
        if v in ('embig_claude_bp','local_yield_gap_bp') and b:
            dta=b.get('embig_spread_bp' if v=='embig_claude_bp' else 'lcy_yield_spread_vs_ust_bp');am=avg(obs);delta=dta-am if dta is not None and am is not None else None
            if delta is not None:assert abs(delta)<1e-5
            annual_check.append(dict(iso3=c,period=y,outcome=v,months=len(obs),claude_dta_annual=dta,mean_all_observed_months=am,annual_min9=r[v],difference=delta))
    rating=b.get('sov_rating_index_1_21');assert rating is None or 1<=rating<=21;r['rating_claude_1_21']=rating;Y.append(r)
# Treatment definitions: never import Claude's 0-filled treatment into analytic panels.
cr=[];macro_map={'gdp_growth':'gdp_growth','gdp_pc':'gdppc_const','inflation':'inflation_wdi','current_account':'ca_gdp_wdi','public_debt':'gg_debt_gdp','fiscal_balance':'gg_balance_gdp'}
for c in countries:
    b=A[c,'2005'];m=master[c];cr.append(dict(iso3=c,claude_primary_system=b['fps_name'],claude_first_year=b['fps_first_year'],claude_primary_year=b['fps_primary_year'],claude_primary_month=b['fps_primary_month'],claude_effective_annual=b['fps_primary_year_eff'],claude_group_time=b['gvar_cs'],claude_confidence=b['fps_date_confidence'],master_first_system=m['first_system'],master_modern_system=m['modern_system'],master_first_year=m['first_year'],master_modern_year=m['modern_year'],master_first_cohort=m['first_cohort_year'],master_broad_cohort=m['broad_cohort_year'],master_narrow_cohort=m['narrow_cohort_year'],master_bank_cohort=m['bank_cohort_year'],master_control_status=m['control_history_status'],master_never_treated_verified=m['never_treated_verified'],unknown_claude_year_zero_group=int(b['fps_primary_year'] is None and b['gvar_cs']==0),broad_effective_year_match=int(num(m['broad_cohort_year'])==b['fps_primary_year_eff']) if num(m['broad_cohort_year']) is not None and b['fps_primary_year_eff'] is not None else None))
macroaudit=[]
for v,cv in macro_map.items():
    pairs=[]
    for r in Y:
        b=A.get((r['iso3'],str(int(r['period'])-1)),{});x=num(r[v]);y=b.get(cv)
        if x is not None and y is not None:pairs.append(abs(x-y))
    macroaudit.append(dict(master_lagged_variable=v,claude_prior_year_variable=cv,paired=len(pairs),median_absolute_difference= S.median(pairs) if pairs else None,max_absolute_difference=max(pairs) if pairs else None,interpretation='Definitions, vintages and units may differ; do not automatically substitute'))
# Separate outcome and treatment data with explicit unique keys. Annual min9 is primary coverage rule inherited from previous pipeline.
save('country_month_harmonized.csv',monthly);save('country_year_harmonized.csv',Y);save('treatment_panel.csv',tr);save('claude_annual_original_decoded.csv',cl);save('embig_reconciliation.csv',diff);save('annual_aggregation_check.csv',annual_check);save('treatment_crosswalk.csv',cr);save('macro_crosswalk_audit.csv',macroaudit);save('source_manifest.csv',manifest)
# Audit observation windows and group-time paired outcomes.
counts=[];windows=[];support=[];summary=[]
for freq,times,rows,outs,minwin in [('monthly',monthtimes,monthly,mo,24),('annual',yeartimes,Y,annual,2)]:
    D=unique(rows,key);assert len(D)==45*len(times)
    for v in outs:
        O={(c,p) for (c,p),r in D.items() if r[v] is not None};OC={k for k in O if D[k]['core_controls_complete']==1}
        for c in countries:
            obs=sorted(p for cc,p in O if cc==c);counts.append(dict(frequency=freq,outcome=v,iso3=c,observed=len(obs),first=obs[0] if obs else None,last=obs[-1] if obs else None,with_core_controls=sum((c,p) in OC for p in times)))
        for spec in ('first','broad','narrow','bank'):
            col=spec+'_cohort_'+('month' if freq=='monthly' else 'year');coh={c:(master[c][col][:7] if freq=='monthly' else str(int(float(master[c][col])))) for c in countries if master[c][col]};G=C.defaultdict(list)
            for c,g in coh.items():G[g].append(c)
            def t(c,p):return T[spec,freq,c,p]
            comp={p:{c for c in countries if t(c,p)['comparison_candidate']=='1'} for p in times};verified={p:{c for c in countries if t(c,p)['comparison_verified']=='1'} for p in times}
            w0=len(windows);s0=len(support)
            for c,g in sorted(coh.items()):
                pre=[p for p in times if c in comp[p] and p<g];post=[p for p in times if t(c,p)['treatment_candidate']=='1.0'];reqpre=pre[-minwin:];reqpost=post[:minwin];npre=sum((c,p) in O for p in pre);npost=sum((c,p) in O for p in post)
                strict=len(reqpre)==len(reqpost)==minwin and all((c,p) in O for p in reqpre+reqpost);strictcore=strict and all((c,p) in OC for p in reqpre+reqpost)
                windows.append(dict(frequency=freq,outcome=v,specification=spec,iso3=c,cohort=g,clean_pre_periods=len(pre),post_periods=len(post),pre_observed=npre,post_observed=npost,observed_count_pass=int(npre>=minwin and npost>=minwin),fixed_adjacent_window_pass=int(strict),fixed_window_core_pass=int(strictcore),required_each_side=minwin,clean_pre_end=pre[-1] if pre else None,post_start=post[0] if post else None))
            for g,members in sorted(G.items()):
                pre=[p for p in times if p<g and set(members)<=comp[p]]
                if not pre:continue
                b=pre[-1]
                for p in times:
                    if p<g or not any(t(c,p)['treatment_candidate']=='1.0' for c in members):continue
                    pool=(comp[b]&comp[p])-set(members);vp=(verified[b]&verified[p])-set(members)
                    pair=lambda cs,obs:sorted(c for c in cs if (c,b) in obs and (c,p) in obs)
                    treated=pair(members,O);controls=pair(pool,O);ver=pair(vp,O);tc=pair(members,OC);cc=pair(pool,OC);vc=pair(vp,OC)
                    support.append(dict(frequency=freq,outcome=v,specification=spec,cohort=g,baseline=b,target=p,treated_calendar=len(members),potential_controls_calendar=len(pool),verified_controls_calendar=len(vp),paired_treated=';'.join(treated),paired_potential_controls=';'.join(controls),paired_verified_controls=';'.join(ver),paired_treated_core=';'.join(tc),paired_potential_controls_core=';'.join(cc),paired_verified_controls_core=';'.join(vc),potential_support=int(bool(treated and controls)),potential_support_core=int(bool(tc and cc)),verified_support=int(bool(treated and ver)),verified_support_core=int(bool(tc and vc))))
            W=windows[w0:];Q=support[s0:];summary.append(dict(frequency=freq,outcome=v,specification=spec,countries_observed=len({c for c,p in O}),observations=len(O),observations_core=len(OC),candidate_cohorts=len(G),candidate_countries=len(coh),count_window_pass=sum(w['observed_count_pass'] for w in W),fixed_window_pass=sum(w['fixed_adjacent_window_pass'] for w in W),fixed_window_core_pass=sum(w['fixed_window_core_pass'] for w in W),group_time_cells=len(Q),potential_paired_cells=sum(q['potential_support'] for q in Q),potential_paired_core_cells=sum(q['potential_support_core'] for q in Q),verified_paired_cells=sum(q['verified_support'] for q in Q),verified_paired_core_cells=sum(q['verified_support_core'] for q in Q),causal_estimation_approved=0))
save('outcome_coverage.csv',counts);save('event_windows.csv',windows);save('cohort_time_support.csv',support);save('identification_summary.csv',summary)
assert all(s['verified_paired_cells']==0 for s in summary);assert len([r for r in monthly if r['embig_prior_bp'] is not None])==1506;assert len([r for r in monthly if r['embig_claude_bp'] is not None])==1518;assert len([r for r in Y if r['rating_claude_1_21'] is not None])==902
status=dict(month_rows=len(monthly),annual_rows=len(Y),treatment_rows=len(tr),support_rows=len(support),annual_min_months=9,core_controls=core,observed_cds=0,verified_controls=0,estimation_approved=False,source_verification='not performed; provenance gaps remain');(out/'run_status.json').write_text(json.dumps(status,indent=2),encoding='utf-8');print(json.dumps(status,indent=2))
# Prioritize source verification by number of supported annual rating group-time cells, without approving controls.
priority=[]
for spec in ('first','broad','narrow','bank'):
    q=[r for r in support if r['frequency']=='annual' and r['outcome']=='rating_claude_1_21' and r['specification']==spec and r['potential_support_core']]
    for c in countries:
        cells=[r for r in q if c in r['paired_potential_controls_core'].split(';')]
        if cells:priority.append(dict(specification=spec,iso3=c,potential_cells=len(cells),distinct_cohorts=len({r['cohort'] for r in cells}),first_target=min(r['target'] for r in cells),last_target=max(r['target'] for r in cells),control_history_status=master[c]['control_history_status'],earlier_reform_review=master[c]['earlier_reform_review'],verified_control=0))
save('rating_comparator_priority.csv',sorted(priority,key=lambda r:(r['specification'],-r['potential_cells'],r['iso3'])))
# Rating measurement diagnostics; adjacent annual changes only (not upgrades/downgrades until scale direction established).
rd=[];YD=unique(Y,key)
for c in countries:
    vals=[(p,YD[c,p]['rating_claude_1_21']) for p in yeartimes if YD[c,p]['rating_claude_1_21'] is not None];pairs=[(v1,v2) for (p1,v1),(p2,v2) in zip(vals,vals[1:]) if int(p2)==int(p1)+1]
    rd.append(dict(iso3=c,observed_years=len(vals),first_year=vals[0][0] if vals else None,last_year=vals[-1][0] if vals else None,distinct_levels=len({v for p,v in vals}),fractional_values=sum(v!=int(v) for p,v in vals),adjacent_pairs=len(pairs),nonzero_adjacent_changes=sum(abs(v2-v1)>1e-9 for v1,v2 in pairs),min_rating_index=min((v for p,v in vals),default=None),max_rating_index=max((v for p,v in vals),default=None)))
save('rating_measurement_diagnostics.csv',rd)

