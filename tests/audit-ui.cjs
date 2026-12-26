const {chromium}=require('playwright');
const assert=require('node:assert/strict');
const base='http://127.0.0.1:8000/';
const {normal}=require('./visible-records.cjs');const count=normal('41').length;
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
  const serviceRecord=normal('41').find(r=>r.osm_services?.internet_access==='wlan');
  if(serviceRecord){await p.fill('#search',serviceRecord.name);const card=p.locator('.card').filter({has:p.getByRole('heading',{name:serviceRecord.name,exact:true})}).first();await card.waitFor();assert.equal(await card.locator('.card-location').textContent(),serviceRecord.province+' · '+(serviceRecord.district??'İlçe bilinmiyor'));assert.equal(await card.locator('.service-label,.addr').count(),0);assert.equal(await card.getByText('Wi-Fi (OSM, teyitsiz)',{exact:false}).count(),0);await p.fill('#search','')}

  // Facilities use positive source values only, including WLAN in general internet.
  const real41=normal('41').filter(r=>r.type!=='polisevi');
  const all54=normal('54');
  const real54=all54.filter(r=>r.type!=='polisevi');
  const wifi=r=>['wlan','wlan;wired','wired;wlan'].includes(r.osm_services?.internet_access);
  const internet=r=>['yes','wired','wlan','wlan;wired','wired;wlan'].includes(r.osm_services?.internet_access);
  const accessible=r=>r.osm_services?.wheelchair==='yes';
  const limited=r=>r.osm_services?.wheelchair==='limited';
  const checkService=async(value,records,predicate)=>{
   await p.selectOption('#service',value);
   const expected=records.filter(predicate);
   assert.equal(await p.locator('#count').textContent(),expected.length+' OSM kaydı');
   assert.equal(await p.locator('.card').count(),Math.min(20,expected.length));
   const headings=await p.locator('.card h2').allTextContents();
   assert.ok(headings.every(name=>expected.some(r=>r.name===name)));
  };
  assert.ok(await p.locator('#serviceField').isVisible());
  assert.equal(await p.locator('#service option[value="breakfast"]').count(),0);
  await checkService('wifi',real41,wifi);
  const district=real41.find(r=>wifi(r)&&r.district).district;
  await p.selectOption('#district',district);
  assert.equal(await p.locator('#count').textContent(),real41.filter(r=>wifi(r)&&r.district===district).length+' OSM kaydı');
  await p.selectOption('#district','');
  await checkService('internet',real41,internet);
  await checkService('wheelchair',real41,accessible);
  await p.selectOption('#province','54');
  await p.locator('#count').getByText(all54.length+' OSM kaydı',{exact:true}).waitFor();
  assert.equal(await p.locator('#service').inputValue(),'');
  await checkService('wheelchair_limited',real54,limited);
  await checkService('wheelchair',real54,accessible);
  await checkService('wifi',real54,wifi);
  await p.click('#demo');
  await p.locator('#count').getByText('3 örnek kayıt',{exact:true}).waitFor();
  assert.equal(await p.locator('#serviceField').isVisible(),false);
  assert.equal(await p.locator('#service').inputValue(),'');
  await p.click('#demo');
  await p.locator('#count').getByText(all54.length+' OSM kaydı',{exact:true}).waitFor();
  await p.selectOption('#province','41');
  await p.locator('#count').getByText(count+' OSM kaydı',{exact:true}).waitFor();
  const footer= p.locator('footer');
  for(const [name,href] of [['Projeler · Anasayfa','https://cisey.github.io/'],['Türkiye Atlası','https://cisey.github.io/turkiye-atlasi/'],['GitHub','https://github.com/cisey/konaklama']])assert.equal(await footer.getByRole('link',{name,exact:true}).getAttribute('href'),href);
  // Atlas design system v1: CSS surface and browser theme color must agree in both themes.
  assert.equal(await p.locator('html').getAttribute('data-theme'),'light');
  assert.equal(await p.evaluate(()=>getComputedStyle(document.documentElement).getPropertyValue('--bg').trim()),'#f4f6f9');
  assert.equal(await p.locator('meta[name="theme-color"]').getAttribute('content'),'#f4f6f9');
  await p.click('#theme');assert.equal(await p.locator('html').getAttribute('data-theme'),'dark');
  assert.equal(await p.evaluate(()=>getComputedStyle(document.documentElement).getPropertyValue('--bg').trim()),'#121722');
  assert.equal(await p.locator('meta[name="theme-color"]').getAttribute('content'),'#121722');
  await p.click('#mapToggle');await p.locator('#map path.leaflet-interactive').first().waitFor();
  await p.selectOption('#service','wifi');
  assert.equal(await p.locator('#map path.leaflet-interactive').count(),real41.filter(wifi).length);
  await p.selectOption('#service','');
  const map=await p.locator('#mapPanel').boundingBox(),list=await p.locator('#results').boundingBox();
  assert.ok(map.y+map.height<=list.y+1,'desktop map must be above list');
  assert.ok(Math.abs(map.width-list.width)<2,'desktop map must fill list width');
  const first=await p.locator('.card').nth(0).boundingBox(),second=await p.locator('.card').nth(1).boundingBox();
  assert.ok(second.x>first.x&&Math.abs(second.y-first.y)<2,'desktop list must show two columns');
  assert.equal(await p.locator('html').getAttribute('data-layout'),'desktop');
  assert.ok(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'desktop must not overflow horizontally');
  assert.equal(await p.locator('.card .map-pin-btn').count(),0);
  assert.equal(await p.locator('#map path.leaflet-interactive').count(),count);
  await p.setViewportSize({width:360,height:800});
  await p.waitForFunction(()=>document.documentElement.dataset.layout==='mobile');
  assert.ok(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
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
  await p.selectOption('#service','wifi');
  assert.equal(await p.locator('#count').textContent(),real41.filter(r=>JSON.parse(saved).includes(r.id)&&wifi(r)).length+' OSM kaydı');
  await p.selectOption('#service','');
  await p.evaluate(()=>localStorage.setItem('konaklama:favorites','broken-json'));
  await q.locator('#favoriteStatus').getByText('Favori deposu okunamadı',{exact:false}).waitFor();
  assert.equal(await q.locator('.star').first().isDisabled(),true);
  assert.equal(await q.evaluate(()=>localStorage.getItem('konaklama:favorites')),'broken-json');
  await p.evaluate(saved=>localStorage.setItem('konaklama:favorites',saved),saved);
  await q.waitForFunction(()=>!document.querySelector('#favoriteStatus').textContent);
  // Explicit layout switch persists across pages and avoids horizontal overflow.
  await p.setViewportSize({width:1280,height:900});
  await p.waitForFunction(()=>document.documentElement.dataset.layout==='desktop');
  await p.click('.layout-switch [data-layout-choice="mobile"]');
  assert.equal(await p.locator('html').getAttribute('data-layout'),'mobile');
  assert.equal(await p.evaluate(()=>localStorage.getItem('konaklama:layout')),'mobile');
  assert.equal(await p.locator('.layout-switch [data-layout-choice="mobile"]').getAttribute('aria-pressed'),'true');
  assert.ok(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
  await p.goto(base+'resmi-konaklama.html');
  await p.getByText('6 resmî kaynak',{exact:true}).waitFor();
  assert.equal(await p.locator('html').getAttribute('data-theme'),'dark');
  assert.equal(await p.locator('html').getAttribute('data-layout'),'mobile');
  assert.ok(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
  await p.click('.layout-switch [data-layout-choice="desktop"]');
  assert.equal(await p.locator('html').getAttribute('data-layout'),'desktop');
  assert.equal(await p.evaluate(()=>localStorage.getItem('konaklama:layout')),'desktop');
  assert.equal(await p.locator('.layout-switch [data-layout-choice="desktop"]').getAttribute('aria-pressed'),'true');
  assert.ok(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
  assert.equal(await p.locator('footer').getByRole('link',{name:'GitHub',exact:true}).getAttribute('href'),'https://github.com/cisey/konaklama');
  assert.equal(await p.locator('footer').getByRole('link',{name:'Projeler · Anasayfa',exact:true}).getAttribute('href'),'https://cisey.github.io/');
  assert.deepEqual(errors,[]);
  console.log('Integration UI audit passed');
 }finally{await b.close()}
})().catch(e=>{console.error(e);process.exit(1)});
