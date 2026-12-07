import json,sys,re
SP='.'
sys.path.insert(0,SP+'/rev/scripts')
from classify_page import classify_page
KEEP2={'electrical','general construction','facilities mgmt','fuel delivery','handyman'}
POS=re.compile(r'^(Sells products|Appears to be|Describes itself as a manufacturer)')
def decide(rec):
    v=classify_page(rec); lab,why=v[0],v[1]; info=v[2] if len(v)>2 and isinstance(v[2],dict) else {}
    if lab=='UNREADABLE': return 'UNVERIFIED',why
    if lab=='MAIN TRADE': return 'CONFIRMED',why
    if lab=='ALSO OFFERS':
        return ('CONFIRMED' if info.get('top_other') in KEEP2 else 'ADJACENT'),why
    if lab=='NOT TRADE' and POS.match(why): return 'REMOVE',why
    if lab=='NOT TRADE' and why.startswith('Refrigeration only'): return 'REFRIGERATION',why
    if lab=='NOT TRADE' and 'Looks like:' in why and info.get('top_other') in ('retail/e-commerce','supplier/manufacturer','food-service equipment','water treatment','school/training','coaching/marketing for contractors','manufacturer cues','well drilling','engineering/consulting','pool','landscaping','cleaning/restoration','roofing','solar','appliance repair','waterproofing/foundation') and info.get('other_score',0)>=4: return 'REMOVE',why
    return 'INCONCLUSIVE',why
if __name__=='__main__':
    import collections
    recs=json.load(open(SP+'/full/merged.json'))
    out={d:decide(r) for d,r in recs.items()}
    json.dump(out,open(SP+'/full/decision.json','w'))
    print(collections.Counter(v[0] for v in out.values()))
    for d,(l,w) in out.items():
        if l=='REMOVE': print(d,'|',recs[d]['title'][:55],'|',w[:60])
