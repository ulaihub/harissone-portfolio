const { chromium, devices } = require('playwright');
(async()=>{const b=await chromium.launch();
for(const [n,o,l,th] of [['d',{viewport:{width:1440,height:900}},'fr','light'],['m',devices['iPhone 13'],'fr','dark'],['s',{viewport:{width:320,height:640},isMobile:true,hasTouch:true},'en','light']]){
const c=await b.newContext(o);const p=await c.newPage();const er=[];p.on('pageerror',e=>er.push(e.message));await p.addInitScript(([l,th])=>{sessionStorage.hfBoot='1';localStorage.lang=l;localStorage.theme=th},[l,th]);
await p.goto('http://localhost:8765/');await p.waitForTimeout(700);
await p.evaluate(()=>document.getElementById('stack').scrollIntoView());await p.waitForTimeout(1500);await p.screenshot({path:`at-${n}-1.png`});
await p.click('#stIc button:nth-child(14)',{force:true});await p.waitForTimeout(500);await p.evaluate(()=>document.getElementById('stCard').scrollIntoView({block:'center'}));await p.screenshot({path:`at-${n}-2.png`});
await p.click('#stCh [data-v=web]');await p.waitForTimeout(800);await p.evaluate(()=>document.getElementById('stRec').scrollIntoView({block:'center'}));await p.screenshot({path:`at-${n}-3.png`});
await p.click('#stGo');await p.waitForTimeout(1500);const pr=await p.evaluate(()=>document.querySelector('#brForm [data-k=type] [data-v=web]').getAttribute('aria-pressed'));
const ov=await p.evaluate(()=>document.documentElement.scrollWidth);
console.log(n,'brief web',pr,'largeur',ov,er);await c.close()}await b.close()})();
