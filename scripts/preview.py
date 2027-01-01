"""Create a portable, standalone preview using the exact app and pilot JSON."""
import pathlib,json,sys,base64,re,hashlib
root=pathlib.Path(__file__).resolve().parents[1]
html=(root/'legacy-index.html').read_text()
# The data and app are bundled atomically; validate raw OSM bytes against
# the exact review index before embedding the parsed objects.
data={}
quality=json.loads((root/'data/quality-index.json').read_bytes())
for p in (root/'data').rglob('*.json'):
    rel=p.relative_to(root).as_posix()
    if 'boundaries' in p.parts:continue
    raw=p.read_bytes()
    if re.fullmatch(r'data/osm/[0-9]{2}\.json',rel) and quality['source_sha256'].get(p.stem)!=hashlib.sha256(raw).hexdigest():
        raise ValueError(f'Preview source/index mismatch: {rel}')
    data[rel]=json.loads(raw)
css=(root/'vendor/leaflet/leaflet.css').read_text()
css=re.sub(r'url\(images/([^)]*)\)',lambda m:'url(data:image/png;base64,'+base64.b64encode((root/'vendor/leaflet/images'/m.group(1)).read_bytes()).decode()+')',css)
html=html.replace('<link rel="stylesheet" href="vendor/leaflet/leaflet.css">','<style>'+css+'</style>')
html=html.replace('<script src="vendor/leaflet/leaflet.js" defer></script>','<script>'+ (root/'vendor/leaflet/leaflet.js').read_text()+'\n</script>')
html=html.replace('<link rel="stylesheet" href="style.css">','<style>'+ (root/'style.css').read_text()+'</style>')
html=html.replace('<script src="release.js" defer></script>','<script>'+ (root/'release.js').read_text()+'\n</script>')
html=html.replace('<script src="app.js" defer></script>','<script>window.PREVIEW_DATA='+json.dumps(data,ensure_ascii=False).replace('<','\\u003c')+';\n'+(root/'app.js').read_text()+'</script>')
html=html.replace('href="resmi-konaklama.html"','href="https://cisey.github.io/konaklama/resmi-konaklama.html"')
pathlib.Path(sys.argv[1] if len(sys.argv)>1 else 'preview.html').write_text(html)
