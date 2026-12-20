const { chromium } = require('playwright');
(async()=>{
  const b = await chromium.launch();
  for (const [vw,vh,tag] of [[1440,900,'d'],[375,812,'m']]) {
    const p = await b.newPage({viewport:{width:vw,height:vh}});
    const errs=[]; p.on('pageerror',e=>errs.push(e.message)); p.on('console',m=>m.type()==='error'&&errs.push(m.text()));
    await p.addInitScript(()=>localStorage.setItem('lang','en'));
    await p.goto('http://localhost:8765/?v='+Date.now()); await p.waitForTimeout(2500);
    if (tag==='d'){ await p.mouse.move(700,330); await p.waitForTimeout(150); await p.mouse.move(760,350); await p.waitForTimeout(900); }
    await p.screenshot({path:`shots/${tag}-hero.png`});
    const ids=['ch-2019','ch-2021','ch-2024','ch-now'];
    for (const id of ids) for (const f of [.15,.5,.85]) {
      await p.evaluate(([id,f])=>{const s=document.getElementById(id);const top=s.getBoundingClientRect().top+scrollY;scrollTo({top:top+(s.offsetHeight-innerHeight)*f,behavior:'instant'});dispatchEvent(new Event('resize'));},[id,f]);
      await p.waitForTimeout(450);
      if (f===.5 || id==='ch-2019') await p.screenshot({path:`shots/${tag}-${id}-${f}.png`});
    }
    for (const id of ['prologue','services','numbers','contact']) { await p.evaluate(id=>{document.getElementById(id).scrollIntoView({behavior:'instant'});},id); await p.waitForTimeout(700); await p.screenshot({path:`shots/${tag}-${id}.png`}); }
    const ov = await p.evaluate(()=>[document.documentElement.scrollWidth, innerWidth]);
    // French
    await p.evaluate(()=>scrollTo({top:0,behavior:'instant'})); await p.waitForTimeout(300);
    await p.click('#langBtn').catch(()=>p.evaluate(()=>document.getElementById('langBtn').click())); await p.waitForTimeout(600);
    await p.screenshot({path:`shots/${tag}-hero-fr.png`});
    await p.evaluate(()=>document.getElementById('prologue').scrollIntoView({behavior:'instant'})); await p.waitForTimeout(700);
    await p.screenshot({path:`shots/${tag}-prologue-fr.png`});
    console.log(tag,'overflow',ov,'errors',JSON.stringify(errs));
    await p.close();
  }
  await b.close();
})();
