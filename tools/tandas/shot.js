const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:2});
const L=JSON.parse(fs.readFileSync(process.argv[2]||'sel.json'));
for(let i=1;i<=L.length;i++){const f='site_'+String(i).padStart(2,'0')+'.html';
await p.goto('file://'+process.cwd()+'/'+f);await p.waitForLoadState('networkidle');await p.waitForTimeout(400);
const safe=L[i-1].show.normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/[^A-Za-z0-9]+/g,'_');
await p.screenshot({path:(process.argv[3]||'capturas')+'/'+String(i).padStart(2,'0')+'_Muestra_web_'+safe+'.jpg',fullPage:true,type:'jpeg',quality:82});}
await b.close();})();
