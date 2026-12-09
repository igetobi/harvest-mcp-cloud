import re
ROOFK=re.compile(r'roof|shingle|\btpo\b|\bepdm\b|storm damage|hail damage|gutter',re.I)
NEG=re.compile(r'supply|supplies|distribut|wholesale|manufactur|software|insurance|adjust|realty|real estate|marketing|staffing|inspection|consult|engineering|lumber|building materials',re.I)
def apollo_evidence(r):
    name=(r.get('Company Name') or '')+' '+(r.get('Company Name for Emails') or '')
    kw=(r.get('Keywords') or '').lower(); desc=(r.get('Short Description') or '')
    naics=r.get('NAICS Codes') or ''; sic=r.get('SIC Codes') or ''
    kwr=sum(1 for k in kw.split(',') if ROOFK.search(k))
    s=[]
    if re.search(r'roof',name,re.I): s.append('name says roofing')
    if '238160' in naics: s.append('NAICS 238160 roofing contractor')
    if '1761' in sic: s.append('SIC 1761 roofing')
    if re.search(r'roof',desc,re.I): s.append('description mentions roofing')
    if kwr>=3: s.append('%d roofing keywords'%kwr)
    neg=NEG.search(name) or NEG.search(desc[:200])
    strong=('name says roofing' in s) or (len(s)>=2)
    return strong, s, bool(neg)
