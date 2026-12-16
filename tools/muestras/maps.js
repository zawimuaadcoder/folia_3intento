const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const ctx=await b.newContext({locale:'es-ES',viewport:{width:1300,height:900}});const p=await ctx.newPage();
const href=fs.readFileSync('href.txt','utf8').trim();
await p.goto(href+'&hl=es',{waitUntil:'domcontentloaded'});try{await p.click('button:has-text("Aceptar todo")',{timeout:3000})}catch(e){}
await p.waitForSelector('h1');await p.waitForTimeout(2500);
const info=await p.evaluate(()=>({h1:document.querySelector('h1').innerText,txt:document.querySelector('div[role=main]').innerText.slice(0,2500)}));
fs.writeFileSync('info.txt',info.h1+'\n'+info.txt);
const tab=await p.$('button[role=tab][aria-label*="Reseñas"]');
if(tab){await tab.click();await p.waitForTimeout(2500);
 for(let i=0;i<10;i++){await p.evaluate(()=>{const e=[...document.querySelectorAll('div.jftiEf')].pop();if(e)e.scrollIntoView()});await p.waitForTimeout(1000);}
 await p.evaluate(()=>document.querySelectorAll('button.w8nwRe').forEach(b=>b.click()));await p.waitForTimeout(800);
 const rv=await p.evaluate(()=>[...document.querySelectorAll('div.jftiEf')].map(d=>({a:(d.querySelector('.d4r55')||{}).innerText,d:(d.querySelector('.rsqaWe')||{}).innerText,t:(d.querySelector('.wiI7pd')||{}).innerText})));
 fs.writeFileSync('reviews.json',JSON.stringify(rv,null,1));console.log('reviews',rv.length);}
const pt=await p.$('button[role=tab][aria-label*="Fotos"], button[aria-label^="Foto de"], button.aoRNLd');
if(pt){await pt.click();await p.waitForTimeout(3000);
 for(let i=0;i<6;i++){await p.mouse.wheel(0,3000);await p.waitForTimeout(800);}
 const urls=await p.evaluate(()=>[...new Set([...document.querySelectorAll('[style*="googleusercontent"]')].map(e=>(e.style.backgroundImage.match(/url\("?(.*?)"?\)/)||[])[1]).filter(Boolean))]);
 fs.writeFileSync('photos.json',JSON.stringify(urls,null,1));console.log('photos',urls.length);}
await b.close()})();
