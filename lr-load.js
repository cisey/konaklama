/* Load the public accommodation view, without accounts or access keys. */
(()=>{ 'use strict';
 const note=document.getElementById('lr-start-note')||document.getElementById('lr-lock-note');
 const showError=text=>{if(note)note.textContent=text};
 const ready=()=>{document.body.classList.remove('lr-locked');if(note)note.hidden=true;document.querySelector('.brand-header')?.removeAttribute('inert');document.getElementById('app')?.removeAttribute('inert')};
 if(location.hash.startsWith('#key='))history.replaceState(null,'',location.pathname+location.search);
 try{sessionStorage.removeItem('cisey.konaklama.private.session.v1')}catch{}
 (async()=>{
  const response=await fetch('./lr-data.json',{cache:'no-cache',credentials:'omit',redirect:'error'});
  if(!response.ok)throw Error('data');
  const doc=await response.json();
  if(doc?.format!=='lr-lodging-public-v1'||!doc.docs||Object.keys(doc.docs).length!==81||!Object.entries(doc.docs).every(([name,text])=>/^konaklama-[0-9]{2}\.json$/.test(name)&&typeof text==='string'))throw Error('format');
  window.__lrPrivateDocs=Object.freeze(doc.docs);
  document.getElementById('province')?.replaceChildren();
  const script=document.createElement('script');script.src='./lr-runtime.js?v=20270101-menu-cache-v12';script.onload=ready;script.onerror=()=>{showError('Uygulama y\u00fcklenemedi. Sayfay\u0131 yenile.')};document.head.append(script);
 })().catch(()=>{showError('Konaklama verisi y\u00fcklenemedi. Sayfay\u0131 yenile.')});
})();
