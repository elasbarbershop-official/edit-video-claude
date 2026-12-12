"""Animated 16:9 (1920x1080) + 9:16 New Year, 12 s versions of the Christmas and New Year posters, trap music + 16:9 Elas outro.
Usage: python3 posters/reels/festive/land.py && posters/reels/render.sh krismas-2026-16x9 tahun-baru-2027-16x9"""
import os, shutil, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
MUSIC, BPM, MSTART = 'elas-trap-100.mp3', 100, 0.42
B = 60 / BPM; OUTRO = round(13 * B, 2); TOTAL = round(OUTRO + 4.2, 2)   # 7.8 + 4.2 = 12.0
b = lambda n: round(n * B, 2)

HEAD = r"""<!doctype html>
<html lang="en" data-resolution="landscape">
<head>
<meta charset="UTF-8" /><meta name="viewport" content="width=1920, height=1080" />
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@600;800;900&display=swap" />
<script src="assets/vendor/gsap.min.js"></script>
<style>
  * { margin:0; padding:0; box-sizing:border-box; }
  html, body { width:1920px; height:1080px; overflow:hidden; background:#091936; font-family:'Montserrat',sans-serif; color:#FAF8F2; }
  #root { position:relative; width:100%; height:100%; overflow:hidden; background:radial-gradient(90% 90% at 30% 100%, #0e2347 0%, #091936 60%); }
  #fx { position:absolute; inset:0; z-index:1; }
  #fx i { position:absolute; display:block; border-radius:50%; }
  #top { position:absolute; left:104px; right:110px; top:70px; display:flex; justify-content:space-between; align-items:center; z-index:3; }
  #top img { height:96px; }
  .eb { display:flex; align-items:center; gap:18px; font-weight:800; font-size:24px; letter-spacing:.26em; text-transform:uppercase; color:#FFBA00; }
  .eb::before { content:''; width:46px; height:3px; background:#FFBA00; }
  #art { position:absolute; z-index:2; }
  #txt { position:absolute; left:1000px; right:110px; top:300px; z-index:3; }
  .h { font-weight:900; letter-spacing:-.025em; line-height:.98; font-size:124px; }
  #h1 { margin-top:26px; } #h2 { color:#FFBA00; }
  #msg { margin-top:34px; font-weight:600; font-size:34px; line-height:1.4; color:rgba(250,248,242,.88); }
  #foot { position:absolute; left:1000px; right:110px; top:925px; border-top:1.5px solid rgba(250,248,242,.16); padding-top:26px;
    font-weight:800; font-size:22px; letter-spacing:.08em; text-transform:uppercase; line-height:1.45; z-index:3; }
  #foot span { display:block; color:#FFBA00; font-weight:700; letter-spacing:.06em; text-transform:none; }
  #flash { position:absolute; inset:0; background:#FFBA00; opacity:0; z-index:8; }
  __CSS__
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="__TOTAL__" data-width="1920" data-height="1080">
  <div id="fx"></div>
  <div id="top"><img src="img/logo.png" alt="" /><span class="eb">__TAG__</span></div>
  <div id="art">__ART__</div>
  <div id="txt"><div id="eb" class="eb">__EB__</div><div id="h1" class="h">__H1__</div><div id="h2" class="h">__H2__</div>
    <div id="msg"><div id="m1">__M1__</div><div id="m2">__M2__</div></div></div>
  <div id="foot">From all of us at Ela's Barbershop<span>www.elasbarbershop.com</span></div>
  <div id="flash"></div>
  <div id="elas-outro" data-composition-id="elas-outro" data-composition-src="compositions/elas-outro-16x9.html"
    data-start="__OUTRO__" data-duration="4.2" data-track-index="1" data-track-kind="graphics" data-width="1920" data-height="1080" style="z-index:20"></div>
  __SFX__
  <audio id="music-bed" class="clip" src="assets/music/__MUSIC__" data-start="0" data-duration="__TOTAL__" data-media-start="__MSTART__" data-volume="0.8" data-fade-out="1.4" data-track-index="9"></audio>
</div>
<script>
  let seed = 11; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  const Y='#FFBA00', Y2='#e6a700', C='#FAF8F2', N='#091936', T = __TOTAL__, Bt = __B__, $ = id => document.getElementById(id);
  window.__timelines = window.__timelines || {};
  const tl = gsap.timeline({ paused: true }), b = n => +(n*Bt).toFixed(2);
  tl.fromTo('#flash', { opacity: .85 }, { opacity: 0, duration: .3, ease: 'power2.out', immediateRender: false }, 0);
  tl.fromTo('#top', { opacity: 0, y: -30 }, { opacity: 1, y: 0, duration: .5, ease: 'power3.out' }, 0.1);
  __JS__
  // text block (same beats for both)
  tl.fromTo('#eb', { opacity: 0, x: -30 }, { opacity: 1, x: 0, duration: .4, ease: 'power3.out' }, b(6.5));
  tl.fromTo('#h1', { opacity: 0, scale: 1.5, transformOrigin: '0% 50%' }, { opacity: 1, scale: 1, duration: .3, ease: 'power4.out' }, b(7));
  tl.fromTo('#h2', { opacity: 0, scale: 1.5, transformOrigin: '0% 50%' }, { opacity: 1, scale: 1, duration: .3, ease: 'power4.out' }, b(8));
  tl.fromTo('#m1', { opacity: 0, y: 24 }, { opacity: 1, y: 0, duration: .45, ease: 'power3.out' }, b(9));
  tl.fromTo('#m2', { opacity: 0, y: 24 }, { opacity: 1, y: 0, duration: .45, ease: 'power3.out' }, b(9.5));
  tl.fromTo('#foot', { opacity: 0 }, { opacity: 1, duration: .5 }, b(10.5));
  window.__timelines['main'] = tl;
</script>
</body>
</html>
"""

XMAS_ART = '<div id="tree"></div>'
XMAS_CSS = '#art { left:150px; top:170px; width:756px; height:783px; }'
XMAS_JS = r"""
  let s = '<svg width="756" height="783" viewBox="0 0 560 580" xmlns="http://www.w3.org/2000/svg" overflow="visible">';
  s += '<defs><clipPath id="pc"><rect x="252" y="430" width="56" height="112" rx="10"/></clipPath>' +
    '<g id="sc"><circle cx="-9" cy="14" r="7" fill="none" stroke="'+C+'" stroke-width="4"/><circle cx="9" cy="14" r="7" fill="none" stroke="'+C+'" stroke-width="4"/>' +
    '<path d="M-5 8 L10 -16 M5 8 L-10 -16" stroke="'+C+'" stroke-width="4" stroke-linecap="round"/></g>' +
    '<radialGradient id="gl"><stop offset="0" stop-color="#FFBA00" stop-opacity=".55"/><stop offset="1" stop-color="#FFBA00" stop-opacity="0"/></radialGradient></defs>';
  s += '<path id="ground" d="M70 562 Q280 520 490 562" stroke="rgba(250,248,242,.3)" stroke-width="4" fill="none"/>';
  s += '<g id="pole"><rect x="246" y="420" width="68" height="14" rx="6" fill="'+C+'"/><g clip-path="url(#pc)"><rect x="252" y="430" width="56" height="112" fill="'+C+'"/><g id="stripes">';
  for (let k = -4; k < 30; k++) s += `<path d="M240 ${490+k*26} l90 -40 v16 l-90 40 Z" fill="${k%2?N:Y}"/>`;
  s += '</g></g><rect x="252" y="430" width="56" height="112" rx="10" fill="none" stroke="'+C+'" stroke-width="5"/><rect x="246" y="538" width="68" height="14" rx="6" fill="'+C+'"/></g>';
  [[100,140,46],[188,230,58],[276,330,70],[364,440,80]].forEach(([y,w,t],k) => {
    s += `<g id="t${k}">`; const x0 = 280 - w/2, n = Math.floor((w-16)/15);
    for (let i = 0; i <= n; i++) { const tx = x0 + 8 + i*(w-16)/n, edge = Math.min(i, n-i), len = t * (0.55 + 0.45*Math.min(1, edge/3));
      s += `<rect x="${tx-3.5}" y="${y+14}" width="7" height="${len}" rx="3.5" fill="${k%2?Y2:Y}"/>`; }
    s += `<rect x="${x0}" y="${y}" width="${w}" height="30" rx="12" fill="${k%2?Y2:Y}"/><rect x="${x0+14}" y="${y+8}" width="${w-28}" height="5" rx="2.5" fill="rgba(250,248,242,.45)"/></g>`;
  });
  [[230,150,'b'],[330,148,'s'],[200,248,'s'],[300,258,'b'],[370,240,'b'],[150,340,'b'],[250,350,'s'],[350,345,'b'],[420,330,'s'],[110,420,'s'],[190,440,'b'],[380,438,'b'],[455,420,'b']]
    .forEach(([x,y,o],k) => {
      s += `<g class="orn" id="o${k}"><path d="M${x} ${y-26} V${y-10}" stroke="${C}" stroke-width="2.5" opacity=".7"/>`;
      s += (o === 's' ? `<use href="#sc" x="${x}" y="${y+6}"/>` : `<circle cx="${x}" cy="${y}" r="${k%3?11:14}" fill="${k%2?C:N}" stroke="${C}" stroke-width="${k%2?0:4}"/>`) + '</g>';
    });
  s += '<circle id="glow" cx="280" cy="52" r="95" fill="url(#gl)" opacity="0"/><path id="star" d="M280 6 L293 40 L329 41 L301 63 L311 97 L280 77 L249 97 L259 63 L231 41 L267 40 Z" fill="'+C+'"/></svg>';
  $('tree').innerHTML = s;
  const fx = $('fx');
  for (let i = 0; i < 190; i++) {
    const sz = 4 + rnd()*11, sp = 50 + rnd()*100, e = document.createElement('i');
    Object.assign(e.style, { left: rnd()*1920+'px', top: (-sp*T + rnd()*(1080 + sp*T))+'px', width: sz+'px', height: sz+'px',
      background: 'rgba(250,248,242,' + (0.15 + rnd()*0.45) + ')' });
    fx.appendChild(e); tl.to(e, { y: sp*T, x: (rnd()-.5)*80, duration: T, ease: 'none' }, 0);
  }
  tl.to('#stripes', { y: -52*6, duration: T, ease: 'none' }, 0);
  tl.fromTo('#ground', { opacity: 0 }, { opacity: 1, duration: .4 }, 0.2);
  tl.fromTo('#pole', { opacity: 0, y: 160 }, { opacity: 1, y: 0, duration: .45, ease: 'back.out(1.6)' }, b(.5));
  [3,2,1,0].forEach((k, i) => tl.fromTo('#t'+k, { opacity: 0, y: -360 }, { opacity: 1, y: 0, duration: .45, ease: 'bounce.out' }, b(1+i) - .1));
  tl.fromTo('.orn', { scale: 0, transformOrigin: '50% 0%' }, { scale: 1, duration: .3, ease: 'back.out(2.5)', stagger: .05 }, b(5));
  tl.fromTo('#star', { scale: 0, rotation: -220, transformOrigin: '50% 50%' }, { scale: 1, rotation: 0, duration: .55, ease: 'back.out(1.8)' }, b(6) - .1);
  tl.to('#glow', { opacity: 1, duration: .3 }, b(6) + .3);
  tl.fromTo('#flash', { opacity: .5 }, { opacity: 0, duration: .25, immediateRender: false }, b(6) + .35);
  for (let i = 0; i < 6; i++) tl.to('#o' + (i*2+1), { opacity: .35, duration: .3, yoyo: true, repeat: 5, ease: 'sine.inOut' }, b(8) + i*.15);
  tl.to('#glow', { opacity: .45, duration: .5, yoyo: true, repeat: 3, ease: 'sine.inOut' }, b(8));
  tl.to('#art', { scale: 1.03, duration: __HOLD__, ease: 'sine.inOut', transformOrigin: '50% 60%' }, b(10));
"""
XMAS_SFX = [('impact-bass-2.mp3', 0, 0.69, 1.9, .5), ('whoosh.mp3', b(.5), .5, 0, .5)] + \
    [('pop.mp3', b(1 + i) + .15, .5, 0, .7) for i in range(4)] + \
    [('sparkle.mp3', b(5), 1.2, 0, .6), ('impact-bass-1.mp3', b(6) + .35, .9, 0, .55),
     ('whoosh-short.mp3', b(7) - .05, .4, 0, .5), ('impact-bass-2.mp3', b(8), .69, 1.9, .5)]

NY_ART = """<div id="cut">
  <div id="old"><b id="oldb">2026</b><b id="oldt">2026</b></div>
  <div id="line"></div>
  <svg id="scis" width="150" height="100" viewBox="-60 -40 120 80" overflow="visible">
    <circle cx="-38" cy="-16" r="14" fill="none" stroke="#FFBA00" stroke-width="7"/><circle cx="-38" cy="16" r="14" fill="none" stroke="#FFBA00" stroke-width="7"/>
    <path id="bl1" d="M-26 -10 L54 10" stroke="#FAF8F2" stroke-width="7" stroke-linecap="round"/>
    <path id="bl2" d="M-26 10 L54 -10" stroke="#FAF8F2" stroke-width="7" stroke-linecap="round"/><circle cx="2" cy="0" r="4" fill="#091936"/></svg>
</div>
<div id="year">2027</div>"""
NY_CSS = """#art { left:60px; top:190px; width:880px; height:720px; }
  #cut { position:absolute; left:0; top:20px; width:880px; height:220px; }
  #old { position:absolute; left:190px; top:0; font-weight:900; font-size:200px; letter-spacing:-.04em; line-height:1; }
  #old b { position:absolute; left:0; top:0; white-space:nowrap; color:transparent; -webkit-text-stroke:4px rgba(250,248,242,.6); }
  #oldt { clip-path:inset(0 0 48% 0); } #oldb { clip-path:inset(52% 0 0 0); }
  #line { position:absolute; left:150px; top:102px; width:0; border-top:5px dashed #FFBA00; }
  #scis { position:absolute; left:40px; top:54px; }
  #year { position:absolute; left:0; top:250px; width:880px; text-align:center; font-weight:900; font-size:330px; letter-spacing:-.05em; line-height:1;
    color:#FFBA00; text-shadow:0 20px 60px rgba(0,0,0,.35); }"""
NY_JS = r"""
  const fx = $('fx');
  // hair-clipping confetti: burst from the new year when it lands, then drift down
  for (let i = 0; i < 90; i++) {
    const e = document.createElementNS('http://www.w3.org/2000/svg','svg'), L = 18 + rnd()*28, bend = (rnd()-.5)*14;
    e.setAttribute('width', 60); e.setAttribute('height', 60); e.setAttribute('viewBox','-30 -30 60 60');
    e.innerHTML = `<path d="M${-L/2} 0 Q0 ${bend} ${L/2} 0" stroke="${rnd()>.45?'#FFBA00':'#FAF8F2'}" stroke-width="${3+rnd()*2.5}" stroke-linecap="round" fill="none"/>`;
    Object.assign(e.style, { position:'absolute', left:'__CX__px', top:'__CY__px', opacity: 0 });
    fx.appendChild(e);
    const a = rnd()*Math.PI*2, d = 200 + rnd()*520, dx = Math.max(-__CL__, Math.min(__CL__, Math.cos(a)*d*1.1)), dy = Math.sin(a)*d*.75 - 120, t0 = b(5) + .05;
    tl.fromTo(e, { x: 0, y: 0, rotation: 0, opacity: 0 }, { x: dx, y: dy, rotation: rnd()*540, opacity: .4 + rnd()*.55, duration: .9, ease: 'power3.out' }, t0);
    tl.to(e, { y: dy + 220 + rnd()*240, rotation: '+=' + (rnd()*200), duration: T - t0 - .9, ease: 'none' }, t0 + .9);
  }
  // scissors snip along the dashed line, cutting 2026
  tl.fromTo('#old', { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: .4, ease: 'power3.out' }, b(.5));
  tl.fromTo('#scis', { opacity: 0 }, { opacity: 1, duration: .2 }, b(1.5));
  tl.to('#scis', { x: 640, duration: b(3), ease: 'none' }, b(1.5));
  tl.to('#line', { width: 640, duration: b(3), ease: 'none' }, b(1.5));
  for (let i = 0; i < 6; i++) {
    tl.to('#bl1', { rotation: 9, svgOrigin: '2 0', duration: b(.25), yoyo: true, repeat: 1, ease: 'sine.inOut' }, b(1.5) + i*b(.5));
    tl.to('#bl2', { rotation: -9, svgOrigin: '2 0', duration: b(.25), yoyo: true, repeat: 1, ease: 'sine.inOut' }, b(1.5) + i*b(.5));
  }
  tl.to('#scis', { opacity: 0, x: 760, duration: .3 }, b(4.5));
  tl.to('#oldb', { y: 120, x: 24, rotation: 9, opacity: 0, duration: .7, ease: 'power2.in' }, b(4.5));
  tl.to('#oldt', { opacity: .35, duration: .4 }, b(4.5));
  tl.fromTo('#year', { opacity: 0, scale: 1.8 }, { opacity: 1, scale: 1, duration: .35, ease: 'power4.out' }, b(5));
  tl.fromTo('#flash', { opacity: .6 }, { opacity: 0, duration: .3, immediateRender: false }, b(5) + .1);
  tl.to('#year', { scale: 1.04, duration: __HOLD__, ease: 'sine.inOut' }, b(10));
"""
NY_SFX = [('impact-bass-2.mp3', 0, 0.69, 1.9, .5), ('whoosh-short.mp3', b(.5), .4, 0, .4)] + \
    [('click.mp3', b(1.5) + i * b(.5) + .1, .3, 0, .6) for i in range(6)] + \
    [('whoosh.mp3', b(4.5), .5, 0, .5), ('impact-bass-1.mp3', b(5) + .05, .9, 0, .6), ('sparkle.mp3', b(5.3), 1.2, 0, .5),
     ('whoosh-short.mp3', b(7) - .05, .4, 0, .5), ('impact-bass-2.mp3', b(8), .69, 1.9, .5)]

def build(name, tag, eb, h1, h2, m1, m2, art, css, js, sfx, head=None, conf=(470, 600, 440), music=MUSIC, mstart=MSTART):
    D = os.path.join(HERE, '..', 'build', name)
    tags = '\n  '.join(
        f'<audio id="sfx-{i}" class="clip" src="assets/sfx/{f}" data-start="{st}" data-duration="{du}"'
        + (f' data-media-start="{ms}"' if ms else '') + f' data-volume="{v}" data-track-index="{2 + i % 3}"></audio>'
        for i, (f, st, du, ms, v) in enumerate(sfx))
    hold = str(round(OUTRO + .4 - b(10), 2))
    html = head or HEAD
    js = js.replace('__CX__', str(conf[0])).replace('__CY__', str(conf[1])).replace('__CL__', str(conf[2]))
    for k, v in [('__CSS__', css), ('__ART__', art), ('__JS__', js.replace('__HOLD__', hold)), ('__SFX__', tags), ('__TAG__', tag),
                 ('__EB__', eb), ('__H1__', h1), ('__H2__', h2), ('__M1__', m1), ('__M2__', m2), ('__TOTAL__', str(TOTAL)),
                 ('__OUTRO__', str(OUTRO)), ('__MUSIC__', music), ('__MSTART__', str(mstart)), ('__B__', str(B))]:
        html = html.replace(k, v)
    for sub in ('assets/vendor', 'assets/sfx', 'assets/music', 'img'):
        os.makedirs(os.path.join(D, sub), exist_ok=True)
    shutil.copy(os.path.join(REPO, 'haircut-0812/assets/vendor/gsap.min.js'), os.path.join(D, 'assets/vendor'))
    for f in {x[0] for x in sfx}:
        shutil.copy(os.path.join(REPO, 'haircut-0812/assets/sfx', f), os.path.join(D, 'assets/sfx'))
    shutil.copy(os.path.join(REPO, 'brand/music', music), os.path.join(D, 'assets/music'))
    shutil.copy(os.path.join(REPO, 'posters/src/img/logo.png'), os.path.join(D, 'img'))
    subprocess.run([os.path.join(REPO, 'brand/install-outro.sh'), D], check=True, capture_output=True)
    shutil.copy(os.path.join(REPO, 'haircut-0812/hyperframes.json'), D)
    open(os.path.join(D, 'index.html'), 'w').write(html)
    print(name, TOTAL, 's')

HEAD_P = (HEAD.replace('data-resolution="landscape"', 'data-resolution="portrait"')
  .replace('content="width=1920, height=1080"', 'content="width=1080, height=1920"')
  .replace('width:1920px; height:1080px;', 'width:1080px; height:1920px;')
  .replace('data-width="1920" data-height="1080"', 'data-width="1080" data-height="1920"')
  .replace('compositions/elas-outro-16x9.html', 'compositions/elas-outro.html')
  .replace('radial-gradient(90% 90% at 30% 100%', 'radial-gradient(120% 70% at 50% 100%')
  .replace('#top { position:absolute; left:104px; right:110px; top:70px;', '#top { position:absolute; left:72px; right:72px; top:110px;')
  .replace('#txt { position:absolute; left:1000px; right:110px; top:300px; z-index:3; }', '#txt { position:absolute; left:60px; right:60px; top:1090px; z-index:3; text-align:center; } #txt .eb { justify-content:center; } #txt .eb::after { content:""; width:46px; height:3px; background:#FFBA00; }')
  .replace("font-size:124px; }", "font-size:150px; }")
  .replace('#msg { margin-top:34px; font-weight:600; font-size:34px;', '#msg { margin-top:40px; font-weight:600; font-size:38px;')
  .replace('#foot { position:absolute; left:1000px; right:110px; top:925px;', '#foot { position:absolute; left:72px; right:72px; top:1700px; text-align:center;')
  .replace("transformOrigin: '0% 50%'", "transformOrigin: '50% 50%'"))
NY_CSS_P = NY_CSS.replace('#art { left:60px; top:190px;', '#art { left:100px; top:250px;')

if __name__ == '__main__':
    build('krismas-2026-16x9', '25.12', "Season's greetings", 'Merry', 'Christmas',
          'Look sharp, celebrate sharper.', 'Have a joyful Christmas with your loved ones.', XMAS_ART, XMAS_CSS, XMAS_JS, XMAS_SFX)
    build('tahun-baru-2027-16x9', '01.01', 'Cut the old. Style the new.', 'Happy', 'New Year',
          'Thank you for your support throughout 2026.', 'New year, fresh cut, new you!', NY_ART, NY_CSS, NY_JS, NY_SFX)
    build('tahun-baru-2027', '01.01', 'Cut the old. Style the new.', 'Happy', 'New Year',
          'Thank you for your support throughout 2026.', 'New year, fresh cut, new you!', NY_ART, NY_CSS_P, NY_JS, NY_SFX,
          head=HEAD_P, conf=(510, 635, 500))
