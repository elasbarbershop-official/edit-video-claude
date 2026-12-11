"""Animated 9:16 Christmas reel (barber comb tree) with trap music + locked Elas outro.
Usage: python3 posters/reels/festive/xmas.py && posters/reels/render.sh krismas-2026"""
import os, shutil, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
D = os.path.join(HERE, '..', 'build', 'krismas-2026')
MUSIC, BPM, MSTART = 'elas-trap-100.mp3', 100, 0.42
B = 60 / BPM; OUTRO = round(20 * B, 2); TOTAL = round(OUTRO + 4.2, 2)
b = lambda n: round(n * B, 2)

HTML = r"""<!doctype html>
<html lang="en" data-resolution="portrait">
<head>
<meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@600;800;900&display=swap" />
<script src="assets/vendor/gsap.min.js"></script>
<style>
  * { margin:0; padding:0; box-sizing:border-box; }
  html, body { width:1080px; height:1920px; overflow:hidden; background:#091936; font-family:'Montserrat',sans-serif; color:#FAF8F2; }
  #root { position:relative; width:100%; height:100%; overflow:hidden;
    background:radial-gradient(120% 70% at 50% 100%, #0e2347 0%, #091936 60%); }
  #snow { position:absolute; inset:0; z-index:1; }
  #snow i { position:absolute; display:block; border-radius:50%; }
  #top { position:absolute; left:72px; right:72px; top:110px; display:flex; justify-content:space-between; align-items:center; z-index:3; }
  #top img { height:100px; }
  .eb { display:flex; align-items:center; gap:18px; font-weight:800; font-size:26px; letter-spacing:.26em; text-transform:uppercase; color:#FFBA00; }
  .eb::before, .eb.c::after { content:''; width:54px; height:4px; background:#FFBA00; }
  #art { position:absolute; left:134px; top:250px; width:812px; height:841px; z-index:2; }
  #txt { position:absolute; left:60px; right:60px; top:1150px; text-align:center; z-index:3; }
  #txt .eb { justify-content:center; }
  .h { font-weight:900; letter-spacing:-.025em; line-height:1; }
  #h1 { font-size:150px; margin-top:26px; } #h2 { font-size:168px; color:#FFBA00; }
  #msg { margin-top:40px; font-weight:600; font-size:40px; line-height:1.4; color:rgba(250,248,242,.88); }
  #foot { position:absolute; left:72px; right:72px; top:1700px; border-top:2px solid rgba(250,248,242,.16); padding-top:34px; text-align:center;
    font-weight:800; font-size:28px; letter-spacing:.08em; text-transform:uppercase; line-height:1.5; z-index:3; }
  #foot span { display:block; color:#FFBA00; font-weight:700; letter-spacing:.06em; text-transform:none; }
  #flash { position:absolute; inset:0; background:#FFBA00; opacity:0; z-index:8; }
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="__TOTAL__" data-width="1080" data-height="1920">
  <div id="snow"></div>
  <div id="top"><img id="logo" src="img/logo.png" alt="" /><span id="tag" class="eb">25.12</span></div>
  <div id="art"></div>
  <div id="txt">
    <div id="eb" class="eb c">Season's greetings</div>
    <div id="h1" class="h">Merry</div>
    <div id="h2" class="h">Christmas</div>
    <div id="msg"><div id="m1">Look sharp, celebrate sharper.</div><div id="m2">Have a joyful Christmas with your loved ones.</div></div>
  </div>
  <div id="foot">From all of us at Ela's Barbershop<span>www.elasbarbershop.com</span></div>
  <div id="flash"></div>
  <div id="elas-outro" data-composition-id="elas-outro" data-composition-src="compositions/elas-outro.html"
    data-start="__OUTRO__" data-duration="4.2" data-track-index="1" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:20"></div>
  __SFX__
  <audio id="music-bed" class="clip" src="assets/music/__MUSIC__" data-start="0" data-duration="__TOTAL__" data-media-start="__MSTART__" data-volume="0.8" data-fade-out="1.6" data-track-index="9"></audio>
</div>
<script>
  let seed = 11; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  const Y='#FFBA00', Y2='#e6a700', C='#FAF8F2', N='#091936', T = __TOTAL__, Bt = __B__;
  // ---- tree svg (same design as the poster), parts grouped for animation ----
  let s = '<svg width="812" height="841" viewBox="0 0 560 580" xmlns="http://www.w3.org/2000/svg" overflow="visible">';
  s += '<defs><clipPath id="pc"><rect x="252" y="430" width="56" height="112" rx="10"/></clipPath>' +
    '<g id="sc"><circle cx="-9" cy="14" r="7" fill="none" stroke="'+C+'" stroke-width="4"/><circle cx="9" cy="14" r="7" fill="none" stroke="'+C+'" stroke-width="4"/>' +
    '<path d="M-5 8 L10 -16 M5 8 L-10 -16" stroke="'+C+'" stroke-width="4" stroke-linecap="round"/></g></defs>';
  s += '<path id="ground" d="M70 562 Q280 520 490 562" stroke="rgba(250,248,242,.3)" stroke-width="4" fill="none"/>';
  s += '<g id="pole"><rect x="246" y="420" width="68" height="14" rx="6" fill="'+C+'"/><g clip-path="url(#pc)"><rect x="252" y="430" width="56" height="112" fill="'+C+'"/><g id="stripes">';
  for (let k = -4; k < 34; k++) s += `<path d="M240 ${490+k*26} l90 -40 v16 l-90 40 Z" fill="${k%2?N:Y}"/>`;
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
  s += '<g id="starg"><radialGradient id="gl"><stop offset="0" stop-color="#FFBA00" stop-opacity=".55"/><stop offset="1" stop-color="#FFBA00" stop-opacity="0"/></radialGradient><circle id="glow" cx="280" cy="52" r="95" fill="url(#gl)" opacity="0"/><path id="star" d="M280 6 L293 40 L329 41 L301 63 L311 97 L280 77 L249 97 L259 63 L231 41 L267 40 Z" fill="'+C+'"/></g></svg>';
  document.getElementById('art').innerHTML = s;
  // ---- snow ----
  const snow = document.getElementById('snow'), flakes = [];
  for (let i = 0; i < 170; i++) {
    const sz = 4 + rnd()*12, sp = 50 + rnd()*110, e = document.createElement('i');
    Object.assign(e.style, { left: rnd()*1080+'px', top: (-sp*T + rnd()*(1920 + sp*T))+'px', width: sz+'px', height: sz+'px',
      background: 'rgba(250,248,242,' + (0.15 + rnd()*0.45) + ')' });
    snow.appendChild(e); flakes.push([e, sp, (rnd()-.5)*80]);
  }
  // ---- timeline ----
  window.__timelines = window.__timelines || {};
  const tl = gsap.timeline({ paused: true }), b = n => +(n*Bt).toFixed(2);
  flakes.forEach(([e, sp, dx]) => tl.to(e, { y: sp*T, x: dx, duration: T, ease: 'none' }, 0));
  tl.to('#stripes', { y: -52*8, duration: T, ease: 'none' }, 0);
  tl.fromTo('#flash', { opacity: .85 }, { opacity: 0, duration: .3, ease: 'power2.out', immediateRender: false }, 0);
  tl.fromTo('#top', { opacity: 0, y: -30 }, { opacity: 1, y: 0, duration: .5, ease: 'power3.out' }, 0.1);
  tl.fromTo('#ground', { opacity: 0 }, { opacity: 1, duration: .4 }, 0.2);
  tl.fromTo('#pole', { opacity: 0, y: 160 }, { opacity: 1, y: 0, duration: .5, ease: 'back.out(1.6)' }, b(1));
  [3,2,1,0].forEach((k, i) => tl.fromTo('#t'+k, { opacity: 0, y: -360 }, { opacity: 1, y: 0, duration: .5, ease: 'bounce.out' }, b(2+i) - .12));
  tl.fromTo('.orn', { scale: 0, transformOrigin: '50% 0%' }, { scale: 1, duration: .35, ease: 'back.out(2.5)', stagger: .06 }, b(6));
  tl.fromTo('#star', { scale: 0, rotation: -220, transformOrigin: '50% 50%' }, { scale: 1, rotation: 0, duration: .6, ease: 'back.out(1.8)' }, b(7) - .1);
  tl.to('#glow', { opacity: 1, duration: .3 }, b(7) + .3);
  tl.fromTo('#flash', { opacity: .55 }, { opacity: 0, duration: .25, immediateRender: false }, b(7) + .4);
  for (let i = 0; i < 6; i++) tl.to('#o' + (i*2+1), { opacity: .35, duration: .3, yoyo: true, repeat: 7, ease: 'sine.inOut' }, b(9) + i*.15);
  tl.to('#glow', { opacity: .45, duration: .6, yoyo: true, repeat: 5, ease: 'sine.inOut' }, b(9));
  tl.fromTo('#eb', { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: .4, ease: 'power3.out' }, b(8));
  tl.fromTo('#h1', { opacity: 0, scale: 1.6 }, { opacity: 1, scale: 1, duration: .3, ease: 'power4.out' }, b(9));
  tl.fromTo('#h2', { opacity: 0, scale: 1.6 }, { opacity: 1, scale: 1, duration: .3, ease: 'power4.out' }, b(10));
  tl.fromTo('#m1', { opacity: 0, y: 24 }, { opacity: 1, y: 0, duration: .45, ease: 'power3.out' }, b(11));
  tl.fromTo('#m2', { opacity: 0, y: 24 }, { opacity: 1, y: 0, duration: .45, ease: 'power3.out' }, b(11.5));
  tl.fromTo('#foot', { opacity: 0 }, { opacity: 1, duration: .5 }, b(12.5));
  tl.to('#art', { scale: 1.03, duration: __HOLD__, ease: 'sine.inOut', transformOrigin: '50% 60%' }, b(12));
  window.__timelines['main'] = tl;
</script>
</body>
</html>
"""
sfx = [('impact-bass-2.mp3', 0, 0.69, 1.9, .5), ('whoosh.mp3', b(1), .5, 0, .5)]
sfx += [('pop.mp3', b(2 + i) + .2, .5, 0, .7) for i in range(4)]
sfx += [('sparkle.mp3', b(6), 1.2, 0, .6), ('impact-bass-1.mp3', b(7) + .4, .9, 0, .55),
        ('whoosh-short.mp3', b(9) - .05, .4, 0, .5), ('impact-bass-2.mp3', b(10), .69, 1.9, .5)]
tags = '\n  '.join(
    f'<audio id="sfx-{i}" class="clip" src="assets/sfx/{f}" data-start="{st}" data-duration="{du}"'
    + (f' data-media-start="{ms}"' if ms else '') + f' data-volume="{v}" data-track-index="{2 + i % 3}"></audio>'
    for i, (f, st, du, ms, v) in enumerate(sfx))
html = (HTML.replace('__TOTAL__', str(TOTAL)).replace('__OUTRO__', str(OUTRO)).replace('__MUSIC__', MUSIC)
        .replace('__MSTART__', str(MSTART)).replace('__B__', str(B)).replace('__SFX__', tags)
        .replace('__HOLD__', str(round(OUTRO + .4 - b(12), 2))))
for sub in ('assets/vendor', 'assets/sfx', 'assets/music', 'img'):
    os.makedirs(os.path.join(D, sub), exist_ok=True)
shutil.copy(os.path.join(REPO, 'haircut-0812/assets/vendor/gsap.min.js'), os.path.join(D, 'assets/vendor'))
for f in {x[0] for x in sfx}:
    shutil.copy(os.path.join(REPO, 'haircut-0812/assets/sfx', f), os.path.join(D, 'assets/sfx'))
shutil.copy(os.path.join(REPO, 'brand/music', MUSIC), os.path.join(D, 'assets/music'))
shutil.copy(os.path.join(REPO, 'posters/src/img/logo.png'), os.path.join(D, 'img'))
subprocess.run([os.path.join(REPO, 'brand/install-outro.sh'), D], check=True, capture_output=True)
shutil.copy(os.path.join(REPO, 'haircut-0812/hyperframes.json'), D)
open(os.path.join(D, 'index.html'), 'w').write(html)
print('krismas-2026', TOTAL, 's')
