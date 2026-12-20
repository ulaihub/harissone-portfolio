const { chromium, devices } = require('playwright');(async()=>{const b=await chromium.launch();
for(const [n,o,l] of [['d',{viewport:{width:1440,height:900}},'fr'],['m',devices['iPhone 13'],'en']]){const p=await (await b.newContext(o)).newPage();const er=[];p.on('pageerror',e=>er.push(e.message));await p.addInitScript(l=>{sessionStorage.hfBoot='1';localStorage.lang=l},l);await p.goto('http://localhost:8765/');await p.waitForTimeout(800);
for(const i of [4,5,6,3,7,8]){await p.evaluate(i=>{const e=document.querySelector('.narr[data-narr="'+i+'"]');scrollTo(0,e.getBoundingClientRect().top+scrollY+e.offsetHeight*.45)},i);await p.waitForTimeout(700);await p.screenshot({path:`nar-${n}-${i}.png`})}
await p.goto('http://localhost:8765/#projet/tara');await p.waitForTimeout(2500);await p.screenshot({path:`nar-${n}-co.png`});
await p.evaluate(()=>{const s=document.querySelector('.pj .pj-sc')||document.querySelector('.pj');s.scrollTo(0,s.scrollHeight)});await p.waitForTimeout(900);await p.screenshot({path:`nar-${n}-br.png`});console.log(n,er)}
await b.close()})();
