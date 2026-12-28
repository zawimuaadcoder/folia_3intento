const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
for(const [n,w,h] of [['m',390,844],['d',1440,900]]){const p=await b.newPage({viewport:{width:w,height:h}});const e=[];p.on('pageerror',x=>e.push(x.message));
await p.goto((process.argv[2].startsWith('http')?'':'file://')+process.argv[2]);await p.waitForTimeout(1500);
console.log(n,await p.evaluate(()=>document.documentElement.scrollWidth),e);
await p.screenshot({path:n+'_full.jpg',fullPage:true,type:'jpeg',quality:70});}
await b.close()})();
