const fmt=(n,d=2)=>isFinite(n)?n.toLocaleString('es-AR',{minimumFractionDigits:d,maximumFractionDigits:d}):'—';
const ars=n=>'$ '+fmt(n);
const num=id=>{const v=document.getElementById(id).value.replace(/\./g,'').replace(',','.');return parseFloat(v)};
const $=id=>document.getElementById(id);
async function getJSON(url,ttlMin=30){
  const k='c:'+url;try{const c=JSON.parse(localStorage.getItem(k)||'null');if(c&&Date.now()-c.t<ttlMin*6e4)return c.d}catch(e){}
  const r=await fetch(url);if(!r.ok)throw new Error(r.status);const d=await r.json();
  try{localStorage.setItem(k,JSON.stringify({t:Date.now(),d}))}catch(e){}return d}
