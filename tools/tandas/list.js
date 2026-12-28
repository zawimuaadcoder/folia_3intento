const {chromium}=require('playwright');const fs=require('fs');
const Q=JSON.parse(fs.readFileSync(process.argv[2]));const out=process.argv[3];
(async()=>{
const b=await chromium.launch();const ctx=await b.newContext({locale:'es-ES'});const p=await ctx.newPage();
let all=fs.existsSync(out)?JSON.parse(fs.readFileSync(out)):[];
for(const q of Q){
 try{
 await p.goto('https://www.google.com/maps/search/'+encodeURIComponent(q)+'?hl=es',{timeout:45000,waitUntil:'domcontentloaded'});
 try{await p.click('button:has-text("Aceptar todo")',{timeout:3000})}catch(e){}
 await p.waitForSelector('div[role=feed]',{timeout:15000});
 for(let i=0;i<6;i++){await p.evaluate(()=>{const f=document.querySelector('div[role=feed]');f.scrollBy(0,4000)});await p.waitForTimeout(1500);}
 const rows=await p.evaluate(()=>[...document.querySelectorAll('div[role=feed] a.hfpxzc')].map(a=>{const c=a.closest('div[role=article]')||a.parentElement;
   const rv=c.querySelector('span[role=img]');return {name:a.getAttribute('aria-label'),href:a.href,rating:rv?rv.getAttribute('aria-label'):'',text:c.innerText,web:!!c.querySelector('a[data-value="Sitio web"],a[aria-label^="Visitar"]')}}));
 rows.forEach(r=>r.q=q); all.push(...rows); console.log(q,rows.length);
 fs.writeFileSync(out,JSON.stringify(all));
 }catch(e){console.log('ERR',q,e.message.slice(0,100))}
 await p.waitForTimeout(2000);
}
await b.close();})();
