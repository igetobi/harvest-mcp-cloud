import csv,json,re,sys,collections
SP='.'
dec=json.load(open(SP+'/full/decision.json'))
recs=json.load(open(SP+'/full/merged.json'))
def S(x): return set(x.split())
# manual calls from reading each flagged site (see REPORT)
RESTORE=S('''westtechs.com notch.com vernesplumbing.com baymechanical.com completecarehvacservices.com rmshvac.com glennscommercial.com dtaylorac.com vrfsc.com endurcompanies.com callaquaclear.com nwkentmech.com phoenixmechanical.net janesradiant.com ndemandllc.com skytownmechanical.com conmechinc.com fourseasonscorp.com pmchvac.com robwestplumbing.com austinhvactx.com gktrefrigeration.com toptechrefrigeration.com jackrich.com smemechanical.com walkerwhitemechanical.com seasonairinc.com diverseak.com a-bearrefrigeration.com''')
KEEP_UNVERIFIED=S('''snovalleyprocess.com skihi.com dmgn.com coscohawaii.com appliedclimate.com northwestcontrol.com trilogyplumbing.com gulfcoastaircare.com mwequipmentgroup.com theconticorporation.com novafireice.com''')
ADJ=S('''architectmechanical.com acscompanies.com lyonshtmtl.com gmppiping.com celticsheetmetal.net luthesheetmetal.com jjsheetmetalny.com ram-mechanical.com industrialprocesspiping.net ductdiagnostics.com ductdoctorlouisiana.com njairduct.com betterair.net airductprovb.com carolinaqualityair.com concordfp.com cherokeyfireprotection.com nulinepf.com afirepro.com afpmd.com reliancefire.com coxfire.com absolutefp.com gartner-refrig.com industrialrefrigserv.com gwayrefrigeration.com tonysrefrigeration.com acrspecialists.com rsiclimate.com drennan.on.ca nashvillerefrigeration.com vprefrigeration.com coast2coastrefrigeration.com fastfixllc.com almservicecompany.com caspersservice.com goodwintucker.com kitchenrepair24.com kpmechanicalservices.com alphaomegarepair.com landielectric.com towerperformance.com drainagesolutionsfl.com''')
final={}
for d,(l,w) in dec.items():
    if l=='REMOVE':
        g='RESTORE' if d in RESTORE else 'KEEP_UNVERIFIED' if d in KEEP_UNVERIFIED else 'ADJACENT' if d in ADJ else 'REMOVE'
    elif l=='REFRIGERATION': g='ADJACENT'
    elif l=='CONFIRMED': g='ADJACENT' if d in ADJ else 'VERIFIED'
    elif l=='ADJACENT': g='ADJACENT'
    else: g='UNVERIFIED'   # INCONCLUSIVE + UNVERIFIED
    if g=='RESTORE': g='VERIFIED'
    if g=='KEEP_UNVERIFIED': g='UNVERIFIED'
    final[d]=(g,w)
print(collections.Counter(v[0] for v in final.values()))
def dom(u):
    u=(u or '').strip().lower(); u=re.sub(r'^https?://','',u); u=re.sub(r'^www\.','',u); return u.split('/')[0].split('?')[0].split(':')[0]
rows=[]
for fn in ['FINAL_KEEP_NEW_only.csv','FINAL_KEEP_possible_dup_phone.csv']:
    rows+=list(csv.DictReader(open(SP+'/dup/'+fn,encoding='utf-8')))
fields=list(rows[0].keys())+['Website check','Website check detail']
outs=collections.defaultdict(list)
for r in rows:
    d=dom(r['Domain'] or r['Website']); g,w=final.get(d,('UNVERIFIED','not fetched'))
    r['Website check']=g; r['Website check detail']=w; outs[g].append(r)
names={'VERIFIED':'ENRICH_verified.csv','UNVERIFIED':'ENRICH_unverified_site_unreadable_or_thin.csv','ADJACENT':'EXCLUDE_adjacent_trades.csv','REMOVE':'EXCLUDE_not_plumbing_hvac.csv'}
for g,n in names.items():
    with open(SP+'/full/'+n,'w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=fields); w.writeheader(); w.writerows(outs[g])
    print(g,len(outs[g]),n)
