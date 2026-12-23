"""Link-only official provider adapter; no HTTP fetching or record import."""
import json,pathlib
ROOT=pathlib.Path(__file__).resolve().parents[2]
def links(code):
    data=json.loads((ROOT/'data/official-links.json').read_text())
    return data['national']+data['provinces'].get(code,[])
