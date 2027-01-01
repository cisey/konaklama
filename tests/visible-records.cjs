// Mirror the public scope; retain raw source and editorial IDs for regression tests.
const fs=require('node:fs'),path=require('node:path');
const quality=require('../data/quality-index.json').provinces;
const raw=code=>require('../data/osm/'+code+'.json').records;
const excluded=code=>{const f=path.join(__dirname,'../data/reviews',code+'.json');return new Set(fs.existsSync(f)?JSON.parse(fs.readFileSync(f)).reviews.map(r=>r.id):[])};
const scoped=code=>raw(code).map(r=>({...r,type:quality[code][r.id]?.type||r.type})).filter(r=>r.type!=='yurt');
const normal=code=>{const ids=excluded(code);return scoped(code).filter(r=>!ids.has(r.id)&&!quality[code][r.id]?.flags?.length)};
const flagged=code=>{const ids=excluded(code);return scoped(code).filter(r=>!ids.has(r.id)&&quality[code][r.id]?.flags?.length)};
module.exports={raw,normal,flagged,excluded,quality};
