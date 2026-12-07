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
    # Cinematic style after the owner's reference reels (Drive "reference"), Elas colours as accents only: clear grade, B&W/colour
    # flicker title card, RGB-glitch and sepia flash frames on cuts, 60 fps slow-mo on the result, 3x3 result grid.
    "haircut-3011": dict(
        title="Transformasi: panjang ke fade bertekstur (cinematic)", music="elas-hiphop-90", bpm=90, offset=0.028,
        # Clear grade with cool blue shadows (owner: keep the blue, no gold, thin vignette)
        grade="eq=contrast=1.1:saturation=1.0,colorbalance=rs=-0.05:gs=-0.01:bs=0.1:rm=-0.02:bm=0.04,unsharp=5:5:0.5",
        credit=(9, 12, "BARBER", "YOIEY"),  # lower third while the barber is on screen (owner-supplied name)
        titlecard=("ELA'S", "BARBERSHOP", "TRANSFORMASI"),
        grid=[("c02", 4.0, 0.42), ("c03", 2.0, 0.42), ("c05", 3.0, 0.40), ("c03", 7.0, 0.42), ("c05", 10.0, 0.40),
              ("c02", 11.0, 0.42), ("c05", 15.0, 0.40), ("c02", 18.0, 0.42), ("c03", 11.0, 0.42)],
        shots=[
            ("c04", 0.0, 4, 0.33, 0.40, "drift", 1.0, "bwpulse"),   # title card over the "before"
            ("c04", 6.6, 2, 0.30, 0.40, "shake", 1.0, "glitch"),
            ("c04", 10.0, 2, 0.30, 0.40, "shake", 1.0, ""),
            ("c06", 1.0, 4, 0.35, 0.42, "punch", 1.5, ""),          # fade on the sides
            ("c08", 2.6, 2, 0.35, 0.42, "shake", 1.5, "glitch"),
            ("c08", 9.5, 2, 0.35, 0.42, "shake", 1.5, ""),
            ("c10", 0.5, 4, 0.40, 0.47, "flash", 1.0, ""),          # top cut
            ("c09", 6.0, 2, 0.40, 0.47, "shake", 1.0, ""),
            ("c09", 12.0, 2, 0.40, 0.47, "shake", 1.0, "glitch"),
            ("c01", 0.5, 4, 0.30, 0.52, "punch", 1.5, ""),          # barber styles the top
            ("c07", 4.5, 2, 0.62, 0.60, "shake", 1.5, ""),
            ("c01", 15.0, 2, 0.30, 0.52, "shake", 1.5, "glitch"),
            ("c07", 13.6, 2, 0.62, 0.60, "shake", 1.5, ""),
            ("c03", 0.0, 4, 0.42, 0.49, "reveal", 1.0, ""),         # result
            ("c05", 9.7, 4, 0.40, 0.47, "drift", 0.5, ""),          # 60 fps slow-mo
            ("c02", 4.4, 2, 0.42, 0.49, "shake", 1.0, ""),
            ("c02", 17.7, 2, 0.42, 0.49, "shake", 1.0, ""),
            ("GRID", 0, 4, 0.5, 0.5, "flash", 1.0, ""),             # 3x3 of the result
            ("c05", 3.0, 4, 0.40, 0.47, "drift", 0.5, ""),          # slow-mo; outro wipes over it
        ],
        labels=[],
    ),
    "haircut-0812": dict(
        title="Transformasi: rambut kerinting ke potongan lurus kemas (hyper)", music="elas-trap-hype-90", bpm=90, offset=2.443,
        source="HAIRCUT 8-12-2026",  # own 64 s trap bed (owner chose it); offset puts its drop (37.11 s) on the reveal
        grade="eq=contrast=1.1:saturation=1.0,colorbalance=rs=-0.05:gs=-0.01:bs=0.1:rm=-0.02:bm=0.04,unsharp=5:5:0.5",
        credit=(9, 28, "BARBER", "WAN"),  # owner-supplied name, while the barber is on screen (c11, c13, c05, c06)
        titlecard=("ELA'S", "BARBERSHOP", "TRANSFORMASI"),
        grid=[("c14", 1.0, 0.45), ("c16", 2.0, 0.42), ("c12", 1.0, 0.42), ("c15", 2.0, 0.42), ("c14", 5.0, 0.45),
              ("c16", 8.0, 0.42), ("c12", 5.0, 0.42), ("c16", 12.0, 0.42), ("c14", 7.0, 0.45)],
        # owner-confirmed order: before = curly (c08-c10) -> Barber Wan: clipper (c11), blow-dry (c13), scissors (c05, c06)
        # -> straight and neat in the cape (c01-c04, c07) -> finished look in uniform, red chair (c12, c14-c16, 60 fps)
        shots=[
            ("c09", 1.0, 4, 0.45, 0.45, "drift", 1.0, "bwpulse"),   # title card over the curly "before"
            ("c08", 0.5, 2, 0.45, 0.45, "shake", 1.0, "glitch"),
            ("c10", 0.5, 1, 0.45, 0.45, "punch", 1.0, ""),
            ("c09", 5.0, 1, 0.45, 0.45, "whipv", 1.0, ""),
            ("c08", 3.0, 1, 0.45, 0.45, "shake", 1.0, ""),
            ("c10", 4.0, 1, 0.45, 0.45, "spin", 1.0, ""),
            ("c09", 8.0, 2, 0.45, 0.45, "flash", 1.0, ""),
            ("c10", 8.0, 1, 0.45, 0.45, "shake", 1.0, "glitch"),
            ("c08", 6.0, 1, 0.45, 0.45, "punch", 1.0, ""),
            ("c11", 0.5, 2, 0.35, 0.48, "punch", 1.5, ""),          # Barber Wan: clipper
            ("c11", 3.5, 1, 0.35, 0.48, "shake", 1.5, "glitch"),
            ("c11", 6.5, 1, 0.35, 0.48, "whipv", 1.5, ""),
            ("c11", 9.5, 1, 0.35, 0.48, "shake", 1.5, ""),
            ("c11", 12.5, 1, 0.35, 0.48, "spin", 1.5, ""),
            ("c11", 15.5, 2, 0.35, 0.48, "flash", 1.5, ""),
            ("c13", 2.0, 2, 0.35, 0.48, "whipv", 1.5, ""),          # blow-dry
            ("c13", 10.0, 1, 0.35, 0.48, "shake", 1.5, "glitch"),
            ("c13", 18.0, 1, 0.35, 0.48, "spin", 1.5, ""),
            ("c13", 26.0, 2, 0.35, 0.48, "punch", 1.5, ""),
            ("c13", 34.0, 1, 0.35, 0.48, "shake", 1.5, ""),
            ("c13", 42.0, 1, 0.35, 0.48, "whipv", 1.5, ""),
            ("c05", 3.0, 1, 0.35, 0.50, "shake", 1.5, "glitch"),   # scissors / finishing
            ("c06", 0.5, 2, 0.35, 0.46, "punch", 1.5, ""),
            ("c05", 7.5, 1, 0.35, 0.50, "spin", 1.5, ""),
            ("c06", 4.0, 1, 0.35, 0.46, "shake", 1.5, ""),
            ("c05", 10.5, 2, 0.35, 0.50, "flash", 1.5, ""),
            ("c06", 8.0, 1, 0.35, 0.46, "whipv", 1.5, "glitch"),
            ("c05", 14.5, 1, 0.35, 0.50, "shake", 1.5, ""),
            ("c06", 12.0, 2, 0.35, 0.46, "punch", 1.5, ""),
            ("c07", 0.5, 1, 0.42, 0.42, "flash", 1.0, ""),          # straight and neat, still in the cape
            ("c02", 1.0, 1, 0.45, 0.45, "shake", 1.0, ""),
            ("c01", 0.5, 2, 0.42, 0.42, "punch", 1.0, ""),
            ("c03", 1.0, 1, 0.48, 0.48, "whipv", 1.0, "glitch"),
            ("c04", 1.0, 1, 0.48, 0.48, "spin", 1.0, ""),
            ("c01", 4.5, 1, 0.42, 0.42, "shake", 1.0, ""),
            ("c02", 4.0, 1, 0.45, 0.45, "shake", 1.0, "glitch"),
            ("c15", 0.5, 2, 0.42, 0.42, "shake", 1.0, "glitch"),    # tease of the finished look
            ("c03", 4.5, 1, 0.48, 0.48, "shake", 1.0, ""),
            ("c14", 0.5, 4, 0.45, 0.45, "reveal", 1.0, ""),         # zoom-slam reveal on the trap drop (34.67 s)
            ("c16", 1.0, 4, 0.42, 0.42, "drift", 0.5, ""),          # 60 fps slow-mo
            ("c12", 1.0, 1, 0.42, 0.42, "shake", 1.0, ""),
            ("c14", 4.0, 1, 0.45, 0.45, "whipv", 1.0, ""),
            ("c16", 6.0, 1, 0.42, 0.42, "shake", 1.0, "glitch"),
            ("c15", 3.0, 1, 0.42, 0.42, "spin", 1.0, ""),
            ("c16", 9.0, 2, 0.42, 0.42, "punch", 1.0, ""),
            ("c14", 6.0, 4, 0.45, 0.45, "drift", 0.5, ""),          # slow-mo
            ("c12", 4.0, 1, 0.42, 0.42, "shake", 1.0, ""),
            ("c16", 13.0, 1, 0.42, 0.42, "shake", 1.0, "glitch"),
            ("c09", 3.0, 1, 0.45, 0.45, "flash", 1.0, ""),          # flash-back to the curly before
            ("c14", 8.0, 1, 0.45, 0.45, "punch", 1.0, ""),          # ...and the finished look
            ("GRID", 0, 4, 0.5, 0.5, "flash", 1.0, ""),      # 3x3 of the finished look
            ("c16", 14.0, 6, 0.42, 0.42, "drift", 0.5, ""),         # slow-mo; outro wipes over it
        ],
        labels=[],
    ),
}


def plan(edit):
    t, shots = 0.0, []
    beat = 60 / edit["bpm"] if "bpm" in edit else BEAT
    for i, sh_ in enumerate(edit["shots"]):
        c, ms, beats, fy, lfy, tr, sp = sh_[:7]
        fx = sh_[7] if len(sh_) > 7 else ""
        d = beats * beat
        shots.append(dict(i=i, clip=c, ms=ms, dur=round(d, 2), start=round(t, 2), fy=fy, lfy=lfy, tr=tr, sp=sp, fx=fx, beat=beat))
        t += d
    outro = round(t - 0.4, 2)  # last shot runs 0.4 s past the outro start
    return shots, outro


FX = {
    # B&W with two colour flickers on the beats, colour from beat 3, fade up from black
    "bwpulse": lambda b: (f"hue=s=0:enable='lt(t,{3*b:.3f})*not(between(t,{b:.3f},{b+0.12:.3f}))*not(between(t,{2*b:.3f},{2*b+0.12:.3f}))',"
                          "fade=t=in:d=0.35:color=0x091936"),
    "glitch": lambda b: "rgbashift=rh=-22:bh=22:gv=6:enable='lt(t,0.13)'",
    # gold duotone flash on the last frames of the shot (logo yellow over navy)
    "sepia": lambda b: f"hue=s=0,colorchannelmixer=rr=1.0:gg=0.73:bb=0.0:bg=0.14:enable='gt(t,{2*b-0.15:.3f})'",
}


def cut(shots, proj, footage, edit, footage60=None):
    os.makedirs(f"{proj}/assets/video", exist_ok=True)
    grade = edit.get("grade", "")
    for s in shots:
        out = f"{proj}/assets/video/s{s['i']:02d}.mp4"
        if s["clip"] == "GRID":
            make_grid(edit, footage, grade, s["dur"] + 0.3, out, f"{proj}/assets/video/s{s['i']:02d}-l.mp4")
            continue
        src = f"{footage}/{s['clip']}.mp4"
        if s["sp"] < 1 and footage60 and os.path.exists(f"{footage60}/{s['clip']}.mp4"):
            src = f"{footage60}/{s['clip']}.mp4"
        need = s["dur"] * s["sp"] + 0.3
        ms = min(s["ms"], max(0.0, dur(src) - need))
        chain = [f"setpts=PTS/{s['sp']}" if s["sp"] != 1 else "", "fps=30", grade, FX[s["fx"]](s["beat"]) if s["fx"] else "", "format=yuv420p"]
        sh("ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f2(ms), "-t", f2(need), "-i", src, "-an",
           "-vf", ",".join(c for c in chain if c), "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-g", "15",
           "-movflags", "+faststart", out)


def make_grid(edit, footage, grade, d, out_p, out_l):
    """3x3 grid of the finished look: portrait 360x640 cells and landscape 640x360 cells, cells pop in one by one."""
    for out, (cw, ch) in ((out_p, (360, 640)), (out_l, (640, 360))):
        ins, fc = [], []
        for k, (c, ms, fy) in enumerate(edit["grid"]):
            ins += ["-ss", f2(ms), "-t", f2(d), "-i", f"{footage}/{c}.mp4"]
            if cw < ch:
                crop = "scale=354:634"
            else:  # 16:9 window from the portrait frame, centred on the hair
                y = int(max(0, min(1920 - 607, fy * 1920 - 300)))
                crop = f"crop=1080:607:0:{y},scale=634:354"
            fc.append(f"[{k}:v]{crop},{grade + ',' if grade else ''}fade=t=in:st={k*0.06:.2f}:d=0.12:color=0x091936,pad={cw}:{ch}:3:3:color=0xFFBA00,setpts=PTS-STARTPTS[g{k}]")
        lay = "|".join(f"{(k%3)*cw}_{(k//3)*ch}" for k in range(9))
        fc.append("".join(f"[g{k}]" for k in range(9)) + f"xstack=inputs=9:layout={lay},fps=30,format=yuv420p[v]")
        sh("ffmpeg", "-nostdin", "-v", "error", "-y", *ins, "-filter_complex", ";".join(fc), "-map", "[v]", "-an", "-t", f2(d),
           "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-g", "15", "-movflags", "+faststart", out)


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
        src = f"{n}-l" if land and s["clip"] == "GRID" else n
        if s["clip"] == "GRID":
            style = 'style="top:0;height:100%"'
        vids.append(f'<video id="v-{n}" class="clip shot" {style} src="assets/video/{src}.mp4" playsinline muted '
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
        elif tr == "whipv":  # vertical whip with motion blur feel
            dy = -220 if s["i"] % 2 else 220
            js.append(f'tl.fromTo("{v}",{{y:{dy},scale:1.18}},{{y:0,scale:1.06,duration:0.2,ease:"power3.out"}},{f2(st)});')
            js.append(f'tl.to("{v}",{{scale:1.0,duration:{f2(d-0.2)},ease:"none"}},{f2(st+0.2)});')
            sfx.append(("whoosh-short.mp3", st - 0.08, 0.4, 0.7, 0))
        elif tr == "spin":  # quick roll-in
            rot = 14 if s["i"] % 2 else -14
            js.append(f'tl.fromTo("{v}",{{rotation:{rot},scale:1.3}},{{rotation:0,scale:1.06,duration:0.24,ease:"back.out(1.6)"}},{f2(st)});')
            js.append(f'tl.to("{v}",{{scale:1.0,duration:{f2(d-0.24)},ease:"none"}},{f2(st+0.24)});')
            sfx.append(("whoosh.mp3", st - 0.1, 0.5, 0.6, 0))
        else:
            js.append(f'tl.fromTo("{v}",{{scale:1.0}},{{scale:1.1,duration:{f2(d)},ease:"sine.inOut"}},{f2(st)});')
    if edit.get("titlecard"):
        big, small, top = edit["titlecard"]
        d0 = shots[0]["dur"]
        bs, ss = (300, 64) if land else (210, 52)
        groups.append(f'<div id="tc" class="grp" style="opacity:1"><div class="tc-band"></div><div class="tc-wrap">'
                      f'<div id="tc-top" class="tc-top">{escape(top)}</div><div id="tc-big" class="tc-big" style="font-size:{bs}px">{escape(big)}</div>'
                      f'<div id="tc-small" class="tc-small" style="font-size:{ss}px">{escape(small)}</div></div></div>')
        b0 = shots[0]["beat"]
        js.append('tl.fromTo("#tc-big",{scale:1.25},{scale:1,duration:0.5,ease:"power4.out"},0);')
        js.append(f'tl.fromTo("#tc-small",{{opacity:0,y:30}},{{opacity:1,y:0,duration:0.3,ease:"power3.out"}},0.1);')
        js.append(f'tl.fromTo("#tc-top",{{opacity:0}},{{opacity:1,duration:0.25}},0.2);')
        js.append(f'tl.to("#tc",{{opacity:0,scale:1.08,duration:0.2,ease:"power2.in"}},{f2(d0-0.2)});')
    if edit.get("credit"):
        a, b, chip, name = edit["credit"]
        st, en = shots[a]["start"], shots[b]["start"] + shots[b]["dur"]
        x, y = (110, 840) if land else (130, 300)
        groups.append(f'<div id="cr" class="grp"><div class="cr" style="left:{x}px;top:{y}px">'
                      f'<span class="cr-chip">{escape(chip)}</span><span id="cr-name" class="cr-name">{escape(name)}</span></div></div>')
        js.append(f'tl.set("#cr",{{opacity:1}},{f2(st)});tl.set("#cr",{{opacity:0}},{f2(en)});')
        js.append(f'tl.fromTo("#cr .cr",{{x:-80,opacity:0}},{{x:0,opacity:1,duration:0.3,ease:"power3.out"}},{f2(st+0.1)});')
        sfx.append(("pop.mp3", st + 0.1, 0.7, 1.0, 0))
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
      #flash {{ position: absolute; inset: 0; background: {YEL}; opacity: 0; z-index: 8; }}
      #vignette {{ position: absolute; inset: 0; z-index: 7; pointer-events: none;
        background: radial-gradient(ellipse at 50% 45%, rgba(9,25,54,0) 75%, rgba(9,25,54,0.12) 90%, rgba(9,25,54,0.25) 100%); }}
      .grp {{ position: absolute; inset: 0; z-index: 10; opacity: 0; }}
      .band {{ position: absolute; }}
      {band_css}
      .chip {{ position: absolute; padding: 6px 30px 14px; background: {YEL}; color: {NAVY}; font-weight: 900; line-height: 1;
        letter-spacing: -0.01em; transform-origin: 0% 50%; white-space: nowrap; }}
      .tc-band {{ position: absolute; left: 0; right: 0; top: {'230px' if land else '560px'}; height: {'620px' if land else '760px'};
        background: linear-gradient(180deg, rgba(9,25,54,0) 0%, rgba(9,25,54,0.6) 30%, rgba(9,25,54,0.6) 70%, rgba(9,25,54,0) 100%); }}
      .cr {{ position: absolute; display: flex; align-items: stretch; font-weight: 900; line-height: 1; white-space: nowrap;
        box-shadow: 0 10px 30px rgba(9,25,54,0.45); }}
      .cr-chip {{ background: {YEL}; color: {NAVY}; font-size: {44 if land else 46}px; padding: 14px 22px 16px; letter-spacing: 0.08em; }}
      .cr-name {{ background: {NAVY}; color: {CREAM}; font-size: {44 if land else 46}px; padding: 14px 26px 16px; letter-spacing: 0.04em; }}
      .tc-wrap {{ position: absolute; left: 0; right: {'0' if land else '130px'}; top: {'330px' if land else '700px'}; text-align: center; }}
      .tc-top {{ color: {CREAM}; font-weight: 800; font-size: {44 if land else 40}px; letter-spacing: 0.45em; margin-bottom: 18px; padding-left: 0.45em; }}
      .tc-big {{ color: {CREAM}; font-weight: 900; line-height: 0.95; text-shadow: 0 10px 40px rgba(0,0,0,0.55); }}
      .tc-small {{ color: {YEL}; font-weight: 800; letter-spacing: 0.32em; margin-top: 14px; padding-left: 0.32em; text-shadow: 0 6px 24px rgba(0,0,0,0.6); }}
      .title {{ position: absolute; color: {CREAM}; font-weight: 900; line-height: 1; letter-spacing: -0.01em; white-space: nowrap;
        text-shadow: 0 6px 24px rgba(9,25,54,0.7); }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{f2(total)}" data-width="{W}" data-height="{H}">
      <!-- FOOTAGE: one client, one barber (Google Drive "{edit.get('source', 'HAIRCUT 30-11-2026')}"), cut on the beat -->
      {nl.join(vids)}
      <div id="vignette"></div>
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
    src = f"{ROOT}/brand/music/{edit['music']}.mp3"
    if edit.get("loop"):  # repeat the groove section [a, b) on the bar line instead of looping the whole (non-loop) track
        a, b = edit["loop"]
        fc = (f"[0:a]atrim=0:{b},asetpts=PTS-STARTPTS[x];[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS[y];"
              f"[0:a]atrim={a},asetpts=PTS-STARTPTS[z];[x][y]acrossfade=d=0.02:c1=tri:c2=tri[xy];[xy][z]acrossfade=d=0.02:c1=tri:c2=tri[m]")
        sh("ffmpeg", "-nostdin", "-v", "error", "-y", "-i", src, "-filter_complex", fc, "-map", "[m]", "-t", "66",
           "-c:a", "libmp3lame", "-b:a", "192k", music)
    else:
        sh("ffmpeg", "-nostdin", "-v", "error", "-y", "-stream_loop", "2", "-i", src,
           "-t", "66", "-c:a", "libmp3lame", "-b:a", "192k", music)
    shutil.copy(music, f"{land}/assets/music/")
    shots, outro = plan(edit)
    footage60 = sys.argv[sys.argv.index("--footage60") + 1] if "--footage60" in sys.argv else None
    cut(shots, proj, footage, edit, footage60)
    shutil.rmtree(f"{land}/assets/video", ignore_errors=True)
    shutil.copytree(f"{proj}/assets/video", f"{land}/assets/video", copy_function=os.link)
    h, total = html(edit, shots, outro, False)
    open(f"{proj}/index.html", "w").write(h)
    open(f"{land}/index.html", "w").write(html(edit, shots, outro, True)[0])
    rows = "\n".join(f"| {s['start']:.1f}–{s['start']+s['dur']:.1f} | {s['clip']} @{s['ms']}s | {s['tr']} {s['fx']} | {s['sp']}× |" for s in shots)
    open(f"{proj}/SHOTS.md", "w").write(
        f"# {edit['title']} ({total:.1f} s)\n\nEdit muzik tanpa suara: {edit['music']} ({edit.get('bpm', 100)} BPM, potong ikut rentak). "
        f"Satu pelanggan, satu barber. Logo outro bermula pada {outro:.2f} s.\n\n| Masa | Klip | Transisi | Laju |\n|---|---|---|---|\n{rows}\n\n"
        "Dijana oleh `brand/tools/music_edit.py`.\n")
    print(f"{name}: {total:.2f}s, outro at {outro}")


if __name__ == "__main__":
    main()
