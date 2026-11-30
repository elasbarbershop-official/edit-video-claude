#!/usr/bin/env python3
"""Subtitle file (.srt) for a siri video: the script text (correct spelling) timed with the Whisper word timestamps
of the real voiceover. usage: python3 siri/tools/srt.py <slug> [out.srt]"""
import json, os, re, sys

SIRI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, SIRI)
from specs import VIDEOS  # noqa: E402


def ts(t):
    ms = int(round(t * 1000))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


NUM = {"puluh", "ribu", "ratus", "belas", "juta", "ringgit"}


def chunks(text, n=7):
    out = []
    for sent in re.split(r"(?<=[.?!,])\s+", text.strip()):
        w = sent.split()
        while w:
            k = n if len(w) > n + 2 else len(w)
            while k < len(w) and re.sub(r"\W", "", w[k].lower()) in NUM:  # never split inside a spoken number
                k += 1
            out.append(" ".join(w[:k])); w = w[k:]
    return out


def main():
    slug = sys.argv[1]
    v = next(v for v in VIDEOS if v["slug"] == slug)
    proj = f"{SIRI}/{slug}"
    html = open(f"{proj}/index.html").read()
    starts = {int(m.group(1)): float(m.group(2)) for m in re.finditer(r'id="vo-(\d+)"[^>]*data-start="([\d.]+)"', html)}
    cues = []
    for i, sc in enumerate(v["scenes"], 1):
        meta = json.load(open(f"{proj}/assets/vo/vo{i}.json"))
        words, dur, t0 = meta["words"], meta["dur"], starts[i]
        parts = chunks(sc["vo"])
        total = sum(len(p) for p in parts)
        acc = 0
        for p in parts:  # map each chunk's character span onto the spoken timeline via the Whisper words
            f0, f1 = acc / total, (acc + len(p)) / total
            acc += len(p)
            k0 = min(len(words) - 1, int(f0 * len(words)))
            k1 = min(len(words), max(k0 + 1, round(f1 * len(words))))
            a = words[k0][1]
            b = words[k1][1] if k1 < len(words) else dur
            a = max(t0 + a, cues[-1][1] if cues else 0.0)
            cues.append((a, max(t0 + b, a + 0.6), p))
    out = sys.argv[2] if len(sys.argv) > 2 else f"{proj}/{slug}.srt"
    with open(out, "w") as f:
        for n, (a, b, text) in enumerate(cues, 1):
            f.write(f"{n}\n{ts(a)} --> {ts(b - 0.02)}\n{text}\n\n")
    print(f"{len(cues)} cues -> {os.path.relpath(out, os.path.dirname(SIRI))}")


if __name__ == "__main__":
    main()
