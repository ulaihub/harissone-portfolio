# Post-build: globe v2 (dotted continents, Douala beacon, flights to Eureka campaign destinations).
P = '/tmp/claude-0/s/058689296724/scratchpad/site/index.html'
s = open(P, encoding='utf-8').read()
def rep(a, b):
    global s
    assert a in s, a[:80]
    s = s.replace(a, b, 1)

# flags (simplified, 30x30, shown in a circle)
flags = (
 '  <symbol id="fl-ca" viewBox="0 0 30 30"><rect width="30" height="30" fill="#fff"/><rect width="8" height="30" fill="#d52b1e"/><rect x="22" width="8" height="30" fill="#d52b1e"/>'
 '<path d="M15 7l1.6 3 2-1-1 5 2.6-2.2.8 1.6 2.4-.4-1 3 1.2.8-4.6 3.6.6 2-3.4-.4V25h-.4v-3.2l-3.4.4.6-2-4.6-3.6 1.2-.8-1-3 2.4.4.8-1.6 2.6 2.2-1-5 2 1z" fill="#d52b1e"/></symbol>\n'
 '  <symbol id="fl-ie" viewBox="0 0 30 30"><rect width="10" height="30" fill="#169b62"/><rect x="10" width="10" height="30" fill="#fff"/><rect x="20" width="10" height="30" fill="#ff883e"/></symbol>\n'
 '  <symbol id="fl-lu" viewBox="0 0 30 30"><rect width="30" height="10" fill="#ed2939"/><rect y="10" width="30" height="10" fill="#fff"/><rect y="20" width="30" height="10" fill="#00a1de"/></symbol>\n'
 '  <symbol id="fl-ae" viewBox="0 0 30 30"><rect width="30" height="10" fill="#00732f"/><rect y="10" width="30" height="10" fill="#fff"/><rect y="20" width="30" height="10" fill="#000"/><rect width="9" height="30" fill="#ff0000"/></symbol>\n'
 '  <symbol id="fl-ru" viewBox="0 0 30 30"><rect width="30" height="10" fill="#fff"/><rect y="10" width="30" height="10" fill="#0039a6"/><rect y="20" width="30" height="10" fill="#d52b1e"/></symbol>\n'
)
rep('  <symbol id="fl-cm"', flags + '  <symbol id="fl-cm"')

# pins: Douala + destinations promoted in the Eureka campaigns he designed
rep("""    const pins = [
      ['Douala','cm',4.05,9.7]
    ]""", """    const pins = [
      ['Douala','cm',4.05,9.7],
      ['Canada','ca',45.4,-75.7],
      ['Dublin','ie',53.35,-6.26,1,-34,-30],
      ['Luxembourg','lu',49.6,6.13,1,-10,34],
      ['Moscou','ru',55.75,37.6,0,14,-28],
      ['Dubaï','ae',25.2,55.27]
    ]""")
rep("    const routes = [];", "    const routes = [[0,1],[0,2],[0,3],[0,4],[0,5]];")

# dotted continents: coarse outlines (lon, lat), point-in-polygon on a dense fibonacci sphere
LAND = r"""
    const LAND = [
      [[-17,21],[-16,28],[-10,30],[-6,36],[10,37],[20,32],[32,31],[35,28],[43,12],[51,12],[40,-3],[40,-15],[35,-25],[27,-34],[18,-35],[14,-22],[12,-6],[9,4],[5,6],[-8,4],[-13,8],[-17,14]],
      [[44,-25],[47,-25],[50,-15],[49,-12],[44,-17]],
      [[-10,36],[-9,43],[-2,44],[-5,48],[2,51],[8,54],[10,57],[5,61],[15,69],[25,71],[30,70],[40,66],[45,55],[40,47],[30,45],[28,41],[23,40],[20,40],[13,45],[15,38],[8,44],[3,43],[-2,37]],
      [[-6,50],[2,51],[0,53],[-3,56],[-6,58],[-5,55]],[[-10,52],[-6,52],[-6,55],[-10,54]],
      [[28,41],[36,36],[35,32],[43,13],[52,16],[57,23],[60,25],[67,25],[73,20],[77,8],[80,15],[88,22],[92,21],[98,16],[100,13],[104,1],[106,10],[109,12],[108,21],[117,23],[122,30],[121,40],[127,38],[130,43],[140,48],[142,54],[135,55],[150,60],[162,60],[170,65],[180,68],[180,72],[140,73],[110,77],[80,73],[68,69],[60,69],[45,67],[40,66],[45,55],[40,47],[48,42],[50,38],[42,37],[36,37]],
      [[130,31],[135,34],[141,38],[142,45],[140,41],[136,36],[131,34]],
      [[95,5],[106,-6],[101,-3]],[[109,1],[117,7],[119,1],[116,-4],[110,-3]],
      [[-168,66],[-162,70],[-140,70],[-125,70],[-110,73],[-90,72],[-80,70],[-75,62],[-65,60],[-60,55],[-55,50],[-66,45],[-70,42],[-76,35],[-81,31],[-80,25],[-82,29],[-90,30],[-97,27],[-97,22],[-92,18],[-87,21],[-88,15],[-83,9],[-78,8],[-85,12],[-92,15],[-105,20],[-110,23],[-115,30],[-118,34],[-124,40],[-124,48],[-130,55],[-140,60],[-150,60],[-160,58],[-165,62]],
      [[-45,60],[-20,70],[-20,80],[-40,83],[-60,80],[-55,70]],
      [[-78,8],[-72,12],[-62,10],[-50,0],[-35,-5],[-38,-13],[-41,-22],[-48,-26],[-58,-35],[-62,-40],[-66,-46],[-68,-54],[-74,-50],[-73,-40],[-71,-30],[-70,-18],[-76,-14],[-81,-5],[-80,1]],
      [[114,-22],[114,-34],[118,-35],[130,-32],[138,-35],[146,-39],[150,-37],[153,-28],[146,-19],[142,-11],[136,-12],[130,-12],[122,-17]]
    ];
    const inPoly = (x,y,P) => { let c=false; for (let i=0,j=P.length-1;i<P.length;j=i++){ const [xi,yi]=P[i],[xj,yj]=P[j]; if (((yi>y)!==(yj>y)) && (x < (xj-xi)*(y-yi)/(yj-yi)+xi)) c=!c; } return c; };
    const isLand = (la,lo) => { const x=lo/D2R, y=la/D2R; return LAND.some(P=>inPoly(x,y,P)); };
"""
rep("    const dots = [], ND = 900, ga = Math.PI*(3-Math.sqrt(5));\n    for (let i=0;i<ND;i++){ const y = 1 - (i/(ND-1))*2; dots.push([Math.asin(y), (i*ga)%(Math.PI*2)]); }",
LAND + """    const dots = [], ND = 5200, ga = Math.PI*(3-Math.sqrt(5));
    for (let i=0;i<ND;i++){ const y = 1 - (i/(ND-1))*2; let lo=(i*ga)%(Math.PI*2); if (lo>Math.PI) lo-=Math.PI*2; const la=Math.asin(y); const land=isLand(la,lo); if (land || i%7===0) dots.push([la,lo,land]); }""")

rep("""      for (const [la,lo] of dots){ const [x,y,z] = proj(la,lo,rot); if (z<=0) continue; h += `<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${(.8+z*1.3).toFixed(2)}" fill="#2a4fb8" opacity="${(.12+z*.38).toFixed(2)}"/>`; }""",
"""      for (const [la,lo,land] of dots){ const [x,y,z] = proj(la,lo,rot); if (z<=0) continue;
        if (land){ const c = la>0.5 ? '#8a5cff' : la>-0.15 ? '#3d7bff' : '#2d9fe0'; h += `<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${(1+z*1.5).toFixed(2)}" fill="${c}" opacity="${(.25+z*.65).toFixed(2)}"/>`; }
        else h += `<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${(.6+z*.7).toFixed(2)}" fill="#2a4fb8" opacity="${(.08+z*.18).toFixed(2)}"/>`; }
      // Douala beacon: expanding rings, timed by scroll and by the clock
      { const [x,y,z] = proj(pins[0].la,pins[0].lo,rot); if (z>0){ const t=(performance.now()/1600)%1; for (const k of [t,(t+.5)%1]) h += `<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${(6+k*34).toFixed(1)}" fill="none" stroke="#ff5fc8" stroke-width="2" opacity="${((1-k)*.8*Math.min(1,z*3)).toFixed(2)}"/>`; } }""")

# plane at the head of each flight instead of a dot
rep("""        const last = pts[pts.length-1]; if (k<1 && last[2]>0) h += `<circle cx="${last[0].toFixed(1)}" cy="${last[1].toFixed(1)}" r="4" fill="#fff" stroke="#8a5cff" stroke-width="2"/>`;""",
"""        const last = pts[pts.length-1], prev = pts[Math.max(0,pts.length-2)];
        if (k<1 && last[2]>0){ const ang = Math.atan2(last[1]-prev[1], last[0]-prev[0])*180/Math.PI;
          h += `<g transform="translate(${last[0].toFixed(1)} ${last[1].toFixed(1)}) rotate(${ang.toFixed(1)})"><path d="M9 0L-6 -6L-3 0L-6 6Z" fill="#fff" stroke="#8a5cff" stroke-width="1.6" stroke-linejoin="round"/></g>`; }
        else if (k>=1){ const t=((performance.now()/2600)+i*.21)%1, idx=Math.round(t*(pts.length-1)), q=pts[idx]; if (q && q[2]>0) h += `<circle cx="${q[0].toFixed(1)}" cy="${q[1].toFixed(1)}" r="3.2" fill="#fff" stroke="#2de0ff" stroke-width="1.6"/>`; }""")

# rotation: Africa and Europe in front, swinging west so Canada comes into view
rep("const rot = .9 - p*2.1; // Douala turns to face us mid-way", "const rot = -.45 + p*.95; // Africa/Europe in front, then swing west towards Canada")

# destination badges appear when their plane lands
rep("const vis = clamp01((z-.12)*4) * clamp01((p - .04 - i*.035)*10);",
    "const vis = clamp01((z-.12)*4) * (i===0 ? clamp01((p-.02)*10) : clamp01((p - .12 - (i-1)*.07 - .16)*12));")

# keep the beacon and the packets moving while the chapter is on screen
rep("  // 04 · a prompt types itself, then the interface assembles", """  if (c4 && !reduce){ let vis4=false; new IntersectionObserver(es=>{vis4=es[0].isIntersecting;},{}).observe(c4);
    let last=0; (function loop(ts){ requestAnimationFrame(loop); if(!vis4||ts-last<40) return; last=ts; const r=c4.getBoundingClientRect(); c4._upd(clamp01(-r.top/(r.height-innerHeight))); })(0); }

  // 04 · a prompt types itself, then the interface assembles""")

# caption under the globe
rep('<div class="globe-stats step" style="--at:.6"><span data-fr="Sites web">Websites</span><span data-fr="Visuels">Visuals</span><span data-fr="Depuis Douala">From Douala</span></div>',
    '<div class="globe-stats step" style="--at:.6"><span data-fr="Sites web">Websites</span><span data-fr="Visuels">Visuals</span><span data-fr="Destinations des campagnes Eureka, depuis Douala">Eureka campaign destinations, from Douala</span></div>')
open(P, 'w', encoding='utf-8').write(s)
print('globe2 ok')

s = open(P, encoding='utf-8').read()
def rep2(a,b):
    global s
    assert a in s, a[:80]; s=s.replace(a,b,1)
rep2("].map(([n,f,la,lo,side])=>({n,f,la:la*D2R,lo:lo*D2R,side}));","].map(([n,f,la,lo,side,dx=0,dy=0])=>({n,f,la:la*D2R,lo:lo*D2R,side,dx,dy}));")
rep2("const left = !!pn.side || x > R*.38;","const left = !!pn.side || (x > R*.38 && !pn.dx);")
rep2("pn.el.style.transform = `translate3d(${px.toFixed(1)}px,${py.toFixed(1)}px,0)","pn.el.style.transform = `translate3d(${(px+pn.dx*s*1.6).toFixed(1)}px,${(py+pn.dy*s*1.6).toFixed(1)}px,0)")
rep2(".globe-stats span{",".globe-stats span{color:#0c1a2b;")
open(P,'w',encoding='utf-8').write(s)
print('globe2b ok')
