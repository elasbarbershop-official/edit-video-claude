#!/usr/bin/env python3
"""Real-footage transformation reel generator (portrait 1080x1920 + full-screen landscape 1920x1080).

usage: python3 brand/tools/footage_reel.py <reel-name> [--footage DIR]
  Reels are defined in REELS below. Footage DIR holds the source clips (cNN.mp4) already scaled to
  1080x1920 / 30 fps. Output: <reel-name>/ (portrait HyperFrames project) and <reel-name>/landscape/.

House style follows vijay-transformasi: navy gradient band, yellow chip + off-white title (Montserrat 900),
cream plate, slow punch-ins, whoosh/pop SFX, Brian VO, lofi music bed, locked Elas outro on the word "Elas".
"""
import hashlib, json, os, re, shutil, subprocess, sys, urllib.request
from html import escape

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
VOICE = "nPczCjzI2devNBz1zQrb"  # ElevenLabs Brian
NAVY, YEL, CREAM = "#091936", "#ffba00", "#faf8f2"

# scene: id, clip, ms (media start), fy/fx (focus of the hair, 0-1), chip/title/plate text, vo, min (s), kind
REELS = {
    "haircut-3011": dict(
        title="2 Pelanggan, 2 Gaya", scenes=[
            dict(id="hook", clip="c09", ms=6.0, fy=0.40, chip="2 PELANGGAN", title="2 GAYA BARU", plate="Tengok sampai habis",
                 vo="Dua pelanggan, dua gaya baru. Tengok sampai habis!", min=3.0, kind="hook"),
            dict(id="b-sebelum", clip="c04", ms=0.0, fy=0.33, chip="PELANGGAN 1", title="RAMBUT PANJANG", plate="Atas disepit dulu",
                 vo="Pelanggan pertama datang dengan rambut atas yang panjang, jadi kami sepit dulu.", min=4.0),
            dict(id="b-proses1", clip="c06", ms=1.0, fy=0.35, chip="PROSES", title="FADE DULU", plate="Tepi & belakang",
                 vo="Tepi dan belakang dipotong fade dulu,", min=2.5),
            dict(id="b-proses2", clip="c08", ms=2.6, fy=0.35, chip="PROSES", title="BENTUKKAN", plate="Bahagian atas",
                 vo="baru bentukkan bahagian atas.", min=2.5),
            dict(id="b-hasil", clip="c09", ms=9.0, fy=0.40, chip="HASIL", title="AKHIR", plate="Fringe kemas, tepi licin",
                 vo='Hasilnya? <break time="0.5s" /> Fringe kemas, tepi licin.', min=4.5, kind="reveal"),
            dict(id="b-belakang", clip="c10", ms=8.0, fy=0.42, chip="BELAKANG", title="PUN KEMAS", plate="",
                 vo="Dari belakang pun kemas.", min=2.5),
            dict(id="banding", kind="compare", before=("c08", 5.2, 0.35), after=("c09", 6.0, 0.40),
                 vo="Tengok bezanya!", min=2.8),
            dict(id="a-proses1", clip="c01", ms=0.5, fy=0.30, lfy=0.52, chip="PELANGGAN 2", title="GAYAKAN", plate="Atas bertekstur",
                 vo="Pelanggan kedua pula, barber kami gayakan bahagian atas supaya nampak bertekstur.", min=4.0),
            dict(id="a-proses2", clip="c07", ms=4.5, fy=0.62, lfy=0.6, chip="PROSES", title="BENTUKKAN", plate="Sampai seimbang",
                 vo="Setiap bahagian dibentuk sampai nampak seimbang.", min=3.0),
            dict(id="a-hasil", clip="c03", ms=0.0, fy=0.42, chip="HASIL", title="AKHIR", plate="Fade licin + tekstur",
                 vo='Hasilnya? <break time="0.5s" /> Fade licin, atas penuh tekstur.', min=4.5, kind="reveal"),
            dict(id="a-sisi", clip="c02", ms=12.5, fy=0.42, chip="SISI", title="PUN KEMAS", plate="",
                 vo="Kemas dari setiap sudut.", min=2.5),
            dict(id="cta", clip="c05", ms=9.0, fy=0.40, chip="GAYA 1", title="ATAU GAYA 2?", plate="Komen di bawah",
                 vo="Gaya mana pilihan anda, satu atau dua? Komen di bawah, dan tempah di Elas Barbershop sekarang!", min=3.0, kind="cta"),
        ]),
    "fade-tekstur": dict(
        title="Fade + Tekstur", scenes=[
            dict(id="hook", clip="c05", ms=3.0, fy=0.40, chip="FADE", title="+ TEKSTUR", plate="Kemas dari tepi",
                 vo="Nak rambut bertekstur, dengan fade yang kemas macam ni?", min=3.0, kind="hook"),
            dict(id="proses1", clip="c01", ms=0.5, fy=0.30, lfy=0.52, chip="PROSES", title="GAYAKAN", plate="Atas bertekstur",
                 vo="Lepas potong, barber kami gayakan bahagian atas supaya nampak bertekstur.", min=4.0),
            dict(id="proses2", clip="c07", ms=4.5, fy=0.62, lfy=0.6, chip="PROSES", title="BENTUKKAN", plate="Sampai seimbang",
                 vo="Setiap bahagian dibentuk dengan teliti, sampai nampak seimbang.", min=3.5),
            dict(id="hasil", clip="c03", ms=0.0, fy=0.42, chip="HASIL", title="AKHIR", plate="Fade licin + tekstur",
                 vo='Dan ini hasilnya! <break time="0.5s" /> Tepi fade yang licin, atas penuh tekstur.', min=5.0, kind="reveal"),
            dict(id="sisi", clip="c02", ms=12.5, fy=0.42, chip="SISI", title="PUN KEMAS", plate="",
                 vo="Dari sisi pun nampak kemas dan bergaya.", min=3.0),
            dict(id="cta", clip="c05", ms=12.0, fy=0.40, chip="NAK GAYA", title="MACAM NI?", plate="Tempah sekarang",
                 vo="Nak gaya macam ni? Tempah di Elas Barbershop sekarang!", min=3.0, kind="cta"),
        ]),
    "fringe-kemas": dict(
        title="Panjang jadi Kemas", scenes=[
            dict(id="hook", clip="c09", ms=6.0, fy=0.40, chip="DARI PANJANG", title="JADI KEMAS", plate="Fringe + fade",
                 vo="Rambut panjang, nak tukar gaya yang lebih kemas?", min=3.0, kind="hook"),
            dict(id="sebelum", clip="c04", ms=0.0, fy=0.33, chip="SEBELUM", title="RAMBUT PANJANG", plate="Atas disepit dulu",
                 vo="Ini rambut pelanggan kami sebelum potong. Bahagian atas panjang, jadi kami sepit dulu.", min=4.0),
            dict(id="proses", clip="c08", ms=2.6, fy=0.35, chip="PROSES", title="FADE DULU", plate="Tepi & belakang",
                 vo="Tepi dan belakang dipotong fade dulu, baru bentukkan bahagian atas.", min=4.0),
            dict(id="hasil", clip="c09", ms=9.0, fy=0.40, chip="HASIL", title="AKHIR", plate="Fringe kemas, tepi licin",
                 vo='Dan ini hasilnya! <break time="0.5s" /> Fringe kemas, tepi licin.', min=5.0, kind="reveal"),
            dict(id="belakang", clip="c10", ms=8.0, fy=0.42, chip="BELAKANG", title="PUN KEMAS", plate="",
                 vo="Dari tepi dan belakang pun nampak kemas.", min=3.0),
            dict(id="banding", kind="compare", before=("c08", 5.2, 0.35), after=("c09", 6.0, 0.40),
                 vo="Tengok bezanya, sebelum dan selepas!", min=3.2),
            dict(id="cta", clip="c10", ms=0.5, fy=0.42, chip="NAK TUKAR", title="GAYA?", plate="Tempah sekarang",
                 vo="Nak tukar gaya? Tempah di Elas Barbershop sekarang!", min=3.0, kind="cta"),
        ]),
}


def sh(*a):
    subprocess.run(a, check=True)


def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]))


def f2(x):
    return f"{x:.2f}".rstrip("0").rstrip(".") if abs(x) > 1e-9 else "0"


_whisper = None


def make_vo(vodir, i, text):
    out = f"{vodir}/vo{i}"
    h = hashlib.sha1(text.encode()).hexdigest()[:12]
    meta = f"{out}.json"
    if os.path.exists(meta) and json.load(open(meta)).get("hash") == h and os.path.exists(out + ".wav"):
        return json.load(open(meta))
    body = json.dumps({"text": text, "model_id": "eleven_multilingual_v2",
                       "voice_settings": {"stability": 0.5, "similarity_boost": 0.8, "style": 0.3, "use_speaker_boost": True}}).encode()
    req = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE}?output_format=mp3_44100_128", data=body,
                                 headers={"xi-api-key": "proxy-injected", "Content-Type": "application/json"})
    try:
        data = urllib.request.urlopen(req, timeout=180).read()
    except urllib.error.HTTPError as e:
        raise SystemExit(f"ElevenLabs error {e.code}: {e.read()[:300]!r}")
    open(out + ".mp3", "wb").write(data)
    sh("ffmpeg", "-nostdin", "-v", "error", "-y", "-i", out + ".mp3", "-af",
       "silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse",
       "-ar", "48000", "-ac", "1", out + ".wav")
    os.remove(out + ".mp3")
    global _whisper
    if _whisper is None:
        import whisper
        _whisper = whisper.load_model("small")
    r = _whisper.transcribe(out + ".wav", language="ms", word_timestamps=True)
    words = [(w["word"].strip(), round(w["start"], 2)) for s in r["segments"] for w in s["words"]]
    m = dict(hash=h, text=text, dur=round(dur(out + ".wav"), 3), words=words)
    json.dump(m, open(meta, "w"), ensure_ascii=False, indent=1)
    return m


def cue(vo, token):
    t = re.sub(r"[^a-z]", "", token.lower())
    for w, s in vo["words"]:
        nw = re.sub(r"[^a-z]", "", w.lower())
        if nw and (nw.startswith(t[:3]) or "ela" in nw):
            return s
    return vo["dur"] * 0.45


def fit(text, width, mx):
    return int(min(mx, width / (0.8 * max(len(text), 1))))


# ---------------------------------------------------------------- layout
def plan(reel, proj, footage):
    vodir = f"{proj}/assets/vo"
    os.makedirs(vodir, exist_ok=True)
    t, out = 0.0, []
    for i, s in enumerate(reel["scenes"], 1):
        vo = make_vo(vodir, i, s["vo"])
        vs = t + (0.15 if i == 1 else 0.3)
        d = max(s["min"], (vs - t) + vo["dur"] + 0.45)
        sc = dict(s, start=round(t, 2), vo_i=i, vo_start=round(vs, 2), vo_dur=vo["dur"])
        if s.get("kind") == "cta":
            outro = round(vs + cue(vo, "Elas"), 2)
            d = max(outro + 0.4 - t, s["min"])
            sc["outro"] = outro
        sc["dur"] = round(d, 2)
        out.append(sc)
        t += sc["dur"]
    return out


def cut_clips(scenes, proj, footage):
    os.makedirs(f"{proj}/assets/video", exist_ok=True)
    os.makedirs(f"{proj}/assets/img", exist_ok=True)
    for s in scenes:
        if s.get("kind") == "compare":
            for side in ("before", "after"):
                c, at, _ = s[side]
                sh("ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", str(at), "-i", f"{footage}/{c}.mp4", "-frames:v", "1",
                   "-q:v", "2", f"{proj}/assets/img/{s['id']}-{side}.jpg")
            continue
        src = f"{footage}/{s['clip']}.mp4"
        need = s["dur"] + 0.6
        ms = min(s["ms"], max(0.0, dur(src) - need))
        s["ms"] = ms
        sh("ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f2(ms), "-i", src, "-t", f2(need), "-c:v", "libx264", "-preset", "medium",
           "-crf", "20", "-g", "15", "-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-movflags", "+faststart",
           f"{proj}/assets/video/{s['id']}.mp4")


def build_html(scenes, land):
    W, H = (1920, 1080) if land else (1080, 1920)
    total = round(scenes[-1]["outro"] + 4.2, 2)
    outro_t = scenes[-1]["outro"]
    vids, graphics, sfx, vo, js, css = [], [], [], [], [], []
    shotH = 3413 if land else 1920
    for k, s in enumerate(scenes):
        st, d, sid = s["start"], s["dur"], s["id"]
        last = k == len(scenes) - 1
        if s.get("kind") == "compare":
            if land:
                boxes = [("before", 0, 0, 960, 1080), ("after", 960, 0, 960, 1080)]
            else:
                boxes = [("before", 0, 0, 1080, 960), ("after", 0, 960, 1080, 960)]
            parts = []
            for side, x, y, w, h in boxes:
                fy = s[side][2]
                lab = "SEBELUM" if side == "before" else "SELEPAS"
                bg = CREAM if side == "before" else YEL
                lx, ly = (x + 60, 120) if land else (130, 300 if side == "before" else y + 60)
                parts.append(f'<img id="cmp-{side}" class="cmp-img" src="assets/img/{sid}-{side}.jpg" '
                             f'style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;object-position:50% {int(fy*100)}%" />'
                             f'<div id="cmp-lab-{side}" class="cmp-lab" style="left:{lx}px;top:{ly}px;background:{bg}">{lab}</div>')
            line = ('<div id="cmp-line" style="position:absolute;left:956px;top:0;width:8px;height:1080px;background:#ffba00"></div>' if land else
                    '<div id="cmp-line" style="position:absolute;left:0;top:956px;width:1080px;height:8px;background:#ffba00"></div>')
            graphics.append(f'<div id="g-{sid}" class="grp" style="z-index:5;background:{NAVY}">{"".join(parts)}{line}</div>')
            js.append(f'tl.set("#g-{sid}",{{opacity:1}},{f2(st)});' + ("" if last else f'tl.set("#g-{sid}",{{opacity:0}},{f2(st+d)});'))
            js.append(f'tl.fromTo("#cmp-before",{{x:{-200 if land else 0},y:{0 if land else -200},opacity:0}},{{x:0,y:0,opacity:1,duration:0.35,ease:"power3.out"}},{f2(st)});')
            js.append(f'tl.fromTo("#cmp-after",{{x:{200 if land else 0},y:{0 if land else 200},opacity:0}},{{x:0,y:0,opacity:1,duration:0.35,ease:"power3.out"}},{f2(st+0.5)});')
            js.append(f'tl.fromTo(".cmp-lab",{{scale:0.6,opacity:0}},{{scale:1,opacity:1,duration:0.25,ease:"back.out(2.2)",stagger:0.5}},{f2(st+0.2)});')
            sfx.append(("whoosh.mp3", st - 0.13, 0.57, 1.0, 0))
            sfx.append(("whoosh.mp3", st + 0.4, 0.57, 0.9, 0))
            sfx.append(("pop.mp3", st + 0.25, 0.7, 1.5, 0))
            sfx.append(("pop.mp3", st + 0.75, 0.7, 1.5, 0))
        else:
            vd = d + (0 if not last else 0)
            fy = s.get("lfy", s["fy"] + 0.07) if land else s["fy"]  # landscape: frame hair + face
            if land:
                top = int(max(H - shotH, min(0, 540 - fy * shotH)))
                style = f'style="top:{top}px;transform-origin:50% {int(fy*shotH)}px"'
            else:
                style = f'style="transform-origin:50% {int(fy*100)}%"'
            fade = ' data-fade-in="0.12"' if k else ""
            vids.append(f'<video id="v-{sid}" class="clip shot" {style} src="assets/video/{sid}.mp4" playsinline data-has-audio="true" '
                        f'data-start="{f2(st)}" data-duration="{f2(vd)}" data-media-start="0" data-volume="0.08"{fade} data-track-index="0"></video>')
            kind = s.get("kind")
            if kind == "reveal":
                js.append(f'tl.fromTo("#v-{sid}",{{scale:1.3}},{{scale:1.0,duration:0.5,ease:"power4.out"}},{f2(st)});')
                js.append(f'tl.fromTo("#v-{sid}",{{scale:1.0}},{{scale:1.08,duration:{f2(d-0.5)},ease:"sine.inOut",immediateRender:false}},{f2(st+0.5)});')
            else:
                z0, z1 = (1.18, 1.06) if kind == "hook" else ((1.0, 1.1) if k % 2 else (1.12, 1.0))
                js.append(f'tl.fromTo("#v-{sid}",{{scale:{z0}}},{{scale:{z1},duration:{f2(d)},ease:"sine.out"}},{f2(st)});')
            # overlay text
            if land:
                cs, ts, ps = fit(s["chip"], 900, 120), fit(s["title"], 1000, 104), 50
                pos = dict(chip=(110, 300), title=(110, 300 + cs + 40), plate=(110, 300 + cs + ts + 110))
                band = '<div class="band band-l"></div>'
            else:
                cs, ts, ps = fit(s["chip"], 760, 124), fit(s["title"], 800, 108), 54
                pos = dict(chip=(130, 300), title=(130, 300 + cs + 44), plate=(130, 300 + cs + ts + 110))
                band = '<div class="band band-p"></div>'
            g = [band, f'<div id="c-{sid}" class="chip" style="left:{pos["chip"][0]}px;top:{pos["chip"][1]}px;font-size:{cs}px">{escape(s["chip"])}</div>',
                 f'<div id="t-{sid}" class="title" style="left:{pos["title"][0]}px;top:{pos["title"][1]}px;font-size:{ts}px">{escape(s["title"])}</div>']
            if s["plate"]:
                g.append(f'<div id="p-{sid}" class="plate" style="left:{pos["plate"][0]}px;top:{pos["plate"][1]}px;font-size:{ps}px">{escape(s["plate"])}</div>')
            graphics.append(f'<div id="g-{sid}" class="grp">{"".join(g)}</div>')
            js.append(f'tl.set("#g-{sid}",{{opacity:1}},{f2(st)});' + ("" if last else f'tl.set("#g-{sid}",{{opacity:0}},{f2(st+d)});'))
            if kind == "hook":  # frame 0 = thumbnail: everything already readable
                js.append(f'tl.fromTo("#c-{sid}",{{scale:1.12}},{{scale:1,duration:0.25,ease:"power4.out"}},0);')
                js.append(f'tl.fromTo("#t-{sid}",{{x:-40}},{{x:0,duration:0.25,ease:"power4.out"}},0);')
                if s["plate"]:
                    js.append(f'tl.fromTo("#p-{sid}",{{scale:0.6,opacity:0}},{{scale:1,opacity:1,duration:0.25,ease:"back.out(2.2)"}},1.0);')
                sfx += [("impact-bass-1.mp3", 0, 2.1, 0.55, 0), ("pop.mp3", 1.0, 0.7, 1.5, 0)]
            else:
                js.append(f'tl.fromTo("#c-{sid}",{{scale:0.5,opacity:0}},{{scale:1,opacity:1,duration:0.28,ease:"back.out(2.2)"}},{f2(st+0.1)});')
                js.append(f'tl.fromTo("#t-{sid}",{{x:-60,opacity:0}},{{x:0,opacity:1,duration:0.3,ease:"power3.out"}},{f2(st+0.22)});')
                if s["plate"]:
                    js.append(f'tl.fromTo("#p-{sid}",{{scale:0.6,opacity:0}},{{scale:1,opacity:1,duration:0.25,ease:"back.out(2.2)"}},{f2(st+0.9)});')
                sfx.append(("whoosh.mp3", st - 0.13, 0.57, 1.0, 0))
                sfx.append(("pop.mp3", st + 0.12, 0.7, 1.5, 0))
                if s["plate"]:
                    sfx.append(("click.mp3", st + 0.9, 0.4, 0.8, 0))
                if kind == "reveal":
                    sfx += [("riser.mp3", st - 2.0, 2.0, 0.35, 1.0), ("impact-bass-1.mp3", st, 2.1, 0.6, 0), ("sparkle.mp3", st + 0.9, 1.8, 0.45, 0)]
                if kind == "cta":
                    sfx += [("impact-bass-2.mp3", st, 0.69, 0.45, 1.9), ("sparkle.mp3", st + 1.2, 1.8, 0.4, 0)]
        vo.append(f'<audio id="vo-{s["vo_i"]}" class="clip" src="assets/vo/vo{s["vo_i"]}.wav" data-start="{f2(s["vo_start"])}" '
                  f'data-duration="{f2(s["vo_dur"])}" data-volume="1" data-track-index="4"></audio>')
    # SFX on two alternating lanes so overlaps never share a lane
    sfx.sort(key=lambda x: x[1])
    lane_end, sfx_html = {2: -1, 3: -1}, []
    for n, (f, at, d, v, ms) in enumerate(sfx):
        at = max(0.0, at)
        lane = 2 if lane_end[2] <= at else 3 if lane_end[3] <= at else 5
        lane_end[lane] = at + d
        extra = f' data-media-start="{f2(ms)}"' if ms else ""
        sfx_html.append(f'<audio id="sfx-{n}" class="clip" src="assets/sfx/{f}" data-start="{f2(at)}" data-duration="{f2(d)}"{extra} '
                        f'data-volume="{f2(v)}" data-track-index="{lane}"></audio>')
    outro_file = "elas-outro-16x9.html" if land else "elas-outro.html"
    head_band = (".band-l{left:0;top:0;width:1200px;height:1080px;background:linear-gradient(90deg,rgba(9,25,54,.82) 0%,rgba(9,25,54,.55) 55%,rgba(9,25,54,0) 100%)}"
                 if land else
                 ".band-p{left:0;top:0;width:1080px;height:980px;background:linear-gradient(180deg,rgba(9,25,54,.72) 0%,rgba(9,25,54,.5) 55%,rgba(9,25,54,0) 100%)}"
                 "")
    shot_css = (f".shot{{position:absolute;left:0;top:0;width:1920px;height:{shotH}px;object-fit:cover;z-index:1}}" if land else
                ".shot{position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover;z-index:1}")
    return f"""<!doctype html>
<html lang="ms" data-resolution="{'landscape' if land else 'portrait'}">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <script src="assets/vendor/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: {W}px; height: {H}px; overflow: hidden; background: {NAVY}; }}
      #root {{ position: relative; width: 100%; height: 100%; font-family: "Montserrat", sans-serif; }}
      {shot_css}
      .grp {{ position: absolute; inset: 0; z-index: 10; opacity: 0; }}
      .band {{ position: absolute; }}
      {head_band}
      .chip {{ position: absolute; padding: 6px 30px 14px; background: {YEL}; color: {NAVY}; font-weight: 900; line-height: 1;
        letter-spacing: -0.01em; transform-origin: 0% 50%; white-space: nowrap; }}
      .title {{ position: absolute; color: {CREAM}; font-weight: 900; line-height: 1; letter-spacing: -0.01em; white-space: nowrap;
        text-shadow: 0 6px 24px rgba(9,25,54,0.65); }}
      .plate {{ position: absolute; padding: 16px 28px; background: {CREAM}; color: {NAVY}; font-weight: 800; line-height: 1;
        transform-origin: 0% 50%; white-space: nowrap; }}
      .cmp-img {{ position: absolute; object-fit: cover; }}
      .cmp-lab {{ position: absolute; padding: 12px 26px 16px; color: {NAVY}; font-weight: 900; font-size: 64px; line-height: 1;
        transform-origin: 0% 50%; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{f2(total)}" data-width="{W}" data-height="{H}">
      <!-- FOOTAGE (lane 0): real customer clips, HAIRCUT 30-11-2026 -->
      {chr(10).join('      ' + v for v in vids).lstrip()}
      <!-- GRAPHICS -->
      {chr(10).join('      ' + g for g in graphics).lstrip()}
      <div id="elas-outro" data-composition-id="elas-outro" data-composition-src="compositions/{outro_file}"
        data-start="{f2(outro_t)}" data-duration="4.2" data-track-index="1" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index: 20"></div>
      <!-- SFX -->
      {chr(10).join('      ' + a for a in sfx_html).lstrip()}
      <!-- MUSIC BED: brand/music/elas-lofi-90.mp3 looped, under voice then up for the outro -->
      <audio id="music-bed" class="clip" src="assets/music/elas-lofi-90-60s.mp3" data-start="0" data-duration="{f2(outro_t)}" data-volume="0.22" data-fade-in="0.3" data-track-index="9"></audio>
      <audio id="music-outro" class="clip" src="assets/music/elas-lofi-90-60s.mp3" data-start="{f2(outro_t)}" data-duration="4.2" data-media-start="{f2(outro_t)}" data-volume="0.55" data-fade-out="1.4" data-track-index="9"></audio>
      <!-- VOICE OVER (lane 4): ElevenLabs Brian, script in SCRIPT.md -->
      {chr(10).join('      ' + a for a in vo).lstrip()}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      {chr(10).join('      ' + j for j in js).lstrip()}
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
""", total


def scaffold(proj, name):
    vj = f"{ROOT}/vijay-transformasi"
    for d in ("assets/vendor", "assets/music", "assets/sfx"):
        os.makedirs(f"{proj}/{d}", exist_ok=True)
    shutil.copy(f"{vj}/assets/vendor/gsap.min.js", f"{proj}/assets/vendor/")
    shutil.copy(f"{vj}/assets/music/elas-lofi-90-60s.mp3", f"{proj}/assets/music/")
    for f in os.listdir(f"{vj}/assets/sfx"):
        shutil.copy(f"{vj}/assets/sfx/{f}", f"{proj}/assets/sfx/")
    sh(f"{ROOT}/brand/install-outro.sh", proj)
    shutil.copy(f"{vj}/hyperframes.json", proj)
    json.dump(dict(id=name, name=name, createdAt="2026-11-30T12:00:00.000Z"), open(f"{proj}/meta.json", "w"), indent=2)
    json.dump({"name": name, "private": True, "type": "module", "scripts": {
        "check": "npx --yes hyperframes@0.9.72 check", "render": "npx --yes hyperframes@0.9.72 render"}},
        open(f"{proj}/package.json", "w"), indent=2)


def main():
    name = sys.argv[1]
    footage = sys.argv[sys.argv.index("--footage") + 1] if "--footage" in sys.argv else f"{ROOT}/{name}/footage"
    reel = REELS[name]
    proj = f"{ROOT}/{name}"
    land = f"{proj}/landscape"
    scaffold(proj, name)
    scaffold(land, name + "-16x9")
    scenes = plan(reel, proj, footage)
    cut_clips(scenes, proj, footage)
    for sub in ("assets/video", "assets/img", "assets/vo"):
        shutil.rmtree(f"{land}/{sub}", ignore_errors=True)
        shutil.copytree(f"{proj}/{sub}", f"{land}/{sub}", copy_function=os.link)
    html, total = build_html(scenes, False)
    open(f"{proj}/index.html", "w").write(html)
    open(f"{land}/index.html", "w").write(build_html(scenes, True)[0])
    rows = "\n".join(f"| {s['start']:.1f}–{s['start']+s['dur']:.1f} | {s.get('chip', 'SEBELUM | SELEPAS')} {s.get('title', '')} | "
                     f"{re.sub(r'<break[^>]*>', '…', s['vo']).replace('Elas Barbershop', 'Ela’s Barbershop')} |" for s in scenes)
    open(f"{proj}/SCRIPT.md", "w").write(
        f"# Skrip — {reel['title']} ({total:.1f} s)\n\nFootage: Google Drive \"HAIRCUT 30-11-2026\" (pelanggan sebenar). "
        f"Suara: ElevenLabs Brian. Muzik: elas-lofi-90. Logo outro bermula pada {scenes[-1]['outro']:.2f} s (perkataan \"Elas\").\n\n"
        f"| Masa | Teks skrin | Voice over |\n|---|---|---|\n{rows}\n\n"
        "Dijana oleh `brand/tools/footage_reel.py`. Teks TTS menulis \"Elas Barbershop\" supaya sebutan betul.\n")
    json.dump(scenes, open(f"{proj}/scenes.json", "w"), ensure_ascii=False, indent=1)
    print(f"{name}: {total:.2f}s, outro at {scenes[-1]['outro']}")


if __name__ == "__main__":
    main()
