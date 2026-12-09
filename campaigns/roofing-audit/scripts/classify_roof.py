import re
STRIP=re.compile(r'under (one|1) roof|roof ?top (unit|tent|bar|deck|restaurant)s?|rooftop units?|roof racks?|raise the roof|over your head',re.I)
ROOF=[r'\broof(?!top)',r'shingle',r'\bre-?roof',r'\btpo\b',r'\bepdm\b',r'\bslate\b',r'standing seam',r'roofer']
CLEAN=[r'roof cleaning',r'soft ?wash',r'pressure wash',r'power wash',r'moss removal',r'gutter cleaning']
OTHER={
 'siding/windows/gutters':[r'\bsiding\b',r'\bwindows?\b',r'\bgutters?\b',r'\bdoors?\b',r'exterior'],
 'general construction':[r'general contract',r'remodel',r'renovation',r'design[- ]?build',r'new construction',r'home builder',r'construction manage',r'\bkitchens?\b',r'\bbathrooms?\b',r'additions'],
 'solar':[r'\bsolar\b',r'photovoltaic',r'\bpanels\b'],
 'hvac/plumbing':[r'\bhvac\b',r'plumb',r'air condition',r'furnace',r'heating'],
 'painting':[r'painting',r'painters?\b'],
 'waterproofing/restoration':[r'waterproof',r'water damage',r'restoration',r'mold',r'masonry',r'foundation'],
 'insurance/claims':[r'public adjust',r'insurance (claim|agency|agent)',r'adjuster',r'claims? (consult|help)'],
 'inspection/consulting':[r'home inspect',r'inspection services',r'consult(ing|ant)',r'engineering',r'forensic',r'expert witness',r'architect'],
 'supplier/manufacturer':[r'distribut',r'wholesale',r'manufactur',r'supply (house|company|co\b)',r'roofing supply',r'building (supply|materials)',r'our products',r'product (line|catalog)',r'find a (contractor|dealer|distributor)',r'become a (dealer|distributor|contractor)',r'warranty registration',r'spec(ification)? sheets?',r'where to buy'],
 'software/marketing':[r'software',r'\bsaas\b',r'\bcrm\b',r'marketing (agency|for)',r'lead generation',r'\bseo\b',r'for roofers',r'for roofing (contractors|companies)',r'websites? for',r'coaching',r'estimat(ing|or) software',r'aerial measurement'],
 'real estate/property mgmt':[r'real estate',r'property management',r'realtor',r'homes for sale',r'apartments?'],
 'cleaning':CLEAN,
}
SERVICE=[r'\binstall',r'\brepair',r'replace',r'free (estimate|inspection|quote)',r'emergency',r'\blicensed\b',r'\binsured\b',r'\bserving\b',r'service area',r'call (us|now|today)',r'schedule',r'contractor',r'our (crew|team)',r'warranty']
SHOP=[r'add to cart',r'shop now',r'checkout',r'\bmy cart\b',r'free shipping',r'\bview cart\b']
BOT=[r'verify(ing)? you are (a )?human',r'just a moment',r'checking your browser',r'enable javascript and cookies',r'attention required',r'access denied',r'captcha',r'ddos protection',r'security check']
DEAD=[r'[\u4e00-\u9fff]{4}',r'\bdaftar\b',r'\btoto\b',r'gacor',r'pokies',r'bluehost',r'just another wordpress site',r'log into facebook',r'does not exist on this server',r'temporarily unavailable',r'currently offline',r'phpmyadmin',r'lost redirection',r'renew this domain',r'domain registration has expired',r'explore domains',r'welcome to your new website',r'this domain is already registered',r'domain (is )?(for sale|may be for sale)',r'buy this domain',r'parked',r'hugedomains',r'domain has expired',r'account (has been )?suspended',r'domain is suspended',r'coming soon',r'under construction',r'default web site page',r'welcome to nginx',r'casino',r'togel',r'\bslot (gacor|online)',r'situs ',r'judi ']
def hits(p,t): return sum(len(re.findall(x,t)) for x in p)
def anyp(p,t): return any(re.search(x,t) for x in p)
def parts(rec):
    f=lambda s: STRIP.sub(' ',(s or '').lower())
    return f(rec.get('title')),f(rec.get('meta')),f(' | '.join(rec.get('headings') or [])),f(' | '.join(rec.get('links') or [])),f(rec.get('text'))
def score(P,pats):
    t,m,h,l,b=P
    s=4*min(hits(pats,t),3)+3*min(hits(pats,m),4)+2*min(hits(pats,h),6)+1.5*min(hits(pats,l),6)+0.25*min(hits(pats,b),20)
    return s,(anyp(pats,t) or anyp(pats,m)),(anyp(pats,h) or anyp(pats,l))
def classify(rec):
    P=parts(rec); t,m,h,l,b=P; tm=t+' '+m
    allt=' '.join(P); n=len(allt.strip())
    if rec.get('error') and not rec.get('text') and not t: return 'UNREADABLE','Could not load: '+rec['error'],{}
    if n<90: return 'UNREADABLE','No readable text (script-only or blank page)',{}
    raw=(rec.get('text') or '')
    if raw and raw.count('\ufffd')>0.02*len(raw): return 'UNREADABLE','Garbled/compressed response',{}
    head=(tm+' '+b[:500])
    if anyp(DEAD,head) and not anyp(ROOF,tm+' '+h): return 'DEAD SITE','Parked, for sale, suspended, placeholder or hijacked domain',{}
    if anyp(BOT,head) and n<1200 and not anyp(ROOF,allt): return 'UNREADABLE','Bot-check page',{}
    rs,rtop,rnav=score(P,ROOF)
    others={k:score(P,p) for k,p in OTHER.items()}
    topk=max(others,key=lambda k:others[k][0]); os_=others[topk][0]
    info={'roof_score':round(rs,1),'roof_in_title_meta':rtop,'roof_in_nav':rnav,'top_other':topk,'other_score':round(os_,1),'chars':n}
    if rs==0:
        if n<600: return 'THIN','Thin page, no roofing words',info
        return 'NO ROOFING','No roofing on the page. Looks like: '+topk,info
    # roof-cleaning businesses
    cl=hits(CLEAN,allt); rf_noclean=hits(ROOF,re.sub('|'.join(CLEAN),' ',allt))
    if cl>=3 and cl>=rf_noclean*0.7 and not re.search(r'roof(ing)? (repair|replacement|install)|roofing contractor|re-?roof',allt):
        return 'ADJACENT','Roof cleaning / pressure washing, not roofing work',info
    # supplier / manufacturer
    svc_frame=re.search(r'roofing contractor|roofers?\b|roof(ing)? (repair|replacement|installation|services|company|experts?)|re-?roof|we install|licensed|insured|free (estimate|inspection)|\binstall(s|ation|er|ers)?\b|protect your home',tm)
    sup_title=re.search(r'suppl(y|ies)|\blumber\b|manufactur|distribut|wholesale|\btools?\b|\bproducts\b|building materials|metal (sales|supply)|carports?',t)
    sup_meta=re.search(r'manufactur(es|er|ers|ing)|distribut(or|ors|es)|wholesale|for contractors|shipped|\btools?\b|our products|building materials|\blumber\b',m)
    lk=l
    sup_links=(re.search(r'\bproducts\b',lk) and re.search(r'colors|carports|catalog|distributor|dealer|cart|shop',lk)) or re.search(r'applicator|tech(nical)? documents|find a (contractor|installer|dealer)|become a (dealer|distributor)|where to buy|product data|spec sheets?',lk)
    sup_strict=re.search(r'\bwe manufacture|manufactures\b|manufacturer of|leading manufacturer|premier manufacturer|distributor of|wholesale|helps roofing contractors|for (roofing )?contractors|\blumber\b|hardware|cut to (your )?length|rolled in|accessories for',m)
    consult=re.search(r'advisory|consultants?\b|consulting|engineering firm|technology associates|forensic|expert witness',tm) and not re.search(r'roofing contractor|roofers?\b|roof (repair|replacement|installation)|contractor|construction|installs?\b|installation|roofing company|crews',tm)
    if consult: return 'NOT ROOFER','Consultant / advisory / engineering firm',info
    if (sup_title or sup_strict or ((sup_meta or sup_links) and not re.search(r'roof',tm))) and not svc_frame:
        return 'NOT ROOFER','Supplier / manufacturer / material seller',info
    if sup_title and re.search(r'suppl(y|ies)|\blumber\b|building materials|wholesale|distribut',t) and not re.search(r'roofing contractor|roofers?\b|roof (repair|replacement)',t):
        return 'NOT ROOFER','Supplier / manufacturer / material seller',info
    shop=hits(SHOP,allt)
    if shop>=3 and not re.search(r'contractor|install|repair|replace|roof',tm):
        return 'NOT ROOFER','Online store',info
    HARD=('supplier/manufacturer','software/marketing','insurance/claims','inspection/consulting','real estate/property mgmt')
    if topk in HARD and os_>=rs*1.0 and not (rtop and re.search(r'roofing|roofer|roof (repair|replacement)',tm)):
        return 'NOT ROOFER','Appears to be %s'%topk,info
    if rtop and rs>=os_*0.8: return 'ROOFING MAIN','Roofing leads the title/description',info
    if rtop: return 'ROOFING SERVICE','Roofing in title/description alongside %s'%topk,info
    if rnav and rs>=4: return 'ROOFING SERVICE','Roofing is a listed service alongside %s'%topk,info
    if rnav and re.search(r'roofing|roof (repair|replacement|maintenance|installation|coating|restoration)',h+' '+l): return 'ROOFING SERVICE','Roofing listed in the site menu/headings alongside %s'%topk,info
    if rs>=3: return 'PASSING','Roofing only mentioned in body text (%s leads)'%topk,info
    if n<600: return 'THIN','Thin page, stray roofing word',info
    return 'NO ROOFING','Only a stray roofing word. Looks like: '+topk,info
