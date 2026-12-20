const { chromium, devices } = require('playwright');
(async()=>{const b=await chromium.launch();const c=await b.newContext(devices['iPhone 13']);const p=await c.newPage();
await p.addInitScript(()=>{sessionStorage.hfBoot='1';localStorage.lang='fr'});await p.goto('http://localhost:8765/');await p.waitForTimeout(1200);
await p.evaluate(()=>document.getElementById('stAtom').scrollIntoView({block:'center'}));await p.waitForTimeout(800);
const r=await p.evaluate(()=>new Promise(res=>{const h=new Set(),y=new Set();const t0=performance.now();(function f(){h.add(document.documentElement.scrollHeight);y.add(Math.round(scrollY));if(performance.now()-t0<4000)requestAnimationFrame(f);else res([[...h],[...y]])})()}));
console.log('hauteurs page',r[0].length,'positions',r[1].length);
const bx=await p.evaluate(()=>{const r=document.getElementById('stAtom').getBoundingClientRect();return [r.left,r.top,r.width,r.height]});
const cdp=await c.newCDPSession(p);
const rot=()=>p.evaluate(()=>getComputedStyle(document.querySelector('#stIc button')).transform);
const swipe=async(dir,y)=>{const x0=bx[0]+bx[2]*(dir>0?.25:.75),x1=bx[0]+bx[2]*(dir>0?.75:.25),Y=bx[1]+bx[3]*y;
 await cdp.send('Input.dispatchTouchEvent',{type:'touchStart',touchPoints:[{x:x0,y:Y}]});for(let i=1;i<=8;i++)await cdp.send('Input.dispatchTouchEvent',{type:'touchMove',touchPoints:[{x:x0+(x1-x0)*i/8,y:Y}]});await cdp.send('Input.dispatchTouchEvent',{type:'touchEnd',touchPoints:[]});await p.waitForTimeout(150)};
const out=[];for(const [d,y] of [[1,.3],[-1,.5],[1,.7],[-1,.4],[1,.5]]){const a=await rot();await swipe(d,y);const b2=await rot();out.push(a!==b2?'tourne':'bloqué')}
console.log('glissés',out.join(' '));
const ic=await p.evaluate(()=>{const b=document.querySelectorAll('#stIc button')[13].getBoundingClientRect();return [b.x+b.width/2,b.y+b.height/2]});
await p.evaluate(()=>{});await cdp.send('Input.dispatchTouchEvent',{type:'touchStart',touchPoints:[{x:ic[0],y:ic[1]}]});await cdp.send('Input.dispatchTouchEvent',{type:'touchEnd',touchPoints:[]});await p.waitForTimeout(300);
console.log('toucher une icône ->',await p.evaluate(()=>document.getElementById('stName').textContent));
await b.close()})();
