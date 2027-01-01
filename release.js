"use strict";
// Pin the public package's hashes once per page. An open tab may not mix a
// newer province file with its older review index/retirements. Only the
// documented unpackaged localhost server has no release manifest.
let releaseHashes=null;
class ReleaseMismatch extends Error {}
const shaPattern=/^[0-9a-f]{64}$/;
const localDevelopment=()=>["localhost","127.0.0.1","[::1]"].includes(location.hostname);
function parseRelease(doc){
 if(!doc||!(/^[0-9a-f]{40}$/.test(doc.git_revision||""))||!doc.sha256||typeof doc.sha256!=="object"||Array.isArray(doc.sha256)||Object.values(doc.sha256).some(x=>typeof x!=="string"||!shaPattern.test(x)))throw new ReleaseMismatch("Yayın doğrulama dosyası geçersiz");
 return doc.sha256;
}
async function initRelease(){
 // The generated single-file preview is an atomic, build-checked bundle.
 if(window.PREVIEW_DATA)return;
 const res=await fetch("release.json",{cache:"no-store"});
 if(res.status===404&&localDevelopment())return;
 if(!res.ok)throw new ReleaseMismatch("Yayın doğrulama dosyası yüklenemedi");
 try{releaseHashes=parseRelease(await res.json())}catch{throw new ReleaseMismatch("Yayın doğrulama dosyası geçersiz")}
}
const verifiedCache=new Map(),MAX_CACHED_PROVINCES=4,provinceDataPattern=/^data\/osm\/[0-9]{2}\.json$/;
async function data(path,qualityHash){
 if(window.PREVIEW_DATA){
  if(!Object.hasOwn(window.PREVIEW_DATA,path))throw new ReleaseMismatch("Önizleme dosyası eksik");
  // Parsed objects are embedded together in the single-file preview; its
  // generation checks every raw OSM file against the quality index.
  return window.PREVIEW_DATA[path];
 }
 const releaseHash=releaseHashes?.[path];
 if(releaseHashes&&(!Object.hasOwn(releaseHashes,path)||!shaPattern.test(releaseHash)))throw new ReleaseMismatch("Yayın dosyası listesinde yok");
 if(qualityHash!==undefined&&(!shaPattern.test(qualityHash)||(releaseHash&&releaseHash!==qualityHash)))throw new ReleaseMismatch("Kaynak ve inceleme sürümü farklı");
 const expected=releaseHash||qualityHash;
 const cacheKey=expected&&provinceDataPattern.test(path)?path+"\0"+expected:null;
 if(cacheKey&&verifiedCache.has(cacheKey)){
  const cached=verifiedCache.get(cacheKey);
  verifiedCache.delete(cacheKey);verifiedCache.set(cacheKey,cached);
  return cached;
 }
 const res=await fetch(path,{cache:"no-cache"});if(!res.ok){if(expected&&(res.status===404||res.status===410))throw new ReleaseMismatch("Sabit yayın dosyası artık yüklenemiyor");throw Error("HTTP "+res.status)}
 if(!expected)return res.json();
 if(!globalThis.crypto?.subtle)throw new ReleaseMismatch("Tarayıcı kaynak doğrulamasını desteklemiyor");
 const raw=await res.arrayBuffer();
 const digest=Array.from(new Uint8Array(await crypto.subtle.digest("SHA-256",raw)),v=>v.toString(16).padStart(2,"0")).join("");
 if(digest!==expected)throw new ReleaseMismatch("Kaynak ve inceleme sürümü farklı");
 const parsed=JSON.parse(new TextDecoder().decode(raw));
 if(cacheKey){verifiedCache.set(cacheKey,parsed);while(verifiedCache.size>MAX_CACHED_PROVINCES)verifiedCache.delete(verifiedCache.keys().next().value)}
 return parsed;
}

function syncThemeMeta(){
 const color=getComputedStyle(document.documentElement).getPropertyValue("--bg").trim();
 if(/^#[0-9a-f]{6}$/i.test(color))document.querySelector('meta[name="theme-color"]').content=color;
}
