/* The real /konaklama/ entry is locked, never the old OSM page by default. */
(()=>{
 'use strict';
 const path=location.pathname,allowed=(location.origin==='https://cisey.github.io'||(location.protocol==='http:'&&location.hostname==='127.0.0.1'))&&['/konaklama/','/konaklama/index.html'].includes(path);
 if(!allowed)return; // existing localhost legacy QA at /
 const fragment=location.hash.slice(1),key=fragment.startsWith('key=')?fragment.slice(4):'';
 const plausible=/^[A-Za-z0-9_-]{43}$/.test(key),slot='cisey.konaklama.private.session.v1';
 if(location.hash)history.replaceState(null,'',location.pathname+location.search);
 let forwarded='';
 if(fragment.startsWith('key=')){
  try{sessionStorage.removeItem(slot);if(plausible)sessionStorage.setItem(slot,key)}catch{if(plausible)forwarded='#key='+key}
  if(!plausible)forwarded='#invalid'
 }
 location.replace('./lr-atlas.html'+location.search+forwarded);
})();
