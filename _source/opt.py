# Post-build: SEO (structured data) + speed (lighter images, lazy loading). Run after meta.py.
import json,re,os
from PIL import Image
p='site/index.html';s=open(p).read()
# me.webp (keeps transparency, ~1/10 size)
if not os.path.exists('site/assets/me.webp'):
    Image.open('site/assets/me.png').resize((1000,1000),Image.LANCZOS).save('site/assets/me.webp','WEBP',quality=82,method=6)
s=s.replace('assets/me.png','assets/me.webp')
# lazy-load every img except the hero portrait
s=re.sub(r'<img(?![^>]*id="me")(?![^>]*loading=)',r'<img loading="lazy" decoding="async"',s)
if 'ld+json' not in s:
    ld={"@context":"https://schema.org","@type":"Person","name":"Harissone Fares Nkayoum","alternateName":"Harissone Fares",
        "jobTitle":"Ingénieur logiciel et designer","description":"Applications mobiles et web, sites et design pour les entreprises.",
        "address":{"@type":"PostalAddress","addressLocality":"Douala","addressCountry":"CM"},
        "knowsAbout":["Flutter","Kotlin","React","Laravel","WordPress","Figma","UI design"],
        "knowsLanguage":["fr","en"],
        "sameAs":["https://www.linkedin.com/in/harissone/","https://github.com/harissonefares","https://www.instagram.com/winterflye/"]}
    s=s.replace('<link rel="icon"','<meta name="robots" content="index,follow">\n<script type="application/ld+json">'+json.dumps(ld,ensure_ascii=False)+'</script>\n<link rel="icon"',1)
open(p,'w').write(s)
# recompress heavy jpgs in place
for root,_,fs in os.walk('site/assets'):
    for f in fs:
        q=os.path.join(root,f)
        if f.endswith('.jpg') and os.path.getsize(q)>110_000:
            im=Image.open(q).convert('RGB');im.save(q,'JPEG',quality=80,optimize=True,progressive=True)
# canonical + robots.txt + sitemap.xml for the real domain
U='https://harissone.com/'
s=open(p).read()
if 'rel="canonical"' not in s:
    s=s.replace('<link rel="icon"',f'<link rel="canonical" href="{U}">\n<link rel="icon"',1);open(p,'w').write(s)
open('site/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {U}sitemap.xml\n')
open('site/sitemap.xml','w').write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n  <url><loc>{U}</loc><changefreq>monthly</changefreq><priority>1.0</priority></url>\n</urlset>\n')
# --- accessibility + loading fixes (Lighthouse) ---
s=open(p).read()
def rep(a,b,cnt=1):
    global s
    assert a in s,a[:60];s=s.replace(a,b,cnt)
rep('<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Anton&family=Instrument+Serif:ital@1&display=swap" rel="stylesheet">',
    '<link rel="preload" as="style" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Anton&family=Instrument+Serif:ital@1&display=swap" onload="this.onload=null;this.rel=\'stylesheet\'"><noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Anton&family=Instrument+Serif:ital@1&display=swap"></noscript>')
rep('<img id="me" src="assets/me.webp"','<img id="me" fetchpriority="high" decoding="async" src="assets/me.webp"')
rep('<link rel="icon"','<link rel="preload" as="image" href="assets/me.webp" fetchpriority="high">\n<link rel="icon"')
rep('id="langBtn" aria-label="Passer en français">FR','id="langBtn" aria-label="FR · Passer en français">FR')
rep("b.setAttribute('aria-label', lang==='fr' ? 'Switch to English' : 'Passer en français');",
    "setTimeout(()=>b.setAttribute('aria-label', b.textContent.trim()+' · '+(lang==='fr' ? 'Switch to English' : 'Passer en français')));")
import re
s=re.sub(r'(<a class="f-front" href="#projet/[a-z]+") aria-label="[^"]*"',r'\1',s)
rep('<pre class="cb-code" aria-label="Code">','<pre class="cb-code">')
a11y='''<script>
(()=>{const fix=()=>{const fr=document.documentElement.lang==='fr';
document.querySelectorAll('[role=tablist]>button').forEach(b=>{b.setAttribute('role','tab');b.setAttribute('aria-selected',b.classList.contains('on')||b.classList.contains('active')||b.getAttribute('aria-pressed')==='true'?'true':'false')});
document.querySelectorAll('a[data-tip]').forEach(a=>{if(!a.textContent.trim())a.setAttribute('aria-label',fr?(a.dataset.tipFr||a.dataset.tip):a.dataset.tip)});
document.querySelectorAll('h4').forEach(h=>{let p=h.previousElementSibling,ok=false;const sec=h.closest('section,header,footer,div');if(sec&&!sec.querySelector('h3')){h.setAttribute('role','heading');h.setAttribute('aria-level','3')}})};
fix();new MutationObserver(fix).observe(document.documentElement,{attributes:true,attributeFilter:['lang']});})();
</script>'''
s=s.replace('</body>',a11y+'\n</body>',1) if '</body>' in s else s+a11y
open(p,'w').write(s)
# --- icons + web manifest ---
s=open(p).read()
if 'rel="manifest"' not in s:
    s=s.replace('<link rel="icon" href="assets/logo.svg" type="image/svg+xml">',
     '<link rel="icon" href="assets/icons/favicon-32.png" sizes="32x32" type="image/png">\n<link rel="icon" href="favicon.ico" sizes="any">\n<link rel="apple-touch-icon" href="assets/icons/apple-touch-icon.png">\n<link rel="manifest" href="site.webmanifest">\n<meta name="apple-mobile-web-app-title" content="Harissone">',1)
    open(p,'w').write(s)
json.dump({"name":"Harissone Fares","short_name":"Harissone","start_url":"./","display":"standalone","background_color":"#0d0d14","theme_color":"#0d0d14",
 "icons":[{"src":"assets/icons/icon-192.png","sizes":"192x192","type":"image/png"},{"src":"assets/icons/icon-512.png","sizes":"512x512","type":"image/png","purpose":"any maskable"}]},
 open('site/site.webmanifest','w'),indent=1)

# ---- speed pass: small portrait for phones, tiny inline avatar ----
import base64,io
from PIL import Image as _I
_src=_I.open('site/assets/me.png')
if not os.path.exists('site/assets/me-640.webp'):
    _src.resize((640,640),_I.LANCZOS).save('site/assets/me-640.webp','WEBP',quality=80,method=6)
_b=io.BytesIO();_src.resize((200,200),_I.LANCZOS).save(_b,'WEBP',quality=72,method=6)
_av='data:image/webp;base64,'+base64.b64encode(_b.getvalue()).decode()
s=open('site/index.html').read()
s=s.replace('url(assets/me.webp) 52% 30%/165%',"url("+_av+") 52% 30%/165%")
s=s.replace('<img id="me" fetchpriority="high" decoding="async" src="assets/me.webp"','<img id="me" fetchpriority="high" decoding="async" src="assets/me.webp" srcset="assets/me-640.webp 640w, assets/me.webp 1000w" sizes="(max-width:700px) 92vw, 560px"',1)
s=s.replace('<link rel="preload" as="image" href="assets/me.webp" fetchpriority="high">','<link rel="preload" as="image" href="assets/me.webp" imagesrcset="assets/me-640.webp 640w, assets/me.webp 1000w" imagesizes="(max-width:700px) 92vw, 560px" fetchpriority="high">',1)
s=s.replace('<img loading="lazy" decoding="async" src="assets/me.webp" alt="">','<img decoding="async" src="assets/me-640.webp" alt="">',1)
open('site/index.html','w').write(s)
# hero reveal canvas: skip drawing when the portrait is off screen
s=open('site/index.html').read()
a='  function frame(t){\n    requestAnimationFrame(frame);'
if a in s and '__heroOff' not in s:
    s=s.replace(a,"  new IntersectionObserver(e=>{window.__heroOff=!e[0].isIntersecting}).observe(cvs);\n  function frame(t){\n    requestAnimationFrame(frame);\n    if(window.__heroOff){lastT=0;return}",1)
    open('site/index.html','w').write(s)
else: print('HERO PATCH MISSING', a in s)
s=open('site/index.html').read()
i=s.find("ById('reveal')");a="dpr = Math.min(devicePixelRatio||1, 2);"
j=s.find(a,i)
if j>0: s=s[:j]+"dpr = matchMedia('(hover:none)').matches?1:Math.min(devicePixelRatio||1, 2);"+s[j+len(a):];open('site/index.html','w').write(s)
