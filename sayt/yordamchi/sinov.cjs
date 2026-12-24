const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:420,height:900}});
const xato=[];p.on('pageerror',e=>xato.push(String(e)));p.on('response',r=>{if(r.status()>=400)xato.push(r.status()+' '+r.url())});
const kod=process.argv[2],ms=(process.argv[3]||'1').split(',');
await p.goto('http://localhost:4199/icho/');await p.waitForSelector('.yil');console.log('yillar',await p.$$eval('.yil h2',x=>x.map(e=>e.textContent.trim()).join(' | ')));
for(const m of ms){await p.goto('http://localhost:4199/icho/#o/'+kod+'/'+m);await p.waitForSelector('.punkt__bosh');await p.waitForTimeout(400);
const n=await p.$$eval('.punkt',x=>x.length);
// hamma punktda yechimni ochish
for(let i=0;i<n;i++){const el=(await p.$$('.punkt'))[i];const bb=await el.$('[data-amal="bilmayman"]');if(bb){await bb.click();const e2=(await p.$$('.punkt'))[i];const y=await e2.$('[data-amal="yechim"]');if(y)await y.click();}}
await p.waitForTimeout(500);await p.evaluate(()=>document.querySelectorAll('img').forEach(i=>i.loading='eager'));await p.waitForTimeout(700);
const br=await p.$$eval('img',x=>x.filter(i=>i.complete&&!i.naturalWidth).map(i=>i.src));const w=await p.evaluate(()=>document.documentElement.scrollWidth);
const xom=await p.evaluate(()=>{const t=document.querySelector('main').innerText;return (t.match(/.{0,25}(~\w+~|\^[^\s^]{1,8}\^|\*\*|\$[^$]{2,40}\$|\{\{smi).{0,25}/g)||[]).slice(0,8)});
console.log(kod,m,'punkt',n,'buzuq rasm',br.length,br.slice(0,2),'kenglik',w,'xom',xom);await p.screenshot({path:`/tmp/s_${kod}_${m}.png`,fullPage:true});}
console.log('xatolar',[...new Set(xato)].slice(0,8));await b.close()})()
