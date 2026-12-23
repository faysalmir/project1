"""Rebuild FPS master from five original batch pairs; no network access required."""
from pathlib import Path
import argparse, json, hashlib
import pandas as pd

# Manual second-pass classification of the selected event, not independent recoding.
# narrow = new rail/platform or major network-level interoperability, not a user-facing overlay.
# bank = documented bank-account interoperability (mixed wallet/bank eligible if established).
# '?' means insufficient evidence; 0 means event does not satisfy definition, not country untreated.
CODING = {
'PAK':('1','1','new_platform','Raast national P2P infrastructure'),
'IND':('0','1','overlay','UPI interface on existing IMPS infrastructure; network-level upgrade not established in register'),
'BRA':('1','1','new_platform','Pix new interoperable infrastructure'),
'MYS':('1','1','replacement_platform','RPP migrated legacy transfers'),
'ZAF':('1','1','new_platform','PayShap new low-value infrastructure'),
'IDN':('1','1','new_platform','BI-FAST new retail infrastructure'),
'PHL':('1','1','new_platform','InstaPay national interoperable retail scheme'),
'HUN':('1','1','new_platform','GIROInstant national infrastructure'),
'TUR':('1','1','new_platform','FAST replaced retail payments on RPS'),
'ARE':('1','1','new_platform','Aani national instant platform'),
'ARG':('1','1','network_interoperability','Full QR interoperability across account providers; earlier 2016 reform candidate'),
'MEX':('0','1','overlay','CoDi merchant collection on SPEI'),
'CHL':('?','1','initial_platform','CCA transfers documented; new rail status at 2008 not established'),
'COL':('1','1','network_interoperability','Bre-B interconnects existing networks'),
'PER':('1','?','network_interoperability','Wallet interoperability rollout timing and bank-account scope unresolved'),
'ECU':('?','?','unresolved','No selected reform established'),
'CHN':('1','1','network_interoperability','IBPS nationwide expansion; launch-era mandatory characteristics unresolved'),
'KOR':('0','1','overlay','Open Banking API access; FPS-specific conditions unresolved'),
'THA':('1','1','new_platform','PromptPay national interoperable service'),
'VNM':('0','1','overlay','VietQR initiation on existing NAPAS247'),
'SAU':('1','1','new_platform','New low-value bank rail sarie'),
'QAT':('1','1','new_platform','Fawran bank-account service distinct from QMP'),
'BHR':('0','?','overlay','BenefitPay and PSP access extension; bank-account interoperability at reform date not separately established'),
'OMN':('1','?','new_platform','MpClear mobile bank/wallet switch; direct bank-account transfer scope at launch unclear'),
'EGY':('1','1','new_platform','IPN national instant bank network'),
'JOR':('1','1','new_platform','CliQ interbank transfers; wallet linkage later'),
'NGA':('1','?','announced_platform','NPS unveiled, commercial date not established'),
'KEN':('1','0','network_interoperability','Selected reform is cross-wallet interoperability, not documented bank-account reform'),
'GHA':('1','?','network_interoperability','MMI cross-wallet reform; bank account scope at launch unclear'),
'MAR':('1','1','new_platform','New bank-based instant transfers distinct from MarocPay'),
'POL':('0','1','overlay','BLIK P2P timing conflict; selected service is an overlay'),
'ROU':('0','1','overlay','RoPay on existing Plati Instant infrastructure'),
'KAZ':('1','1','replacement_platform','Upgraded IPS national platform'),
'GEO':('?','?','planned_platform','National IPS planned; alternatives not excluded'),
'ARM':('1','1','new_platform','ArcaPay new bank P2P platform; continuous service unresolved'),
'UZB':('?','?','unresolved','Business pilot not household retail'),
'MNG':('1','?','replacement_platform','ACH+ new platform; account scope at reform date not explicit in register'),
'LKA':('0','1','overlay','JustPay third-party initiation on CEFTS'),
'MDV':('1','1','new_platform','Favara new national bank platform'),
'IRQ':('?','?','unresolved','Wholesale upgrade does not establish retail reform'),
'URY':('0','1','overlay','Toke QR on existing transfer infrastructure; continuous service unresolved'),
'PRY':('0','1','overlay','Subparticipant expansion on SPI; initial SPI alternative'),
'CRI':('0','1','overlay','SINPE Movil low-value alias service on existing infrastructure'),
'SEN':('1','1','new_platform','PI-SPI regional bank/nonbank interoperable platform; shared WAEMU shock'),
'ZMB':('1','1','network_interoperability','NFS mobile bank/wallet interoperability; continuous launch-era availability unresolved'),
}
# A known earlier possible reform must not be ignored when using a later selected event as first modernization.
EARLIER = {'ARG':'2016 mobile payment platform','PRY':'2022 SPI introduction','BHR':'2015 EFTS introduction','ROU':'2019 Plati Instant; AliasPay development 2020','LKA':'2015 CEFTS introduction','MEX':'2015 continuous SPEI','CRI':'2000 TFT/PIN candidate','POL':'2012 Express Elixir','URY':'2023 continuous service','KEN':'2017 PesaLink','MNG':'2014 low-value FPS','PER':'2020 continuous CCE','IND':'2010 IMPS','MYS':'2006 IBFT','ZAF':'2006 RTC','PAK':'2006/07 1LINK; 2021 Raast bulk','ARE':'2019 IPI','QAT':'2020 QMP','JOR':'2014 JoMoPay','EGY':'2017 wallet switch','MAR':'2018 MarocPay','COL':'2019 Transfiya / Visionamos','VNM':'prior NAPAS247','IDN':'prior shared ATM infrastructure','THA':'earlier ORFT','TUR':'earlier RPS','CHN':'2006 BEPS / 2010 IBPS','KOR':'2001 EBS','KAZ':'2019 Sunqar','GHA':'2015 GIP','NGA':'2011 NIP','ZMB':'2018/19 switching','SEN':'earlier regional and bilateral arrangements not excluded'}

def cohort(r, role):
    y=r[f'{role}_year']; m=r[f'{role}_month']; dt=r[f'{role}_date']; prec=r[f'{role}_date_precision']
    if pd.isna(y): return None,None,None
    y=int(y); launch=None; co=None
    if prec=='day' and pd.notna(dt):
        d=pd.Timestamp(dt); assert d.year==y and (pd.isna(m) or d.month==int(m)); launch=d.to_period('M').to_timestamp(); co=d+pd.offsets.MonthBegin(0)
    elif prec=='month' and pd.notna(m):
        launch=pd.Timestamp(y,int(m),1); co=launch+pd.offsets.MonthBegin(1)
    return y+1,launch,co

def main(src,out):
    out.mkdir(parents=True,exist_ok=True)
    fs=[]; es=[]; manifest=[]
    for i in range(1,6):
        for typ, arr in [('country_status',fs),('evidence',es)]:
            path=src/f'fps_batch{i}_{typ}.csv'; d=pd.read_csv(path); manifest.append(dict(file=path.name,rows=len(d),columns=len(d.columns),sha256=hashlib.sha256(path.read_bytes()).hexdigest()))
            if arr: assert list(d.columns)==list(arr[0].columns.drop("source_batch")),path
            d['source_batch']=i; arr.append(d)
    f=pd.concat(fs,ignore_index=True); e=pd.concat(es,ignore_index=True)
    assert len(f)==45 and f.iso3.is_unique and len(e)==273 and e.evidence_id.is_unique
    assert set(f.iso3)==set(CODING) and set(e.iso3)<=set(f.iso3)
    assert e.source_url.str.startswith(('https://','http://')).all()
    em=e.set_index('evidence_id'); audit=[]; links=[]; changes=[]
    for idx,r in f.iterrows():
        iso=r.iso3
        for role,n in [('first',6),('modern',7)]:
            ids=str(r[f'{role}_evidence_ids']).split(';')
            assert all(i in em.index and em.loc[i,'iso3']==iso for i in ids)
            for j in ids: links.append(dict(iso3=iso,event_role=role,evidence_id=j))
            flags=[r[f'{role}_E{k}'] for k in range(1,n+1)]
            assert all(pd.isna(v) or v in (0,1) for v in flags)
            ok=all(v==1 for v in flags); a=int(r[f'{role}_include_annual_provisional']); m=int(r[f'{role}_include_monthly_provisional'])
            y,launch,c=cohort(r,role)
            aa=bool(a and ok and y is not None); mm=bool(m and aa and c is not None)
            oldy=r[f'{role}_cohort_year']; oldc=r[f'{role}_cohort_month']
            if aa: assert pd.notna(oldy) and int(oldy)==y,(iso,role,oldy,y)
            if mm: assert pd.notna(oldc) and pd.Timestamp(oldc)==c,(iso,role,oldc,c)
            if not aa: assert pd.isna(oldy),(iso,role,'unexpected annual cohort')
            if not mm: assert pd.isna(oldc),(iso,role,'unexpected monthly cohort')
            f.loc[idx,f'{role}_gate_annual']=int(aa); f.loc[idx,f'{role}_gate_monthly']=int(mm)
            f.loc[idx,f'{role}_status_harmonized']='candidate_eligible' if aa else 'unresolved'
            f.loc[idx,f'{role}_criteria_missing']=sum(pd.isna(v) for v in flags)
            f.loc[idx,f'{role}_criteria_failed']=sum(v==0 for v in flags)
            audit.append(dict(iso3=iso,event_role=role,all_mandatory_positive=int(ok),annual_gate=int(aa),monthly_gate=int(mm),missing_criteria=';'.join(f'E{k}' for k,v in enumerate(flags,1) if pd.isna(v)),failed_criteria=';'.join(f'E{k}' for k,v in enumerate(flags,1) if v==0),evidence_links=len(ids),cohort_check='pass',historical_precedence_or_timing='pending_independent_review',notes=r[f'{role}_notes']))
        n,b,typ,why=CODING[iso]; f.loc[idx,'narrow_event_qualifies']=None if n=='?' else int(n); f.loc[idx,'bank_event_qualifies']=None if b=='?' else int(b)
        f.loc[idx,'modern_event_type']=typ; f.loc[idx,'specification_rationale']=why; f.loc[idx,'earlier_reform_review']=EARLIER.get(iso,'Earlier qualifying reforms not exhaustively excluded')
        f.loc[idx,'control_history_status']='unverified'; f.loc[idx,'never_treated_verified']=0; f.loc[idx,'final_estimation_approved']=0
        for spec,condition in [('broad',True),('narrow',n=='1'),('bank',b=='1')]:
            for freq in ['annual','monthly']:
                eligible=int(condition and f.loc[idx,f'modern_gate_{freq}']==1)
                f.loc[idx,f'{spec}_include_{freq}_candidate']=eligible
                field='year' if freq=='annual' else 'month'
                f.loc[idx,f'{spec}_cohort_{field}']=r[f'modern_cohort_{field}'] if eligible else None
            f.loc[idx,f'{spec}_country_status']='selected_event_candidate' if f.loc[idx,f'{spec}_include_annual_candidate'] else 'unresolved_no_control_assignment'
    # Calendar-only support; comparison candidates must have own eligible selected event and remain outside launch/anticipation buffer.
    support=[]; panel=[]
    specs=['first','broad','narrow','bank']
    for spec in specs:
        for freq in ['annual','monthly']:
            field='year' if freq=='annual' else 'month'; gate=f'first_gate_{freq}' if spec=='first' else f'{spec}_include_{freq}_candidate'
            cohortcol=f'{spec}_cohort_{field}'; role='first' if spec=='first' else 'modern'
            periods=list(range(2000,2026)) if freq=='annual' else list(pd.period_range('2000-01','2025-12',freq='M'))
            candidates={}
            for _,r in f.iterrows():
                if r[gate]!=1: continue
                co=int(r[cohortcol]) if freq=='annual' else pd.Period(r[cohortcol],freq='M')
                _,launch,_=cohort(r,role); launchperiod=int(r[f'{role}_year']) if freq=='annual' else launch.to_period('M')
                candidates[r.iso3]=(co,launchperiod)
            # For comparison screening, leave launch year/month and prior 1 year / 3 months out.
            buffer=1 if freq=='annual' else 3
            for t in periods:
                ctrl=[i for i,(g,l) in candidates.items() if t<l-buffer]
                treated=[i for i,(g,l) in candidates.items() if t>=g]
                support.append(dict(specification=spec,frequency=freq,period=str(t),candidate_treated=len(treated),potential_later_event_controls=len(ctrl),potential_control_iso3=';'.join(sorted(ctrl)),verified_controls=0,interpretation='calendar_only_not_validated'))
                for iso in f.iso3:
                    g,l=candidates.get(iso,(None,None)); value=None; ev=None; state='unresolved'
                    if g is not None:
                        ev=(t-g) if freq=='annual' else (t-g).n
                        if t>=g: value=1;state='post_selected_event_candidate'
                        elif t<l-buffer: value=0;state='potential_pre_event_not_verified_control'
                        else: state='launch_or_anticipation_excluded'
                    panel.append(dict(iso3=iso,specification=spec,frequency=freq,period=str(t),treatment_candidate=value,event_time_candidate=ev,comparison_candidate=int(iso in ctrl),comparison_verified=0,state=state))
            for iso,(g,l) in candidates.items():
                pre=sum(t<l-buffer for t in periods); post=sum(t>=g for t in periods)
                mask=f.iso3.eq(iso); f.loc[mask,f'{spec}_{freq}_pre_calendar']=pre;f.loc[mask,f'{spec}_{freq}_post_calendar']=post
                threshold=2 if freq=='annual' else 24
                f.loc[mask,f'{spec}_{freq}_window_candidate']=int(pre>=threshold and post>=threshold)
    f.to_csv(out/'fps_master_country_status.csv',index=False); e.to_csv(out/'fps_master_evidence.csv',index=False)
    pd.DataFrame(audit).to_csv(out/'fps_eligibility_audit.csv',index=False);pd.DataFrame(links).to_csv(out/'fps_evidence_links.csv',index=False)
    pd.DataFrame(support).to_csv(out/'fps_comparison_support.csv',index=False); pd.DataFrame(panel).to_csv(out/'fps_candidate_treatment_panel.csv',index=False)
    pd.DataFrame(manifest).to_csv(out/'source_manifest.csv',index=False)
    summary=[]
    for spec in specs:
        for freq in ['annual','monthly']:
            gate=f'first_gate_{freq}' if spec=='first' else f'{spec}_include_{freq}_candidate'; win=f'{spec}_{freq}_window_candidate'; ss=pd.DataFrame(support); ss=ss[(ss.specification==spec)&(ss.frequency==freq)]; both=ss[(ss.candidate_treated>0)&(ss.potential_later_event_controls>0)]
            summary.append(dict(specification=spec,frequency=freq,candidate_events=int(f[gate].sum()),calendar_window_pass=int(f[win].sum()),periods_with_treated_and_potential_controls=len(both),last_potential_comparison_period=both.period.iloc[-1] if len(both) else '',verified_controls=0))
    pd.DataFrame(summary).to_csv(out/'fps_audit_summary.csv',index=False)
    print(pd.DataFrame(summary).to_string(index=False));print('country/evidence/panel rows:',len(f),len(e),len(panel))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--input',type=Path,default=Path('.'));p.add_argument('--output',type=Path,default=Path('output'));a=p.parse_args();main(a.input,a.output)
