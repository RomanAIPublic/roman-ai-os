#!/usr/bin/env python3
"""Score only evidenced, complete rubrics; never fill unknowns automatically."""
import argparse, json, sys, pathlib

WEIGHTS={
    'software': {'correctness':30,'requirements':20,'regression_security':20,'maintainability':15,'efficiency':15},
    'creative': {'audience_offer_relevance':25,'brief_specific_originality':25,'narrative_clarity':20,'execution_quality':20,'measurement_design':10},
    'client': {'scope_compliance':30,'qa_evidence':25,'timeliness':15,'change_control':15,'handoff_clarity':15},
}

def evaluate(obj):
    kind=obj.get('category')
    if kind not in WEIGHTS: return {'status':'INVALID_CATEGORY','expected':list(WEIGHTS)}
    if obj.get('critical_gates_passed') is not True:
        return {'status':'BLOCKED_OR_UNKNOWN_GATES','reason':'Critical gates must be verified true; no numeric quality score.'}
    values=obj.get('scores') or {}
    evidence=obj.get('evidence') or {}
    missing=[]
    for key in WEIGHTS[kind]:
        val=values.get(key)
        if not isinstance(val,(int,float)) or isinstance(val,bool) or not (0<=val<=5): missing.append(key+':score')
        if not isinstance(evidence.get(key),str) or not evidence[key].strip(): missing.append(key+':evidence')
    if missing: return {'status':'INSUFFICIENT_EVIDENCE','missing':missing}
    score=sum(WEIGHTS[kind][key]*values[key]/5 for key in WEIGHTS[kind])
    return {'status':'SCORED','category':kind,'score_out_of_100':round(score,2),'formula':'sum(weight_i * score_i / 5)','note':'Rubrica este propusă; scorul nu dovedește impactul de business.'}

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('input_json');a=p.parse_args()
    obj=json.loads(pathlib.Path(a.input_json).read_text(encoding='utf-8'))
    result=evaluate(obj)
    print(json.dumps(result,ensure_ascii=False,indent=2))
    sys.exit(0 if result['status']=='SCORED' else 1)
