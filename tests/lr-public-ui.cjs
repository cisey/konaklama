const {chromium}=require('playwright');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const http=require('node:http');
const root=path.resolve(__dirname,'..');
const source=JSON.parse(fs.readFileSync(path.join(root,'lr-data.json'),'utf8'));
const docs=Object.values(source.docs).map(JSON.parse);
assert.equal(docs.length,81);
const gaziantep=docs.find(x=>x.province==='Gaziantep').records.length;
const mime={'.html':'text/html; charset=utf-8','.js':'text/javascript; charset=utf-8','.json':'application/json','.css':'text/css','.svg':'image/svg+xml','.png':'image/png','.webmanifest':'application/manifest+json'};
const server=http.createServer((req,res)=>{
 const u=new URL(req.url,'http://127.0.0.1');
 if(!u.pathname.startsWith('/konaklama/')){res.writeHead(404).end();return}
 const relative=decodeURIComponent(u.pathname.slice('/konaklama/'.length))||'index.html';
 const file=path.resolve(root,relative);
 if(!file.startsWith(root+path.sep)||!fs.existsSync(file)||!fs.statSync(file).isFile()){res.writeHead(404).end();return}
 res.setHeader('Content-Type',mime[path.extname(file)]||'application/octet-stream');
 fs.createReadStream(file).pipe(res);
});
(async()=>{
 await new Promise(resolve=>server.listen(0,'127.0.0.1',resolve));
 const base='http://127.0.0.1:'+server.address().port+'/konaklama/';
 const browser=await chromium.launch({headless:true,executablePath:process.env.CHROMIUM_PATH||undefined});
 try {
  for(const width of [320,360,390,1366])for(const theme of ['light','dark']){
   const ctx=await browser.newContext({viewport:{width,height:844}});
   await ctx.route('https://**',route=>route.abort());
   await ctx.addInitScript(t=>localStorage.setItem('konaklama-lr-tema',t),theme);
   let release; const gate=new Promise(r=>{release=r});
   await ctx.route('**/lr-data.json',async r=>{await gate;await r.continue()});
   const page=await ctx.newPage(), errors=[];
   page.on('pageerror',e=>errors.push(e.message));
   try {
    await page.goto(base,{waitUntil:'domcontentloaded'});
    assert.equal(page.url(),base);
    assert.equal(await page.locator('main').isVisible(),true);
    assert.equal(await page.locator('#lr-lock').count(),0);
    assert.equal(await page.locator('#lr-start-note').isVisible(),true);
    release();
    await page.locator('#cards .record-card').first().waitFor();
    assert.equal(await page.locator('#lr-start-note').isVisible(),false);
    assert.equal(await page.locator('.brand-header').evaluate(e=>getComputedStyle(e).borderRadius),'12px');
    assert.equal(await page.locator('.brand-header').evaluate(e=>[getComputedStyle(e).borderTopWidth,getComputedStyle(e).borderRightWidth,getComputedStyle(e).borderBottomWidth,getComputedStyle(e).borderLeftWidth].join(',')),'1px,1px,1px,1px');
    assert.equal(await page.locator('#cards .record-card').count(),Math.min(40,gaziantep));
    const colors=await page.locator('#province').evaluate(e=>{
     const style=getComputedStyle(e), token=document.createElement('span');document.body.append(token);
     const resolve=(property,name)=>{token.style[property]='var('+name+')';return getComputedStyle(token)[property]};
     const expected={background:resolve('backgroundColor','--card2'),border:resolve('borderTopColor','--line'),text:resolve('color','--ink')};token.remove();
     return {actual:{background:style.backgroundColor,border:style.borderTopColor,text:style.color},expected};
    });
    assert.deepEqual(colors.actual,colors.expected,'Header city control must use neutral theme tokens');
    await page.locator('#province').focus();
    assert.equal(await page.locator('#province').evaluate(e=>getComputedStyle(e).outlineStyle),'solid');
    await page.locator('#province').blur();
    console.log('Neutral province colors and focus passed:',width,theme,JSON.stringify(colors.actual));
    const m=await page.evaluate(()=>{
     const h=document.querySelector('.brand-header h1'),p=document.querySelector('.header-province');
     return {titleRight:h.getBoundingClientRect().right,provinceLeft:p.getBoundingClientRect().left,titleScroll:h.scrollWidth,titleWidth:h.clientWidth,overflow:document.documentElement.scrollWidth-innerWidth,cols:getComputedStyle(document.querySelector('#cards')).gridTemplateColumns,badges:[...document.querySelectorAll('.record-badge')].map(x=>[x.scrollWidth,x.clientWidth])};
    });
    assert.ok(m.titleRight<=m.provinceLeft+1&&m.titleScroll<=m.titleWidth+1,'Header overflow '+JSON.stringify(m));
    assert.ok(m.overflow<=1&&m.badges.every(([scroll,client])=>scroll<=client+1),'Card overflow '+JSON.stringify(m));
    if(width===1366)assert.equal(m.cols.split(' ').length,2);
    assert.equal(await page.locator('.record-kind-label').first().isVisible(),true);
    assert.equal(await page.locator('#quality-sort').inputValue(),'reviews');
    const expectedTop=await page.evaluate(()=>[...rows].sort((a,b)=>(b.reviews??-1)-(a.reviews??-1))[0]);
    assert.equal(await page.locator('.record-kind-label').first().innerText(),expectedTop.cat);
    assert.equal(await page.locator('#cards .record-card h2').first().innerText(),expectedTop.name);
    assert.ok(await page.evaluate(()=>streetResults.every((r,i,a)=>i===0||(a[i-1].reviews??-1)>=(r.reviews??-1))),'default reviews descending');
    if(width!==1366)assert.equal(await page.locator('.record-map').first().evaluate(x=>getComputedStyle(x,'::before').content),'"↗"');
    await page.locator('#menu-open').click();
    assert.deepEqual(await page.locator('.drawer-atlases a').evaluateAll(a=>a.map(x=>x.getAttribute('href'))),['https://cisey.github.io/turkiye-atlasi/','https://cisey.github.io/gezi/','https://cisey.github.io/yemek/','https://cisey.github.io/akaryakit-sarj/']);
    await page.locator('#menu-close').click();
    if(width===390||width===1366){
     await page.locator('.record-fav').first().click();
     await page.locator('.record-fav[aria-pressed=true]').first().waitFor();
     await page.locator('#jump-favorites').click();
     await page.locator('#fav-panel').waitFor();
     assert.ok((await page.locator('#jump-favorites').innerText()).includes('(1)'));
     await Promise.all([page.waitForNavigation({waitUntil:'domcontentloaded'}),page.locator('#atlas-home').click()]);
     await page.locator('#cards .record-card').first().waitFor();
     assert.equal(page.url(),base);
     assert.ok((await page.locator('#jump-favorites').innerText()).includes('(1)'));
    }
    assert.deepEqual(errors,[]);
    console.log('Active LR UI passed:',width,theme);
   } finally {release();await ctx.close()}
  }
 } finally{await browser.close();server.close()}
})().catch(e=>{console.error(e);server.close();process.exit(1)});
