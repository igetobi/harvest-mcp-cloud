import csv,json,re,sys,os,collections
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); os.chdir(os.path.join(HERE,'..'))
from classify_mild import classify_rest,classify_gc,G_HARD
from apollo_mild import evidence
recs=json.load(open('merged.json'))
if os.path.exists('render.jsonl'):
    for l in open('render.jsonl'):
        r=json.loads(l)
        if not r.get('error') and (r.get('text') or r.get('title')): recs[r['domain']]=r
MAN=json.load(open('manual.json')) if os.path.exists('manual.json') else {}
FOREIGN=re.compile(r'\.(ca|uk|au|nz|fr|de|es|it|nl|ie|mx|br|in|za|pk|ec|ve|ch|be|at|se|no|dk|pl|pt|jp|kr|cn|cl|ar|pe)$')
GC_TITLE=r'general contract|construction (company|services|management|group|inc|llc|co\b)|builders?\b|remodel|renovation|design[- ]?build|custom homes?|home ?builder|commercial construction'
def dom(u):
    u=(u or '').strip().lower(); u=re.sub(r'^https?://','',u); u=re.sub(r'^www\.','',u); return u.split('/')[0].split('?')[0].split(':')[0]
for kind,cl in (('rest',classify_rest),('gc',classify_gc)):
    rows=list(csv.DictReader(open(kind+'/data/master.csv',encoding='utf-8-sig')))
    out=collections.defaultdict(list); tally=collections.Counter()
    for r in rows:
        d=dom(r['Website']); rec=recs.get(d)
        strong,ev,neg=evidence(r,kind)
        if rec: lab,why,info=cl(rec)
        else: lab,why,info=('NO WEBSITE','No website in Apollo',{})
        if d in MAN.get(kind,{}): lab,why=MAN[kind][d]; info={}
        if d and FOREIGN.search(d): g='EXCLUDE'; why='Non-US website. '+why
        elif lab in('MAIN','SERVICE','MANUAL KEEP'): g='VERIFIED'
        elif lab=='GC + SPECIALTY':
            g='VERIFIED' if re.search(GC_TITLE,(rec.get('title') or '').lower()) else 'REVIEW'
        elif lab=='WEAK':
            g='UNVERIFIED' if (strong and not neg and info.get('other_score',0)<6) else 'REVIEW'
            if g=='UNVERIFIED': why='Website wording generic; Apollo: '+'; '.join(ev)
        elif lab=='PASSING':
            g='UNVERIFIED' if strong and not neg else 'EXCLUDE'
        elif lab in('NO MATCH','NOT TARGET','SPECIALTY','MANUAL EXCLUDE'): g='EXCLUDE'
        elif lab=='DEAD SITE': g='HOLD'
        else:
            err=(rec or {}).get('error','')
            if err.startswith('dns'): g='HOLD'; why='Domain does not resolve. '+why
            elif strong and not neg: g='UNVERIFIED'; why=('No website; ' if lab=='NO WEBSITE' else 'Website unreadable; ')+'Apollo: '+'; '.join(ev)
            else: g='HOLD'; why=why+' / Apollo evidence weak ('+('; '.join(ev) or 'none')+')'
        r2={'Check':g,'Website verdict':lab,'Reason':why,'Looks like':info.get('top_other','') if info else '','Domain':d}; r2.update(r)
        out[g].append(r2); tally[(g,lab)]+=1
    fields=['Check','Website verdict','Reason','Looks like','Domain']+list(rows[0].keys())
    os.makedirs(kind+'/out',exist_ok=True)
    for g in ('VERIFIED','UNVERIFIED','REVIEW','HOLD','EXCLUDE'):
        with open(f'{kind}/out/{g}.csv','w',newline='',encoding='utf-8') as f:
            w=csv.DictWriter(f,fieldnames=fields); w.writeheader(); w.writerows(out[g])
    print('==',kind,{g:len(v) for g,v in out.items()})
    for k,v in sorted(tally.items(),key=lambda x:-x[1])[:14]: print('  ',k,v)
