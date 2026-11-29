"""Fixed offline fault injection and checker ablation; no live model requests.

The quotation-only comparator deliberately removes subject/status/instruction
checks. It is a diagnostic ablation, not a previous release or a fair general
baseline. Inputs/expected outcomes are frozen separately from this runner.
"""
import argparse
import copy
import hashlib
import json
from datetime import datetime,timezone
from pathlib import Path
from urllib.error import URLError

from .notice_evidence import check_evidence,literal_quote,validate_response,extract_evidence_notice,source_candidates
from .workspace_service import Workspace

ROOT=Path(__file__).resolve().parent.parent

def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()

def quote_only_accepts(raw,notice):
    validate_response(raw,notice)
    block=raw['consequences'][0]
    sentence=notice['sentences'][block['sentence_id']-1]
    quotes=[block[k] for k in ('location_quote','restriction_quote','date_quote') if block[k] is not None]
    quotes += [item['quote'] for item in block['travel_modes']]
    return all(literal_quote(quote,sentence) is not None for quote in quotes)

def run(output):
    output=Path(output)
    if output.exists():raise ValueError('Choose a fresh evidence directory')
    output.mkdir(parents=True)
    path=ROOT/'fixtures/evaluation/release-stress.json'
    spec=json.loads(path.read_text(encoding='utf-8'));rows=[]
    for case in spec['cases']:
        raw=copy.deepcopy(case['raw_reply']);before=quote_only_accepts(raw,case['notice'])
        after=check_evidence(raw,case['notice']);e=case['expected']
        passed=(before==e['quote_only_accepts'] and after['access_status']==e['checked_access_status']
                and bool(after['fields']['restriction'])==e['checked_restriction_present'] and raw==case['raw_reply'])
        rows.append({'id':case['id'],'kind':'synthetic checker ablation','passed':passed,
                     'raw_reply':raw,'quote_only_accepts':before,'checked':after,'expected':e,'model_requests':0})
    empty_attempts=[]
    def forbidden(*args,**kwargs):
        empty_attempts.append(True)
        raise AssertionError('Empty retrieval must stop before transport')
    try:extract_evidence_notice(spec['empty_retrieval'],opener=forbidden)
    except RuntimeError as exc:
        empty={'message':str(exc),'reported_requests':getattr(exc,'requests_made',None)}
    else:empty={}
    rows.append({'id':'empty-retrieval','passed':empty.get('reported_requests')==0 and not empty_attempts,
                 'kind':'synthetic unsupported subject','observed':empty,'transport_attempts':len(empty_attempts),'model_requests':0})
    attempts=[]
    def refused(request,timeout):
        attempts.append({'endpoint':request.full_url,'timeout':timeout})
        raise URLError('deliberately simulated connection refusal')
    workspace=Workspace(ROOT,opener=refused)
    failed=workspace.draft_koigen_notice({'notice_id':'hamar-koigen-footpath'})
    request=copy.deepcopy(spec['manual_scenario']);request['modeled_section_confirmation']=False
    try:workspace.assess(request)
    except ValueError as exc:gate={'blocked':True,'message':str(exc)}
    else:gate={'blocked':False}
    request['modeled_section_confirmation']=True
    result=workspace.assess(request);route=result['journeys'][0]
    distances=[route[k] for k in ('baseline_metres','metres','change_metres')]
    good=(failed['state']=='failed' and failed['failure']['kind']=='ollama_unavailable'
          and 'fields' not in failed and len(attempts)==1 and gate['blocked'] and distances==spec['expected_manual_metres'])
    rows.append({'id':'model-refusal','kind':'injected transport failure; no actual socket opened','passed':good,
                 'draft_result':failed,'unconfirmed_gate':gate,'confirmed_manual_metres':distances,
                 'fake_transport_attempts':len(attempts),'live_model_requests':0})
    workspace.ai_control({'enabled':False});before=len(attempts)
    try:workspace.draft_koigen_notice({'notice_id':'hamar-koigen-footpath'})
    except ValueError as exc:pause={'blocked':True,'message':str(exc)}
    else:pause={'blocked':False}
    manual=workspace.assess(request)['journeys'][0]
    lengths=[manual[k] for k in ('baseline_metres','metres','change_metres')]
    rows.append({'id':'ai-pause','kind':'backend stop control','passed':pause['blocked'] and len(attempts)==before and lengths==spec['expected_manual_metres'],
                 'observed':pause,'additional_transport_attempts':len(attempts)-before,'manual_metres':lengths,'live_model_requests':0})
    report={'id':spec['id'],'recorded_at_utc':datetime.now(timezone.utc).isoformat(),'scope':spec['scope'],
            'fixture_sha256':sha(path),'code_sha256':{name:sha(ROOT/name) for name in ('harness/release_stress.py','harness/notice_evidence.py','harness/workspace_service.py')},
            'summary':{'passed':sum(row['passed'] for row in rows),'total':len(rows),'live_model_requests':0,
                       'literal_only_accepts_two_negative_diagnostics':all(row['quote_only_accepts'] for row in rows[1:3]),
                       'full_checker_withholds_two_negative_statuses':all(row['checked']['access_status']=='unknown' for row in rows[1:3]),
                       'supported_control_retained':rows[0]['checked']['access_status']=='closed'},'results':rows,
            'interpretation':'Mechanism-level offline diagnostics using authored replies and injected transport. Not a live attack, human usability study, new model comparison or estimate of general safety/accuracy.'}
    (output/'results.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    lines=['# Release stress diagnostics','',report['interpretation'],'',
           '| Case | Passed | Observation |','| --- | --- | --- |']
    for row in rows:
        observation=('quotation-only accepts; full checker status '+row['checked']['access_status']) if 'checked' in row else json.dumps({k:v for k,v in row.items() if k in ('transport_attempts','fake_transport_attempts','confirmed_manual_metres','additional_transport_attempts','manual_metres')})
        lines.append('| '+row['id']+' | '+str(row['passed'])+' | '+observation+' |')
    (output/'summary.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    print(json.dumps(report['summary']));return all(row['passed'] for row in rows)

def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--output',required=True,type=Path)
    args=parser.parse_args();raise SystemExit(0 if run(args.output) else 1)

if __name__=='__main__':main()
