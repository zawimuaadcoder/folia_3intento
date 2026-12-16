const {chromium}=require('playwright');const fs=require('fs');
const IN=JSON.parse(fs.readFileSync(process.argv[2]));const out=process.argv[3];
(async()=>{
const b=await chromium.launch();const ctx=await b.newContext({locale:'es-ES'});const p=await ctx.newPage();
let res=fs.existsSync(out)?JSON.parse(fs.readFileSync(out)):{};
for(const r of IN){ if(res[r.href])continue;
 try{
  await p.goto(r.href+(r.href.includes('?')?'&':'?')+'hl=es',{timeout:45000,waitUntil:'domcontentloaded'});
  try{await p.click('button:has-text("Aceptar todo")',{timeout:2500})}catch(e){}
  await p.waitForSelector('h1',{timeout:15000}); await p.waitForTimeout(1500);
  const info=await p.evaluate(()=>{const g=s=>{const e=document.querySelector(s);return e?(e.getAttribute('aria-label')||e.innerText):''};
    return {web:g('a[data-item-id="authority"]'),phone:g('button[data-item-id^="phone"]'),addr:g('button[data-item-id="address"]'),cat:g('button.DkEaL'),claim:!!document.querySelector('a[data-item-id="merchant"]'),
     ig:[...document.querySelectorAll('a[href*="instagram.com"],a[href*="facebook.com"]')].map(a=>a.href).slice(0,3)}});
  let dates=[];
  const tab=await p.$('button[role=tab][aria-label*="Reseñas"]');
  if(tab){await tab.click();await p.waitForTimeout(2000);
   try{await p.click('button[aria-label="Ordenar reseñas"]',{timeout:4000});await p.waitForTimeout(1200);
       await p.click('[role=menuitemradio]:has-text("Más recientes")',{timeout:4000});await p.waitForTimeout(2500);}catch(e){console.log('nosort')}
   let last=-1;for(let i=0;i<14;i++){const c=await p.evaluate(()=>{const n=document.querySelectorAll('span.rsqaWe, span.xRkPPb').length;const e=[...document.querySelectorAll('span.rsqaWe, span.xRkPPb')].pop();if(e)e.scrollIntoView();return n});if(c===last&&i>2)break;last=c;await p.waitForTimeout(1100);}
   dates=await p.evaluate(()=>[...document.querySelectorAll('span.rsqaWe, span.xRkPPb')].map(e=>e.innerText.trim()));
  }
  res[r.href]={...info,dates,newest:dates[0]||'',oldest:dates[dates.length-1]||'',n:dates.length};
  console.log(r.name,'|',res[r.href].oldest,'|',dates.length,'|',info.web);
  fs.writeFileSync(out,JSON.stringify(res));
 }catch(e){console.log('ERR',r.name,e.message.slice(0,80))}
}
await b.close();})();
