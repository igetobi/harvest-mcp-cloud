import csv,json,re,sys,collections,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from classify_roof import classify
from apollo_signals import apollo_evidence
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
recs=json.load(open('merged.json'))
for fn in ('render.jsonl','render2.jsonl'):
    if os.path.exists(fn):
        for l in open(fn):
            r=json.loads(l)
            if not r.get('error') and (r.get('text') or r.get('title')): recs[r['domain']]=r
MAN=json.load(open('manual.json')) if os.path.exists('manual.json') else {}
FOREIGN=re.compile(r'\.(ca|uk|au|nz|fr|de|es|it|nl|ie|mx|br|in|za|pk|ec|ve|ch|be|at|se|no|dk|pl|pt|jp|kr|cn|cl|ar|pe|group)$')
def dom(u):
    u=(u or '').strip().lower(); u=re.sub(r'^https?://','',u); u=re.sub(r'^www\.','',u); return u.split('/')[0].split('?')[0].split(':')[0]
rows=list(csv.DictReader(open('data/master.csv',encoding='utf-8-sig')))
out=collections.defaultdict(list); why=collections.Counter()
for r in rows:
    d=dom(r['Website']); rec=recs.get(d)
    strong,ev,neg=apollo_evidence(r)
    lab,reason=(classify(rec)[:2] if rec else ('UNREADABLE','No website in Apollo'))
    if d in MAN: lab,reason=MAN[d]
    namer=bool(re.search(r'roof',r['Company Name'],re.I))
    if d and FOREIGN.search(d): g='EXCLUDE'; reason='Non-US website ('+d.rsplit('.',1)[1]+'). '+reason
    elif lab in('ROOFING MAIN','ROOFING SERVICE'): g='ROOFING'
    elif lab=='PASSING': g='ROOFING' if namer else 'EXCLUDE'
    elif lab in('NOT ROOFER','NO ROOFING','ADJACENT','NOT ROOFER (manual)'): g='EXCLUDE'
    elif lab=='DEAD SITE': g='HOLD'
    else: # UNREADABLE / THIN
        err=(rec or {}).get('error','')
        if err.startswith('dns'): g='HOLD'; reason='Domain does not resolve. '+reason
        elif strong and not neg: g='ROOFING_UNVERIFIED'; reason='Website unreadable; Apollo: '+'; '.join(ev)
        else: g='HOLD'; reason='Website unreadable and Apollo evidence weak ('+('; '.join(ev) or 'none')+')'
    r2=dict(r); r2['Roofing check']=g; r2['Website verdict']=lab; r2['Reason']=reason; r2['Domain']=d
    out[g].append(r2); why[(g,lab)]+=1
fields=['Roofing check','Website verdict','Reason','Domain']+list(rows[0].keys())
names={'ROOFING':'ROOFING_verified.csv','ROOFING_UNVERIFIED':'ROOFING_unverified_site_unreadable.csv','HOLD':'HOLD_dead_or_no_evidence.csv','EXCLUDE':'EXCLUDE_not_roofing.csv'}
for g,n in names.items():
    with open('out/'+n,'w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=fields); w.writeheader(); w.writerows(out[g])
    print(g,len(out[g]),n)
for k,v in sorted(why.items(),key=lambda x:-x[1])[:20]: print(k,v)
