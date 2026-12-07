import re,json

PLUMB=[r'plumb',r'\bdrains?\b',r'sewer',r'water heater',r'tankless',r're-?pip',r'rooter',r'backflow',r'hydro[- ]?jet',r'gas line',r'water line',r'trenchless',r'pipe (repair|lining|replacement)']
HVAC=[r'hvac',r'\bheating\b(?! oil)',r'furnace',r'air[- ]?condition',r'\bac (repair|install|service|unit)',r'\ba/c\b',r'\bcooling\b',r'heat pump',r'ductless',r'mini[- ]?split',r'boiler',r'ventilat',r'duct ?work',r'indoor air quality',r'thermostat',r'geothermal',r'heating and (cooling|air)',r'heating & (cooling|air)']
MECHP=[r'mechanical contractor',r'mechanical (services?|systems?|company|inc|corp)\b',r'\bmep\b',r'steamfit',r'pipefit']
TRADE=PLUMB+HVAC+MECHP
REFRIG=[r'refrigerat',r'walk-?in',r'ice machine',r'cold storage']
OTHER={
 'electrical':[r'\belectric(al|ian|ians)?\b',r'\bwiring\b',r'generator'],
 'roofing':[r'\broof',r'\bsiding\b',r'\bgutter'],
 'solar':[r'\bsolar\b',r'photovoltaic'],
 'landscaping':[r'landscap',r'\blawn\b',r'irrigation',r'tree (service|removal)',r'sprinkler'],
 'pest':[r'pest control',r'exterminat'],
 'cleaning/restoration':[r'janitorial',r'carpet clean',r'water damage',r'restoration',r'mold (remediation|removal)',r'disaster',r'power wash',r'\bmaid\b',r'duct clean'],
 'waterproofing/foundation':[r'waterproof',r'foundation repair',r'crawl ?space',r'basement'],
 'general construction':[r'general contract',r'remodel',r'design[- ]?build',r'\bconcrete\b',r'paving',r'\bmasonry\b',r'new construction',r'home builder',r'construction manage'],
 'fuel delivery':[r'heating oil',r'oil delivery',r'fuel delivery',r'\bpropane\b',r'fuel oil',r'petroleum',r'diesel'],
 'engineering/consulting':[r'consulting engineer',r'engineering (firm|services)',r'\bcommissioning\b',r'architect',r'energy audit',r'\bconsultan'],
 'supplier/manufacturer':[r'distributor',r'wholesale',r'manufactur',r'supply house',r'our products',r'authorized dealer',r"manufacturers'? rep",r'parts (and|&) supplies'],
 'manufacturer cues':[r'find a (dealer|contractor|distributor|installer)',r'become a (dealer|distributor)',r'where to buy',r'warranty registration',r'spec(ification)? sheets?',r'product (line|catalog)',r'design and manufactur',r'\boem\b',r'\bseries\b'],
 'coaching/marketing for contractors':[r'coaching',r'workshop',r'mastermind',r'marketing (agency|services) for',r'lead generation',r'websites? for (contractors|plumbers|hvac)',r'\bseo\b',r'for contractors'],
 'well drilling':[r'well drilling',r'water well',r'drilling'],
 'food-service equipment':[r'food ?service equipment',r'restaurant equipment',r'commercial kitchen',r'kitchen equipment',r'cooking equipment',r'ice machine'],
 'pool':[r'\bpool\b',r'\bspa\b'],
 'water treatment':[r'water soften',r'water treatment',r'water filtration',r'reverse osmosis',r'water conditioning',r'water purif',r'bottled water',r'salt delivery',r'free water test',r'culligan',r'kinetico',r'rainsoft',r'ecowater',r'water coolers?'],
 'appliance repair':[r'appliance repair'],
 'handyman':[r'handyman'],
 'auto repair':[r'auto repair',r'automotive',r'oil change',r'\btires?\b',r'\bbrakes?\b',r'transmission',r'\bvehicles?\b',r'car care'],
 'school/training':[r'trade school',r'apprentice',r'training (program|center|course)',r'\bschool\b',r'certification (course|class)'],
 'retail/e-commerce':[r'add to cart',r'shop now',r'free shipping',r'\bcart\b',r'online store',r'\bparts\b'],
 'facilities mgmt':[r'facilit(y|ies) (management|maintenance|services)',r'janitorial'],
}
SERVICE=[r'\binstall',r'\brepair',r'maintenance',r'service call',r'schedule (a )?(service|appointment)',r'free (estimate|quote)',r'emergency',r'\blicensed\b',r'\bserving\b',r'service area',r'24/?7',r'tune-?up',r'replacement',r'\bour technicians?\b',r'book (online|now|a)',r'call (us|now|today)']
PRODUCT=[r'add to cart',r'shop now',r'free shipping',r'\bcart\b',r'checkout',r'our products',r'\bbuy\b',r'order (now|online)',r'\bcatalog',r'subscription (box|plan|service)',r'filters? (subscription|delivered)',r'\bdiy\b',r'direct sales']
BOT=[r'verify(ing)? you are (a )?human',r'just a moment',r'checking your browser',r'enable javascript and cookies',r'attention required',r'cloudflare',r'access denied',r'captcha',r'please wait while',r'ddos protection',r'security check']
PARKED=[r'domain (is )?(for sale|may be for sale)',r'this domain',r'buy this domain',r'parked',r'godaddy',r'hugedomains',r'sedo\b',r'domain has expired',r'under construction',r'coming soon',r'default web site page',r'welcome to nginx',r'apache2 (ubuntu )?default']

def hits(pats,t): return sum(len(re.findall(p,t)) for p in pats)
def anyp(pats,t): return any(re.search(p,t) for p in pats)

def score(rec,pats):
    t=(rec.get('title') or '').lower(); m=(rec.get('meta') or '').lower()
    h=' | '.join(rec.get('headings') or []).lower(); l=' | '.join(rec.get('links') or []).lower()
    b=(rec.get('text') or '').lower()
    s=4*min(hits(pats,t),3)+3*min(hits(pats,m),4)+2*min(hits(pats,h),6)+1.5*min(hits(pats,l),6)+0.25*min(hits(pats,b),20)
    top=anyp(pats,t) or anyp(pats,m)
    nav=anyp(pats,h) or anyp(pats,l)
    return s,top,nav

def classify_page(rec):
    t=(rec.get('title') or '').lower(); m=(rec.get('meta') or '').lower()
    all_=' '.join([t,m,' '.join(rec.get('headings') or []).lower(),' '.join(rec.get('links') or []).lower(),(rec.get('text') or '').lower()])
    content=len(all_.strip())
    st=rec.get('status')
    if rec.get('error') and not rec.get('text') and not t:
        return 'UNREADABLE','Could not load: '+rec['error'],{}
    if content<90:
        return 'UNREADABLE','Page had no readable text (script-only site)',{}
    first=(t+' '+m+' '+(rec.get('text') or '')[:400]).lower()
    if anyp(BOT,first) and content<1200 and not anyp(TRADE,all_):
        return 'UNREADABLE','Bot-check page, no business content',{}
    if anyp(PARKED,first) and content<1500 and not anyp(TRADE,all_):
        return 'UNREADABLE','Parked / for-sale / placeholder page',{}
    ts,ttop,tnav=score(rec,TRADE)
    rs,rtop,rnav=score(rec,REFRIG)
    others={k:score(rec,p) for k,p in OTHER.items()}
    topk=max(others,key=lambda k:others[k][0]); os_,otop,onav=others[topk]
    info={'trade_score':round(ts,1),'trade_in_title_meta':ttop,'trade_in_nav':tnav,'top_other':topk,'other_score':round(os_,1)}
    if ts==0 and rs==0:
        return 'NOT TRADE','No plumbing or HVAC mentioned. Looks like: '+topk if os_>0 else 'No plumbing or HVAC mentioned',info
    if ts==0 and rs>0:
        return 'NOT TRADE','Refrigeration only (no plumbing/HVAC mentioned)',info
    # supplier / engineering with no service-provider framing
    if re.search(r'manufactur(er|ing)|\boem\b',t+' '+m) and not re.search(r'contractor|install|repair|service',t+' '+m):
        return 'NOT TRADE','Describes itself as a manufacturer',{}
    full=' '.join([t,m,' '.join(rec.get('headings') or []).lower(),' '.join(rec.get('links') or []).lower(),(rec.get('text') or '').lower()])
    svc_n=hits(SERVICE,full); prod_n=hits(PRODUCT,full)
    info['service_signals']=svc_n; info['product_signals']=prod_n
    if prod_n>=3 and prod_n>=0.5*svc_n:
        return 'NOT TRADE','Sells products rather than providing plumbing/HVAC service (product signals %d vs service %d)'%(prod_n,svc_n),info
    HARD=('supplier/manufacturer','engineering/consulting','auto repair','school/training','retail/e-commerce','food-service equipment','manufacturer cues','coaching/marketing for contractors','well drilling','water treatment')
    if topk in HARD and os_>=ts*0.8 and not ttop:
        return 'NOT TRADE','Appears to be a %s'%topk,info
    if topk in HARD and os_>=ts*1.0:
        return 'NOT TRADE','Appears to be a %s'%topk,info
    if ttop and ts>=os_*0.8:
        return 'MAIN TRADE','Plumbing/HVAC is in the page title or description and leads the page',info
    if ttop:
        return 'ALSO OFFERS','Plumbing/HVAC in title/description but %s weighs more (score %.0f vs %.0f)'%(topk,os_,ts),info
    if tnav and ts>=4:
        return 'ALSO OFFERS','Plumbing/HVAC is a listed service alongside %s'%topk,info
    if ts>=3:
        return 'PASSING MENTION','Plumbing/HVAC mentioned in body text only',info
    return 'NOT TRADE','Only a stray plumbing/HVAC word on the page. Looks like: '+topk,info
