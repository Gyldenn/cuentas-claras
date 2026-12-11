const fmt=(n,d=2)=>isFinite(n)?n.toLocaleString('es-AR',{minimumFractionDigits:d,maximumFractionDigits:d}):'—';
const ars=n=>'$ '+fmt(n);
const num=id=>{const v=document.getElementById(id).value.replace(/\./g,'').replace(',','.');return parseFloat(v)};
const $=id=>document.getElementById(id);
async function getJSON(url,ttlMin=30){
  const k='c:'+url;try{const c=JSON.parse(localStorage.getItem(k)||'null');if(c&&Date.now()-c.t<ttlMin*6e4)return c.d}catch(e){}
  const r=await fetch(url);if(!r.ok)throw new Error(r.status);const d=await r.json();
  try{localStorage.setItem(k,JSON.stringify({t:Date.now(),d}))}catch(e){}return d}
// Contador de visitas anónimo (sin cookies ni datos personales): 1 por página y sesión. Leer con visitas.py
(function(){try{if(!/github\.io$/.test(location.hostname))return;
  const s=(location.pathname.replace(/^\/cuentas-claras\/?/,'').replace(/\/$/,'')||'inicio').replace(/[^a-z0-9-]/gi,'-');
  const k='v:'+s;if(sessionStorage.getItem(k))return;sessionStorage.setItem(k,1);
  fetch('https://abacus.jasoncameron.dev/hit/cuentas-claras-gyl/'+s,{mode:'cors',keepalive:true}).catch(()=>{});
}catch(e){}})();
