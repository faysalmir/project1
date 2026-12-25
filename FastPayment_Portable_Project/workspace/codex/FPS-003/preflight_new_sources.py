"""Structural intake checks only. No observation is accepted as externally verified.
Run --self-test now. Run --kind/--observations/--register only after PI follow-up.
The input CSV is never altered; validation report is written to stdout.
"""
import argparse, csv, datetime as dt, hashlib, json, math, re, unittest
from pathlib import Path
from urllib.parse import urlparse

COUNTRIES=set('PAK IND BRA MYS ZAF IDN PHL HUN TUR ARE ARG MEX CHL COL PER ECU CHN KOR THA VNM SAU QAT BHR OMN EGY JOR NGA KEN GHA MAR POL ROU KAZ GEO ARM UZB MNG LKA MDV IRQ URY PRY CRI SEN ZMB'.split())
COMMON={'iso3','source_id','source_record_id'}
CDS=COMMON|{'date','cds_bps','tenor_years','currency','aggregation','contract_clause','reference_entity','seniority','quote_type','unit','source_frequency'}
RATING=COMMON|{'year','rating_value','agency','issuer','currency','rating_scope','scale_min','scale_max','scale_direction','aggregation','mapping_reference','observation_timing','source_frequency'}
REGISTER={'source_id','source_url','retrieval_date','series_id','raw_file','sha256','access_conditions','reuse_conditions','definition_reference','transform_reference'}
PLACEHOLDERS={'','unknown','n/a','na','tbd','unverified','none','missing','pending','not available','null','unspecified'}

def known(value): return isinstance(value,str) and value.strip().lower() not in PLACEHOLDERS
def finite(x):
    try: return math.isfinite(float(x))
    except (ValueError,TypeError): return False
def iso_date(x):
    try:
        d=dt.date.fromisoformat(x)
        return d if d.isoformat()==x else None
    except (ValueError,TypeError):return None
def url_ok(x):
    try:
        u=urlparse(x);return u.scheme in {'http','https'} and bool(u.hostname) and not (u.username or u.password)
    except ValueError:return False

def row_errors(r,kind):
    req=CDS if kind=='cds' else RATING
    errors=[f'missing/unknown {k}' for k in sorted(req) if not known(r.get(k))]
    if errors:return errors
    if r['iso3'] not in COUNTRIES:errors.append('country outside universe')
    if kind=='cds':
        d=iso_date(r['date'])
        if not d or not 2000<=d.year<=2025 or d.day!=1:errors.append('date must be first day of reference month in 2000-2025')
        if not finite(r['cds_bps']) or float(r['cds_bps'])<0:errors.append('CDS must be finite nonnegative bp')
        if not finite(r['tenor_years']) or float(r['tenor_years'])!=5:errors.append('not a five-year contract')
        if r['currency']!='USD':errors.append('not USD')
        if r['unit']!='bps':errors.append('not basis points')
        if r['aggregation'] not in {'monthly_mean','month_end'}:errors.append('explicit monthly_mean or month_end required')
        if r['source_frequency'] not in {'daily','monthly'}:errors.append('source frequency must be daily or monthly for this intake')
        if r['quote_type'] not in {'par_spread','conventional_spread'}:errors.append('spread quote required; upfront points not accepted')
    else:
        if not re.fullmatch(r'\d{4}',r['year']) or not 2000<=int(r['year'])<=2025:errors.append('year outside range')
        if not all(finite(r[k]) for k in ('rating_value','scale_min','scale_max')):errors.append('nonfinite rating/scale')
        elif not float(r['scale_min'])<float(r['scale_max']) or not float(r['scale_min'])<=float(r['rating_value'])<=float(r['scale_max']):errors.append('rating outside documented scale')
        if r['scale_direction'] not in {'higher_better','higher_worse'}:errors.append('explicit direction required')
        if r['aggregation'] not in {'year_end','annual_mean','annual_snapshot','annual_index'}:errors.append('unsupported annual rating construction')
        if r['source_frequency'] not in {'daily','event','monthly','annual'}:errors.append('unsupported source frequency')
    return errors

def read(p,required):
    with p.open(encoding='utf-8-sig',newline='') as f:
        reader=csv.DictReader(f); fields=reader.fieldnames or []
        if len(fields)!=len(set(fields)) or not required<=set(fields):raise ValueError(f'{p.name}: duplicate or missing headers: {sorted(required-set(fields))}')
        rows=list(reader)
    if any(None in r or any(v is None for v in r.values()) for r in rows):raise ValueError('malformed CSV row')
    return rows

def validate(kind,observations,register):
    errors=[]; sources={}
    rows=read(observations,CDS if kind=='cds' else RATING)
    for i,r in enumerate(read(register,REGISTER),2):
        bad=[k for k in REGISTER if not known(r.get(k))]
        if bad:errors.append(f'register row {i}: missing {bad}');continue
        sid=r['source_id']; d=iso_date(r['retrieval_date'])
        if sid in sources:errors.append(f'register row {i}: duplicate source_id')
        if not d or not url_ok(r['source_url']):errors.append(f'register row {i}: malformed source URL/date')
        raw=(register.parent/r['raw_file']).resolve()
        if not raw.is_relative_to(register.parent.resolve()) or not raw.is_file() or not re.fullmatch('[a-fA-F0-9]{64}',r['sha256']):errors.append(f'register row {i}: invalid raw path/hash')
        elif hashlib.sha256(raw.read_bytes()).hexdigest()!=r['sha256'].lower():errors.append(f'register row {i}: raw hash mismatch')
        sources[sid]=r
    seen=set(); series=set()
    for i,r in enumerate(rows,2):
        e=row_errors(r,kind)
        if e:errors.extend(f'observation row {i}: {v}' for v in e);continue
        if r['source_id'] not in sources:errors.append(f'observation row {i}: no registered source')
        # Do not pool providers, clauses, quote types, currencies, rating scales, or aggregations.
        dimensions=('source_id','reference_entity','currency','tenor_years','contract_clause','seniority','quote_type','aggregation','source_frequency','unit') if kind=='cds' else ('source_id','agency','issuer','currency','rating_scope','scale_min','scale_max','scale_direction','aggregation','mapping_reference','observation_timing','source_frequency')
        identity=tuple(r[k] for k in dimensions)
        k=(r['iso3'],r['date'] if kind=='cds' else r['year'],identity)
        if k in seen:errors.append(f'observation row {i}: duplicate country-period-series key')
        seen.add(k);series.add(identity)
    if not rows:errors.append('no observations acquired (header-only file)')
    return {'kind':kind,'rows':len(rows),'registered_sources':len(sources),'distinct_series_definitions':len(series),'structural_pass':not errors,'errors':errors,'external_source_verified':False,'merge_approved':False,'causal_estimation_approved':False,'manual_review_required':['source document and raw-record linkage','sovereign entity/issuer and contract definition','aggregation from raw dates and handling missing observations','rating mapping and fractional index construction','rights and licensing; nonempty metadata is not proof','resolve conflicting series before unique country-period merge; preserve separate month-end/monthly-mean outcomes']}

class PreflightTests(unittest.TestCase):
    # Synthetic in-memory fixtures exercise validation logic only; no data are persisted.
    def cds(self):return dict(iso3='PAK',source_id='TEST',source_record_id='TEST',date='2010-01-01',cds_bps='0',tenor_years='5',currency='USD',aggregation='monthly_mean',contract_clause='TEST CLAUSE',reference_entity='TEST ENTITY',seniority='TEST SENIORITY',quote_type='par_spread',unit='bps',source_frequency='daily')
    def rating(self):return dict(iso3='PAK',source_id='TEST',source_record_id='TEST',year='2010',rating_value='14.5',agency='TEST AGENCY',issuer='TEST ISSUER',currency='USD',rating_scope='TEST SCOPE',scale_min='1',scale_max='21',scale_direction='higher_better',aggregation='annual_mean',mapping_reference='TEST MAPPING',observation_timing='TEST TIMING',source_frequency='daily')
    def test_valid_formats(self):
        self.assertEqual(row_errors(self.cds(),'cds'),[]); self.assertEqual(row_errors(self.rating(),'rating'),[])
    def test_cds_invalid(self):
        for field,value in [('currency','EUR'),('tenor_years','10'),('date','2026-01-01'),('date','2010-01-31'),('cds_bps','nan'),('cds_bps','-1'),('aggregation','annual_mean'),('contract_clause','unknown'),('quote_type','upfront'),('iso3','USA')]:
            with self.subTest(field=field,value=value):self.assertTrue(row_errors(dict(self.cds(),**{field:value}),'cds'))
    def test_month_end_separate(self):self.assertEqual(row_errors(dict(self.cds(),aggregation='month_end'),'cds'),[])
    def test_rating_invalid(self):
        for field,value in [('rating_value','22'),('rating_value','inf'),('scale_direction','unknown'),('year','2026'),('mapping_reference','TBD'),('agency',''),('scale_min','21')]:
            with self.subTest(field=field,value=value):self.assertTrue(row_errors(dict(self.rating(),**{field:value}),'rating'))
    def test_provenance_format(self):
        self.assertTrue(url_ok('https://example.invalid/test')); self.assertFalse(url_ok('ftp://example.invalid'));self.assertFalse(url_ok('https://user:pass@example.invalid'));self.assertIsNone(iso_date('2025-02-30'))

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--self-test',action='store_true');ap.add_argument('--kind',choices=['cds','rating']);ap.add_argument('--observations',type=Path);ap.add_argument('--register',type=Path);a=ap.parse_args()
    if a.self_test:
        result=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(PreflightTests));raise SystemExit(not result.wasSuccessful())
    if not all((a.kind,a.observations,a.register)):ap.error('use --self-test or provide kind, observations and register')
    try:result=validate(a.kind,a.observations,a.register)
    except (ValueError,OSError) as e:result={'structural_pass':False,'errors':[str(e)],'merge_approved':False,'causal_estimation_approved':False}
    print(json.dumps(result,indent=2));raise SystemExit(not result['structural_pass'])
