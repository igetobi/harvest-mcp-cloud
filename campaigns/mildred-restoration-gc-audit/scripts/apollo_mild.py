import re
R_NAME=re.compile(r'restor|water damage|mold|mould|disaster|flood|dry(ing)?\b|servpro|servicemaster|paul davis|belfor|puroclean|rytech|911|mitigat|remediat|recovery',re.I)
R_KW=re.compile(r'water damage|water mitigation|fire damage|smoke damage|mold|flood|restoration|mitigation|remediation|storm damage|sewage|iicrc',re.I)
R_NEG=re.compile(r'concrete restor|masonry restor|historic|auto|furniture|insurance|adjust|training|school|software|marketing|staffing|supply|distribut|manufactur',re.I)
G_NAME=re.compile(r'construct|builder|building|contract|remodel|renovat|homes\b|general|develop',re.I)
G_KW=re.compile(r'general contract|construction management|design[- ]?build|custom home|home build|commercial construction|residential construction|remodel|renovation|tenant improvement|new construction|construction services',re.I)
G_NEG=re.compile(r'architect|engineer|real estate|realty|staffing|software|marketing|supply|lumber|manufactur|distribut|roofing|plumbing|electric|hvac|paving|concrete|landscap|painting|excavat',re.I)
def evidence(r,kind):
    name=(r.get('Company Name') or '')+' '+(r.get('Company Name for Emails') or '')
    kw=(r.get('Keywords') or ''); desc=(r.get('Short Description') or '')
    naics=r.get('NAICS Codes') or ''; sic=r.get('SIC Codes') or ''
    s=[]
    if kind=='rest':
        if R_NAME.search(name): s.append('name suggests restoration')
        k=sum(1 for x in kw.split(',') if R_KW.search(x))
        if k>=3: s.append('%d restoration keywords'%k)
        if R_KW.search(desc): s.append('description mentions restoration work')
        if '562910' in naics: s.append('NAICS 562910 remediation')
        neg=R_NEG.search(name) or R_NEG.search(desc[:200])
    else:
        if G_NAME.search(name): s.append('name suggests construction')
        k=sum(1 for x in kw.split(',') if G_KW.search(x))
        if k>=2: s.append('%d general-contracting keywords'%k)
        if G_KW.search(desc): s.append('description mentions general contracting')
        if re.search(r'2361|2362',naics) or re.search(r'\b15(21|22|41|42)\b',sic): s.append('building-construction industry code')
        neg=G_NEG.search(name) or (G_NEG.search(desc[:200]) and not G_KW.search(desc))
    strong=len(s)>=2 or (s and s[0].startswith('name') and len(s)>=1 and kind=='rest')
    return bool(strong),s,bool(neg)
