"use strict";
const {chromium}=require("playwright"),assert=require("node:assert/strict"),fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto");
const {raw,normal,quality}=require("./visible-records.cjs");
const root=path.resolve(__dirname,".."),host="https://konaklama.test/";
const allowed=new Map();
for(const file of ["legacy-index.html","resmi-konaklama.html","app.js","official.js","release.js","style.css","vendor/leaflet/leaflet.css","vendor/leaflet/leaflet.js","data/provinces.json","data/official-links.json","data/quality-index.json","data/favorite-retirements.json","data/reviews/41.json","data/osm/41.json","data/osm/03.json","data/osm/59.json"])allowed.set(file,fs.readFileSync(path.join(root,file)));
const manifest={git_revision:"a".repeat(40),sha256:Object.fromEntries([...allowed].map(([f,b])=>[f,crypto.createHash("sha256").update(b).digest("hex")]))};
function contentType(f){return f.endsWith(".html")?"text/html; charset=utf-8":f.endsWith(".js")?"application/javascript; charset=utf-8":f.endsWith(".css")?"text/css; charset=utf-8":f.endsWith(".json")?"application/json; charset=utf-8":"application/octet-stream"}
(async()=>{const browser=await chromium.launch({headless:true,executablePath:process.env.CHROMIUM_PATH||undefined});try{
 for(const viewport of [{width:390,height:844},{width:1366,height:900}]){
  const ctx=await browser.newContext({viewport}),errors=[];
  let poison=null,dropManifest=false,retirementFixture=null;
  await ctx.route("**/*",async route=>{
   const url=new URL(route.request().url());if(url.origin!=="https://konaklama.test")return route.abort();
   const f=url.pathname.slice(1)||"legacy-index.html";
   if(f==="release.json")return dropManifest?route.fulfill({status:404,body:""}):route.fulfill({json:{...manifest,sha256:{...manifest.sha256,...(retirementFixture?{"data/favorite-retirements.json":crypto.createHash("sha256").update(retirementFixture).digest("hex")}:{})}}});
   let b=allowed.get(f);if(!b)return route.fulfill({status:404,body:""});
   if(f==="data/favorite-retirements.json"&&retirementFixture)b=retirementFixture;
   if(f===poison)b=Buffer.concat([b,Buffer.from(" ")]);
   return route.fulfill({status:200,body:b,contentType:contentType(f)});
  });
  const p=await ctx.newPage();p.on("pageerror",e=>errors.push(e.message));
  await p.goto(host+"resmi-konaklama.html");await p.locator(".card").first().waitFor();assert.equal(await p.locator("#count").textContent(),"6 resmî kaynak");
  for(const dark of [false,true]){
   if(dark)await p.click("#theme");
   const theme=await p.evaluate(()=>({bg:getComputedStyle(document.documentElement).getPropertyValue("--bg").trim(),meta:document.querySelector('meta[name="theme-color"]').content}));
   assert.equal(theme.bg,theme.meta);assert.equal(theme.bg,dark?"#121722":"#f4f6f9");
   assert.ok(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
  }
  for(const f of ["data/provinces.json","data/official-links.json"]){
   poison=f;
   for(const endpoint of ["resmi-konaklama.html","legacy-index.html"]){
    await p.goto(host+endpoint);await p.getByText(/Yayın dosyaları.*doğrulanamadı/).first().waitFor();assert.equal(await p.locator(".card").count(),0);
   }
  }
  poison=null;dropManifest=true;await p.goto(host+"resmi-konaklama.html");await p.getByText(/Yayın dosyaları.*doğrulanamadı/).waitFor();assert.equal(await p.locator(".card").count(),0);
  dropManifest=false;await p.goto(host+"legacy-index.html");await p.getByText(normal("41").length+" OSM kaydı",{exact:true}).waitFor();
  await p.selectOption("#province","03");await p.getByText(normal("03").length+" OSM kaydı",{exact:true}).waitFor();
  const school=normal("03").find(r=>quality["03"][r.id]?.review_hints?.includes("school_pension_hint"));
  assert.ok(school);await p.fill("#search",school.name);const card=p.locator(".card").filter({has:p.getByRole("heading",{name:school.name,exact:true})}).first();await card.waitFor();
  assert.ok(await card.getByText(/Okul pansiyonu adı/).isVisible());assert.equal(await card.locator("a").count(),0);assert.equal(await card.locator(".star").count(),1);
  await p.click("#mapToggle");assert.ok(await p.locator("#map path.leaflet-interactive").count()>0);
  // Existing bad alias must not be shown as a selectable/endorsed replacement. Keep favorite ID.
  const hidden=raw("03").find(r=>r.type==="yurt"||quality["03"][r.id]?.type==="yurt");
  const retired="osm:node:999999999999999";retirementFixture=Buffer.from(JSON.stringify({schema_version:1,records:{[retired]:{province_code:"03",replacement_id:hidden.id}}}));
  await p.evaluate(id=>localStorage.setItem("konaklama:favorites",JSON.stringify([id])),retired);
  await p.reload();await p.getByText(normal("41").length+" OSM kaydı",{exact:true}).waitFor();await p.selectOption("#province","03");await p.getByText(normal("03").length+" OSM kaydı",{exact:true}).waitFor();
  await p.click("#favorites");await p.getByText(/Eşleşme adayı artık uygun değil/).waitFor();
  assert.equal(await p.getByText(/Onaylı eşleşme adayı:/).count(),0);assert.deepEqual(await p.evaluate(()=>JSON.parse(localStorage.getItem("konaklama:favorites"))),[retired]);
  assert.deepEqual(errors,[]);await ctx.close();
 }
 console.log("K01/K04/K06/K09 exact-package mobile and desktop browser checks passed");
}finally{await browser.close()}})().catch(e=>{console.error(e);process.exitCode=1});
