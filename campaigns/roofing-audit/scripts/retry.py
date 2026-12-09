import sys,json,time
sys.path.insert(0,'./rev/scripts')
from fetch import fetch
from concurrent.futures import ThreadPoolExecutor
SP='.'
doms=[d.strip() for d in open(SP+'/roof/data/retry_domains.txt') if d.strip()]
def go(d):
    r=fetch('www.'+d); r['domain']=d; r['via']='www-retry'; return r
t0=time.time()
with ThreadPoolExecutor(max_workers=24) as ex, open(SP+'/roof/retry.jsonl','w') as f:
    for r in ex.map(go,doms): f.write(json.dumps(r)+'\n')
print('retry done %.0fs'%(time.time()-t0))
