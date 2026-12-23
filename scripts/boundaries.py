"""Pinned ODbL Topografya district geometry; no network or nearest-district guessing."""
import json, math, pathlib
ROOT=pathlib.Path(__file__).resolve().parents[1]
VERSION='v2026.10.0'
def source(code):
    return {'provider':'topografya-osm','version':VERSION,'license':'ODbL-1.0','url':f'https://github.com/topografya/veri/blob/{VERSION}/sinirlar/ilce/{code}.topo.json'}
def decode(topology):
    scale=topology['transform']['scale']; origin=topology['transform']['translate']
    arcs=[]
    for arc in topology['arcs']:
        x=y=0; points=[]
        for dx,dy in arc:
            x+=dx; y+=dy; points.append((x*scale[0]+origin[0], y*scale[1]+origin[1]))
        arcs.append(points)
    def ring(refs):
        pts=[]
        for i in refs:
            seq=arcs[i] if i>=0 else arcs[~i][::-1]
            pts.extend(seq if not pts else seq[1:])
        if len(pts)<4 or pts[0]!=pts[-1]: raise ValueError('invalid ring')
        return pts
    for g in topology['objects']['ilce']['geometries']:
        a=g['arcs']; polygons=[a] if g['type']=='Polygon' else a if g['type']=='MultiPolygon' else None
        if polygons is None: raise ValueError(g['type'])
        yield g['properties'],[[ring(r) for r in p] for p in polygons]
def inside_ring(p, ring):
    x,y=p; result=False
    for (ax,ay),(bx,by) in zip(ring,ring[1:]):
        if (ay>y)!=(by>y) and x < (bx-ax)*(y-ay)/(by-ay)+ax: result=not result
    return result
def inside(p,polygons):
    return any(inside_ring(p,poly[0]) and not any(inside_ring(p,h) for h in poly[1:]) for poly in polygons)
def distance_m(p,polygons):
    x,y=p; sx=111320*math.cos(math.radians(y));sy=110574
    best=math.inf
    for poly in polygons:
        for ring in poly:
            for (ax,ay),(bx,by) in zip(ring,ring[1:]):
                ax,ay,bx,by=(ax-x)*sx,(ay-y)*sy,(bx-x)*sx,(by-y)*sy
                dx,dy=bx-ax,by-ay; den=dx*dx+dy*dy
                t=max(0,min(1,-(ax*dx+ay*dy)/den)) if den else 0
                best=min(best,math.hypot(ax+t*dx,ay+t*dy))
    return best
def canonical_district(name,province):
    from adapters.osm import norm
    return 'Merkez' if norm(name)==norm(province)+' merkez' else name

def bbox(polygons):
    pts=[pt for poly in polygons for ring in poly for pt in ring]
    return min(x for x,y in pts),min(y for x,y in pts),max(x for x,y in pts),max(y for x,y in pts)

def bbox_contains(point,box):
    x,y=point;a,b,c,d=box
    return a<=x<=c and b<=y<=d

class DistrictIndex:
    def __init__(self,code,expected):
        self.code=code;self.entries=list(decode(json.loads((ROOT/'data/boundaries'/f'{code}.topo.json').read_text())))
        self.entries=[({**p,'ilce_adi':canonical_district(p['ilce_adi'],p['il_adi'])},polys) for p,polys in self.entries]
        self.boxes=[bbox(polys) for _,polys in self.entries]
        if {p['ilce_adi'] for p,_ in self.entries}!=set(expected) or any(p['il_kodu']!=code for p,_ in self.entries):
            raise ValueError('district topology does not match province directory')
    def match(self,lat,lon):
        if lat is None or lon is None:return None,'unknown',None
        point=(lon,lat)
        hits=[(pr,poly) for (pr,poly),box in zip(self.entries,self.boxes) if bbox_contains(point,box) and inside(point,poly)]
        if len(hits)!=1:
            distance=min(distance_m(point,p) for _,p in self.entries)
            return None,'boundary_review' if len(hits)>1 or distance<=30 else 'outside_boundary',round(distance,1)
        pr,poly=hits[0];dist=distance_m(point,poly)
        if dist<=30:return None,'boundary_review',round(dist,1)
        return pr['ilce_adi'],'polygon_match',round(dist,1)
