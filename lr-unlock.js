/* AES-256-GCM authenticated unlock. Key never sent to a server, never localStorage. */
(()=>{
 'use strict';
 const slot='cisey.konaklama.private.session.v1',note=document.getElementById('lr-lock-note'),clear=document.getElementById('lr-lock-clear');
 let keyText=location.hash.startsWith('#key=')?location.hash.slice(5):null;
 const invalid=location.hash==='#invalid';
 if(location.hash)history.replaceState(null,'',location.pathname+location.search);
 const forget=()=>{try{sessionStorage.removeItem(slot)}catch{}};
 clear.hidden=false;clear.onclick=()=>{forget();location.replace('./lr-atlas.html')};
 if(invalid){forget();note.textContent='Anahtar geçersiz. Sana gönderilen özel bağlantıyı yeniden aç.';return}
 if(keyText===null)try{keyText=sessionStorage.getItem(slot)}catch{}
 if(!keyText){note.textContent='Kişisel konaklama listesi kilitli. Sana gönderilen anahtarlı bağlantıyı aç.';return}
 if(!/^[A-Za-z0-9_-]{43}$/.test(keyText)){forget();note.textContent='Anahtar geçersiz. Özel bağlantıyı yeniden aç.';return}
 if(!globalThis.crypto?.subtle){forget();note.textContent='Güvenli tarayıcı desteği yok. HTTPS bağlantısını normal Chrome’da aç.';return}
 if(!((location.origin==='https://cisey.github.io'||(location.protocol==='http:'&&location.hostname==='127.0.0.1'))&&location.pathname.startsWith('/konaklama/'))){forget();note.textContent='Bu özel veri yalnız Konaklama Atlası adresinde açılır.';return}
 note.textContent='Kişisel konaklama listesi açılıyor…';
 (async()=>{
  const keyBytes=Uint8Array.from(atob(keyText.replace(/-/g,'+').replace(/_/g,'/')+'='),c=>c.charCodeAt(0));
  if(keyBytes.length!==32)throw Error('invalid key');
  const key=await crypto.subtle.importKey('raw',keyBytes,{name:'AES-GCM'},false,['decrypt']);keyBytes.fill(0);
  const response=await fetch('./lr-private.bin',{cache:'no-store',credentials:'omit',redirect:'error',referrerPolicy:'no-referrer'});
  if(!response.ok)throw Error('asset');
  const bytes=new Uint8Array(await response.arrayBuffer());
  if(bytes.length<28||bytes.length>12*1024*1024)throw Error('size');
  const plain=await crypto.subtle.decrypt({name:'AES-GCM',iv:bytes.subarray(0,12),additionalData:new TextEncoder().encode('cisey-konaklama-lr-v1')},key,bytes.subarray(12));
  const doc=JSON.parse(new TextDecoder('utf-8',{fatal:true}).decode(plain));
  if(doc?.format!=='private-lr-locked-v1'||!doc.docs||Object.keys(doc.docs).length!==81||!Object.entries(doc.docs).every(([name,text])=>/^konaklama-[0-9]{2}\.json$/.test(name)&&typeof text==='string'))throw Error('format');
  window.__lrPrivateDocs=Object.freeze(doc.docs);
  try{sessionStorage.setItem(slot,keyText)}catch{}keyText=null;
  const script=document.createElement('script');script.src='./lr-runtime.js';
  script.onload=()=>{
    document.body.classList.remove('lr-locked');
    const footer=document.querySelector('.source-footer')||document.querySelector('footer')||document.querySelector('main');
    const lock=document.createElement('button');lock.type='button';lock.textContent='Kişisel listeyi kilitle';lock.onclick=()=>{forget();location.replace('./lr-atlas.html')};footer?.append(lock);
  };
  script.onerror=()=>{delete window.__lrPrivateDocs;forget();note.textContent='Uygulama kodu yüklenemedi. Özel bağlantıyı yeniden aç.'};
  document.head.append(script);
 })().catch(()=>{keyText=null;delete window.__lrPrivateDocs;forget();note.textContent='Anahtar yanlış veya şifreli veri açılamadı. Sana gönderilen özel bağlantıyı yeniden aç.'});
})();
