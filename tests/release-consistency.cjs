"use strict";
// Real app.js functions with a minimal DOM/network fixture; no browser or network.
const assert=require("node:assert/strict"),vm=require("node:vm"),fs=require("node:fs"),path=require("node:path");
const {createHash,webcrypto}=require("node:crypto");
const code=fs.readFileSync(path.join(__dirname,"../app.js"),"utf8").replace(/\binit\(\);\s*$/,"");
const sha=s=>createHash("sha256").update(s).digest("hex");
const provincePath="data/osm/07.json",qualityPath="data/quality-index.json",retirePath="data/favorite-retirements.json";
const id="osm:node:1",province=JSON.stringify({schema_version:1,dataset:"osm",province_code:"07",records:[{id,name:"Sentetik tesis"}]});
const oldQuality=JSON.stringify({schema_version:1,source_sha256:{"07":sha(province)},provinces:{"07":{}}});
const retire=JSON.stringify({schema_version:1,records:{}});
function fixture({host="cisey.github.io",manifest=true,locks=true,raw=province,missing=false,preview=false}={}){
 const files=new Map([[provincePath,raw],[qualityPath,oldQuality],[retirePath,retire]]);
 if(manifest)files.set("release.json",JSON.stringify({git_revision:"a".repeat(40),sha256:{[provincePath]:sha(province),[qualityPath]:sha(oldQuality),[retirePath]:sha(retire)}}));
 const calls=[],writes=[],els=new Map();
 const cell=id=>{if(!els.has(id))els.set(id,{value:id==="province"?"07":"",checked:false,hidden:false,replaceChildren(){}});return els.get(id)};
 const ctx=vm.createContext({window:{addEventListener(){},...(preview?{PREVIEW_DATA:{[provincePath]:JSON.parse(province)}}:{})},
   location:{hostname:host,reload(){}},navigator:locks?{locks:{request:(_,cb)=>cb()}}:{},
   localStorage:{getItem:key=>key==="konaklama:favorites"?JSON.stringify([id]):null,setItem:(k,v)=>writes.push([k,v])},
   document:{getElementById:cell,createElement(){return {}}},
   TextDecoder,crypto:webcrypto,
   fetch:async (file,options)=>{calls.push([file,options]);const content=files.get(file);return content===undefined?new Response("",{status:404}):new Response(content)},
 });
 const run=string=>vm.runInContext(string,ctx);
 run(code);
 run('render=()=>{};syncDemo=()=>{};syncServices=()=>{};renderOfficial=()=>{}');
 run('provinces={"07":{districts:[],osm_available:true,review_available:false}}');
 return {run,calls,writes,files};
}
(async()=>{
 const live=fixture();
 await live.run('initRelease()');
 assert.equal((await live.run('data("data/osm/07.json")')).records[0].id,id);
 assert.equal((await live.run('data("data/favorite-retirements.json")')).schema_version,1);
 assert.ok(live.calls.every(([,o])=>o.cache==="no-store"));
 await assert.rejects(live.run('data("data/demo/07.json")'),/listesinde yok/);
 live.files.set(retirePath,JSON.stringify({schema_version:1,records:{[id]:{province_code:"07",replacement_id:null}}}));
 await assert.rejects(live.run('data("data/favorite-retirements.json")'),/sürümü farklı/);
 // Manifest agrees with stale review, but newer province arrives in this tab.
 live.files.set(provincePath,province+"\n");
 live.run('qualityIndex='+oldQuality);
 await live.run('load()');
 assert.equal(live.run('error&&releaseMismatch'),true);
 assert.equal(live.run('records.length'),0);
 assert.equal(live.run('reviews.size'),0);
 assert.equal(live.run('favorites.has("osm:node:1")'),true);
 assert.deepEqual(live.writes,[]);
 // Exact bytes accepted, no extra data requests.
 live.files.set(provincePath,province);
 await live.run('load()');
 assert.equal(live.run('!error&&records.length===1'),true);
 // Missing release can only be a local development server.
 await assert.rejects(fixture({manifest:false}).run('initRelease()'),/yüklenemedi/);
 const local=fixture({host:"127.0.0.1",manifest:false,raw:province+" "});
 await local.run('initRelease()');local.run('qualityIndex='+oldQuality);
 await local.run('load()');assert.equal(local.run('error&&releaseMismatch&&!records.length'),true);
 // Offline, atomically generated portable preview does not fetch metadata.
 const preview=fixture({preview:true,manifest:false});
 await preview.run('initRelease()');
 assert.equal((await preview.run('data("data/osm/07.json")')).records[0].id,id);
 assert.equal(preview.calls.length,0);
 // A browser without Web Locks keeps its stored favorites accessible read-only.
 const favorite=fixture({locks:false});
 assert.equal(favorite.run('favoriteBlocked&&favorites.has("osm:node:1")'),true);
 assert.match(favorite.run('favoriteWarning'),/korunuyor/);
 await favorite.run('toggleFavorite("osm:node:1",true)');
 assert.deepEqual(favorite.writes,[]);
 console.log("Release consistency and read-only favorites checks passed");
})().catch(e=>{console.error(e);process.exitCode=1});
