const { chromium, devices } = require('playwright');
(async()=>{const b=await chromium.launch();
for(const [n,o,l] of [['d',{viewport:{width:1440,height:900}},'fr'],['m',devices['iPhone 13'],'fr'],['me',devices['iPhone 13'],'en']]){
const c=await b.newContext(o);const p=await c.newPage();const er=[];p.on('pageerror',e=>er.push(e.message));await p.addInitScript(l=>{sessionStorage.hfBoot='1';localStorage.lang=l},l);
await p.goto('http://localhost:8765/#projet/tara');await p.waitForTimeout(2500);await p.screenshot({path:`ta-${n}-co.png`});
await p.goto('http://localhost:8765/#projet/tara/plateforme');await p.waitForTimeout(3000);await p.screenshot({path:`ta-${n}-1.png`});
await p.evaluate(()=>{const s=document.querySelector('.pj .pj-sc')||document.querySelector('.pj');s.scrollTo(0,s.scrollHeight*.45)});await p.waitForTimeout(900);await p.screenshot({path:`ta-${n}-2.png`});
console.log(n,er);await c.close()}await b.close()})();
