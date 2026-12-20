import json, re, sys
SP = '/tmp/claude-0/s/058689296724/scratchpad/'
T = open('/root/.claude/skills/cinematic-portfolio/assets/template/index.html', encoding='utf-8').read().split('\n')
L = lambda a, b: '\n'.join(T[a-1:b])  # 1-based inclusive

def rep(s, old, new, n=1):
    c = s.count(old)
    if c != n:
        sys.exit(f'expected {n} of {old[:70]!r}, found {c}')
    return s.replace(old, new)

# ── HEAD + CSS (lines 1..565), minus bros (297..315), learn (412..418), ath (474..506)
head = '\n'.join(T[0:296] + T[315:411] + T[418:473] + T[506:565])
head = rep(head, '<title>Jan Mráz · UX/UI Designer</title>', '<title>Harissone Fares · Software engineer &amp; designer</title>')
head = rep(head, 'content="Jan Mráz — UX/UI designer, content creator and co-founder of Atheros, based in Prague."',
           'content="Harissone Fares Nkayoum: software engineer and designer in Douala, Cameroon. Mobile and web apps for businesses."')
head = rep(head, '  --pw:min(76vw,1120px);', '  --pw:min(62vw,920px);')
head = rep(head, '.portrait{bottom:calc(var(--pw) * -.08)}', '.portrait{bottom:calc(var(--pw) * -.02)}')
head = rep(head, '.brand svg{width:26px;height:26px;margin-top:0}', '.brand svg{width:104px;height:28px;margin-top:0}')
head = rep(head, '.tile svg{width:34px;height:34px}', '.tile svg{width:78px;height:30px}')
for l in ['  .learn{grid-template-columns:1fr}', '  .learn-art{display:none}', '  .bros{width:min(88vw,360px)}',
          '  .bros .tag{display:none}', '  .bro .sig{height:22px}', '  .bro figcaption b{font-size:14px}', '  .bro figcaption span{font-size:10px}']:
    head = rep(head, l + '\n', '')
head = rep(head, '</style>', '''/* language switch */
.lang-btn{font-weight:600;letter-spacing:.06em;cursor:pointer}
.big-glyph{width:min(340px,80%)}
.big-glyph svg{fill:#e6e6ec;stroke:none}
/* work: project cards that stack on scroll */
.stackwork{background:#0b0b0d;color:#f2f2f4;border-radius:var(--radius);margin-top:40px;padding-bottom:14vh}
.stackwork .work-intro{padding:120px 0 50px}
.stackwork .h2{color:#f5f5f7}
.stackwork .eyebrow{color:rgba(255,255,255,.6)}
.cats{display:flex;flex-wrap:wrap;gap:8px}
.cats button{font:600 12px/1 var(--font);letter-spacing:.12em;text-transform:uppercase;color:#d8d8de;background:transparent;border:1px solid rgba(255,255,255,.16);border-radius:999px;padding:12px 16px;cursor:pointer;transition:background .3s,color .3s}
.cats button:hover{border-color:rgba(255,255,255,.4)}
.cats button.on{background:#f2f2f4;color:#0b0b0d;border-color:#f2f2f4}
.stack{padding:0 var(--gutter)}
.pcard{--s:1;--b:1;position:sticky;top:calc(84px + var(--i,0) * 26px);height:min(76vh,700px);margin:0 auto 9vh;max-width:1400px;
  display:grid;grid-template-columns:minmax(0,5fr) minmax(0,6fr);border-radius:30px;overflow:hidden;
  background:#151518;border:1px solid rgba(255,255,255,.08);box-shadow:0 -30px 80px -30px rgba(0,0,0,.85);
  transform:scale(var(--s));transform-origin:50% 0;filter:brightness(var(--b));will-change:transform}
.pcard[hidden]{display:none}
.pc-copy{display:flex;flex-direction:column;justify-content:space-between;gap:24px;padding:clamp(26px,3.4vw,48px);min-height:0}
.pc-top{display:flex;justify-content:space-between;align-items:center;gap:12px}
.pc-num{font:600 13px/1 ui-monospace,SFMono-Regular,Menlo,monospace;color:rgba(255,255,255,.35);white-space:nowrap;flex:none}
.pc-num b{color:#f2f2f4}.pc-num i{font-style:normal}
.pc-tag{font:600 11px/1 ui-monospace,SFMono-Regular,Menlo,monospace;letter-spacing:.12em;text-transform:uppercase;padding:10px 14px;border:1px solid rgba(255,255,255,.16);border-radius:999px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0}
.pc-main h3{font-family:Anton,Impact,"Arial Narrow",sans-serif;font-weight:400;font-size:clamp(46px,6.2vw,104px);line-height:.92;letter-spacing:-.005em;color:#efeee9}
.pc-line{font-family:"Instrument Serif",Georgia,serif;font-style:italic;font-size:clamp(22px,2.3vw,34px);letter-spacing:-.02em;margin-top:16px;color:#e9e7e1}
.pc-desc{margin-top:16px;font-size:16px;line-height:1.6;color:rgba(255,255,255,.62);max-width:520px}
.pc-btns{display:flex;flex-wrap:wrap;gap:10px}
.pbtn{display:inline-flex;align-items:center;gap:10px;height:46px;padding:0 20px;border-radius:999px;background:#ecebe6;color:#0b0b0d;font:600 12px/1 ui-monospace,SFMono-Regular,Menlo,monospace;letter-spacing:.12em;text-transform:uppercase;white-space:nowrap}
.pbtn.hi{background:var(--hi);color:#120d06}
.pbtn svg{width:14px;height:14px}
a.pbtn{transition:transform .4s var(--ease)}a.pbtn:hover{transform:translateY(-2px)}
.pc-media{position:relative;background:var(--panel);overflow:hidden;min-height:0}
.pc-media img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transform:scale(calc(1.06 - (1 - var(--s)) * .4))}
.pc-open{position:absolute;top:22px;right:22px;display:inline-flex;align-items:center;gap:10px;height:46px;padding:0 20px;border-radius:999px;background:#f2f1ec;color:#0b0b0d;font:600 12px/1 ui-monospace,SFMono-Regular,Menlo,monospace;letter-spacing:.14em;box-shadow:0 10px 30px -10px rgba(0,0,0,.6)}
.pc-open svg{width:14px;height:14px}
@media (max-width:900px){
  .stackwork .work-intro{padding:80px 0 34px}
  .pcard{grid-template-columns:1fr;grid-template-rows:40% minmax(0,1fr);height:min(84svh,760px);top:calc(64px + var(--i,0) * 16px)}
  .pc-media{order:-1}
  .pc-desc{display:none}
  .pc-open{top:14px;right:14px;height:38px;padding:0 14px}
  .pbtn{height:40px;padding:0 14px}
}
@media (max-width:560px){ .pc-btns .pbtn:not(.hi){display:none} }
@media (prefers-reduced-motion:reduce){ .pcard{transform:none;filter:none} }
</style>''')
head = rep(head, 'family=Inter:wght@400;500;600;700&display=swap', 'family=Inter:wght@400;500;600;700&family=Anton&family=Instrument+Serif:ital@1&display=swap')

# ── SVG sprite
ic = json.load(open(SP + 'icons.json'))
logo_d = open(SP + 'logo.d').read()
sprite = L(569, 599)
sprite = re.sub(r'  <symbol id="logo".*?</symbol>', f'  <symbol id="logo" viewBox="0 0 1561 413"><path fill-rule="evenodd" d="{logo_d}"/></symbol>', sprite, count=1, flags=re.S)
sprite = re.sub(r'  <symbol id="fl-.*?</symbol>\n', '', sprite)
sprite = re.sub(r'  <symbol id="br-.*?</symbol>\n', '', sprite)
sprite = re.sub(r'  <symbol id="so-(tiktok|youtube|x|threads|facebook)".*?</symbol>\n', '', sprite)
sprite = re.sub(r'  <linearGradient id="athGrad".*?</linearGradient>\n', '', sprite)
sprite = re.sub(r'  <symbol id="ath-.*?</symbol>\n', '', sprite)
extra = (
    '  <symbol id="fl-cm" viewBox="0 0 30 30"><rect width="10" height="30" fill="#007a5e"/><rect x="10" width="10" height="30" fill="#ce1126"/><rect x="20" width="10" height="30" fill="#fcd116"/>'
    '<path d="M15 11.2l1.1 3.3h3.5l-2.8 2.1 1 3.3-2.8-2-2.8 2 1-3.3-2.8-2.1h3.5z" fill="#fcd116"/></symbol>\n'
    + ''.join(f'  <symbol id="br-{k.lower()}" viewBox="0 0 24 24"><path fill="#{v["hex"]}" d="{v["d"]}"/></symbol>\n' for k, v in ic.items() if k in ('Flutter', 'Kotlin', 'Wordpress'))
    + ''.join(f'  <symbol id="so-{k.lower()}" viewBox="0 0 24 24"><path fill="currentColor" d="{v["d"]}"/></symbol>\n' for k, v in ic.items() if k in ('Github', 'Whatsapp'))
)
sprite = rep(sprite, '  <linearGradient id="gradLogo"', extra + '  <linearGradient id="gradLogo"')

body = open(SP + 'body.html', encoding='utf-8').read()

# ── SCRIPT (1009..1730)
js = L(1009, 1730)
js = rep(js, "document.getElementById('jan')", "document.getElementById('me')")
js = rep(js, "const tz = 'Europe/Prague';", "const tz = 'Africa/Douala';")
js = rep(js, "new Intl.DateTimeFormat('en-GB',{timeZone:tz,", "new Intl.DateTimeFormat(lang==='fr'?'fr-FR':'en-GB',{timeZone:tz,")
js = rep(js, "    date.textContent = `${g('day')} ${g('month')}, ${g('year')}`;",
         "    date.textContent = lang==='fr' ? `${g('day')} ${g('month')} ${g('year')}` : `${g('day')} ${g('month')}, ${g('year')}`;")
js = rep(js, """  const slides = [
    ['New tutorial','Cinematic scroll sites with Claude × Higgsfield'],
    ['Series · Part 22','3 amazing sites for UX/UI designers'],
    ['Series · Part 4','3 Claude skills for UX/UI designers'],
  ];""", """  const SLIDES = {
    en:[['Now','Developer & designer, at your service'],['Mobile & web','Apps in Flutter, Swift, Kotlin and for the web'],['Let’s talk','Your business app, designed and built']],
    fr:[['Aujourd’hui','Développeur et designer, à votre service'],['Mobile et web','Des apps en Flutter, Swift, Kotlin et pour le web'],['Parlons-en','L’app de votre entreprise, conçue et développée']],
  };
  const slides = () => SLIDES[lang];""")
js = rep(js, "lbl.textContent=slides[si][0]; ttl.textContent=slides[si][1];", "lbl.textContent=slides()[si][0]; ttl.textContent=slides()[si][1];")
js = rep(js, "si = (si + d + slides.length) % slides.length;", "si = (si + d + slides().length) % slides().length;")

# language: decided before anything renders
js = rep(js, "  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;",
"""  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ───────── language (EN / FR) ─────────
     Every translatable element carries its French HTML in data-fr; the English stays in the markup. */
  let lang = (()=>{ try { const s = localStorage.getItem('lang'); if (s==='en'||s==='fr') return s; } catch(e){}
    return /^fr/i.test(navigator.language||'') ? 'fr' : 'en'; })();
  const i18n = [...document.querySelectorAll('[data-fr]')];
  i18n.forEach(el => { el.dataset.en = el.innerHTML; });
  const langHooks = [];
  function applyLang(){
    document.documentElement.lang = lang;
    i18n.forEach(el => { el.innerHTML = lang==='fr' ? el.dataset.fr : el.dataset.en; });
    const b = document.getElementById('langBtn');
    b.textContent = lang==='fr' ? 'EN' : 'FR';
    b.setAttribute('aria-label', lang==='fr' ? 'Switch to English' : 'Passer en français');
    langHooks.forEach(f => f());
  }
  document.getElementById('langBtn').onclick = () => { lang = lang==='fr' ? 'en' : 'fr'; try{ localStorage.setItem('lang', lang); }catch(e){} applyLang(); };""")

# hidden logo: a wide script wordmark instead of a square mark
js = rep(js, "  const LOGO = { h:.9, top:-.06, ar:1 };", "  const LW = 1561, LH = 413;\n  const LOGO = { h:.2, top:.17, ar:LW/LH };")
js = rep(js, """    const hpx = Math.round(Math.min(2400, portrait.offsetHeight*LOGO.h*1.42*dpr)), s = hpx/1132;
    logoCvs.width = hpx; logoCvs.height = hpx;
    const c = lctx;
    c.save(); c.scale(s,s); c.clip(logoPath);
    const g = c.createLinearGradient(0,0,1132,1132);""", """    const hpx = Math.round(Math.min(900, portrait.offsetHeight*LOGO.h*1.42*dpr)), s = hpx/LH;
    logoCvs.width = Math.round(LW*s); logoCvs.height = hpx;
    const c = lctx;
    c.save(); c.scale(s,s); c.clip(logoPath,'evenodd');
    const g = c.createLinearGradient(0,0,LW,LH);""")
js = rep(js, "c.fillStyle = g; c.fillRect(0,0,1132,1132);", "c.fillStyle = g; c.fillRect(0,0,LW,LH);")
js = rep(js, """    const hl = c.createRadialGradient(330,280,0,330,280,620);""", """    const hl = c.createRadialGradient(LW*.3,LH*.25,0,LW*.3,LH*.25,LW*.5);""")
js = rep(js, "c.fillStyle = hl; c.fillRect(0,0,1132,1132);", "c.fillStyle = hl; c.fillRect(0,0,LW,LH);")
js = rep(js, "const sh = c.createLinearGradient(300,300,1132,1132);", "const sh = c.createLinearGradient(LW*.3,0,LW,LH);")
js = rep(js, "c.fillStyle = sh; c.fillRect(0,0,1132,1132);", "c.fillStyle = sh; c.fillRect(0,0,LW,LH);")
js = rep(js, "  const IW = 2000, IH = 2000;", "  const IW = 1400, IH = 1400;")
# no glasses: drop the HUD (from its comment to the end of buildReveal)
a = js.index('    // 3. "design glasses"')
b = js.index("    o.restore();\n  }\n", a)
js = js[:a] + js[b + len("    o.restore();\n"):]
# the demo sweep goes across the eyes
js = rep(js, "y0 = pr.y + pr.h*.40;", "y0 = pr.y + pr.h*.43;")
js = rep(js, "sy = pr.y + pr.h*.40;", "sy = pr.y + pr.h*.43;")

# scrub: rebuilt when the language changes
js = rep(js, """  const scrub = document.getElementById('scrub');
  scrub.innerHTML = scrub.textContent.trim().split(/\\s+/).map(w=>`<span class="w">${w}</span>`).join(' ');
  const words = [...scrub.querySelectorAll('.w')];""", """  const scrub = document.getElementById('scrub');
  let words = [];
  function splitScrub(){
    scrub.innerHTML = scrub.textContent.trim().split(/\\s+/).map(w=>`<span class="w">${w}</span>`).join(' ');
    words = [...scrub.querySelectorAll('.w')];
  }
  splitScrub();""")
js = rep(js, "  addEventListener('scroll', onScroll, {passive:true}); onScroll();",
         "  addEventListener('scroll', onScroll, {passive:true}); onScroll();\n  langHooks.push(() => { splitScrub(); onScroll(); });")

# chapters: ids, remove bros + Atheros, adapt the visuals
js = rep(js, "const c3 = document.getElementById('ch-2019');", "const c3 = document.getElementById('ch-2021');")
js = rep(js, "const c1 = document.getElementById('ch-2016');", "const c1 = document.getElementById('ch-2019');")
js = rep(js, "const c4 = document.getElementById('ch-2020');", "const c4 = document.getElementById('ch-2024');")
js = rep(js, "// 01 · a design tool: wireframes are sketched, then turn into polished UI while Jan (and later the client) work on it",
         "// 01 · a design tool: wireframes are sketched, then turn into polished UI while Harissone (and later the client) work on it")
js = rep(js, "const jan = document.getElementById('curJan')", "const me = document.getElementById('curMe')")
js = rep(js, "      // which screen Jan is on, and how far along the move to it", "      // which screen Harissone is on, and how far along the move to it")
js = rep(js, "      jan.style.opacity = p > .04 ? 1 : 0;\n      jan.style.transform", "      me.style.opacity = p > .04 ? 1 : 0;\n      me.style.transform")
a = js.index("  // 02 · three circles drift together into one studio")
b = js.index("  // 03 · the 1% curve")
js = js[:a] + js[b:]
js = rep(js, "  const extras = [...document.querySelectorAll('.ath')];\n", "")
js = rep(js, "const all = [...chs, ...cases, ...extras];", "const all = [...chs, ...cases];")

# 02 · growth curve over three years at Thrust (36 months)
js = rep(js, "  // 03 · the 1% curve: 1.01^n over a year", "  // 02 · a growth curve over three years at Thrust Techno (36 months)")
js = rep(js, """      cDay.textContent = 'Day ' + n;
      cMul.textContent = Math.pow(1.01,n).toFixed(2) + '×';""", """      const m = Math.round(36*n/365);
      cDay.textContent = (lang==='fr' ? 'Mois ' : 'Month ') + m;
      cMul.textContent = String(2021 + Math.min(3, Math.floor(m/12)));""")
js = rep(js, "    c3._upd = p => {", "    c3._upd = p => { c3._p2 = p;")
js = rep(js, "  // 04 · glossy globe", "  if (c3) langHooks.push(() => c3._upd(c3._p2||0));\n\n  // 03 · glossy globe")

# 03 · globe centred on Douala
a = js.index("    const pins = [")
b = js.index("].map(([n,f,la,lo,side])", a)
js = js[:a] + "    const pins = [\n      ['Douala','cm',4.05,9.7]\n    " + js[b:]
js = rep(js, "    // flight paths from the UN hubs out to the field\n    const routes = [[0,2],[0,1],[2,3],[2,4],[2,5],[0,6],[6,7],[7,8],[5,6]];", "    const routes = [];")
js = rep(js, "const rot = 1.35 - p*3.9; // spin from the Americas to Asia", "const rot = .9 - p*2.1; // Douala turns to face us mid-way")

# 04 · the prompt
js = rep(js, "  // 05 · a prompt types itself, then the interface assembles", "  // 04 · a prompt types itself, then the interface assembles")
js = rep(js, """    const pt = document.getElementById('ptext'), msg = 'Design a cinematic, scroll-driven portfolio with a hover reveal';
    c5._upd = p => { pt.textContent = msg.slice(0, Math.round(msg.length*clamp01((p-.08)/.45))); };""",
"""    const pt = document.getElementById('ptext');
    const MSG = { en:'Design and build a mobile app for my business', fr:'Conçois et développe une app mobile pour mon entreprise' };
    c5._upd = p => { c5._p2 = p; const msg = MSG[lang]; pt.textContent = msg.slice(0, Math.round(msg.length*clamp01((p-.08)/.45))); };
    langHooks.push(() => c5._upd(c5._p2||0));""")

# year rail: translated label for "Now"
js = rep(js, "rail.innerHTML = chs.map(s=>`<a href=\"#${s.id}\"><span>${s.dataset.year}</span><i></i></a>`).join('');",
         "const railHTML = () => chs.map(s=>`<a href=\"#${s.id}\"><span>${lang==='fr' && s.dataset.yearFr || s.dataset.year}</span><i></i></a>`).join('');\n  rail.innerHTML = railHTML();")
js = rep(js, "  const railLinks = [...rail.children];", "  let railLinks = [...rail.children];\n  langHooks.push(() => { rail.innerHTML = railHTML(); railLinks = [...rail.children]; story(); });")

# finally: apply the language once everything is wired up, and keep the carousel + clock in step
js = rep(js, "\n})();\n</script>", r"""
  /* ───────── work: cards stack, category filter ───────── */
  const cards = [...document.querySelectorAll('.pcard')];
  function renumber(){
    const vis = cards.filter(c => !c.hidden), n = String(vis.length).padStart(2,'0');
    vis.forEach((c,i) => { c.style.setProperty('--i', i); c.querySelector('.pc-num b').textContent = String(i+1).padStart(2,'0'); c.querySelector('.pc-total').textContent = n; });
  }
  document.querySelectorAll('.cats button').forEach(b => b.addEventListener('click', () => {
    document.querySelectorAll('.cats button').forEach(x => x.classList.toggle('on', x===b));
    cards.forEach(c => { c.hidden = b.dataset.cat !== 'all' && c.dataset.cat !== b.dataset.cat; });
    renumber(); stackFx();
  }));
  let stTick = false;
  function stackFx(){
    stTick = false;
    const vis = cards.filter(c => !c.hidden);
    vis.forEach((c,i) => {
      const nx = vis[i+1];
      let k = 0;
      if (nx && !reduce){ const top = parseFloat(getComputedStyle(nx).top)||0; k = clamp01(1 - (nx.getBoundingClientRect().top - top) / (innerHeight*.8)); }
      c.style.setProperty('--s', (1 - k*.06).toFixed(4)); c.style.setProperty('--b', (1 - k*.45).toFixed(3));
    });
  }
  addEventListener('scroll', () => { if(!stTick){ stTick = true; requestAnimationFrame(stackFx); } }, {passive:true});
  addEventListener('resize', stackFx);
  renumber(); stackFx();
""" + "\n  langHooks.push(() => { tick(); lbl.textContent = slides()[si][0]; ttl.textContent = slides()[si][1]; });\n  applyLang();\n})();\n</script>")

out = head + '\n<body>\n\n' + sprite + '\n\n' + body + '\n' + js + '\n</body>\n</html>\n'
out = rep(out, '<html lang="en">', '<html lang="en">')
open(SP + 'site/index.html', 'w', encoding='utf-8').write(out)
leftovers = [w for w in ['Jan', 'Mráz', 'Atheros', 'Prague', 'janm_ux', 'Matchday', 'STORS', 'Higgsfield', 'Claude', 'bro', 'ath', 'learn'] if re.search(r'\b' + w + r'\b', out)]
print('ok', len(out), 'leftovers:', leftovers)

