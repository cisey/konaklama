"""Versioned regional source configuration; no network access."""
import json,re
from validate import ROOT,P

BASE='https://download.openstreetmap.fr/extracts/europe/turkey/'

def select_region(region=None,codes=None,config=None,provinces=None):
    cfg=config if config is not None else json.loads((ROOT/'data/regions.json').read_text())
    p=P if provinces is None else provinces
    if cfg.get('schema_version')!=1:raise ValueError('unsupported regional configuration')
    key=region or cfg['default_region']
    if key not in cfg['regions']:raise ValueError('region not configured or approved')
    spec=cfg['regions'][key]
    if spec['provider']!='osm-france-extract' or spec['license']!='ODbL-1.0':raise ValueError('unapproved regional source')
    slug=spec['source_slug']
    if not re.fullmatch(r'[a-z0-9_-]+',slug):raise ValueError('invalid extract slug')
    allowed=spec['approved_provinces']
    if not allowed or len(set(allowed))!=len(allowed) or any(c not in p for c in allowed):raise ValueError('invalid approved province configuration')
    selected=allowed if codes is None else list(codes)
    if not selected or len(set(selected))!=len(selected) or any(c not in allowed for c in selected):raise ValueError('province outside approved regional scope')
    return {'region':key,'label':spec['label'],'provider':spec['provider'],'license':spec['license'],'province_codes':list(selected),'source_url':BASE+slug+'.osm.pbf','state_url':BASE+slug+'.state.txt','checksum_url':BASE+slug+'.osm.pbf.md5'}
