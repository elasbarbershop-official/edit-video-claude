# Elas Barbershop — video projects

Each folder (e.g. `vijay-transformasi/`, `keratin-vs-rebonding/`) is a HyperFrames project for
Elas Barbershop social reels (1080×1920, Malay).

## Brand rules — apply to EVERY video

1. **End every video with the locked logo outro.** Install it with `brand/install-outro.sh <project>`,
   then mount `compositions/elas-outro.html` as the last scene, 4.2 s long, starting on the word
   "Elas" in the voiceover (or the final beat). Keep the previous scene running ~0.4 s past that
   point so the wipe reveals over it. Never edit the outro inside a project; change the master in
   `brand/elas-outro/` and re-install it everywhere.
2. **Background music on every video.** Bed tracks are in `brand/music/` (`elas-lofi-90.mp3` default,
   `elas-trap-100.mp3` energetic, `elas-hiphop-90.mp3` upbeat hip-hop for music-only footage edits, 40 s, not a loop; `elas-trap-hype-90.mp3` energetic trap, 64 s, drop at 37.11 s). They are 30 s seamless loops: extend to the film length with
   ffmpeg `-stream_loop`, put them in the root as `<audio id="music-bed">`, about 0.25 volume under
   voice, raised to about 0.6 over the outro, with a fade-out at the end.
3. Colours: navy `#091936`, yellow `#FFBA00`, off-white `#FAF8F2`. Font: Montserrat 800/900.
4. Voiceover: ElevenLabs "Brian" (`nPczCjzI2devNBz1zQrb`, `eleven_multilingual_v2`). Write
   "Ke-ratin" in TTS text so it is pronounced correctly; add `<break time="0.5s" />` before punchlines.
5. Finish at about −15 LUFS (`loudnorm=I=-15:TP=-1.5`) with no clipping.
6. **Every finished video gets a `CAPTION.md`** in its project folder, delivered with the render:
   - **TikTok:** 2–3 short lines in Malay: the hook question, a "tengok sampai habis" pull, and a
     comment CTA (e.g. Komen "KERATIN"). Then 5–6 hashtags: 2–3 topic tags, `#elasbarbershop`,
     `#fyp`, and one Malaysia tag.
   - **Instagram:** the hook, then 3–4 key points as emoji bullets (✂️ ✨ ⏳), the verdict, and a
     comment/DM-to-book CTA. Add any footnote the video has (e.g. "bergantung pada jenis rambut").
     Then 10–14 hashtags mixing topic, Malaysian hair/barber tags, `#reelsmalaysia` and `#elasbarbershop`.
   - Claims must match the video. No invented prices, locations or results. Ask for the shop's
     location hashtag rather than guessing one.
7. **Animated explainer style (default for tips/education reels):** build with the generator in
   `siri/` (`siri/specs.py` → `python3 siri/tools/build.py <slug>` → `siri/tools/finish.sh <slug>`).
   It applies the house style: the Elas 2D character (`siri/tools/character.py`) as the hero,
   word-by-word captions with the spoken word highlighted, a short top title with one keyword in a
   yellow block, tick badge pills, navy/cream alternating scenes, yellow tip scenes, diagonal stripe
   transitions, the comment-box CTA, music bed and the locked logo outro. New topics are added as
   entries in `siri/specs.py`.
8. **Landscape (16:9, 1920×1080) versions are full screen.** Never put the portrait video in the
   middle with side panels. Build the landscape natively at 1920×1080 and end it with
   `compositions/elas-outro-16x9.html` (installed by `brand/install-outro.sh`):
   - Animated siri videos: `python3 siri/tools/build.py --16x9 <slug>` → `siri/tools/finish.sh <slug>-16x9`
     (renders to `siri/renders/landscape/<slug>-16x9.mp4`). Text column left, character on the right.
   - Real footage: a `landscape/` HyperFrames project beside the portrait one (see
     `vijay-transformasi/landscape/`): footage fills the frame (cover crop framed on the hair), text on
     the left over a navy gradient, before/after side by side, same VO, music and finished audio mix.
   - YouTube gets the 16:9 version as a normal video (not a Short).
9. **Content studio (`studio/`)** for the series "DI SEBALIK KERUSI BARBER — BY ELA'S" (tagline "Lebih
   daripada sekadar gunting rambut."). **v2.0: 170 topics in 17 categories** (`studio/content/topics.json`), seven
   strategy groups with the target mix, 10 storytelling formats, hook bank, characters, environments and voice styles
   in `studio/content/library.json` (see `studio/README.md`). Choose the next topic with `studio.py pick` (owner
   priority first; skips Approved/Scheduled/Published and fact-check topics without sources), make its folder with
   `studio.py package <id>`, write the scene spec in `siri/specs.py` with `topic_id` and `voice=` from the package,
   build/render with `studio.py make <id> --render`, then `siri/tools/srt.py`, `siri/tools/gbp_cut.py` and a `QC.md`.
   The 90-day plan is `studio.py calendar --days 90` (days already in Metricool are kept). Weekday themes: Mon hair
   science/myths, Tue business & finance, Wed psychology & lifestyle, Thu history/tech/technique/TVET, Fri comedy &
   barber life, Sat products & hygiene, Sun motivation & stories. Business and story topics use the scene types
   `shop/chart/split/morph/follow` (`siri/tools/style_biz.py`, stickman). Rules: never invent the founder's
   experience, testimonials, customer stories, prices or product claims; label every money figure as "contoh
   ilustrasi"; label fiction as "kisah rekaan"; health topics need reliable sources, no diagnosis or cure claims, and
   should suggest seeing a professional; humour never mocks customers, workers, race, religion or any group; nothing is
   scheduled without the owner's approval; never change the strategy mix automatically (suggest it, record the
   reason). Set the topic's status as you go (Idea → … → Published).
10. **Posting pattern (Metricool, auto-publish, Asia/Kuala_Lumpur), one set per video:** Instagram Reel 10:00 ·
    Google Business Profile 11:00 (type "photo" = video to the gallery, no text; Google takes videos of 30 s
    or less, so post `siri/renders/gbp/<slug>-30s.mp4` made by `python3 siri/tools/gbp_cut.py <slug>`) ·
    Facebook Reel 12:00 · YouTube Short 9:16 16:00 · TikTok 18:00 · Threads 20:00 (TikTok caption without
    #fyp, under 500 characters) · YouTube normal video 16:9 14:00 (moved from 21:00 per Metricool best-time data). Animated videos are marked AI-generated
    on IG/YT/TikTok; real-customer footage is not. Media URLs are the public raw.githubusercontent links on
    this branch, so push the renders before scheduling.
11. **Raw customer footage (default format, approved by the owner 30 Nov 2026).** When the owner uploads raw haircut
    clips (Google Drive), assume they are **one client and one barber = one video** unless told otherwise. Build it with
    `brand/tools/music_edit.py` (add an entry to `EDITS`, copy `haircut-3011` as the template):
    - **No voiceover, no explanation.** Music only: `brand/music/elas-hiphop-90.mp3` (upbeat hip-hop, 90 BPM, cuts on
      the beat), plus light whoosh/impact SFX.
    - **Different music on every video (owner, 7 Dec 2026).** Do not reuse the previous footage edit's track: generate a new
      ~62 s instrumental hip-hop bed with ElevenLabs Music at 90 BPM (save it in `brand/music/`, find the kick phase and set
      `offset`), and note which edit used which track. Owner wants **energetic** beats (hard 808 trap/hype), not bouncy/West Coast; offer 2 samples to choose from. Line the
      track's drop up with the reveal via `offset`. Used so far: haircut-3011 `elas-hiphop-90`, haircut-0812 `elas-trap-hype-90`.
    - Order the clips as the real process: before → fade/cut → styling → result. Fast cuts (2–4 beats), process clips
      sped up 1.5×, result in 60 fps slow-mo, one zoom-slam reveal.
    - Look (from the owner's reference reels in Drive "reference"): **clear, bright grade with cool blue shadows**
      (`eq=contrast=1.1:saturation=1.0,colorbalance=rs=-0.05:gs=-0.01:bs=0.1:rm=-0.02:bm=0.04,unsharp=5:5:0.5`), **thin
      navy vignette**, **no gold tint**. Transitions: punch zoom, yellow flash, whip/shake, RGB glitch frames.
    - Opening title card: B&W "before" shot with colour flickers on the beat, centred **ELA'S** + yellow **BARBERSHOP**
      + "TRANSFORMASI". Near the end a **3×3 grid** of the result (yellow gaps). No other on-screen text.
    - **Credit the barber** with the `BARBER <NAME>` lower-third while the barber is on screen, and in the captions.
      Ask the owner for the barber's name if it is not given; never guess it.
    - Locked logo outro (with the clipper sound) on the last beat; both 9:16 and full-screen 16:9; a ≤30 s GBP cut.
    - Real customer footage: not marked as AI-generated.
