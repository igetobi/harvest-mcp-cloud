import re
# ---------- shared ----------
BOT=[r'verify(ing)? you are (a )?human',r'just a moment',r'checking your browser',r'enable javascript and cookies',r'attention required',r'access denied',r'captcha',r'ddos protection',r'security check']
DEAD=[r'[\u4e00-\u9fff]{4}',r'\bdaftar\b',r'\btoto\b',r'gacor',r'pokies',r'casino',r'\bslot (online|gacor)',r'bluehost',r'just another wordpress site',r'log into facebook',r'does not exist on this server',r'temporarily unavailable',r'currently offline',r'phpmyadmin',r'renew this domain',r'domain registration has expired',r'explore domains',r'welcome to your new website',r'this domain is already registered',r'domain (is )?(for sale|may be for sale)',r'buy this domain',r'parked',r'hugedomains',r'domain has expired',r'account (has been )?suspended',r'domain is suspended',r'coming soon',r'under construction',r'default web site page',r'welcome to nginx']
SHOP=[r'add to cart',r'shop now',r'checkout',r'\bmy cart\b',r'free shipping',r'\bview cart\b']
def hits(p,t): return sum(len(re.findall(x,t)) for x in p)
def anyp(p,t): return any(re.search(x,t) for x in p)
def parts(rec,strip):
    f=lambda s: strip.sub(' ',(s or '').lower())
    return f(rec.get('title')),f(rec.get('meta')),f(' | '.join(rec.get('headings') or [])),f(' | '.join(rec.get('links') or [])),f(rec.get('text'))
def score(P,pats):
    t,m,h,l,b=P
    s=4*min(hits(pats,t),3)+3*min(hits(pats,m),4)+2*min(hits(pats,h),6)+1.5*min(hits(pats,l),6)+0.25*min(hits(pats,b),20)
    return s,(anyp(pats,t) or anyp(pats,m)),(anyp(pats,h) or anyp(pats,l))
def precheck(rec,P,target):
    t,m,h,l,b=P; tm=t+' '+m; n=len(' '.join(P).strip())
    if rec.get('error') and not rec.get('text') and not rec.get('title'): return ('UNREADABLE','Could not load: '+rec['error'])
    if n<90: return ('UNREADABLE','No readable text (script-only or blank page)')
    raw=rec.get('text') or ''
    if raw and raw.count('\ufffd')>0.02*len(raw): return ('UNREADABLE','Garbled/compressed response')
    head=tm+' '+b[:500]
    if anyp(DEAD,head) and not anyp(target,tm+' '+h): return ('DEAD SITE','Parked, for sale, suspended, placeholder or hijacked domain')
    if anyp(BOT,head) and n<1200 and not anyp(target,' '.join(P)): return ('UNREADABLE','Bot-check page')
    return None
SUPPLIER=[r'distribut',r'wholesale',r'manufactur',r'supply (house|company|co\b)',r'our products',r'product (line|catalog)',r'find a (contractor|dealer|distributor)',r'become a (dealer|distributor)',r'where to buy',r'spec(ification)? sheets?',r'equipment (sales|rental)',r'\brentals?\b']
SOFT=[r'software',r'\bsaas\b',r'\bcrm\b',r'marketing (agency|for)',r'lead generation',r'\bseo\b',r'websites? for',r'coaching',r'for contractors\b',r'estimat(ing|or) software']
TRAIN=[r'training',r'certification (course|class)',r'\bcourses?\b',r'\bschool\b',r'academy',r'\bclasses\b',r'iicrc approved school']
INSUR=[r'insurance (agency|agent|company|carrier)',r'public adjust',r'adjust(e|o)rs?',r'restoration auditing',r'auditing',r'claims? (adjust|consult|management)',r'policy',r'get a quote on (auto|home) insurance']
REAL=[r'real estate',r'property management',r'realtor',r'homes for sale',r'apartments? for rent',r'leasing']
ARCH=[r'architect',r'engineering (firm|services)',r'structural engineer',r'civil engineer',r'interior design(er)?',r'drafting']
# ---------- restoration ----------
R_STRIP=re.compile(r'(concrete|masonry|brick|stone|historic(al)?|furniture|auto(motive)?|car|classic car|hair|art|painting|wood ?floor|floor|deck|tub|bathtub|headlight|vintage|antique|leather|piano|boat|photo|stained glass|church|window|ecological|habitat|wetland|stream|land|soil|prairie|forest|dental|tooth|teeth|vision|faith|ministry|marriage)\s+restorations?|restoration hardware',re.I)
R_TARGET=[r'water damage',r'water mitigation',r'water extraction',r'water removal',r'flood(ing)? (damage|cleanup|clean-up|restoration|removal)',r'fire damage',r'smoke damage',r'fire (and|&) (water|smoke)',r'water (and|&) fire',r'mold (remediation|removal|abatement|inspection|testing)',r'mould',r'storm damage restoration',r'sewage (cleanup|clean-up|backup)',r'damage restoration',r'disaster (restoration|recovery|cleanup)',r'emergency restoration',r'restoration (company|services|contractor|experts|specialists|professionals)',r'iicrc',r'servpro',r'servicemaster',r'paul davis',r'belfor',r'puroclean',r'rainbow restoration',r'911 restoration',r'rytech',r'dry ?out',r'structural drying',r'dehumidif',r'burst pipe',r'mitigation',r'\bremediation\b']
R_OTHER={
 'cleaning (carpet/janitorial)':[r'carpet clean',r'janitorial',r'commercial cleaning',r'house ?cleaning',r'maid',r'upholstery',r'tile (and|&) grout',r'window cleaning',r'pressure wash',r'duct clean'],
 'general construction/remodel':[r'general contract',r'remodel',r'renovation',r'custom homes?',r'home builder',r'new construction',r'kitchens?',r'bathrooms?',r'additions',r'design[- ]?build'],
 'roofing':[r'\broof(?!top)',r'shingle'],
 'plumbing/hvac':[r'plumb',r'\bhvac\b',r'drain cleaning',r'water heater',r'air condition',r'furnace'],
 'asbestos/abatement/environmental':[r'asbestos',r'lead (paint|abatement)',r'abatement',r'environmental (consult|services|testing)',r'phase i',r'hazardous (waste|materials)',r'demolition'],
 'biohazard/trauma cleaning':[r'biohazard',r'crime scene',r'trauma clean',r'hoarding',r'unattended death'],
 'insurance/adjusting':INSUR,
 'training/school':TRAIN,
 'software/marketing':SOFT,
 'supplier/equipment':SUPPLIER,
 'real estate':REAL,
 'pest':[r'pest control',r'extermina',r'termite'],
 'waterproofing/foundation':[r'waterproof',r'foundation repair',r'crawl ?space',r'basement'],
}
R_HARD=('insurance/adjusting','training/school','software/marketing','supplier/equipment','real estate')
def classify_rest(rec):
    P=parts(rec,R_STRIP); pre=precheck(rec,P,R_TARGET)
    if pre: return pre[0],pre[1],{}
    t,m,h,l,b=P; tm=t+' '+m; n=len(' '.join(P))
    ts,ttop,tnav=score(P,R_TARGET)
    others={k:score(P,p) for k,p in R_OTHER.items()}
    topk=max(others,key=lambda k:others[k][0]); os_=others[topk][0]
    info={'target_score':round(ts,1),'top_other':topk,'other_score':round(os_,1),'chars':n}
    svc=re.search(r'restoration|mitigation|remediation|water damage|fire damage|mold|cleanup|clean-up|24/7|emergency|contractor|services',tm)
    SPEC=[r'water damage',r'water mitigation',r'water extraction',r'water removal',r'flood',r'fire damage',r'smoke',r'fire (and|&) water',r'water (and|&) fire',r'\bmold\b',r'mould',r'sewage',r'iicrc',r'servpro',r'servicemaster',r'paul davis',r'belfor',r'puroclean',r'rytech',r'dry ?out',r'structural drying',r'dehumidif',r'burst pipe',r'remediation',r'biohazard']
    spec=hits(SPEC,' '.join(P))
    info['specific_hits']=spec
    if ts>0 and spec==0 and topk in ('roofing','general construction/remodel','waterproofing/foundation','cleaning (carpet/janitorial)'):
        return 'NO MATCH','Only general/storm/exterior "restoration" wording, no water, fire or mold work. Looks like: '+topk,info
    if ts==0:
        if n<600: return 'THIN','Thin page, no restoration words',info
        return 'NO MATCH','No water/fire/mold restoration on the page. Looks like: '+topk,info
    if re.search(r'manufactur|distribut|wholesale|supply|supplies|equipment sales|rentals?\b',tm) and not svc:
        return 'NOT TARGET','Supplier / equipment / rental company',info
    if hits(SHOP,' '.join(P))>=3 and not svc: return 'NOT TARGET','Online store',info
    if topk in R_HARD and os_>=ts and not (ttop and svc):
        return 'NOT TARGET','Appears to be %s'%topk,info
    if ttop and ts>=os_*0.8: return 'MAIN','Restoration leads the title/description',info
    if ttop: return 'SERVICE','Restoration in title/description alongside %s'%topk,info
    if tnav and ts>=4: return 'SERVICE','Restoration is a listed service alongside %s'%topk,info
    if tnav and re.search(r'water damage|fire damage|mold (remediation|removal)|water mitigation|restoration',h+' '+l): return 'SERVICE','Restoration listed in the menu/headings alongside %s'%topk,info
    if ts>=3: return 'PASSING','Restoration only mentioned in body text (%s leads)'%topk,info
    if n<600: return 'THIN','Thin page, stray restoration word',info
    return 'NO MATCH','Only a stray restoration word. Looks like: '+topk,info
# ---------- general contractors ----------
G_STRIP=re.compile(r'website builder|site builder|page builder|brand builder|team builder|body ?builder|list builder',re.I)
G_TARGET=[r'general contract',r'construction (company|services|management|manager|firm|group)',r'\bbuilders?\b',r'custom homes?',r'home ?build',r'design[- ]?build',r'commercial construction',r'residential construction',r'new construction',r'remodel',r'renovation',r'tenant improvement',r'build[- ]?outs?',r'pre-?construction',r'additions',r'construction (and|&) remodel',r'\bconstruction\b']
G_OTHER={
 'roofing':[r'\broof(?!top)',r'shingle',r'\bgutters?\b'],
 'plumbing':[r'plumb',r'drain',r'water heater',r'sewer'],
 'hvac':[r'\bhvac\b',r'air condition',r'furnace',r'heat pump',r'heating (and|&) (air|cooling)'],
 'electrical':[r'electrician',r'electrical (contractor|services)',r'\bwiring\b',r'generator'],
 'painting':[r'painting',r'painters?\b',r'coatings?',r'pressure wash'],
 'concrete/paving/excavation':[r'\bconcrete\b',r'paving',r'asphalt',r'excavat',r'site ?work',r'grading',r'driveways?'],
 'landscaping/outdoor':[r'landscap',r'hardscap',r'\blawn\b',r'irrigation',r'\bpools?\b',r'fenc(e|ing)',r'decks?\b',r'patios?',r'marine construction',r'\bdocks?\b',r'seawalls?',r'boat lifts?'],
 'flooring/cabinets/countertops':[r'flooring',r'\bcabinet',r'countertop',r'\btile\b',r'hardwood'],
 'windows/doors/siding':[r'\bwindows?\b',r'\bdoors?\b',r'\bsiding\b'],
 'solar':[r'\bsolar\b',r'photovoltaic'],
 'restoration':[r'water damage',r'fire damage',r'mold remediation',r'restoration'],
 'drywall/insulation/steel':[r'drywall',r'insulation',r'steel erect',r'framing',r'masonry',r'welding',r'demolition'],
 'architecture/engineering/design':ARCH,
 'real estate/development':REAL+[r'investment',r'investors?',r'developer'],
 'supplier/materials':SUPPLIER+[r'lumber',r'building (supply|materials)'],
 'software/marketing':SOFT,
 'staffing':[r'staffing',r'recruit',r'job seekers',r'hiring agency'],
 'inspection/consulting':[r'home inspect',r'inspection services',r'consult(ing|ant)',r'estimating services',r'expert witness'],
 'handyman':[r'handyman'],
}
G_HARD=('architecture/engineering/design','real estate/development','supplier/materials','software/marketing','staffing','inspection/consulting')
GC_STRONG=r'general contract|construction (company|services|management|firm|group)|design[- ]?build|custom homes?|home ?builder|commercial construction|residential construction|remodel|renovation|construction (and|&) remodel|\bbuilders?\b'
def classify_gc(rec):
    P=parts(rec,G_STRIP); pre=precheck(rec,P,G_TARGET)
    if pre: return pre[0],pre[1],{}
    t,m,h,l,b=P; tm=t+' '+m; n=len(' '.join(P))
    ts,ttop,tnav=score(P,G_TARGET)
    others={k:score(P,p) for k,p in G_OTHER.items()}
    topk=max(others,key=lambda k:others[k][0]); os_=others[topk][0]
    info={'target_score':round(ts,1),'top_other':topk,'other_score':round(os_,1),'chars':n}
    strong_tm=bool(re.search(GC_STRONG,tm)); strong_nav=bool(re.search(GC_STRONG,h+' '+l))
    svc=re.search(r'contractor|construction|build|remodel|renovat|install|licensed|insured|free estimate',tm)
    if ts==0:
        if n<600: return 'THIN','Thin page, no construction words',info
        return 'NO MATCH','No general contracting on the page. Looks like: '+topk,info
    if re.search(r'manufactur|distribut|wholesale|supply|supplies|lumber|rentals?\b',tm) and not re.search(r'contractor|general contract|construction (company|services)|builders?\b|remodel',tm):
        return 'NOT TARGET','Supplier / manufacturer / rental company',info
    if hits(SHOP,' '.join(P))>=3 and not svc: return 'NOT TARGET','Online store',info
    if topk in G_HARD and os_>=ts and not strong_tm:
        return 'NOT TARGET','Appears to be %s'%topk,info
    TRADE_ONLY=topk not in G_HARD and topk not in ('restoration',)
    if TRADE_ONLY and os_>=2*ts and not re.search(r'general contract|construction (company|services|management)|builders?\b|remodel|renovation|design[- ]?build',t):
        return 'SPECIALTY','Specialty trade, not a general contractor: %s'%topk,info
    if strong_tm and ts>=os_*0.8: return 'MAIN','General contracting / construction / remodeling leads the title or description',info
    if strong_tm: return 'GC + SPECIALTY','General contracting in title/description, but %s weighs more'%topk,info
    if strong_nav and ts>=4: return 'GC + SPECIALTY','General contracting listed on the site alongside %s'%topk,info
    if os_>=4 and os_>ts: return 'SPECIALTY','Specialty trade, not a general contractor: %s'%topk,info
    if ts>=4 and re.search(r'\bconstruction\b',tm): return 'MAIN','Construction company (generic wording)',info
    if n<600: return 'THIN','Thin page, weak construction wording',info
    return 'WEAK','Only generic construction words. Looks like: '+topk,info
