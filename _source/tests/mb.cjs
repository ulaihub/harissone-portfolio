const { chromium, devices } = require('playwright');
(async()=>{const b=await chromium.launch();
for(const [n,o] of [['d',{viewport:{width:1440,height:900}}],['m',devices['iPhone 13']],['low',{...devices['iPhone 13']}]]){
const c=await b.newContext(o);const p=await c.newPage();const er=[];p.on('pageerror',e=>er.push(e.message));
await p.addInitScript(n=>{sessionStorage.hfBoot='1';localStorage.lang='fr';if(n==='low')Object.defineProperty(navigator,'deviceMemory',{get:()=>2})},n);
for(const k of ['longstar/site']){await p.goto('http://localhost:8765/#projet/'+k);await p.waitForTimeout(2500);
 const r=await p.evaluate(()=>{const m=document.querySelector('.pj-mob');if(!m||m.hidden)return 'none';m.scrollIntoView({block:'center'});return m.className});
 await p.waitForTimeout(4000);const t=await p.evaluate(()=>{const i=document.querySelector('.pm-sc img');return [i&&i.complete,getComputedStyle(i).transform,document.querySelector('.pm-ph').className]});
 console.log(n,k,r,JSON.stringify(t));await p.screenshot({path:`mb-${n}-${k.split('/')[0]}.png`})}
const ov=await p.evaluate(()=>document.documentElement.scrollWidth);console.log(n,'w',ov,er);await c.close()}await b.close()})();
