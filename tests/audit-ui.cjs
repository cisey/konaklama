const {chromium}=require('playwright');
const assert=require('node:assert/strict');
const base='http://127.0.0.1:8000/';
const count=require('../data/osm/41.json').records.length-require('../data/reviews/41.json').reviews.length;
(async()=>{
 const b=await chromium.launch({headless:true,executablePath:process.env.CHROMIUM_PATH||undefined});
 try{
  const ctx=await b.newContext({viewport:{width:1280,height:900}});
  await ctx.route('https://tile.openstreetmap.org/**',r=>r.abort());
  const p=await ctx.newPage(),q=await ctx.newPage(),errors=[];
  for(const page of [p,q]){page.on('pageerror',e=>errors.push(e.message));await page.goto(base);await page.locator('#count').getByText(count+' OSM kaydı',{exact:true}).waitFor()}
  await p.selectOption('#type','ogretmenevi');
  assert.equal(await p.locator('#teacherLinks').getByRole('link',{name:'MEB öğretmenevi listesi ↗'}).getAttribute('href'),'https://dhgm.meb.gov.tr/edestek/ogretmenevi/ogretmenevi_liste.aspx');
  assert.equal(await p.locator('#teacherLinks').getByRole('link',{name:'Bağımsız rehber ↗'}).getAttribute('href'),'https://ogretmenevine.com/sehir/kocaeli');
  await p.selectOption('#type','');assert.equal(await p.locator('#teacherLinks').isVisible(),false);
  const serviceRecord=require('../data/osm/41.json').records.find(r=>r.osm_services?.internet_access==='wlan');
  if(serviceRecord){await p.fill('#search',serviceRecord.name);const card=p.locator('.card').filter({has:p.getByRole('heading',{name:serviceRecord.name,exact:true})}).first();await card.locator('.service-label').getByText('Wi-Fi',{exact:false}).waitFor();await p.fill('#search','')}
  const footer= p.locator('footer');
  for(const [name,href] of [['Projeler · Anasayfa','https://cisey.github.io/'],['Türkiye Atlası','https://cisey.github.io/turkiye-atlasi/'],['GitHub','https://github.com/cisey/konaklama']])assert.equal(await footer.getByRole('link',{name,exact:true}).getAttribute('href'),href);
  await p.click('#theme');assert.equal(await p.locator('html').getAttribute('data-theme'),'dark');
  assert.equal(await p.evaluate(()=>getComputedStyle(document.documentElement).getPropertyValue('--bg').trim()),'#0b0f17');
  await p.click('#mapToggle');await p.locator('#map path.leaflet-interactive').first().waitFor();
  const map=await p.locator('#mapPanel').boundingBox(),list=await p.locator('#results').boundingBox();
  assert.ok(map.x>list.x+list.width-1,'desktop map must be beside list');
  await p.setViewportSize({width:360,height:800});assert.ok(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
  const mobileMap=await p.locator('#mapPanel').boundingBox(),mobileList=await p.locator('#results').boundingBox();
  assert.ok(mobileMap.y+mobileMap.height<=mobileList.y+1,'mobile map must be above list');
  await p.click('#mapToggle');
  // Two tabs save different IDs together. Buttons use requested add/remove intent and
  // Web Locks merge the current disk state rather than replacing an old in-memory set.
  const a=p.locator('.star').nth(0),c=q.locator('.star').nth(1);
  await Promise.all([a.click(),c.click()]);
  await p.waitForFunction(()=>JSON.parse(localStorage.getItem('konaklama:favorites')||'[]').length===2);
  await q.waitForFunction(()=>document.querySelectorAll('.star[aria-pressed=true]').length===2);
  await p.click('#favorites');await p.waitForFunction(()=>document.querySelectorAll('.card').length===2);
  const saved=await p.evaluate(()=>localStorage.getItem('konaklama:favorites'));
  await p.evaluate(()=>localStorage.setItem('konaklama:favorites','broken-json'));
  await q.locator('#favoriteStatus').getByText('Favori deposu okunamadı',{exact:false}).waitFor();
  assert.equal(await q.locator('.star').first().isDisabled(),true);
  assert.equal(await q.evaluate(()=>localStorage.getItem('konaklama:favorites')),'broken-json');
  await p.evaluate(saved=>localStorage.setItem('konaklama:favorites',saved),saved);
  await q.waitForFunction(()=>!document.querySelector('#favoriteStatus').textContent);
  await p.goto(base+'resmi-konaklama.html');
  await p.getByText('6 resmî kaynak',{exact:true}).waitFor();
  assert.equal(await p.locator('html').getAttribute('data-theme'),'dark');
  assert.equal(await p.locator('footer').getByRole('link',{name:'GitHub',exact:true}).getAttribute('href'),'https://github.com/cisey/konaklama');
  assert.equal(await p.locator('footer').getByRole('link',{name:'Projeler · Anasayfa',exact:true}).getAttribute('href'),'https://cisey.github.io/');
  assert.deepEqual(errors,[]);
  console.log('Integration UI audit passed');
 }finally{await b.close()}
})().catch(e=>{console.error(e);process.exit(1)});
