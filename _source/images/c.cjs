const { chromium } = require('playwright');const fs=require('fs');
const u=f=>'data:image/png;base64,'+fs.readFileSync('c/'+f).toString('base64');
const bg='radial-gradient(120% 90% at 70% 10%,#ffb300,#f2560a 50%,#2a0c02)';
const st=`*{margin:0;box-sizing:border-box}body{width:1480px;height:880px;background:${bg};position:relative;overflow:hidden}
.lap{position:absolute;left:90px;top:110px;width:1060px}.scr{background:#111;border-radius:22px 22px 0 0;padding:16px 16px 20px;box-shadow:0 30px 80px rgba(0,0,0,.45)}
.scr img{display:block;width:100%;aspect-ratio:1600/763;object-fit:cover;object-position:top;border-radius:4px}.base{height:26px;background:linear-gradient(#d9dbe0,#a9acb3);margin:0 -70px;border-radius:0 0 26px 26px}
.ph{position:absolute;background:#111;border-radius:50px;padding:12px;box-shadow:0 30px 70px rgba(0,0,0,.55),inset 0 0 0 2px #444}
.ph div{width:100%;height:100%;border-radius:40px;overflow:hidden;background:#f5f1ea}.ph img{width:100%;height:100%;object-fit:cover;object-position:top;display:block}`;
const ph=(f,x,y,w,h,r=0)=>`<div class=ph style="left:${x}px;top:${y}px;width:${w}px;height:${h}px;transform:rotate(${r}deg)"><div><img src="${u(f)}"></div></div>`;
const three=(a,b,c)=>`<style>${st}</style>${ph(a,250,120,330,690,-5)}${ph(c,900,120,330,690,5)}${ph(b,575,95,330,690)}`;
(async()=>{const br=await chromium.launch();const p=await br.newPage({viewport:{width:1480,height:880}});
const shot=async(h,o)=>{await p.setContent(h);await p.waitForTimeout(300);await p.screenshot({path:'out/'+o,type:'jpeg',quality:84})};
fs.mkdirSync('out',{recursive:true});
await shot(`<style>${st}</style><div class=lap><div class=scr><img src="${u('bo.png')}"></div><div class=base></div></div>${ph('home.png',1090,150,300,640)}`,'tara-dev.jpg');
await shot(three('recap.png','home.png','wallet.png'),'tara-3ph.jpg');
await shot(three('enl.png','course.png','gains.png'),'tara-3pl.jpg');
await shot(three('profil.png','appel.png','veh.png'),'tara-p1.jpg');
await shot(`<style>${st}</style>${ph('carte.png',380,110,330,700,-4)}${ph('rech.png',770,110,330,700,4)}`,'tara-p2.jpg');
await shot(`<style>*{margin:0}body{width:1480px;height:880px;background:#f5f1ea;display:flex;align-items:center}img{width:1480px}</style><img src="${u('bo.png')}">`,'tara-bo.jpg');
await br.close()})();
