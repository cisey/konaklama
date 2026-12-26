"""Source-derived review rules; do not infer verified facility identity."""
import re
from adapters.osm import norm

DORM=re.compile(r'\b(?:ogrenci|talebe|kiz|erkek|yuksekokulu|universitesi)\b.{0,60}\byurd(?:u|lari)?\b|\b(?:kyk|dormitory)\b|\byurt(?:u)?$|\bogrenci\s+(?:pansiyon\w*|ev\w*|apart\w*)\b|\byurt\s+mudurlugu\b')
CLOSED=re.compile(r'\b(?:closed|abandoned|yikildi|kapandi|terk edilmis)\b')
SUBPOI=re.compile(r'\b(?:otopark|parking|guvenlik girisi|security entrance)\b')
# Only name-level review cues: a named entrance is not an independently verified lodging POI.
ENTRANCE=re.compile(r'\b(?:entrance|giris(?:i)?)\s*$')
# A pool-only name or a terminal explicit indoor/outdoor pool description can denote a
# hotel amenity rather than the hotel itself. Preserve mixed lodging + pool names.
POOL=re.compile(r'\b(?:pool|havuz(?:u)?)(?:\s+[0-9]+)?\s*$')
EXPLICIT_POOL=re.compile(r'\b(?:acik ve kapali havuz(?:u)?|indoor and outdoor pool)\s*$')
RESTAURANT=re.compile(r'\b(?:restaurant|restoran(?:i)?|lokanta(?:si)?)\s*$')
# Include common English/Turkish variants and misspellings ("pansion"), otherwise a
# name describing both accommodation and a restaurant/pool may be falsely separated.
LODGING=re.compile(r'\b(?:otel\w*|hotel\w*|motel\w*|hostel\w*|resort\w*|pansiyon\w*|pension\w*|pansion\w*|apart\w*|camp\w*|kamp\w*|mocamp\w*|karavan\w*|caravan\w*|bungal(?:ov|ow)\w*|chalet\w*|villa\w*|cabin\w*|guest\s*house\w*|konuk\s*evi|misafirhane\w*|house\w*|home\w*|lodge\w*|dag\s*evi|yurt\w*|dorm\w*|ogretmen\s*evi|konaklama\w*)\b')
CAMP=re.compile(r'^\d+(?:\s+(?:tent|tents|cadir)(?:\b.*)?)?$')
def classify(r):
    name=norm(r['name']);flags=[];kind=None
    if r['type']!='yurt' and r.get('osm_tourism') in ('hotel','motel','hostel','guest_house','apartment') and (DORM.search(name) or r.get('osm_student_evidence')):
        kind='yurt'
    if 'yurt mudurlugu' in name:flags.append('subpoi_hint')
    if CLOSED.search(name):flags.append('closure_hint')
    if 'subpoi_hint' not in flags and SUBPOI.search(name) and not (re.search(r'\b(?:camping|kamp)\b',name) and '&' in name):flags.append('subpoi_hint')
    if 'subpoi_hint' not in flags and (ENTRANCE.search(name) or EXPLICIT_POOL.search(name) or (POOL.search(name) and not LODGING.search(name))):
        flags.append('subpoi_hint')
    if RESTAURANT.search(name) and not LODGING.search(name):flags.append('nonlodging_hint')
    if r['type'] in ('kamp','karavan') and CAMP.fullmatch(name):flags.append('camp_point_hint')
    return kind,flags

# Name evidence only: do not change existing raw type or normal membership
# without an actual reviewed decision. Keep flags (exclude) and hints (warn) separate.
SCHOOL_PENSION=re.compile(r'\b(?:lisesi|yibo)\b.*\bpansiyonu\b')
APART_SPELLING=re.compile(r'\b(?:apartotel(?:i)?|aparthotel)\b')
TEACHER_SPELLING=re.compile(r'\bogretmenler\s*evi\b')

def review_hints(r):
    name=norm(r['name'])
    cues=[]
    if r['type']!='yurt' and SCHOOL_PENSION.search(name):
        cues.append('school_pension_hint')
    if r['type']!='apart' and APART_SPELLING.search(name):
        cues.append('apart_spelling_hint')
    if r['type']!='ogretmenevi' and TEACHER_SPELLING.search(name):
        cues.append('teacher_spelling_hint')
    return cues

def editorial_state(r, official_excluded=False):
    """Effective type and display/bridge membership, not actual lodging status."""
    kind,flags=classify(r)
    effective=kind or r['type']
    visible='official_excluded' if official_excluded else ('excluded_dorm' if effective=='yurt' else ('review_only' if flags else 'normal'))
    return {'type':effective,'visibility':visible,'flags':flags,'review_hints':review_hints(r),
            'osm_tourism':r.get('osm_tourism'),'osm_student_evidence':r.get('osm_student_evidence',{})}

def normal_candidate(r, official_excluded=False):
    state=editorial_state(r,official_excluded)
    return state['visibility']=='normal' and state['type']!='polisevi' and 'school_pension_hint' not in state['review_hints']
