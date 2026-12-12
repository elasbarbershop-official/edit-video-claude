"""Animated 12 s videos (9:16 + 16:9) for the Malaysian festival posters.
The artwork comes from posters/src/festive.html (node posters/reels/festive/extract.js -> festivals.json);
each piece of the barber-tool object pops in on the beat, then flash, headline slam, message and the Elas outro.
Usage: node posters/reels/festive/extract.js && python3 posters/reels/festive/fest_video.py && posters/reels/render.sh <names>"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from land import HEAD, HEAD_P, build, b

DATA = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'festivals.json')))
JS = r"""
  const fx = $('fx');
  for (let i = 0; i < 70; i++) {
    const s = 3 + rnd()*8, e = document.createElement('i');
    Object.assign(e.style, { left: rnd()*__W__+'px', top: rnd()*__H__+'px', width: s+'px', height: s+'px',
      background: (rnd() > .5 ? 'rgba(255,186,0,' : 'rgba(250,248,242,') + (0.15 + rnd()*0.35) + ')' });
    fx.appendChild(e);
    tl.fromTo(e, { opacity: 0 }, { opacity: 1, duration: .6 }, rnd()*1.5);
    tl.to(e, { y: -(40 + rnd()*120), duration: T, ease: 'none' }, 0);
  }
  // wrap every top-level drawing element in its own <g> so it can pop in without touching its own transform
  const svg = document.querySelector('#art svg'), skip = ['defs','clipPath','linearGradient','radialGradient'], pcs = [];
  [...svg.children].forEach(el => { if (skip.includes(el.tagName)) return;
    const g = document.createElementNS('http://www.w3.org/2000/svg', 'g'); svg.insertBefore(g, el); g.appendChild(el); pcs.push(g); });
  const beats = [.5, 1.25, 2, 2.75, 3.5, 4.25], per = Math.ceil(pcs.length / beats.length);
  pcs.forEach((g, i) => { const k = Math.floor(i / per), j = i - k*per, n = Math.min(per, pcs.length - k*per);
    tl.fromTo(g, { opacity: 0, scale: .4, transformOrigin: '50% 50%' },
      { opacity: 1, scale: 1, duration: .35, ease: 'back.out(2.2)' }, b(beats[k]) + (n > 1 ? j * (Math.min(.5, n*.03) / n) : 0)); });
  tl.fromTo('#flash', { opacity: .5 }, { opacity: 0, duration: .3, immediateRender: false }, b(5));
  tl.fromTo('#art', { scale: 1 }, { scale: 1.05, duration: .15, yoyo: true, repeat: 1, ease: 'power2.out', transformOrigin: '50% 50%', immediateRender: false }, b(5));
  tl.to('#art', { scale: 1.03, duration: __HOLD__, ease: 'sine.inOut', transformOrigin: '50% 50%' }, b(10));
"""
SFX = [('impact-bass-2.mp3', 0, 0.69, 1.9, .5)] + [('pop.mp3', b(t) + .05, .5, 0, .6) for t in (.5, 1.25, 2, 2.75, 3.5, 4.25)] + \
    [('sparkle.mp3', b(4.5), 1.2, 0, .5), ('impact-bass-1.mp3', b(5) + .05, .9, 0, .6),
     ('whoosh-short.mp3', b(7) - .05, .4, 0, .5), ('impact-bass-2.mp3', b(8), .69, 1.9, .5)]

def split_h1(h):
    m = re.match(r'(.*?)\s*(?:<br>)?\s*<em>(.*)</em>', h)
    return m.group(1).strip(), m.group(2).strip()

def fit(text, maxw, cap):  # Montserrat 900 ~0.68 em per character
    return int(min(cap, maxw / (max(len(text), 1) * 0.68)))

def keep_flag_whole(svg):  # the Jalur Gemilang must never appear half-built
    a = svg.index('<rect x="170" y="70"'); z = svg.index('fill="#FFCC00"></path>', svg.index('<circle', a)) + len('fill="#FFCC00"></path>')
    return svg[:a] + '<g>' + svg[a:z] + '</g>' + svg[z:]

MUSIC_BY = {'cny': 'cny', 'aidilfitri': 'raya', 'aidiladha': 'haji', 'merdeka': 'merdeka', 'hari-malaysia': 'msday', 'deepavali': 'deepavali'}

for name, d in DATA.items():
    music = 'fest-%s.mp3' % MUSIC_BY[name.rsplit('-', 1)[0]]   # brand/tools/festive_music.py
    if name.startswith('merdeka'): d['svg'] = keep_flag_whole(d['svg'])
    h1, h2 = split_h1(d['h1']); m = d['msg'].split('<br>'); m1, m2 = m[0], (m[1] if len(m) > 1 else '')
    for land in (False, True):
        m1, m2 = m[0], (m[1] if len(m) > 1 else '')
        W, H = (1920, 1080) if land else (1080, 1920)
        aw, ah, ax, ay = (880, 672, 60, 190) if land else (1000, 763, 40, 230)
        svg = re.sub(r'<svg width="\d+" height="\d+"', f'<svg width="{aw}" height="{ah}" viewBox="0 0 760 580" overflow="visible"', d['svg'], count=1)
        maxw, cap = (810, 124) if land else (960, 150)
        css = f"#art {{ left:{ax}px; top:{ay}px; width:{aw}px; height:{ah}px; }} #h1 {{ font-size:{fit(h1, maxw, cap)}px; }} #h2 {{ font-size:{fit(h2, maxw, cap)}px; }}"
        if land and name.startswith('aidiladha'):   # 16:9 text column is narrower: avoid a lone "Aidiladha," line
            m1, m2 = 'Wishing you a blessed Aidiladha,', 'full of gratitude and togetherness.'
        js = JS.replace('__W__', str(W)).replace('__H__', str(H))
        build(name + ('-16x9' if land else ''), d['tag'], d['eb'], h1, h2, m1, m2, svg, css, js, SFX, head=HEAD if land else HEAD_P, music=music, mstart=0)
