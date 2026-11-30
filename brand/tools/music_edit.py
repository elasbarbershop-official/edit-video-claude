#!/usr/bin/env python3
"""Music-driven transformation edit (no voiceover): cuts on the beat, punch/flash/shake transitions, short chips,
energetic trap bed and the locked Elas outro. Portrait 1080x1920 + full-screen landscape 1920x1080.

usage: python3 brand/tools/music_edit.py <name> --footage DIR
  DIR holds the source clips (cNN.mp4) scaled to 1080x1920 / 30 fps. Edits are defined in EDITS below.
"""
import json, os, shutil, subprocess, sys
from html import escape

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from footage_reel import ROOT, NAVY, YEL, CREAM, sh, dur, f2, fit, scaffold  # noqa: E402

BEAT = 0.6  # default: elas-trap-100 (100 BPM, downbeat at 0); an edit may set its own "bpm" and "offset"

# shot: clip, media start, beats, focus y (portrait), landscape focus y, transition, speed
# transitions: punch (zoom slam), flash (white flash), shake (whip + tilt), drift (plain cut, slow push)
EDITS = {
    "haircut-3011": dict(
        title="Transformasi: panjang ke fade bertekstur", music="elas-hiphop-90", bpm=90, offset=0.028,
        shots=[
            ("c05", 3.0, 4, 0.40, 0.47, "punch", 1.0),     # hook: final look first
            ("c04", 0.0, 4, 0.33, 0.40, "flash", 1.0),     # SEBELUM: long top clipped up
            ("c04", 6.6, 2, 0.30, 0.40, "shake", 1.0),
            ("c04", 10.0, 2, 0.30, 0.40, "shake", 1.0),
            ("c06", 1.0, 4, 0.35, 0.42, "punch", 1.5),     # FADE: sides and back
            ("c08", 2.6, 2, 0.35, 0.42, "shake", 1.5),
            ("c08", 9.5, 2, 0.35, 0.42, "shake", 1.5),
            ("c10", 0.5, 4, 0.40, 0.47, "flash", 1.0),     # top cut
            ("c09", 6.0, 2, 0.40, 0.47, "shake", 1.0),
            ("c09", 12.0, 2, 0.40, 0.47, "shake", 1.0),
            ("c01", 0.5, 4, 0.30, 0.52, "punch", 1.5),     # GAYAKAN: barber styles the top
            ("c07", 4.5, 2, 0.62, 0.60, "shake", 1.5),
            ("c01", 15.0, 2, 0.30, 0.52, "shake", 1.5),
            ("c07", 13.6, 2, 0.62, 0.60, "shake", 1.5),
            ("c03", 0.0, 4, 0.42, 0.49, "reveal", 1.0),    # HASIL AKHIR
            ("c02", 4.4, 2, 0.42, 0.49, "shake", 1.0),
            ("c02", 17.7, 2, 0.42, 0.49, "shake", 1.0),
            ("c05", 9.7, 4, 0.40, 0.47, "flash", 1.0),
            ("c05", 13.0, 4, 0.40, 0.47, "drift", 1.0),    # last shot: outro wipes over it
        ],
        # chips: (first shot, last shot, chip, title)
        labels=[(0, 0, "TRANSFORMASI", "TENGOK HASIL DIA"), (1, 3, "SEBELUM", ""), (4, 6, "FADE", ""),
                (7, 9, "POTONG", ""), (10, 13, "GAYAKAN", ""), (14, 17, "HASIL AKHIR", "")],
    ),
}


def plan(edit):
    t, shots = 0.0, []
    beat = 60 / edit["bpm"] if "bpm" in edit else BEAT
    for i, (c, ms, beats, fy, lfy, tr, sp) in enumerate(edit["shots"]):
        d = beats * beat
        shots.append(dict(i=i, clip=c, ms=ms, dur=round(d, 2), start=round(t, 2), fy=fy, lfy=lfy, tr=tr, sp=sp))
        t += d
    outro = round(t - 0.4, 2)  # last shot runs 0.4 s past the outro start
    return shots, outro


def cut(shots, proj, footage):
    os.makedirs(f"{proj}/assets/video", exist_ok=True)
    for s in shots:
        src = f"{footage}/{s['clip']}.mp4"
        need = s["dur"] * s["sp"] + 0.3
        ms = min(s["ms"], max(0.0, dur(src) - need))
        vf = f"setpts=PTS/{s['sp']}," if s["sp"] != 1 else ""
        sh("ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f2(ms), "-t", f2(need), "-i", src, "-an",
           "-vf", vf + "fps=30,format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-g", "15",
           "-movflags", "+faststart", f"{proj}/assets/video/s{s['i']:02d}.mp4")


def html(edit, shots, outro, land):
    W, H = (1920, 1080) if land else (1080, 1920)
    shotH = 3413 if land else 1920
    total = round(outro + 4.2, 2)
    vids, js, sfx, groups = [], [], [], []
    for s in shots:
        st, d, n = s["start"], s["dur"], f"s{s['i']:02d}"
        fy = s["lfy"] if land else s["fy"]
        if land:
            top = int(max(H - shotH, min(0, 540 - fy * shotH)))
            style = f'style="top:{top}px;transform-origin:50% {int(fy*shotH)}px"'
        else:
            style = f'style="transform-origin:50% {int(fy*100)}%"'
        vids.append(f'<video id="v-{n}" class="clip shot" {style} src="assets/video/{n}.mp4" playsinline muted '
                    f'data-start="{f2(st)}" data-duration="{f2(d)}" data-media-start="0" data-track-index="0"></video>')
        tr, v = s["tr"], f"#v-{n}"
        if tr == "punch":
            js.append(f'tl.fromTo("{v}",{{scale:1.35}},{{scale:1.06,duration:0.3,ease:"power4.out"}},{f2(st)});')
            js.append(f'tl.to("{v}",{{scale:1.0,duration:{f2(d-0.3)},ease:"none"}},{f2(st+0.3)});')
            sfx.append(("impact-bass-2.mp3", st, 0.69, 0.5, 1.9))
        elif tr == "reveal":
            js.append(f'tl.fromTo("{v}",{{scale:1.45}},{{scale:1.05,duration:0.45,ease:"power4.out"}},{f2(st)});')
            js.append(f'tl.to("{v}",{{scale:1.0,duration:{f2(d-0.45)},ease:"none"}},{f2(st+0.45)});')
            js.append(f'tl.fromTo("#flash",{{opacity:1}},{{opacity:0,duration:0.35,ease:"power2.out",immediateRender:false}},{f2(st)});')
            sfx += [("riser.mp3", st - 2.4, 2.4, 0.5, 0.6), ("impact-bass-1.mp3", st, 2.1, 0.8, 0), ("sparkle.mp3", st + 0.6, 1.8, 0.5, 0)]
        elif tr == "flash":
            js.append(f'tl.fromTo("#flash",{{opacity:0.9}},{{opacity:0,duration:0.22,ease:"power2.out",immediateRender:false}},{f2(st)});')
            js.append(f'tl.fromTo("{v}",{{scale:1.12}},{{scale:1.0,duration:{f2(d)},ease:"sine.out"}},{f2(st)});')
            sfx.append(("whoosh-cinematic.mp3", st - 0.15, 1.0, 0.55, 1.8))
        elif tr == "shake":
            dx = 140 if s["i"] % 2 else -140
            js.append(f'tl.fromTo("{v}",{{x:{dx},rotation:{2.5 if dx > 0 else -2.5},scale:1.15}},'
                      f'{{x:0,rotation:0,scale:1.06,duration:0.22,ease:"power3.out"}},{f2(st)});')
            js.append(f'tl.to("{v}",{{scale:1.0,duration:{f2(d-0.22)},ease:"none"}},{f2(st+0.22)});')
            sfx.append(("whoosh-short.mp3", st - 0.08, 0.4, 0.7, 0))
        else:
            js.append(f'tl.fromTo("{v}",{{scale:1.0}},{{scale:1.1,duration:{f2(d)},ease:"sine.inOut"}},{f2(st)});')
    for k, (a, b, chip, title) in enumerate(edit["labels"]):
        st, en = shots[a]["start"], shots[b]["start"] + shots[b]["dur"]
        if land:
            cs, ts, x, y = fit(chip, 900, 120), fit(title, 1000, 96), 110, 300
        else:
            wide = 840 if k == 0 else 760
            cs, ts, x, y = fit(chip, wide, 124), fit(title, wide, 100), 130, 300
        band = "band-l" if land else "band-p"
        inner = f'<div class="band {band}"></div><div id="c{k}" class="chip" style="left:{x}px;top:{y}px;font-size:{cs}px">{escape(chip)}</div>'
        if title:
            inner += f'<div id="t{k}" class="title" style="left:{x}px;top:{y+cs+44}px;font-size:{ts}px">{escape(title)}</div>'
        groups.append(f'<div id="g{k}" class="grp">{inner}</div>')
        js.append(f'tl.set("#g{k}",{{opacity:1}},{f2(st)});tl.set("#g{k}",{{opacity:0}},{f2(en)});')
        if k == 0:  # frame 0 is the thumbnail: readable at once
            js.append(f'tl.fromTo("#c{k}",{{scale:1.15}},{{scale:1,duration:0.25,ease:"power4.out"}},0);')
            js.append(f'tl.fromTo("#t{k}",{{x:-40}},{{x:0,duration:0.25,ease:"power4.out"}},0);')
        else:
            js.append(f'tl.fromTo("#c{k}",{{scale:0.4,opacity:0}},{{scale:1,opacity:1,duration:0.25,ease:"back.out(2.4)"}},{f2(st+0.05)});')
            sfx.append(("pop.mp3", st + 0.05, 0.7, 1.2, 0))
    sfx.sort(key=lambda x: x[1])
    lane_end, sfx_html = {2: -1, 3: -1, 5: -1}, []
    for n, (f, at, d, vol, ms) in enumerate(sfx):
        at = max(0.0, at)
        lane = next((l for l in (2, 3, 5) if lane_end[l] <= at), 6)
        lane_end[lane] = at + d
        extra = f' data-media-start="{f2(ms)}"' if ms else ""
        sfx_html.append(f'<audio id="sfx-{n}" class="clip" src="assets/sfx/{f}" data-start="{f2(at)}" data-duration="{f2(d)}"{extra} '
                        f'data-volume="{f2(vol)}" data-track-index="{lane}"></audio>')
    music = edit["music"]
    band_css = (".band-l{left:0;top:0;width:1200px;height:1080px;background:linear-gradient(90deg,rgba(9,25,54,.7) 0%,rgba(9,25,54,.35) 50%,rgba(9,25,54,0) 100%)}"
                if land else
                ".band-p{left:0;top:0;width:1080px;height:900px;background:linear-gradient(180deg,rgba(9,25,54,.62) 0%,rgba(9,25,54,.3) 50%,rgba(9,25,54,0) 100%)}")
    nl = "\n      "
    return f"""<!doctype html>
<html lang="ms" data-resolution="{'landscape' if land else 'portrait'}">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <script src="assets/vendor/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: {W}px; height: {H}px; overflow: hidden; background: {NAVY}; }}
      #root {{ position: relative; width: 100%; height: 100%; font-family: "Montserrat", sans-serif; overflow: hidden; }}
      .shot {{ position: absolute; left: 0; top: 0; width: {W}px; height: {shotH}px; object-fit: cover; z-index: 1; }}
      #flash {{ position: absolute; inset: 0; background: #ffffff; opacity: 0; z-index: 8; }}
      .grp {{ position: absolute; inset: 0; z-index: 10; opacity: 0; }}
      .band {{ position: absolute; }}
      {band_css}
      .chip {{ position: absolute; padding: 6px 30px 14px; background: {YEL}; color: {NAVY}; font-weight: 900; line-height: 1;
        letter-spacing: -0.01em; transform-origin: 0% 50%; white-space: nowrap; }}
      .title {{ position: absolute; color: {CREAM}; font-weight: 900; line-height: 1; letter-spacing: -0.01em; white-space: nowrap;
        text-shadow: 0 6px 24px rgba(9,25,54,0.7); }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{f2(total)}" data-width="{W}" data-height="{H}">
      <!-- FOOTAGE: one client, one barber (Google Drive "HAIRCUT 30-11-2026"), cut on the beat -->
      {nl.join(vids)}
      <div id="flash"></div>
      <!-- LABELS -->
      {nl.join(groups)}
      <div id="elas-outro" data-composition-id="elas-outro" data-composition-src="compositions/{'elas-outro-16x9.html' if land else 'elas-outro.html'}"
        data-start="{f2(outro)}" data-duration="4.2" data-track-index="1" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index: 20"></div>
      <!-- SFX -->
      {nl.join(sfx_html)}
      <!-- MUSIC: brand/music/{music}.mp3 looped; no voiceover, music leads, fade-out under the outro -->
      <audio id="music-bed" class="clip" src="assets/music/{music}-60s.mp3" data-start="0" data-duration="{f2(total)}" data-media-start="{f2(edit.get('offset', 0))}" data-volume="0.8" data-fade-out="1.6" data-track-index="9"></audio>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      tl.set("#flash", {{ opacity: 0 }}, 0);
      {nl.join(js)}
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
""", total


def main():
    name = sys.argv[1]
    footage = sys.argv[sys.argv.index("--footage") + 1]
    edit = EDITS[name]
    proj, land = f"{ROOT}/{name}", f"{ROOT}/{name}/landscape"
    for p, n in ((proj, name), (land, name + "-16x9")):
        for sub in ("assets/video", "assets/vo", "assets/img/cmp"):
            shutil.rmtree(f"{p}/{sub}", ignore_errors=True)
        for f in ("scenes.json", "SCRIPT.md"):
            if os.path.exists(f"{p}/{f}"):
                os.remove(f"{p}/{f}")
        scaffold(p, n)
    music = f"{proj}/assets/music/{edit['music']}-60s.mp3"
    sh("ffmpeg", "-nostdin", "-v", "error", "-y", "-stream_loop", "2", "-i", f"{ROOT}/brand/music/{edit['music']}.mp3",
       "-t", "60", "-c:a", "libmp3lame", "-b:a", "192k", music)
    shutil.copy(music, f"{land}/assets/music/")
    shots, outro = plan(edit)
    cut(shots, proj, footage)
    shutil.rmtree(f"{land}/assets/video", ignore_errors=True)
    shutil.copytree(f"{proj}/assets/video", f"{land}/assets/video", copy_function=os.link)
    h, total = html(edit, shots, outro, False)
    open(f"{proj}/index.html", "w").write(h)
    open(f"{land}/index.html", "w").write(html(edit, shots, outro, True)[0])
    rows = "\n".join(f"| {s['start']:.1f}–{s['start']+s['dur']:.1f} | {s['clip']} @{s['ms']}s | {s['tr']} | {s['sp']}× |" for s in shots)
    open(f"{proj}/SHOTS.md", "w").write(
        f"# {edit['title']} ({total:.1f} s)\n\nEdit muzik tanpa suara: {edit['music']} ({edit.get('bpm', 100)} BPM, potong ikut rentak). "
        f"Satu pelanggan, satu barber. Logo outro bermula pada {outro:.2f} s.\n\n| Masa | Klip | Transisi | Laju |\n|---|---|---|---|\n{rows}\n\n"
        "Dijana oleh `brand/tools/music_edit.py`.\n")
    print(f"{name}: {total:.2f}s, outro at {outro}")


if __name__ == "__main__":
    main()
