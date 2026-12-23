"use strict";
// Candidate/large province smoke test, never calls public tile service.
const { chromium } = require("playwright");
const assert = require("node:assert/strict");
const { performance } = require("node:perf_hooks");
const code = process.env.SCALE_PROVINCE || "34";
const quality = require("../data/quality-index.json").provinces[code];
const records = require("../data/osm/" + code + ".json").records.filter(r=>!quality[r.id]?.flags?.length).map(r=>({...r,type:quality[r.id]?.type||r.type}));
(async () => {
  const browser = await chromium.launch({headless:true, executablePath:process.env.CHROMIUM_PATH || undefined});
  try {
    const ctx = await browser.newContext({viewport:{width:360,height:800},isMobile:true,hasTouch:true});
    await ctx.route("https://tile.openstreetmap.org/**", route => route.abort());
    const page = await ctx.newPage(), errors = [];
    page.on("pageerror", error => errors.push(error.message));
    await page.goto("http://127.0.0.1:8000/");
    await page.locator("#count").getByText("97 OSM kaydı",{exact:true}).waitFor();
    let start = performance.now();
    await page.selectOption("#province",code);
    await page.locator("#count").getByText(records.length+" OSM kaydı",{exact:true}).waitFor();
    console.log("list load ms:",Math.round(performance.now()-start));
    assert.equal(await page.locator(".card").count(),20);
    start = performance.now();
    await page.click("#mapToggle");
    await page.waitForFunction(n=>document.querySelectorAll("#map path.leaflet-interactive").length===n,records.length);
    console.log("all map markers ms:",Math.round(performance.now()-start));
    const hotels = records.filter(r=>r.type==="otel").length;
    start = performance.now();
    await page.selectOption("#type","otel");
    await page.locator("#count").getByText(hotels+" OSM kaydı",{exact:true}).waitFor();
    assert.equal(await page.locator(".card").count(),20);
    assert.equal(await page.locator("#map path.leaflet-interactive").count(),hotels);
    console.log("filter + map ms:",Math.round(performance.now()-start));
    assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),true);
    assert.deepEqual(errors,[]);
    console.log("Scale UI passed:", records.length, "records; tiles blocked intentionally");
  } finally { await browser.close(); }
})().catch(error=>{console.error(error);process.exit(1)});
