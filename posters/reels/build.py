"""Build one HyperFrames project per tip reel (9:16) from the screenshots made by slides.js.
Trap music, bullets revealed on the beat, swipe to the end slide, locked Elas outro.
Usage: python3 posters/reels/build.py  -> posters/reels/build/<set>-<nn>/index.html"""
import os, shutil, subprocess
ROOT = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(ROOT, '..', '..'))
SETS = {  # music file, bpm, media start (first strong beat)
    'tips':  ('elas-trap-hype-90.mp3', 90, 37.11),   # starts right on the drop
    'tips2': ('elas-trap-100.mp3', 100, 0.42),
}
TPL = """<!doctype html>
<html lang="ms" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/vendor/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #091936; }}
      #root {{ position: relative; width: 100%; height: 100%; overflow: hidden; }}
      #g {{ position: absolute; inset: 0; transform-origin: 50% 40%; }}
      .st {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }}
      #end {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; z-index: 5; }}
      #flash {{ position: absolute; inset: 0; background: #ffba00; opacity: 0; z-index: 8; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="1080" data-height="1920">
      <div id="g">
        <img id="s0" data-layout-allow-occlusion class="st" src="img/s0.png" />
        <img id="s1" data-layout-allow-occlusion class="st" src="img/s1.png" style="opacity:0" />
        <img id="s2" data-layout-allow-occlusion class="st" src="img/s2.png" style="opacity:0" />
        <img id="s3" data-layout-allow-occlusion class="st" src="img/s3.png" style="opacity:0" />
      </div>
      <img id="end" data-layout-allow-occlusion src="img/end.png" />
      <div id="flash"></div>
      <div id="elas-outro" data-composition-id="elas-outro" data-composition-src="compositions/elas-outro.html"
        data-start="{outro}" data-duration="4.2" data-track-index="1" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index: 20"></div>
      <audio id="sfx-0" class="clip" src="assets/sfx/impact-bass-2.mp3" data-start="0" data-duration="0.69" data-media-start="1.9" data-volume="0.5" data-track-index="2"></audio>
      <audio id="sfx-1" class="clip" src="assets/sfx/pop.mp3" data-start="{b1}" data-duration="0.5" data-volume="0.8" data-track-index="2"></audio>
      <audio id="sfx-2" class="clip" src="assets/sfx/pop.mp3" data-start="{b2}" data-duration="0.5" data-volume="0.8" data-track-index="3"></audio>
      <audio id="sfx-3" class="clip" src="assets/sfx/pop.mp3" data-start="{b3}" data-duration="0.5" data-volume="0.8" data-track-index="2"></audio>
      <audio id="sfx-4" class="clip" src="assets/sfx/whoosh.mp3" data-start="{wh}" data-duration="0.5" data-volume="0.6" data-track-index="3"></audio>
      <audio id="music-bed" class="clip" src="assets/music/{music}" data-start="0" data-duration="{total}" data-media-start="{mstart}" data-volume="0.8" data-fade-out="1.6" data-track-index="9"></audio>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      tl.fromTo("#g", {{scale:1.14}}, {{scale:1.0, duration:0.45, ease:"power4.out"}}, 0);
      tl.fromTo("#flash", {{opacity:0.85}}, {{opacity:0, duration:0.3, ease:"power2.out", immediateRender:false}}, 0);
      tl.to("#g", {{scale:1.04, duration:{hold}, ease:"none"}}, 0.45);
      tl.to("#s1", {{opacity:1, duration:0.15}}, {b1});
      tl.to("#s2", {{opacity:1, duration:0.15}}, {b2});
      tl.to("#s3", {{opacity:1, duration:0.15}}, {b3});
      tl.fromTo("#end", {{x:1080}}, {{x:0, duration:0.35, ease:"power3.out", immediateRender:true}}, {endt});
      tl.to("#g", {{x:-360, duration:0.35, ease:"power3.out"}}, {endt});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""
for name in sorted(os.listdir(os.path.join(ROOT, 'build'))):
    d = os.path.join(ROOT, 'build', name); s = name.split('-')[0]
    music, bpm, mstart = SETS[s]; B = 60 / bpm
    endt = round(15 * B, 2); outro = round(18 * B, 2); total = round(outro + 4.2, 2)
    v = dict(total=total, outro=outro, endt=endt, b1=round(3 * B, 2), b2=round(5 * B, 2), b3=round(7 * B, 2),
             wh=round(endt - 0.08, 2), hold=round(endt - 0.45, 2), music=music, mstart=mstart)
    for sub in ('assets/vendor', 'assets/sfx', 'assets/music'):
        os.makedirs(os.path.join(d, sub), exist_ok=True)
    shutil.copy(os.path.join(REPO, 'haircut-0812/assets/vendor/gsap.min.js'), os.path.join(d, 'assets/vendor'))
    for f in ('impact-bass-2.mp3', 'pop.mp3', 'whoosh.mp3'):
        shutil.copy(os.path.join(REPO, 'haircut-0812/assets/sfx', f), os.path.join(d, 'assets/sfx'))
    shutil.copy(os.path.join(REPO, 'brand/music', music), os.path.join(d, 'assets/music'))
    subprocess.run([os.path.join(REPO, 'brand/install-outro.sh'), d], check=True, capture_output=True)
    shutil.copy(os.path.join(REPO, 'haircut-0812/hyperframes.json'), d)
    open(os.path.join(d, 'index.html'), 'w').write(TPL.format(**v))
    print(name, v['total'], 's')
