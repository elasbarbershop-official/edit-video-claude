#!/usr/bin/env python3
"""Two-pass loudness normalisation to -15 LUFS with a true-peak limiter (brand rule 5).
usage: python3 brand/tools/loudnorm.py in.mp4 out.mp4   (video stream is copied)"""
import json, re, subprocess, sys

src, dst = sys.argv[1], sys.argv[2]
log = subprocess.run(["ffmpeg", "-nostdin", "-i", src, "-af", "loudnorm=I=-15:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
                     capture_output=True, text=True).stderr
m = json.loads(re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", log, re.S).group(0))
af = (f"loudnorm=I=-15:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:"
      f"measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,"
      "aresample=192000,alimiter=limit=0.75:attack=1:release=60:level=false,aresample=48000")
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", src, "-c:v", "copy", "-af", af, "-c:a", "aac", "-b:a", "192k",
                "-movflags", "+faststart", dst], check=True)
