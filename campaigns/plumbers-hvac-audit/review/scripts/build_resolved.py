import csv,json,sys,collections
SP='.'
sys.path.insert(0,SP+'/rev/scripts')
from classify_page import classify_page
recs=json.load(open(SP+'/rev/merged.json'))
KEEP_SECONDARY={'electrical','general construction','facilities mgmt','fuel delivery','handyman'}
def decide(dom):
    r=recs.get(dom)
    if not r: return 'UNRESOLVED','No readable website / no domain',''
    v=classify_page(r); lab,why=v[0],v[1]; info=v[2] if len(v)>2 and isinstance(v[2],dict) else {}
    if lab=='UNREADABLE': return 'UNRESOLVED',why,lab
    if lab=='MAIN TRADE': return 'KEEP',why,lab
    if lab=='ALSO OFFERS':
        if info.get('top_other') in KEEP_SECONDARY: return 'KEEP',why+' (multi-trade contractor)',lab
        return 'ADJACENT',why,lab
    return 'REMOVE',why,lab
rows=list(csv.DictReader(open(SP+'/audit/out/plumbers_hvac_REVIEW.csv',encoding='utf-8-sig')))
fields=list(rows[0].keys())+['Page verdict']
out=collections.defaultdict(list)
for r in rows:
    d,why,lab=decide(r['Domain'])
    r2=dict(r); r2['Audit']={'KEEP':'KEEP','REMOVE':'REMOVE','ADJACENT':'ADJACENT','UNRESOLVED':'UNRESOLVED'}[d]
    r2['Why']=why; r2['Page verdict']=lab; out[d].append(r2)
def w(name,rs):
    with open(SP+'/rev/out/'+name,'w',newline='',encoding='utf-8') as f:
        wr=csv.DictWriter(f,fieldnames=fields); wr.writeheader(); wr.writerows(rs)
for k,n in [('KEEP','review_resolved_KEEP.csv'),('REMOVE','review_resolved_REMOVE.csv'),('ADJACENT','review_resolved_ADJACENT.csv'),('UNRESOLVED','review_resolved_UNRESOLVED.csv')]:
    w(n,out[k]); print(k,len(out[k]))
# FINAL files
base=list(csv.DictReader(open(SP+'/audit/out/plumbers_hvac_KEEP.csv',encoding='utf-8-sig')))
rem=list(csv.DictReader(open(SP+'/audit/out/plumbers_hvac_REMOVED.csv',encoding='utf-8-sig')))
for r in base: r['Page verdict']=''
for r in rem: r['Page verdict']=''
w('FINAL_KEEP.csv',base+out['KEEP'])
w('FINAL_REMOVED.csv',rem+out['REMOVE'])
print('FINAL_KEEP',len(base)+len(out['KEEP']),'FINAL_REMOVED',len(rem)+len(out['REMOVE']))
open(SP+'/rev/out/domains_FINAL_KEEP.txt','w').write('\n'.join(sorted({r['Domain'] for r in base+out['KEEP'] if r['Domain']}))+'\n')
open(SP+'/rev/out/domains_FINAL_REMOVED.txt','w').write('\n'.join(sorted({r['Domain'] for r in rem+out['REMOVE'] if r['Domain']}))+'\n')
