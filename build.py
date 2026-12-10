"""Frozen HUD state/national PIT build; offline, using pyxlsb 1.0.10.
Source: HUD 2007–2025 PIT Counts by State, retrieved 2026-12-10.
Public-domain federal data; archived HUD Web Publication Standards section 1D.
"""
from pathlib import Path
import csv
import hashlib
import json
from pyxlsb import open_workbook

ROOT=Path(__file__).resolve().parent
manifest=json.loads((ROOT/'archive/manifest.json').read_text())
for entry in manifest:
    raw=(ROOT/'archive'/entry['file']).read_bytes()
    assert len(raw)==entry['bytes'],f"Byte count changed: {entry['file']}"
    assert hashlib.sha256(raw).hexdigest()==entry['sha256'],f"Checksum changed: {entry['file']}"
source=ROOT/'archive/pit-2007-2025.xlsb'
assert hashlib.sha256(source.read_bytes()).hexdigest()=='c04ebcbe51c87fd4b1c7e02b8285c86388d44b572d433b52c36403921d5a9e9a','Frozen workbook changed; independently review a new snapshot'
territories={'AS','GU','MP','PR','VI'}
rows=[]
with open_workbook(str(source)) as workbook:
    assert all(str(y) in workbook.sheets for y in range(2007,2026))
    with workbook.get_sheet('CoCs, States, DDs') as sheet:
        lookup=[[c.v for c in r] for r in sheet.rows()]
    assert lookup[0][:2]==['State','State Name']
    pairs=[(r[0],r[1]) for r in lookup if isinstance(r[0],str) and len(r[0])==2]
    assert len(pairs)==56 and len(dict(pairs))==56
    names=dict(pairs)
    for year in range(2007,2026):
        with workbook.get_sheet(str(year)) as sheet:
            source_rows=[[c.v for c in r] for r in sheet.rows()]
        required=['State','Overall Homeless','Sheltered Total Homeless','Unsheltered Homeless']
        candidates=[i for i,r in enumerate(source_rows) if all(label in r for label in required)]
        assert len(candidates)==1,f'Ambiguous header {year}'
        header_index=candidates[0];header=source_rows[header_index]
        for label in required:assert header.count(label)==1
        indices=[header.index(label) for label in required]
        seen=set();year_rows=[]
        for source_row in source_rows[header_index+1:]:
            raw_code=source_row[indices[0]]
            if raw_code is None or raw_code=='':
                assert all(source_row[c] in [None,'',' '] for c in indices),f'Values without a geography {year}'
                continue
            code='US' if raw_code=='Total' else raw_code
            assert code=='US' or code in names,f'Unknown geography {code}'
            assert code not in seen;seen.add(code)
            values=[]
            for col in indices[1:]:
                v=source_row[col]
                if v in [None,'',' ']:values.append('')
                else:
                    assert isinstance(v,(int,float)) and v>=0 and int(v)==v,f'Invalid count {year} {code}'
                    values.append(int(v))
            expected_missing=(code=='AS' and year>=2020) or (code=='MP' and (year<=2016 or year>=2023))
            assert all(v=='' for v in values)==expected_missing,f'Unexpected missing geography counts {year} {code}'
            assert all(v!='' for v in values) or all(v=='' for v in values),'Partial component missingness'
            overall,sheltered,unsheltered=values
            if overall!='':assert overall==sheltered+unsheltered,f'Components do not add {year} {code}'
            comparable=year!=2021 and not expected_missing
            note='source_counts_missing' if expected_missing else 'covid_incomplete_unsheltered_2021' if year==2021 else '2025_carryforward_rules_apply' if year==2025 else 'published_count_method_changes_apply'
            row={'year':year,'geography_code':code,'geography_name':'United States (HUD reporting coverage)' if code=='US' else names[code], 'geography_type':'national' if code=='US' else 'territory' if code in territories else 'district' if code=='DC' else 'state', 'reported_overall_homeless':overall,'reported_sheltered_homeless':sheltered,'reported_unsheltered_homeless':unsheltered,'overall_homeless_comparable':overall if comparable else '', 'unsheltered_homeless_comparable':unsheltered if comparable else '', 'overall_unsheltered_comparable':'true' if comparable else 'false','comparability_note':note}
            year_rows.append(row)
        expected_codes=set(names)|{'US'}
        if year<2020:expected_codes.remove('AS')
        assert seen==expected_codes,f'Geography coverage changed {year}'
        total=next(r for r in year_rows if r['geography_code']=='US')
        for field in ['reported_overall_homeless','reported_sheltered_homeless','reported_unsheltered_homeless']:
            assert sum(r[field] for r in year_rows if r['geography_code']!='US' and r[field]!='')==total[field],f'National/state sum mismatch {year} {field}'
        rows.extend(sorted(year_rows,key=lambda r:r['geography_code']))
assert len(rows)==1070 and len({(r['year'],r['geography_code']) for r in rows})==1070
assert sum(r['reported_overall_homeless']=='' for r in rows)==19
by_key={(r['year'],r['geography_code']):r for r in rows}
for year,values in [(2007,(647258,391401,255857)),(2021,(380630,326126,54504)),(2024,(771480,497256,274224)),(2025,(745652,479332,266320))]:
    row=by_key[(year,'US')]
    assert tuple(row[f] for f in ['reported_overall_homeless','reported_sheltered_homeless','reported_unsheltered_homeless'])==values,f'National source anchor {year}'
national=[]
for year in range(2007,2026):
    r=by_key[(year,'US')];overall=r['overall_homeless_comparable'];unsheltered=r['unsheltered_homeless_comparable']
    national.append({'year':year,'overall_homeless':overall,'sheltered_homeless':r['reported_sheltered_homeless'],'unsheltered_homeless':unsheltered,'unsheltered_share_percent':100*unsheltered/overall if overall!='' else ''})
assert national[14]['year']==2021 and national[14]['overall_homeless']=='' and national[14]['unsheltered_homeless']=='' and national[14]['sheltered_homeless']==326126
latest=[]
for r in rows:
    if r['year']==2025 and r['geography_type'] in ['state','district']:
        latest.append({'year':2025,'geography_code':r['geography_code'],'geography_name':r['geography_name'],'overall_homeless':r['reported_overall_homeless'],'unsheltered_homeless':r['reported_unsheltered_homeless'],'unsheltered_share_percent':100*r['reported_unsheltered_homeless']/r['reported_overall_homeless']})
latest.sort(key=lambda r:(-r['unsheltered_share_percent'],r['geography_code']))
for i,r in enumerate(latest):r['display_order']=i+1
assert len(latest)==51
(ROOT/'data').mkdir(exist_ok=True)
def write_csv(name,data):
    with (ROOT/'data'/name).open('w',newline='',encoding='utf-8') as stream:
        writer=csv.DictWriter(stream,fieldnames=list(data[0]),lineterminator='\n');writer.writeheader();writer.writerows(data)
write_csv('geography-year.csv',rows);write_csv('national-trend.csv',national);write_csv('latest-state-shares.csv',latest)
print(json.dumps({'geography_year_rows':len(rows),'national_rows':len(national),'latest_state_dc_rows':len(latest),'missing_geography_years':19,'national_2025':national[-1],'reported_overall_change_2024_2025_percent':100*(745652/771480-1),'top_state_shares':latest[:3]},indent=2))
