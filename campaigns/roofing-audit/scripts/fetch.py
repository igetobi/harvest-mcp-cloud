import sys,os,ssl,json,re,time,urllib.request,urllib.error,socket
from html.parser import HTMLParser
from concurrent.futures import ThreadPoolExecutor,as_completed
SP='.'
OUT=os.environ.get('FETCH_OUT',SP+'/rev/fetch.jsonl')
UA='list-audit/1.0 (checking what a business does; one request per site)'
cafile='/root/.ccr/ca-bundle.crt'
ctx=ssl.create_default_context(cafile=cafile) if os.path.exists(cafile) else ssl.create_default_context()

class P(HTMLParser):
    def __init__(s):
        super().__init__(convert_charrefs=True)
        s.title='';s.meta=[];s.h=[];s.a=[];s.txt=[];s._in=None;s._skip=0;s._buf=''
    def handle_starttag(s,t,a):
        a=dict(a)
        if t in('script','style','noscript','svg'): s._skip+=1
        if t=='title': s._in='title'; s._buf=''
        elif t in('h1','h2','h3'): s._in='h'; s._buf=''
        elif t=='a': s._in='a'; s._buf=''
        elif t=='meta':
            n=(a.get('name') or a.get('property') or '').lower()
            if n in('description','og:description','keywords','og:title','twitter:description') and a.get('content'):
                s.meta.append(a['content'].strip())
    def handle_endtag(s,t):
        if t in('script','style','noscript','svg') and s._skip: s._skip-=1
        if t=='title' and s._in=='title': s.title=re.sub(r'\s+',' ',s._buf).strip(); s._in=None
        elif t in('h1','h2','h3') and s._in=='h':
            v=re.sub(r'\s+',' ',s._buf).strip()
            if v: s.h.append(v[:140])
            s._in=None
        elif t=='a' and s._in=='a':
            v=re.sub(r'\s+',' ',s._buf).strip()
            if 2<len(v)<60: s.a.append(v)
            s._in=None
    def handle_data(s,d):
        if s._skip: return
        if s._in: s._buf+=d
        d=d.strip()
        if d: s.txt.append(d)

def fetch(dom):
    rec={'domain':dom,'status':None,'final':'','error':'','title':'','meta':'','headings':[],'links':[],'text':''}
    for scheme in ('https://','http://'):
        try:
            req=urllib.request.Request(scheme+dom,headers={'User-Agent':UA,'Accept':'text/html,*/*;q=0.8','Accept-Language':'en-US,en;q=0.8'})
            with urllib.request.urlopen(req,timeout=14,context=ctx) as r:
                raw=r.read(600000); rec['status']=r.status; rec['final']=r.geturl()
                ct=r.headers.get('Content-Type','')
                cs=re.search(r'charset=([\w-]+)',ct); enc=cs.group(1) if cs else 'utf-8'
            try: html=raw.decode(enc,errors='replace')
            except Exception: html=raw.decode('utf-8',errors='replace')
            p=P()
            try: p.feed(html)
            except Exception: pass
            rec['title']=p.title[:200]; rec['meta']=' | '.join(dict.fromkeys(p.meta))[:600]
            rec['headings']=list(dict.fromkeys(p.h))[:25]; rec['links']=list(dict.fromkeys(p.a))[:90]
            rec['text']=re.sub(r'\s+',' ',' '.join(p.txt))[:5000]
            rec['error']=''
            return rec
        except urllib.error.HTTPError as e:
            rec['status']=e.code; rec['error']='http %d'%e.code
            if scheme=='https://' and e.code in (403,429,503): 
                return rec   # blocked / unavailable: do not push further
        except urllib.error.URLError as e:
            rec['error']=('dns' if isinstance(e.reason,socket.gaierror) else 'ssl' if isinstance(e.reason,ssl.SSLError) else 'conn: '+str(e.reason)[:60])
        except Exception as e:
            rec['error']=type(e).__name__+': '+str(e)[:60]
    return rec

if __name__=='__main__':
    doms=[d.strip() for d in open(sys.argv[1]) if d.strip()]
    done=set()
    if os.path.exists(OUT):
        for l in open(OUT):
            try: done.add(json.loads(l)['domain'])
            except Exception: pass
    todo=[d for d in doms if d not in done]
    print('to fetch:',len(todo),'already done:',len(done),flush=True)
    t0=time.time(); n=0
    with ThreadPoolExecutor(max_workers=int(sys.argv[2]) if len(sys.argv)>2 else 16) as ex, open(OUT,'a') as f:
        futs={ex.submit(fetch,d):d for d in todo}
        for fu in as_completed(futs):
            rec=fu.result(); f.write(json.dumps(rec)+'\n'); f.flush(); n+=1
            if n%100==0: print('%d/%d  %.0fs'%(n,len(todo),time.time()-t0),flush=True)
    print('DONE',n,'in %.0fs'%(time.time()-t0),flush=True)
