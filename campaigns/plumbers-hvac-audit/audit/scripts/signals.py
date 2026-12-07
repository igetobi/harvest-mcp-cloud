import re
PLUMB = [r'plumb', r'\bdrain', r'sewer', r'water heater', r'tankless', r'repipe', r're-pip', r'rooter',
         r'water line', r'gas line', r'leak detect', r'backflow', r'hydro ?jet', r'water softener',
         r'\bpiping\b', r'pipe fitt', r'pipefitt', r'sump pump', r'water treatment']
HVAC  = [r'hvac', r'\bheating\b', r'\bheat\b', r'air[- ]?condition', r'\ba/?c\b', r'furnace', r'heat pump',
         r'\bcooling\b', r'refrigerat', r'ventilat', r'\bduct', r'boiler', r'comfort', r'climate',
         r'\bhvac/?r\b', r'chiller', r'geothermal', r'thermostat', r'air quality', r'mini[- ]?split',
         r'\bsheet metal\b']
MECH  = [r'mechanical contract', r'\bmechanical\b', r'steamfit', r'mep\b']
# clearly a different trade
OTHER = {
 'electrical': [r'electric', r'wiring', r'\bgenerator'],
 'roofing':    [r'roof', r'gutter', r'siding'],
 'solar':      [r'solar', r'photovoltaic'],
 'cleaning':   [r'janitor', r'cleaning', r'maid', r'carpet', r'pressure wash', r'window wash'],
 'pest':       [r'pest control', r'exterminat'],
 'landscape':  [r'landscap', r'lawn', r'irrigation', r'tree service', r'sprinkler'],
 'gen_const':  [r'general contract', r'remodel', r'home builder', r'custom home', r'construction management',
                r'design[- ]?build', r'concrete', r'paving', r'masonry', r'framing', r'drywall', r'painting', r'flooring', r'fencing', r'excavat'],
 'engineering':[r'engineering', r'architect', r'surveying'],
 'real_estate':[r'real estate', r'property manage', r'realty', r'mortgage', r'insurance'],
 'software':   [r'software', r'saas', r'marketing agency', r'staffing', r'consulting', r'recruit'],
 'retail_dist':[r'distribut', r'wholesale', r'supply house', r'manufactur', r'supplier'],
 'auto_other': [r'automotive', r'restaurant', r'church', r'school', r'hospital', r'law firm', r'attorney'],
}
def anyhits(pats,text):
    return [p for p in pats if re.search(p,text)]
def blob(x):
    return ' '.join([(x.get('Company Name for Emails') or ''),(x.get('Keywords') or ''),(x.get('Short Description') or '')]).lower()
def name(x): return (x.get('Company Name for Emails') or '').lower()
def codes(s): return [c for c in re.split(r'[,\s]+',s or '') if c]
