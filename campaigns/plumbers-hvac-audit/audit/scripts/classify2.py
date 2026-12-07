import re,sys
sys.path.insert(0,'./audit/scripts')
from signals import name,codes

STRONG = [r'plumb', r'hvac', r'\bheating\b', r'\bhtg\b', r'air[- ]?condition', r'furnace', r'sewer', r'\bdrains?\b',
          r'rooter', r'water heater', r'tankless', r'boiler', r'heat pump', r'geothermal', r'\bcooling\b',
          r'ductless', r'mini[- ]?split', r'refrigerat', r'ventilat', r'heating and cooling', r'\bhvac/?r\b']
WEAKN  = [r'\bair\b', r'\bcomfort', r'climate', r'\bheat\b', r'\bduct', r'\bcool\b', r'\bkool\b', r'\bac\b', r'\ba/c\b',
          r'pipe', r'piping', r'\bcondition', r'\btemp']
MECH   = [r'mechanical', r'\bmech\b', r'\bmep\b', r'steamfit', r'pipefit']
PL_ONLY= [r'plumb', r'sewer', r'\bdrains?\b', r'rooter', r'water heater', r'tankless', r'pipe', r'piping']
HV_ONLY= [r'hvac', r'\bheating\b', r'air[- ]?condition', r'furnace', r'heat pump', r'\bcooling\b', r'refrigerat', r'ventilat',
          r'boiler', r'\bair\b', r'\bcomfort', r'climate', r'\bheat\b', r'\bduct', r'geothermal', r'\bcool\b', r'\bac\b', r'\ba/c\b', r'\bkool\b']

OTHER_NAME = {
 'electrical':[r'electric'], 'roofing':[r'roof', r'siding', r'gutter'], 'solar':[r'solar'],
 'landscape':[r'landscap', r'lawn', r'irrigat', r'tree ', r'sprinkler'], 'pest':[r'pest', r'exterminat'],
 'cleaning':[r'clean', r'janitor', r'maid', r'restoration', r'restore', r'disaster', r'remediat'],
 'waterproof':[r'waterproof', r'foundation', r'basement', r'crawl'],
 'gen_const':[r'construction', r'builder', r'remodel', r'contracting', r'general contract', r'concrete', r'paving',
              r'masonry', r'paint', r'floor', r'fenc', r'handyman', r'excavat', r'demolition', r'insulation', r'drywall'],
 'engineering':[r'engineer', r'architect', r'consult', r'design'],
 'pool':[r'pool\b', r'\bspa\b'], 'fuel':[r'\bfuel', r'propane', r'\boil\b', r'petroleum', r'\benergy'],
 'auto':[r'automotive', r'\bauto\b', r'truck', r'\btire'],
 'other':[r'software', r'technolog', r'staffing', r'realty', r'real estate', r'insurance', r'capital', r'holdings', r'ventures', r'media', r'marketing'],
}
# other-trade words that DISQUALIFY a name-strong match into REVIEW (these businesses are a different trade first)
DISQUAL = {'cleaning','pest','fuel','landscape','roofing','solar','pool','waterproof','auto','other','engineering'}
SUPPLIER_NAME = [r'\bsupply\b', r'\bsupplies\b', r'distribut', r'wholesale', r'manufactur', r'\bparts\b', r'\bproducts\b', r'\bindustries\b']
SUPPLIER_DESC = [r'distributor', r'manufactur', r'wholesale', r'supplier', r'\brepresentative', r'sales rep', r'supply house']
SVC_DESC = [r'contractor', r'\bservic', r'install', r'repair', r'maintenance', r'replacement', r'technician', r'licensed']
RETAIL_PAT = [r'e-?commerce', r'\bd2c\b', r'online (store|retail|shop)', r'consumer internet', r'subscription', r'direct[- ]to[- ]consumer', r'\bretailer\b']
REFRIG_ONLY_BLOCK = [r'hvac', r'heating', r'air', r'cooling', r'plumb', r'mechanical', r'climate', r'comfort', r'heat']
AIR_HINT = r'\b(air|aire)[a-z]*'
AIR_NOT  = r'(airport|airline|airgas|aircraft|airbnb|airborne|airmail|airsoft)'
CONTRACTOR_NAME = [r'contract', r'install', r'service', r'repair', r'heating', r'plumbing', r'hvac', r'mechanical']

def H(pats,t): return [p for p in pats if re.search(p,t)]

def classify(x):
    n=name(x); desc=(x.get('Short Description') or '').lower(); kw=(x.get('Keywords') or '').lower()
    cs=codes(x.get('NAICS Codes'))+codes(x.get('SIC Codes'))
    code_trade = any(c.startswith('23822') for c in cs) or '1711' in cs
    code_supply = any(c.startswith(('423','3334','5074','5075','5078','5722','5251','333')) for c in cs)
    n_strong=bool(H(STRONG,n)); n_weak=bool(H(WEAKN,n)) and not n_strong; n_mech=bool(H(MECH,n))
    d_strong=bool(H(STRONG,desc)); d_mech=bool(H(MECH,desc))
    k_strong=bool(H(STRONG,kw))
    kw_n=len(H(STRONG,kw)); k_rich = kw_n>=3; k_vrich = kw_n>=4
    eng_code = (cs[:1] and (cs[0].startswith('541330') or cs[0]=='8711')) or ('541330' in cs and not code_trade)
    eng_desc = bool(H([r'consulting engineer', r'engineering (and|&) design', r'engineering firm', r'design firm', r'consulting firm', r'architect'],desc))
    svc=bool(H(SVC_DESC,desc)); sup_desc=bool(H(SUPPLIER_DESC,desc))
    other=[k for k,p in OTHER_NAME.items() if H(p,n)]
    disq=[o for o in other if o in DISQUAL]
    sup_name=bool(H(SUPPLIER_NAME,n))
    pl = bool(H(PL_ONLY,n+' '+desc)) or bool(H(PL_ONLY[:5],kw))
    hv = bool(H(HV_ONLY,n+' '+desc)) or bool(H([r'hvac',r'heating',r'air[- ]?condition',r'furnace',r'heat pump'],kw))
    trade='Plumbing + HVAC' if (pl and hv) else 'Plumbing' if pl else 'HVAC' if hv else 'Mechanical' if (n_mech or d_mech) else ''

    # 1. engineering firms, then suppliers / distributors / manufacturers
    if (eng_desc or eng_code) and not n_strong and not code_trade:
        return 'REMOVE','Engineering / consulting firm, not a contractor',trade
    if sup_name and not (H(CONTRACTOR_NAME,n) and svc and not sup_desc):
        return 'REMOVE','Supplier / distributor / manufacturer (name)',trade
    if code_supply and not code_trade and not (n_strong or n_weak or n_mech) and not (d_strong and svc and not sup_desc):
        return 'REMOVE','Supplier / manufacturer (industry code, no service evidence)',trade
    if sup_desc and not n_strong and not code_trade and not (k_rich and svc):
        if d_strong and svc and re.search(r'provid|offer|specializ|serving|serves',desc):
            return 'REVIEW','Description mentions suppliers/manufacturers but also says it provides HVAC/plumbing service',trade
        return 'REMOVE','Supplier / manufacturer (description)',trade

    # 2. trade named in the company name
    if n_strong:
        refrig_only = bool(re.search(r'refrigerat',n)) and not H([p for p in STRONG if 'refrigerat' not in p],n) and not H(REFRIG_ONLY_BLOCK,n)
        if refrig_only and not code_trade:
            return 'REVIEW','Refrigeration-only name; no plumbing/HVAC industry code',trade
        if disq:
            return 'REVIEW','Plumbing/HVAC word in name but also %s'%'/'.join(disq),trade
        return 'KEEP','Name states plumbing/HVAC',trade
    if n_weak:
        retail = bool(H(RETAIL_PAT,desc+' '+kw))
        if (code_trade or d_strong) and retail and not code_trade:
            return 'REVIEW','Weak trade word in name; description reads as a retailer / e-commerce business',trade
        if code_trade or d_strong:
            if disq: return 'REVIEW','Weak trade word in name + %s'%'/'.join(disq),trade
            return 'KEEP','Name suggests HVAC/plumbing, confirmed by code or description',trade
        return 'REVIEW','Name suggests HVAC/plumbing but nothing confirms it',trade
    if n_mech:
        if code_trade or d_strong:
            return 'KEEP','Mechanical contractor, confirmed by code or description',trade or 'Mechanical'
        if d_mech and svc:
            return 'REVIEW','"Mechanical" in name; description says services but not which trade',trade or 'Mechanical'
        return 'REVIEW','"Mechanical" in name, nothing confirms plumbing/HVAC',trade or 'Mechanical'

    # 3. trade not in the name: decide on code + description
    if code_trade and d_strong:
        if disq or 'gen_const' in other:
            return 'REVIEW','Plumbing/HVAC code + description, but name suggests %s'%'/'.join(other),trade
        return 'KEEP','Plumbing/HVAC code + description',trade
    if d_strong and svc and not code_trade:
        if disq: return 'REVIEW','Description mentions trade; name suggests %s'%'/'.join(disq),trade
        if 'gen_const' in other: return 'REVIEW','Description mentions trade; name suggests general contractor',trade
        return 'REVIEW','Trade in description only, no plumbing/HVAC industry code',trade
    if code_trade and not d_strong:
        if k_rich and not other: return 'KEEP','Plumbing/HVAC code + rich trade keywords',trade
        if k_strong and not other: return 'REVIEW','Plumbing/HVAC code + keywords only (name and description silent)',trade
        return 'REVIEW' if not other else 'REMOVE', 'Plumbing/HVAC code only, no text confirms it'+(' (name suggests %s)'%'/'.join(other) if other else ''),trade
    if d_strong:
        return 'REVIEW','Trade in description only, weak context',trade
    if k_vrich and not other:
        return 'KEEP','Rich plumbing/HVAC keywords (4+ distinct terms), industry code missing',trade
    if k_rich and not other:
        return 'REVIEW','Several plumbing/HVAC keywords, but no code, name or description support',trade
    if k_strong:
        return 'REMOVE','Only a stray trade keyword; no code, name or description support',trade
    if other:
        return 'REMOVE','Different trade: %s'%'/'.join(other),''
    if re.search(AIR_HINT,n) and not re.search(AIR_NOT,n):
        return 'REVIEW','Name hints at air/HVAC but the record has no data to confirm it',''
    return 'REMOVE','No plumbing/HVAC signal anywhere',''
