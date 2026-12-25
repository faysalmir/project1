"""FPS-003 read-only validation; output only to a new JSON in this task folder."""
import collections as C
import csv, hashlib, io, json, math, statistics, zipfile, argparse
from pathlib import Path
import pandas as pd  # Independent Stata reader, not the harmonizer's parser.

ROOT = Path(__file__).resolve().parents[3]
TASK = Path(__file__).resolve().parent
AUDIT = ROOT / 'harmonization_audit_20261219'
MASTER = ROOT / 'fps_master_research_package/fps_master_package'
checks = []
metrics = {}

def check(name, ok, detail=None):
    checks.append(dict(check=name, passed=bool(ok), detail=detail))

def read_bytes(b):
    return list(csv.DictReader(io.StringIO(b.decode('utf-8-sig'))))

def read(p):
    return read_bytes(p.read_bytes())

def source_bytes(s):
    if '::' in s:
        archive, member = s.split('::', 1)
        with zipfile.ZipFile(ROOT / archive) as z:
            return z.read(member)
    return (ROOT / s).read_bytes()

def sha(b): return hashlib.sha256(b).hexdigest()
def key(r): return r['iso3'], r['period']
def idx(rows, k):
    d = {k(r): r for r in rows}
    if len(d) != len(rows): raise ValueError('Duplicate keys')
    return d

def num(x):
    if x is None or x == '' or pd.isna(x): return None
    x = float(x)
    if not math.isfinite(x): raise ValueError('Nonfinite value')
    return x

def eq(a,b,tol=1e-7):
    a,b = num(a),num(b)
    return a is b if a is None or b is None else math.isclose(a,b,rel_tol=1e-12,abs_tol=tol)

def flag(r,c): return r[c]=='1'
def split(s): return set(s.split(';')) if s else set()

def main(out):
    manifest = read(AUDIT/'source_manifest.csv')
    for r in manifest:
        b = source_bytes(r['source'])
        check('source hash and length: '+r['source'],sha(b)==r['sha256'] and len(b)==int(r['bytes']))
    metrics['manifest_entries']=len(manifest)
    files=sorted(p.name for p in AUDIT.iterdir() if p.suffix in ('.csv','.json'))
    rebuilds=sorted(TASK.glob('rebuild_*'))
    metrics['rebuilds']={}
    for d in rebuilds:
        differences=[]
        for f in files:
            p=d/f
            if not p.exists() or sha(p.read_bytes())!=sha((AUDIT/f).read_bytes()): differences.append(f)
        metrics['rebuilds'][d.name]={'compared':len(files),'byte_differences':differences}
        semantic_differences=[f for f in differences if f!='run_status.json' or not (d/f).exists() or json.loads((d/f).read_bytes())!=json.loads((AUDIT/f).read_bytes())]
        check('rebuild reproducibility (CSV bytes, JSON content): '+d.name,not semantic_differences,{'byte_differences':differences,'semantic_differences':semantic_differences})

    master=idx(read(MASTER/'fps_master_country_status.csv'),lambda r:r['iso3'])
    countries=set(master)
    expected=set('PAK IND BRA MYS ZAF IDN PHL HUN TUR ARE ARG MEX CHL COL PER ECU CHN KOR THA VNM SAU QAT BHR OMN EGY JOR NGA KEN GHA MAR POL ROU KAZ GEO ARM UZB MNG LKA MDV IRQ URY PRY CRI SEN ZMB'.split())
    check('country universe',countries==expected)
    years=[str(y) for y in range(2000,2026)]
    months=[f'{y}-{m:02}' for y in years for m in range(1,13)]
    m=idx(read(AUDIT/'country_month_harmonized.csv'),key)
    y=idx(read(AUDIT/'country_year_harmonized.csv'),key)
    for label,d,periods in [('monthly',m,months),('annual',y,years)]:
        check(label+' exact skeleton',set(d)=={(c,p) for c in countries for p in periods},len(d))

    tr=read(AUDIT/'treatment_panel.csv')
    tk=lambda r:(r['specification'],r['frequency'],r['iso3'],r['period'])
    t=idx(tr,tk)
    specs=['first','broad','narrow','bank']
    check('treatment exact skeleton',set(t)=={(s,f,c,p) for s in specs for f,ps in [('monthly',months),('annual',years)] for c in countries for p in ps},len(t))
    check('treatment original rows unchanged',t==idx(read(MASTER/'fps_candidate_treatment_panel.csv'),tk))
    states=C.Counter(r['state'] for r in tr)
    metrics['treatment_states']=dict(states)
    metrics['missing_treatment']=sum(r['treatment_candidate']=='' for r in tr)
    check('unresolved treatment remains missing',all(r['treatment_candidate']=='' and not flag(r,'comparison_candidate') for r in tr if r['state']=='unresolved'))
    check('none verified as comparator or never-treated',all(num(r['comparison_verified'])==0 for r in tr) and all(num(r['never_treated_verified'])==0 for r in master.values()))

    old=idx(read_bytes(source_bytes('fps_spread_expanded.zip::fps_spread_expanded/inputs/embi_monthly.csv')),lambda r:(r['iso3'],r['date'][:7]))
    new=idx(read(ROOT/'sovereign_spreads_monthly.csv'),lambda r:(r['iso3'],f"{int(r['year']):04}-{int(r['month']):02}"))
    outcomes=['embig_prior_bp','embig_claude_bp','local_yield_gap_bp','cds_usd5y_bp']
    comparisons=[('embig_prior_bp',old,'embi_bps'),('embig_claude_bp',new,'embig_spread_bp'),('local_yield_gap_bp',new,'lcy_yield_spread_vs_ust_bp'),('claude_local_yield_pct',new,'gov_bond_yield_lcy'),('claude_ust10y_pct',new,'ust10y'),('claude_vix',new,'vix'),('claude_em_composite_bp',new,'embig_em_composite_bp')]
    for v,d,col in comparisons:
        check('monthly values match original: '+v,all(eq(r[v],d.get(k,{}).get(col)) for k,r in m.items()))
    check('yield differential arithmetic',all(eq(r['local_yield_gap_bp'],100*(num(r['claude_local_yield_pct'])-num(r['claude_ust10y_pct'])),1e-5) for r in m.values() if r['local_yield_gap_bp']))
    check('CDS source and outcome empty',not read_bytes(source_bytes('fps_cds_research_package.zip::fps_spread_expanded/cds/cds_monthly.csv')) and all(not r['cds_usd5y_bp'] for r in [*m.values(),*y.values()]))
    dta=pd.read_stata(ROOT/'fps_sovereign_panel.dta',convert_categoricals=False)
    raw=idx(dta.to_dict('records'),lambda r:(r['iso3'],str(int(r['year']))))
    check('Stata original dimensions and keys',dta.shape==(945,120) and set(raw)=={(c,p) for c in countries for p in years if p>='2005'},list(dta.shape))
    check('rating independently decoded matches annual output',all(eq(r['rating_claude_1_21'],raw.get(k,{}).get('sov_rating_index_1_21')) for k,r in y.items()))
    decoded=idx(read(AUDIT/'claude_annual_original_decoded.csv'),lambda r:(r['iso3'],str(int(float(r['year'])))))
    check('decoded DTA numeric variables match independent reader',set(decoded)==set(raw) and all(eq(decoded[k][col],r[col]) for k,r in raw.items() for col in dta.select_dtypes(include='number').columns))
    ratings={k:num(r['rating_claude_1_21']) for k,r in y.items() if r['rating_claude_1_21']}
    pairs=[(v,ratings[c,str(int(p)+1)]) for (c,p),v in ratings.items() if (c,str(int(p)+1)) in ratings]
    unknown=sorted(c for (c,p),r in raw.items() if p=='2005' and num(r['fps_primary_year']) is None and num(r['gvar_cs'])==0)
    metrics['rating']={'observed':len(ratings),'countries':len({c for c,p in ratings}),'fractional':sum(v!=int(v) for v in ratings.values()),'adjacent_pairs':len(pairs),'nonzero_adjacent_changes':sum(abs(a-b)>1e-9 for a,b in pairs),'unknown_claude_year_zero_group':unknown}
    check('rating range and diagnostics',all(1<=v<=21 for v in ratings.values()) and len(ratings)==902 and metrics['rating']['fractional']==664)
    overlap=[(k,num(r['embig_claude_bp'])-num(r['embig_prior_bp'])) for k,r in m.items() if r['embig_prior_bp'] and r['embig_claude_bp']]
    worst=max(overlap,key=lambda kv:abs(kv[1]))
    metrics['embig_overlap']={'overlap':len(overlap),'prior_only':sum(bool(r['embig_prior_bp']) and not r['embig_claude_bp'] for r in m.values()),'claude_only':sum(bool(r['embig_claude_bp']) and not r['embig_prior_bp'] for r in m.values()),'median_absolute_gap_bp':statistics.median(abs(v) for k,v in overlap),'within_1bp':sum(abs(v)<=1 for k,v in overlap),'largest_gap':{'key':worst[0],'claude_minus_prior_bp':worst[1]}}
    rec=idx(read(AUDIT/'embig_reconciliation.csv'),key)
    check('EMBIG reconciliation rows',set(rec)=={k for k,r in m.items() if r['embig_prior_bp'] or r['embig_claude_bp']} and all(eq(r['prior_bp'],m[k]['embig_prior_bp']) and eq(r['claude_bp'],m[k]['embig_claude_bp']) for k,r in rec.items()) and all(eq(rec[k]['difference_claude_minus_prior_bp'],v) and eq(rec[k]['abs_difference_bp'],abs(v)) for k,v in overlap))
    metrics['negative_local_gaps']=sum(num(r['local_yield_gap_bp'])<0 for r in m.values() if r['local_yield_gap_bp'])
    core=['gdp_growth','gdp_pc','inflation','current_account','public_debt']
    for label,d in [('monthly',m),('annual',y)]:
        check(label+' core controls flag',all(flag(r,'core_controls_complete')==all(num(r[v]) is not None for v in core) for r in d.values()))
        metrics[label+'_coverage']={v:{'observations':sum(bool(r[v]) for r in d.values()),'countries':len({c for (c,p),r in d.items() if r[v]}),'with_core':sum(bool(r[v]) and flag(r,'core_controls_complete') for r in d.values())} for v in outcomes+(['rating_claude_1_21'] if label=='annual' else [])}
    for f,d,member,periodcol in [('monthly',m,'country_month_economics.csv','date'),('annual',y,'country_year_economics.csv','year')]:
        econ=idx(read_bytes(source_bytes('fps_spread_expanded.zip::fps_spread_expanded/outputs/'+member)),lambda r:(r['iso3'],r[periodcol][:7] if f=='monthly' else r[periodcol]))
        columns=set(next(iter(econ.values()))) & set(next(iter(d.values()))) - {'iso3'}
        check(f+' economic source fields preserved',set(d)==set(econ) and all(eq(r[c],econ[k][c]) for k,r in d.items() for c in columns))
    for v in outcomes:
        failures=0
        for (c,p),r in y.items():
            obs=[num(m[c,f'{p}-{i:02}'][v]) for i in range(1,13) if m[c,f'{p}-{i:02}'][v]]
            failures+=int(int(r[v+'_nmonths'])!=len(obs) or any(not eq(r[col],statistics.mean(obs) if len(obs)>=n else None) for col,n in [(v,9),(v+'_min6',6),(v+'_min12',12)]))
        check('annual aggregation 6/9/12: '+v,failures==0,failures)

    # Independent support audit using full candidate group and paired observations.
    support=read(AUDIT/'cohort_time_support.csv')
    sk=lambda r:tuple(r[c] for c in ('frequency','outcome','specification','cohort','target'))
    sd=idx(support,sk)
    expected_keys=set(); bad=[]; status_mismatch=[]
    for f,periods,d in [('monthly',months,m),('annual',years,y)]:
        for s in specs:
            groups=C.defaultdict(set)
            for c,r in master.items():
                g=r[s+'_cohort_'+('month' if f=='monthly' else 'year')]
                if g: groups[g[:7] if f=='monthly' else str(int(float(g)))].add(c)
            comp={p:{c for c in countries if flag(t[s,f,c,p],'comparison_candidate')} for p in periods}
            for g,cs in groups.items():
                pre=[p for p in periods if p<g and cs<=comp[p]]
                if not pre: continue
                b=pre[-1]
                for p in periods:
                    active={c for c in cs if t[s,f,c,p]['treatment_candidate']=='1.0'}
                    if p<g or not active: continue
                    pool=(comp[b]&comp[p])-cs
                    for v in outcomes+(['rating_claude_1_21'] if f=='annual' else []):
                        k=(f,v,s,g,p); expected_keys.add(k)
                        if k not in sd: continue
                        q=sd[k]
                        def pair(a,core_only=False):
                            return {c for c in a if all(d[c,period][v] and (not core_only or flag(d[c,period],'core_controls_complete')) for period in (b,p))}
                        pt,pc,tc,cc=pair(cs),pair(pool),pair(cs,True),pair(pool,True)
                        if pt-active: status_mismatch.append({'key':k,'members_not_treated_at_target':sorted(pt-active)})
                        if not (q['baseline']==b and int(q['treated_calendar'])==len(cs) and int(q['potential_controls_calendar'])==len(pool) and q['verified_controls_calendar']=='0' and split(q['paired_treated'])==pt and split(q['paired_potential_controls'])==pc and split(q['paired_treated_core'])==tc and split(q['paired_potential_controls_core'])==cc and not q['paired_verified_controls'] and not q['paired_verified_controls_core'] and flag(q,'potential_support')==bool(pt and pc) and flag(q,'potential_support_core')==bool(tc and cc) and not flag(q,'verified_support') and not flag(q,'verified_support_core')): bad.append(k)
    check('support grid and paired rows independently reproduce',expected_keys==set(sd) and not bad,{'expected':len(expected_keys),'actual':len(sd),'mismatch_count':len(bad),'examples':bad[:5]})
    check('paired treated actually treated at target',not status_mismatch,{'count':len(status_mismatch),'examples':status_mismatch[:5]})
    metrics['verified_support_cells']=sum(flag(q,'verified_support') for q in support)
    # Verify each summary count against its row-level support/window files.
    windows=read(AUDIT/'event_windows.csv')
    group=lambda r:(r['frequency'],r['outcome'],r['specification'])
    def grouped(rows):
        a=C.defaultdict(list)
        for r in rows:a[group(r)].append(r)
        return a
    sg,wg=grouped(support),grouped(windows)
    badw=[]
    for w in windows:
        f,v,s=group(w);c=w['iso3'];g=w['cohort']; periods,d,n=(months,m,24) if f=='monthly' else (years,y,2)
        pre=[p for p in periods if p<g and flag(t[s,f,c,p],'comparison_candidate')]
        post=[p for p in periods if t[s,f,c,p]['treatment_candidate']=='1.0']
        a,b=[p for p in pre if d[c,p][v]],[p for p in post if d[c,p][v]]
        fixed= len(pre)>=n and len(post)>=n and all(d[c,p][v] for p in pre[-n:]+post[:n])
        strict=fixed and all(flag(d[c,p],'core_controls_complete') for p in pre[-n:]+post[:n])
        if not (int(w['required_each_side'])==n and int(w['clean_pre_periods'])==len(pre) and int(w['post_periods'])==len(post) and int(w['pre_observed'])==len(a) and int(w['post_observed'])==len(b) and flag(w,'observed_count_pass')==(len(a)>=n and len(b)>=n) and flag(w,'fixed_adjacent_window_pass')==fixed and flag(w,'fixed_window_core_pass')==strict): badw.append((f,v,s,c))
    check('event-window values reproduce',not badw,{'mismatches':len(badw)})
    badsummary=[]
    for r in read(AUDIT/'identification_summary.csv'):
        g=group(r); q,w=sg[g],wg[g]
        counts={'group_time_cells':len(q),'potential_paired_cells':sum(flag(a,'potential_support') for a in q),'potential_paired_core_cells':sum(flag(a,'potential_support_core') for a in q),'verified_paired_cells':sum(flag(a,'verified_support') for a in q),'verified_paired_core_cells':sum(flag(a,'verified_support_core') for a in q),'count_window_pass':sum(flag(a,'observed_count_pass') for a in w),'fixed_window_pass':sum(flag(a,'fixed_adjacent_window_pass') for a in w),'fixed_window_core_pass':sum(flag(a,'fixed_window_core_pass') for a in w),'causal_estimation_approved':0}
        if any(int(r[k])!=v for k,v in counts.items()):badsummary.append(g)
    check('summary counts reproduce',not badsummary,badsummary)
    check('estimation remains blocked',json.loads((AUDIT/'run_status.json').read_text())['estimation_approved'] is False)
    result={'checks':checks,'metrics':metrics,'passed':sum(c['passed'] for c in checks),'failed':sum(not c['passed'] for c in checks),'estimation_approved':False,'external_sources_verified':False,'pandas_version':pd.__version__}
    with out.open('x',encoding='utf-8') as f:json.dump(result,f,indent=2)
    print(json.dumps(result,indent=2));return result['failed']

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--output',default='validation_results.json');a=parser.parse_args()
    out=TASK/a.output
    if out.resolve().parent!=TASK or out.exists():raise SystemExit('Output must be a new file directly inside FPS-003')
    raise SystemExit(bool(main(out)))
