import csv,sys,collections,re,os
sys.path.insert(0,'./audit/scripts')
from classify2 import classify
csv.field_size_limit(10**8)
SP='.'
OUT=SP+'/audit/out'; os.makedirs(OUT,exist_ok=True)
rdr=csv.DictReader(open(SP+'/audit/data/master.csv',encoding='utf-8-sig',errors='replace'))
cols=list(rdr.fieldnames); rows=list(rdr)
def dom(u):
    u=(u or '').strip().lower(); u=re.sub(r'^https?://','',u); u=re.sub(r'^www\.','',u); return u.split('/')[0]
seen=collections.Counter(dom(x['Website']) for x in rows if x['Website'].strip())
newcols=['Audit','Trade','Why','Domain','Duplicate domain']+cols
allrows=[]
for x in rows:
    b,w,t=classify(x)
    d=dom(x['Website'])
    y={'Audit':b,'Trade':t,'Why':w,'Domain':d,'Duplicate domain':'yes' if d and seen[d]>1 else ''}
    y.update(x); allrows.append(y)
def write(path,data):
    with open(path,'w',newline='',encoding='utf-8') as f:
        wr=csv.DictWriter(f,fieldnames=newcols); wr.writeheader(); wr.writerows(data)
keep=[y for y in allrows if y['Audit']=='KEEP']
rev=[y for y in allrows if y['Audit']=='REVIEW']
rem=[y for y in allrows if y['Audit']=='REMOVE']
write(OUT+'/plumbers_hvac_ALL_audited.csv',allrows)
write(OUT+'/plumbers_hvac_KEEP.csv',keep)
write(OUT+'/plumbers_hvac_REVIEW.csv',rev)
write(OUT+'/plumbers_hvac_REMOVED.csv',rem)
open(OUT+'/domains_KEEP.txt','w').write('\n'.join(sorted({y['Domain'] for y in keep if y['Domain']}))+'\n')
open(OUT+'/domains_REMOVED.txt','w').write('\n'.join(sorted({y['Domain'] for y in rem if y['Domain']}))+'\n')
print('rows total',len(allrows),'| KEEP',len(keep),'| REVIEW',len(rev),'| REMOVE',len(rem),'| sum',len(keep)+len(rev)+len(rem))
print('trade split (KEEP):',dict(collections.Counter(y['Trade'] or '(unlabelled)' for y in keep)))
print('duplicate-domain rows:',sum(1 for y in allrows if y['Duplicate domain']))
