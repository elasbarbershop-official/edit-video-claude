# ELA'S AI Content Studio: Di Sebalik Kerusi Barber

The production system for Ela's Barbershop's faceless animated reels. It covers the series
**DI SEBALIK KERUSI BARBER, BY ELA'S** ("Lebih daripada sekadar gunting rambut.") and the earlier
tips series. Every video is rendered in 9:16 for TikTok, Reels and Shorts, and in full-screen 16:9 for YouTube.

## How it fits together

| Part | Where | What it does |
|---|---|---|
| Topic database (70 titles, 7 categories) | `studio/content/topics.json` | Title, category, sub-series, style, status, linked video slug, fact-check flag |
| 30-day calendar | `studio/content/calendar.json`, `CALENDAR.md` | Keeps the Mon/Wed/Fri tips already scheduled in Metricool and fills Tue/Thu/Sat/Sun from the weekday themes |
| Brand / video / voice config | `studio/config/*.json` | Colours, fonts, logo, outro, formats, loudness, voice and pronunciation |
| Scripts and storyboards | `siri/specs.py` | One entry per video. Every scene has its voiceover line, on-screen text and visual type, plus cue words that time each animation to the spoken word |
| Animation engine | `siri/tools/build.py`, `style2.py`, `style_biz.py`, `stickman.py`, `character.py`, `icons.py` | Builds HyperFrames compositions from the spec, in both 9:16 and 16:9 (`--16x9`) |
| Voiceover | `build.py` → ElevenLabs Brian | Cached per line. Whisper takes word timestamps from the real audio, so captions and animations follow the actual speech |
| Subtitles | `style2.captions` | Burned-in, word by word, with the spoken word highlighted |
| Render + mix | `siri/tools/finish.sh` | Lint/layout/contrast check, render, loudness −15 LUFS |
| Captions | `CAPTION.md` per video | TikTok and Instagram text in the house pattern (see the root `CLAUDE.md`) |
| Publishing | Metricool (connected) | Scheduled by Claude only after you approve |

### Why HyperFrames rather than Remotion

The brief suggested Remotion. This repo already renders reliably with HyperFrames (HTML + GSAP,
headless Chromium + FFmpeg), and the locked logo outro, music beds, voice pipeline and 20 finished
videos all use it. Switching to Remotion would add a second toolchain and a licence question for
company use, and it would not improve the output. Both tools render code-based animation to MP4.

### Colours

`config/brand.json` uses the colours sampled from the official logo (#091936 / #FFBA00 / #FAF8F2).
The brief listed #0A1A37 / #FCBE06 / #F8F7F2, which look the same on screen. Keeping the logo values
means every scene matches the locked outro exactly.

## Content database v2.0 (1 Dec 2026)

- **170 topics in 17 categories** (`content/topics.json`): A–G from v1 (unchanged, statuses and history kept) plus
  H Psikologi pelanggan · I Sains rambut · J Kebersihan & keselamatan · K Teknik barber · L Kewangan & pengurusan ·
  M Teknologi & AI · N TVET & kerjaya · O Kisah beremosi · P Komedi · Q Gaya hidup lelaki. `tools/expand_v2.py`
  is the idempotent migration that added them.
- Every topic has a unique `id`, `group` (one of seven strategy groups, counted once), `format` (storytelling
  format A–J), `needs_fact_check`, `sources`, `history`, and `priority` for the owner's 15 priority titles.
- **Strategy mix** (`mix`): Pendidikan 25 · Perniagaan 20 · Psikologi & gaya hidup 15 · Komedi 15 ·
  Penceritaan & motivasi 10 · Teknologi & AI 10 · Promosi 5. The v1 mix is kept as `mix_v1`.
- **Library** (`content/library.json`): 10 storytelling formats with their scene plans, the hook bank (15 hooks,
  matched to formats, not repeated within 7 videos), durations, voice styles per category (ElevenLabs settings),
  13+2 sub-series, 8 recurring faceless characters, 19 environments (with what the renderer can draw today),
  per-platform caption rules, hashtag pools and accuracy rules.
- **Packages** (`packages/<id>-<slug>/`): `PACKAGE.md` with the 30 fields of the brief, `package.json`, `QC.md`.

## Commands

```bash
cd studio
python3 tools/studio.py topics [--cat L] [--group biz] [--format C] [--priority]
python3 tools/studio.py pick --n 3                    # selection engine: priority first, skips live topics and unsourced facts
python3 tools/studio.py source 73 https://… "nota"    # attach a reference (needed before fact-check topics can be picked)
python3 tools/studio.py package 111                   # content package folder with every field the tools can fill
python3 tools/studio.py calendar --days 90 --start 2027-02-01 [--per-week 7|5|3] [--batch category|subseries]
python3 tools/studio.py add "Tajuk baharu?" --cat L   # also works for new categories
python3 tools/studio.py addcat R "Nama kategori" --subseries "Sub-siri" --group edu --format A
python3 tools/studio.py status 111 Approved           # status changes are kept in each topic's history
python3 tools/studio.py perf 111 views=1200 likes=80 comments=12 shares=9 saves=30 completion_rate=34 --platform tiktok
python3 tools/studio.py report --by group             # category|group|subseries|format; suggestions only, never auto-changes
python3 tools/studio.py make 111 --render             # build + render 9:16 and 16:9 from siri/specs.py
python3 ../siri/tools/srt.py 68-untung-sebenar-rm30k  # subtitle file from the script + Whisper timings
```

Status flow: Idea → Research → Script → Storyboard → Production → Rendering → Review → Approved → Scheduled → Published.

## Asking Claude in plain Malay

Open Claude Code in this repo and say what you want. Claude writes the script into `siri/specs.py`,
builds it, reviews the frames, renders both sizes, writes `CAPTION.md` and asks before scheduling. For example:

- "Hasilkan video untuk tajuk 32."
- "Hasilkan tujuh video untuk minggu ini." (Claude takes the next seven calendar slots)
- "Hasilkan video mengenai perbezaan Pomade dan Hair Wax." (topic 51)
- "Jadualkan video 21 di Metricool hari Selasa 1 Dis." (only after you approve the render)

## Demo video v2 (topic 111)

`siri/renders/68-untung-sebenar-rm30k.mp4` (9:16), `siri/renders/landscape/68-untung-sebenar-rm30k-16x9.mp4` and the
GBP cut are topic 111, "Jualan RM30,000 sebulan, tetapi berapa keuntungan sebenar?", picked by `pick` and built in
format C (business simulation). Package, SRT and QC report: `packages/111-jualan-rm30-000-sebulan-tetapi-berapa/`.
Status: **Review**, not scheduled.

## Pilot video

`siri/renders/21-kedai-penuh-tapi-rugi.mp4` (9:16) and `siri/renders/landscape/21-kedai-penuh-tapi-rugi-16x9.mp4`
are topic 31, "Kedai gunting penuh pelanggan, tetapi kenapa masih rugi?" (44.7 s, Brian voice, −15.8 LUFS).
The scenes are: a full shop of stickman barbers that dims into a worried owner and an RM0 wallet; sales vs
profit charts with a ≠ stamp; an RM100 cost split (gaji, sewa, elektrik, peralatan, produk, operasi) whose
balance counts down to RM10, labelled as an illustrative example; a clipper that turns into a management
dashboard; a follow card; and the locked logo outro. Status: **Review**, not yet scheduled.

## Costs

| Service | Used for | Cost |
|---|---|---|
| ElevenLabs Starter (already subscribed) | Brian voiceover | Monthly plan; one 45 s video uses roughly 700–900 characters |
| Metricool (already connected) | Scheduling and analytics | Your current plan |
| HyperFrames, FFmpeg, Whisper, Chromium | Rendering, alignment | Free and local |
| Music beds and SFX in `brand/` | Sound | Generated or royalty-free, licence notes in `assets/sfx/CREDITS.md` |

## Not built yet (honest list)

- **Dashboard** (brief sections 18–19). The command line (`report`, `calendar`, `pick`) and Claude Code do these jobs.
- **Automatic script writing inside the tool.** There is no AI API key in the pipeline. `package` fills every
  structural field; Claude Code writes the script, storyboard and captions on request, and you approve them.
- **Automatic research.** Fact-check categories (A, E, F, H, I, J, K, N) are not picked until sources are attached
  with `source`. Claude researches and records sources when writing those scripts.
- **Dedicated art for many environments and characters.** The library lists 19 environments and 8 characters; the
  renderer draws them today with the shop, chart, split, dashboard, stickman and Elas character scenes. Environments
  marked `planned` (classroom, academy, family home, competition stage, cinematic space…) fall back to theme
  backgrounds and icons. Microscopic/3D hair, cinematic 2.5D lighting, parallax and depth of field are not built yet.
- **Thumbnails and 1:1 format.** The first frame is the thumbnail.
- **Automatic analytics import.** Numbers are recorded with `perf`; Metricool analytics can be read on request
  (YouTube data is not available through Metricool).
