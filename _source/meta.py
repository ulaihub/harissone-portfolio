# Post-build: share preview (Open Graph / Twitter) tags. Run after build.py and globe2.py.
# SITE_URL: set to the real address once the site has its own domain (absolute URLs are needed by WhatsApp/LinkedIn).
SITE_URL='https://harissone.com'
p='site/index.html';s=open(p).read()
if 'property="og:title"' not in s:
    img=(SITE_URL.rstrip('/')+'/' if SITE_URL else '')+'assets/og.jpg'
    tags=f'''<meta name="theme-color" content="#0d0d14">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Harissone Fares">
<meta property="og:title" content="Harissone Fares · Apps mobiles, web &amp; design">
<meta property="og:description" content="Ingénieur logiciel et designer à Douala. Je conçois et développe des applications mobiles et web pour les entreprises, du premier croquis à l’app en ligne.">
<meta property="og:image" content="{img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Harissone Fares, apps mobiles, web et design pour les entreprises, Douala">
<meta property="og:locale" content="fr_FR">
<meta property="og:locale:alternate" content="en_US">
{f'<meta property="og:url" content="{SITE_URL}">' if SITE_URL else ''}
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="Harissone Fares · Apps mobiles, web &amp; design">
<meta name="twitter:description" content="Ingénieur logiciel et designer à Douala : applications mobiles et web pour les entreprises.">
<meta name="twitter:image" content="{img}">
'''
    s=s.replace('<link rel="icon"',tags+'<link rel="icon"',1)
    open(p,'w').write(s)
