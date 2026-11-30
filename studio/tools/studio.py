"""ELA'S AI Content Studio: topic database, 30-day calendar and performance log.

usage:
  python3 studio/tools/studio.py topics [--cat D] [--status Idea] [--group biz] [--format C] [--priority]
  python3 studio/tools/studio.py add "Tajuk baharu?" --cat D
  python3 studio/tools/studio.py addcat R "Nama kategori" --subseries "Sub-siri" --group edu --format A
  python3 studio/tools/studio.py pick [--n 3] [--allow-unverified]                  (content selection engine)
  python3 studio/tools/studio.py package <id>                                       (content package folder)
  python3 studio/tools/studio.py source <id> <url> ["nota"]                          (attach a reference)
  python3 studio/tools/studio.py status <id> <Status> [--slug <siri-slug>]
  python3 studio/tools/studio.py calendar [--days 90] [--start 2026-12-01] [--per-week 7|5|3] [--batch category|subseries]
  python3 studio/tools/studio.py perf <id> views=1200 likes=80 ...      (record real numbers)
  python3 studio/tools/studio.py report [--by category|group|subseries|format]   (real numbers only; suggestions, never auto-changes)
  python3 studio/tools/studio.py make <id> [--render]                     (build 9:16 + 16:9 for a topic that has a spec)

Status flow: Idea > Research > Script > Storyboard > Production > Rendering > Review > Approved > Scheduled > Published.
"""
import argparse, datetime as dt, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
STUDIO = os.path.dirname(HERE)
ROOT = os.path.dirname(STUDIO)
TOPICS = f"{STUDIO}/content/topics.json"
CAL = f"{STUDIO}/content/calendar.json"
PERF = f"{STUDIO}/content/performance.json"
STATUSES = ["Idea", "Research", "Script", "Storyboard", "Production", "Rendering", "Review", "Approved", "Scheduled", "Published"]
DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
HARI = dict(Mon="Isnin", Tue="Selasa", Wed="Rabu", Thu="Khamis", Fri="Jumaat", Sat="Sabtu", Sun="Ahad")
METRICS = ["views", "reach", "likes", "comments", "shares", "saves", "watch_time_s", "avg_view_s", "completion_rate", "followers", "ctr"]


LIB = f"{STUDIO}/content/library.json"
PKG = f"{STUDIO}/packages"
LIVE = ("Approved", "Scheduled", "Published")   # never picked again
WORKING = ("Research", "Script", "Storyboard", "Production", "Rendering", "Review")


def load():
    return json.load(open(TOPICS))


def lib():
    return json.load(open(LIB))


def slugify(t):
    s = re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")
    return "-".join(s.split("-")[:6])


def save(db):
    json.dump(db, open(TOPICS, "w"), ensure_ascii=False, indent=1)


def cmd_topics(a):
    db = load()
    for t in db["topics"]:
        if a.cat and t["category"] != a.cat.upper():
            continue
        if a.status and t["status"].lower() != a.status.lower():
            continue
        if a.group and t.get("group") != a.group:
            continue
        if a.format and t.get("format") != a.format.upper():
            continue
        if a.priority and not t.get("priority"):
            continue
        pr = f'P{t["priority"]:<2}' if t.get("priority") else "   "
        print(f'{t["id"]:>3}  {t["category"]}  {t.get("group", ""):<5} {t.get("format", "")} {pr} {t["status"]:<10} {t["title"]}' + (f'  [{t["slug"]}]' if t.get("slug") else ""))


def cmd_add(a):
    db = load()
    cat = a.cat.upper()
    if cat not in db["categories"]:
        sys.exit(f"unknown category {cat}; choose from {', '.join(db['categories'])}")
    norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
    if any(norm(t["title"]) == norm(a.title) for t in db["topics"]):
        sys.exit("topic already exists")
    c = db["categories"][cat]
    sys.path.insert(0, HERE)
    from expand_v2 import FACT_CHECK_CATS, pick_format, CATS
    fmt = pick_format(cat, a.title) if cat in CATS else c.get("format", "A")
    t = dict(id=max(x["id"] for x in db["topics"]) + 1, category=cat, category_name=c["name"], subseries=c["subseries"],
             style=c["style"], title=a.title, status="Idea", slug=None, needs_fact_check=cat in FACT_CHECK_CATS or c.get("fact_check", False),
             group=c.get("group", "edu"), format=fmt, sources=[], history=[dict(date=dt.date.today().isoformat(), status="Idea")])
    db["topics"].append(t); save(db)
    print(f"added #{t['id']}: {t['title']}")


def cmd_status(a):
    db = load()
    if a.status not in STATUSES:
        sys.exit(f"status must be one of: {' > '.join(STATUSES)}")
    for t in db["topics"]:
        if t["id"] == a.id:
            t["status"] = a.status
            t.setdefault("history", []).append(dict(date=dt.date.today().isoformat(), status=a.status))
            if a.slug:
                t["slug"] = a.slug
            save(db); print(f'#{t["id"]} -> {t["status"]}'); return
    sys.exit("no such topic")


def existing_schedule():
    """Days already booked in Metricool: siri/JADUAL.md (slug) and studio/content/JADUAL.md (date | topic id | slug)."""
    out = {}
    path = f"{ROOT}/siri/JADUAL.md"
    if os.path.exists(path):
        for m in re.finditer(r"\| \w+ (\d{4}-\d\d-\d\d) \| ([0-9a-z-]+) \|", open(path).read()):
            out[m.group(1)] = m.group(2)
    path = f"{STUDIO}/content/JADUAL.md"
    if os.path.exists(path):
        for m in re.finditer(r"\| \w+ (\d{4}-\d\d-\d\d) \| (\d+) \| ([0-9a-z-]+)", open(path).read()):
            out.setdefault(m.group(1), f"#{m.group(2)}")
    return out


def cmd_calendar(a):
    """Plan --days of content: keep posts already booked in Metricool, then fill the open days from the weekday
    themes, choosing the category whose strategy group is furthest below its target share (brief sections 5 and 14)."""
    db = load()
    start = dt.date.fromisoformat(a.start) if a.start else dt.date.today() + dt.timedelta(days=1)
    booked = existing_schedule()
    by_slug = {t["slug"]: t for t in db["topics"] if t.get("slug")}
    by_slug.update({f'#{t["id"]}': t for t in db["topics"]})
    days_on = {7: set(DAYS), 5: {"Mon", "Tue", "Wed", "Thu", "Fri"}, 3: {"Mon", "Wed", "Fri"}}[a.per_week]
    used = {t["id"] for t in db["topics"] if t["status"] != "Idea" or t.get("slug")}
    rank = lambda t: (t.get("priority") or 99, t["id"])
    pool = {c: sorted([t for t in db["topics"] if t["category"] == c and t["id"] not in used], key=rank) for c in db["categories"]}
    target = db["mix"]; count = {g: 0 for g in target}; n = 0
    recent_sub, out = [], []
    batch_key = {"category": "category", "subseries": "subseries"}.get(a.batch)
    last_batch = None
    for i in range(a.days):
        d = start + dt.timedelta(days=i)
        wd = DAYS[d.weekday()]; iso = d.isoformat()
        if iso in booked:
            t = by_slug.get(booked[iso])
            g = t.get("group") if t else None
            if g: count[g] += 1; n += 1
            out.append(dict(date=iso, day=wd, category=t["category"] if t else None, group=g, topic_id=t["id"] if t else None,
                            title=t["title"] if t else booked[iso], status="Scheduled", source="Metricool (sudah dijadual)"))
            if t: recent_sub = (recent_sub + [t["subseries"]])[-2:]
            continue
        if wd not in days_on:
            continue
        themes = db["weekday_plan"][wd]
        themes = themes if isinstance(themes, list) else [themes]
        cands = [c for c in themes if pool.get(c)] or [c for c in pool if pool[c]]
        if not cands:
            out.append(dict(date=iso, day=wd, category=None, group=None, topic_id=None, title="(tiada tajuk tersisa)", status="Idea")); continue
        deficit = lambda c: target[db["categories"][c]["group"]] / 100 * (n + 1) - count[db["categories"][c]["group"]]
        if batch_key and last_batch and any((pool[c][0][batch_key] if pool.get(c) else None) == last_batch for c in pool):
            cat = next(c for c in pool if pool.get(c) and pool[c][0][batch_key] == last_batch)
        else:
            cat = max(cands, key=lambda c: (deficit(c), -(pool[c][0].get("priority") or 99)))
        lst = pool[cat]
        t = next((x for x in lst if x["subseries"] not in recent_sub), lst[0])
        lst.remove(t)
        g = t["group"]; count[g] += 1; n += 1
        recent_sub = (recent_sub + [t["subseries"]])[-2:]
        last_batch = t[batch_key] if batch_key else None
        out.append(dict(date=iso, day=wd, category=cat, group=g, topic_id=t["id"], title=t["title"], status=t["status"],
                        format=t.get("format"), priority=t.get("priority"), source="studio (cadangan)"))
    plan = dict(start=start.isoformat(), days=a.days, per_week=a.per_week, batch=a.batch, entries=out,
                mix_actual={g: round(100 * count[g] / max(1, n), 1) for g in count}, mix_target=target)
    json.dump(plan, open(CAL, "w"), ensure_ascii=False, indent=1)
    G = db.get("groups", {})
    md = [f"# Kalendar kandungan {a.days} hari — Di Sebalik Kerusi Barber", "",
          f"Mula {start.isoformat()} (Asia/Kuala_Lumpur), {a.per_week} video seminggu" + (f", batch ikut {a.batch}" if a.batch else "") +
          ". Hari yang sudah dijadual di Metricool dikekalkan; hari lain ialah **cadangan** (tiada apa dijadual tanpa kelulusan pemilik).", "",
          "Nisbah strategi (sasaran → pelan): " + ", ".join(f"{G.get(g, {}).get('name', g)} {target[g]}% → {plan['mix_actual'][g]}%" for g in target), "",
          "| Tarikh | Hari | Kat. | Kumpulan | # | Tajuk | Status |", "|---|---|---|---|---|---|---|"]
    for e in out:
        md.append(f'| {e["date"]} | {HARI[e["day"]]} | {e["category"] or ""} | {G.get(e.get("group"), {}).get("name", "") if e.get("group") else ""} | {e["topic_id"] or ""} | {e["title"]} | {e["status"]} |')
    open(f"{STUDIO}/content/CALENDAR.md", "w").write("\n".join(md) + "\n")
    print("\n".join(md[:6]))
    print(f"{len(out)} entries -> studio/content/CALENDAR.md")


def cmd_pick(a):
    """Content selection engine: owner priority first, then the calendar order. Skips topics already live
    (Approved/Scheduled/Published) and, unless --allow-unverified, topics that still need sourced facts."""
    db = load(); picked = []
    order = sorted(db["topics"], key=lambda t: (t.get("priority") or 99, t["id"]))
    for t in order:
        why = None
        if t["status"] in LIVE:
            why = f"sudah {t['status']}"
        elif t["status"] in WORKING:
            why = f"sedang {t['status']}"
        elif t.get("needs_fact_check") and not t.get("sources") and not a.allow_unverified:
            why = "perlu sumber rujukan dahulu (needs_fact_check)"
        if why:
            if t.get("priority"):
                print(f"  langkau P{t['priority']} #{t['id']} {t['title'][:60]} — {why}")
            continue
        picked.append(t)
        if len(picked) >= a.n:
            break
    for t in picked:
        print(f"PILIH #{t['id']} [{t['category']}/{t['group']}/format {t['format']}] {t['title']}")


def cmd_source(a):
    db = load()
    for t in db["topics"]:
        if t["id"] == a.id:
            t.setdefault("sources", []).append(dict(url=a.url, note=a.note or "", added=dt.date.today().isoformat()))
            save(db); print(f"#{a.id}: {len(t['sources'])} sumber"); return
    sys.exit("no such topic")


def cmd_addcat(a):
    db = load(); c = a.code.upper()
    if c in db["categories"]:
        sys.exit("category exists")
    if a.group not in db["mix"]:
        sys.exit(f"group must be one of {', '.join(db['mix'])}")
    db["categories"][c] = dict(name=a.name, subseries=a.subseries, style=a.style, group=a.group, format=a.format.upper(),
                               duration=[30, 60], voice="pendidikan", renderer="siri-style2", animation=a.style, env=["minimalist-studio"], chars=["narrator"])
    save(db); print(f"added category {c}: {a.name}")


def cmd_package(a):
    """Create studio/packages/<id>-<slug>/ with every field of the content package (brief section 12). Fields the
    tools can fill are filled; script, storyboard and captions are left as clearly marked TODO for the writer."""
    db = load(); L = lib()
    t = next((x for x in db["topics"] if x["id"] == a.id), None)
    if not t:
        sys.exit("no such topic")
    c = db["categories"][t["category"]]
    slug = t.get("slug") or f'{t["id"]}-{slugify(t["title"])}'
    folder = f"{PKG}/{t['id']:03d}-{slugify(t['title'])}"
    os.makedirs(folder, exist_ok=True)
    fmt = L["formats"][t["format"]]
    recent = [x.get("hook") for x in db["topics"] if x.get("hook")][-7:]
    fit_ = [h for h in L["hooks"] if t["format"] in h["formats"] and h["id"] not in recent]
    fit_ = fit_[t["id"] % len(fit_):] + fit_[:t["id"] % len(fit_)] if fit_ else []  # rotate so topics vary
    hooks = (fit_ + [h for h in L["hooks"] if h not in fit_])[:3]
    tags = L["hashtags"]["core"] + L["hashtags"].get(t["group"], [])
    pkg = dict(content_id=t["id"], category=f'{t["category"]} — {t["category_name"]}', subseries=t["subseries"],
               title=t["title"], group=db["groups"][t["group"]]["name"], format=f'{t["format"]} — {fmt["name"]}',
               structure=fmt["steps"], scene_plan=fmt["scenes"], duration_s=c["duration"], voice=L["voice_styles"][c["voice"]],
               animation=c["animation"], renderer=c["renderer"], environments={e: L["environments"][e] for e in c["env"]},
               characters={k: L["characters"][k] for k in c["chars"]}, hook_options=[h["text"] for h in hooks],
               hashtags=tags, music=L["subseries"].get(t["subseries"], {}).get("music", "elas-lofi-90"),
               needs_fact_check=t.get("needs_fact_check"), sources=t.get("sources", []), status=t["status"],
               accuracy_rules=[v for k, v in L["accuracy"].items() if k in {"edu": ["science_health"], "biz": ["finance"], "psy": ["psychology"],
                                "fun": ["story"], "story": ["story", "tvet"], "tech": ["technology"], "promo": ["science_health"]}[t["group"]]],
               spec=f"siri/specs.py (topic_id={t['id']}, voice=\"{c['voice']}\")", outputs=dict(portrait=f"siri/renders/{slug}.mp4", landscape=f"siri/renders/landscape/{slug}-16x9.mp4",
               gbp=f"siri/renders/gbp/{slug}-30s.mp4", srt=f"{folder}/{slug}.srt", caption=f"siri/{slug}/CAPTION.md"))
    json.dump(pkg, open(f"{folder}/package.json", "w"), ensure_ascii=False, indent=1)
    md = os.path.join(folder, "PACKAGE.md")
    if not os.path.exists(md):  # never overwrite a package the writer has filled in
        todo = "_TODO: tulis oleh penulis skrip (Claude) dan semak pemilik._"
        sections = [("1. Content ID", str(t["id"])), ("2. Kategori", pkg["category"]), ("3. Sub-siri", t["subseries"]),
                    ("4. Tajuk utama", t["title"]), ("5. Tajuk alternatif (3)", todo), ("6. Hook (3 pilihan)", "\n".join(f"- {h}" for h in pkg["hook_options"])),
                    ("7. Sasaran penonton", todo), ("8. Objektif", todo), ("9. Skrip suara latar", todo), ("10. Storyboard", todo),
                    ("11. Babak demi babak", " → ".join(fmt["steps"])), ("12. Arahan visual", todo), ("13. Jenis animasi", c["animation"]),
                    ("14. Pergerakan kamera", todo), ("15. Teks pada skrin", todo), ("16. Kesan bunyi", "whoosh, pop, click, impact (assets/sfx)"),
                    ("17. Muzik latar", pkg["music"]), ("18. Transisi", "diagonal stripe (siri), yellow flash"), ("19. CTA", todo),
                    ("20. Thumbnail", "Bingkai pertama video (tajuk + hook)"), ("21. Caption TikTok", todo), ("22. Caption Instagram", todo),
                    ("23. Caption Facebook", todo), ("24. Tajuk YouTube Shorts", todo), ("25. YouTube description", todo),
                    ("26. Hashtag", " ".join(tags)), ("27. SRT", pkg["outputs"]["srt"]), ("28. MP4", pkg["outputs"]["portrait"]),
                    ("29. Sumber rujukan", "\n".join(f"- {x['url']} {x.get('note', '')}" for x in t.get("sources", [])) or ("_Perlu sumber sebelum terbit._" if t.get("needs_fact_check") else "Tiada fakta luaran (angka contoh ilustrasi).")),
                    ("30. Laporan QC", todo)]
        open(md, "w").write(f"# Pakej kandungan #{t['id']} — {t['title']}\n\n" + "\n\n".join(f"## {h}\n\n{b}" for h, b in sections) + "\n")
    print(f"package -> {os.path.relpath(folder, ROOT)}")


def cmd_perf(a):
    db = load()
    if not any(t["id"] == a.id for t in db["topics"]):
        sys.exit("no such topic")
    perf = json.load(open(PERF)) if os.path.exists(PERF) else {"entries": []}
    rec = {"topic_id": a.id, "recorded": dt.date.today().isoformat(), "platform": a.platform}
    for kv in a.metrics:
        k, v = kv.split("=", 1)
        if k not in METRICS:
            sys.exit(f"unknown metric {k}; use {', '.join(METRICS)}")
        rec[k] = float(v)
    perf["entries"].append(rec)
    json.dump(perf, open(PERF, "w"), indent=1); print("recorded", rec)


def cmd_report(a):
    """Group REAL recorded numbers by category/group/subseries/format. Prints suggestions only: the strategy mix is
    never changed automatically (change it in topics.json 'mix' and note the reason in 'strategy_log')."""
    if not os.path.exists(PERF):
        sys.exit("no performance data yet: record real numbers with `perf` first")
    db = load(); top = {t["id"]: t for t in db["topics"]}
    agg = {}
    for e in json.load(open(PERF))["entries"]:
        t = top.get(e["topic_id"], {})
        k = t.get(a.by, "?") if a.by != "category" else t.get("category", "?")
        s = agg.setdefault(k, dict(n=0, views=0, eng=0, saves=0, shares=0, comp=[]))
        s["n"] += 1; s["views"] += e.get("views", 0)
        s["eng"] += sum(e.get(x, 0) for x in ("likes", "comments", "shares", "saves"))
        s["saves"] += e.get("saves", 0); s["shares"] += e.get("shares", 0)
        if "completion_rate" in e: s["comp"].append(e["completion_rate"])
    print(f"{a.by:<12} posts  avg_views  engagement  saves  shares  completion")
    rows = sorted(agg.items(), key=lambda kv: -kv[1]["views"] / max(1, kv[1]["n"]))
    for k, s in rows:
        comp = f'{sum(s["comp"]) / len(s["comp"]):.0f}%' if s["comp"] else "-"
        print(f'{k:<12} {s["n"]:>5}  {s["views"] / s["n"]:>9.0f}  {100 * s["eng"] / max(1, s["views"]):>9.1f}%  {s["saves"]:>5.0f}  {s["shares"]:>6.0f}  {comp:>10}')
    if len(rows) >= 2 and sum(s["n"] for _, s in rows) >= 10:
        print(f"\nCadangan (semak dahulu, tiada perubahan automatik): lebihkan '{rows[0][0]}', kurangkan '{rows[-1][0]}'.")
    else:
        print("\nData belum cukup (kurang 10 siaran direkod) untuk cadangan strategi.")


def cmd_make(a):
    import subprocess
    sys.path.insert(0, f"{ROOT}/siri")
    from specs import VIDEOS
    v = next((v for v in VIDEOS if v.get("topic_id") == a.id), None)
    if not v:
        db = load(); t = next((t for t in db["topics"] if t["id"] == a.id), None)
        if t and t.get("slug"):
            v = next((v for v in VIDEOS if v["slug"] == t["slug"]), None)
    if not v:
        sys.exit(f"topic #{a.id} has no script yet: add an entry with topic_id={a.id} to siri/specs.py (ask Claude: 'tulis skrip untuk tajuk {a.id}')")
    slug = v["slug"]
    for extra in ([], ["--16x9"]):
        subprocess.run([sys.executable, f"{ROOT}/siri/tools/build.py", *extra, slug], check=True)
    for d, other in ((slug, "elas-outro-16x9.html"), (slug + "-16x9", "elas-outro.html")):
        f = f"{ROOT}/siri/{d}/compositions/{other}"
        if os.path.exists(f):
            os.remove(f)
    if a.render:
        subprocess.run([f"{ROOT}/siri/tools/finish.sh", slug], check=True)
        print(f"renders: siri/renders/{slug}.mp4 and siri/renders/landscape/{slug}-16x9.mp4")
    db = load()
    for t in db["topics"]:
        if t["id"] == a.id and t["status"] in ("Idea", "Research", "Script", "Storyboard", "Production"):
            t["status"] = "Review" if a.render else "Production"; t["slug"] = slug
    save(db)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = p.add_subparsers(dest="cmd", required=True)
    x = sp.add_parser("topics"); x.add_argument("--cat"); x.add_argument("--status"); x.add_argument("--group"); x.add_argument("--format")
    x.add_argument("--priority", action="store_true"); x.set_defaults(f=cmd_topics)
    x = sp.add_parser("addcat"); x.add_argument("code"); x.add_argument("name"); x.add_argument("--subseries", required=True)
    x.add_argument("--group", required=True); x.add_argument("--format", default="A"); x.add_argument("--style", default="2d-motion"); x.set_defaults(f=cmd_addcat)
    x = sp.add_parser("pick"); x.add_argument("--n", type=int, default=1); x.add_argument("--allow-unverified", action="store_true"); x.set_defaults(f=cmd_pick)
    x = sp.add_parser("package"); x.add_argument("id", type=int); x.set_defaults(f=cmd_package)
    x = sp.add_parser("source"); x.add_argument("id", type=int); x.add_argument("url"); x.add_argument("note", nargs="?"); x.set_defaults(f=cmd_source)
    x = sp.add_parser("add"); x.add_argument("title"); x.add_argument("--cat", required=True); x.set_defaults(f=cmd_add)
    x = sp.add_parser("status"); x.add_argument("id", type=int); x.add_argument("status"); x.add_argument("--slug"); x.set_defaults(f=cmd_status)
    x = sp.add_parser("calendar"); x.add_argument("--days", type=int, default=90); x.add_argument("--start")
    x.add_argument("--per-week", type=int, choices=(7, 5, 3), default=7); x.add_argument("--batch", choices=("category", "subseries")); x.set_defaults(f=cmd_calendar)
    x = sp.add_parser("perf"); x.add_argument("id", type=int); x.add_argument("metrics", nargs="+"); x.add_argument("--platform", default="all"); x.set_defaults(f=cmd_perf)
    x = sp.add_parser("report"); x.add_argument("--by", choices=("category", "group", "subseries", "format"), default="category"); x.set_defaults(f=cmd_report)
    x = sp.add_parser("make"); x.add_argument("id", type=int); x.add_argument("--render", action="store_true"); x.set_defaults(f=cmd_make)
    a = p.parse_args(); a.f(a)


if __name__ == "__main__":
    main()
