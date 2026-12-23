"""Create a portable, standalone preview using the exact app and pilot JSON."""
import pathlib,json,sys
root=pathlib.Path(__file__).resolve().parents[1]
html=(root/'index.html').read_text()
data={str(p.relative_to(root)):json.loads(p.read_text()) for p in (root/'data').rglob('*.json') if 'boundaries' not in p.parts}
html=html.replace('<link rel="stylesheet" href="style.css">','<style>'+ (root/'style.css').read_text()+'</style>')
html=html.replace('<script src="app.js" defer></script>','<script>window.PREVIEW_DATA='+json.dumps(data,ensure_ascii=False).replace('<','\\u003c')+';\n'+(root/'app.js').read_text()+'</script>')
pathlib.Path(sys.argv[1] if len(sys.argv)>1 else 'preview.html').write_text(html)
