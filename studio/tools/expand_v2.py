#!/usr/bin/env python3
"""Content database expansion v2.0 (owner brief, 1 Dec 2026): 70 -> 170 topics, 7 -> 17 categories.

Idempotent: existing topics, statuses, slugs and history are never changed; only missing fields are added.
usage: python3 studio/tools/expand_v2.py
"""
import json, os, re

STUDIO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOPICS = f"{STUDIO}/content/topics.json"

# Seven strategy groups (each video counts once) and their starting share of the calendar.
GROUPS = {
    "edu": {"name": "Pendidikan & fakta menarik", "share": 25},
    "biz": {"name": "Perniagaan & kewangan", "share": 20},
    "psy": {"name": "Psikologi & gaya hidup", "share": 15},
    "fun": {"name": "Komedi & hiburan", "share": 15},
    "story": {"name": "Penceritaan & motivasi", "share": 10},
    "tech": {"name": "Teknologi & AI", "share": 10},
    "promo": {"name": "Promosi produk & perkhidmatan", "share": 5},
}

# Category metadata. A-G keep their original name/subseries/style; v2 adds group, default format,
# duration, voice style, animation style, environments and characters.
CATS = {
    "A": dict(group="edu", format="B", duration=[30, 60], voice="pendidikan", renderer="siri-style2",
              animation="2D motion graphics, ikon & watak Elas", env=["minimalist-studio", "science-lab"], chars=["scientist", "customer"]),
    "B": dict(group="psy", format="F", duration=[30, 60], voice="pendidikan", renderer="siri-style2",
              animation="2D motion graphics, watak Elas (bentuk muka & gaya)", env=["premium-barbershop", "minimalist-studio"], chars=["barber", "customer"]),
    "C": dict(group="fun", format="E", duration=[30, 60], voice="komedi", renderer="siri-biz",
              animation="2.5D storytelling, stickman premium", env=["neighbourhood-barbershop", "premium-barbershop"], chars=["barber", "customer"]),
    "D": dict(group="biz", format="C", duration=[45, 90], voice="perniagaan", renderer="siri-biz",
              animation="Stickman premium + carta kewangan", env=["financial-space", "business-office"], chars=["owner", "mentor"]),
    "E": dict(group="edu", format="H", duration=[40, 90], voice="dokumentari", renderer="siri-style2",
              animation="Dokumentari 2D, garis masa animasi", env=["historical-barbershop", "traditional-barbershop"], chars=["narrator"]),
    "F": dict(group="promo", format="F", duration=[30, 45], voice="pendidikan", renderer="siri-style2",
              animation="Product motion graphics", env=["product-studio"], chars=["barber"]),
    "G": dict(group="story", format="D", duration=[45, 90], voice="motivasi", renderer="siri-style2",
              animation="2.5D cinematic motivasi", env=["cinematic-space", "training-academy"], chars=["junior", "mentor"]),
    "H": dict(name="Psikologi Pelanggan & Tingkah Laku Manusia", subseries="Psikologi Di Sebalik Kerusi", style="2.5d-story",
              group="psy", format="A", duration=[40, 60], voice="psikologi", renderer="siri-style2",
              animation="Premium 2D/2.5D, visual psikologi, animated storytelling", env=["premium-barbershop", "neighbourhood-barbershop"], chars=["customer", "barber"]),
    "I": dict(name="Sains Rambut Yang Jarang Diketahui", subseries="Sains Rambut", style="2d-motion",
              group="edu", format="A", duration=[30, 60], voice="pendidikan", renderer="siri-style2",
              animation="Scientific animation, keratan rentas & diagram animasi", env=["science-lab", "microscopic-hair"], chars=["scientist"]),
    "J": dict(name="Kebersihan & Keselamatan Barbershop", subseries="Barber Bersih, Pelanggan Selamat", style="2d-motion",
              group="edu", format="G", duration=[30, 60], voice="pendidikan", renderer="siri-style2",
              animation="Scientific explainer, infografik & demonstrasi animasi", env=["premium-barbershop", "science-lab"], chars=["scientist", "barber"]),
    "K": dict(name="Teknik & Ilmu Profesional Barber", subseries="Akademi Barber", style="2d-motion",
              group="edu", format="F", duration=[45, 90], voice="pendidikan", renderer="siri-style2",
              animation="Technical illustration, demonstrasi langkah demi langkah", env=["training-academy", "competition-stage"], chars=["barber", "junior"]),
    "L": dict(name="Realiti Kewangan & Pengurusan Perniagaan", subseries="Bisnes Di Sebalik Gunting", style="stickman",
              group="biz", format="C", duration=[45, 90], voice="perniagaan", renderer="siri-biz",
              animation="Stickman premium, carta kewangan, simulasi perniagaan", env=["financial-space", "business-office"], chars=["owner", "mentor"]),
    "M": dict(name="Teknologi, AI & Digitalisasi Barbershop", subseries="Barber Digital", style="tech",
              group="tech", format="J", duration=[30, 90], voice="teknologi", renderer="siri-biz",
              animation="Futuristic motion graphics, animasi UI & dashboard", env=["digital-barbershop", "dashboard"], chars=["digital-expert", "owner"]),
    "N": dict(name="Pendidikan TVET & Masa Depan Kerjaya", subseries="Dari Kemahiran Ke Kejayaan", style="2.5d-story",
              group="story", format="H", duration=[45, 90], voice="motivasi", renderer="siri-style2",
              animation="Inspirational 2.5D, visual laluan kerjaya", env=["classroom", "training-academy"], chars=["junior", "mentor"]),
    "O": dict(name="Kisah Kehidupan & Penceritaan Beremosi", subseries="Kisah Di Sebalik Gunting", style="2.5d-story",
              group="story", format="D", duration=[60, 120], voice="emosi", renderer="siri-biz",
              animation="Cinematic 2.5D, watak faceless, pencahayaan dramatik", env=["cinematic-space", "family-home", "neighbourhood-barbershop"], chars=["narrator", "barber", "owner"]),
    "P": dict(name="Situasi Komedi & Sindiran Industri", subseries="Drama Barbershop", style="stickman",
              group="fun", format="E", duration=[15, 30], voice="komedi", renderer="siri-biz",
              animation="Cartoon comedy, stickman premium, timing komedi", env=["neighbourhood-barbershop", "premium-barbershop"], chars=["barber", "customer", "owner"]),
    "Q": dict(name="Gaya Hidup, Disiplin & Pembangunan Diri Lelaki", subseries="Lelaki Berkualiti", style="2d-motion",
              group="psy", format="I", duration=[45, 90], voice="motivasi", renderer="siri-style2",
              animation="Cinematic minimalist, lifestyle motion graphics", env=["minimalist-studio", "urban-malaysia"], chars=["customer", "mentor"]),
}

NEW = {
    "H": ["Kenapa lelaki sanggup menunggu barber kegemaran mereka?",
          "Kenapa pelanggan takut mencuba barber baharu?",
          "Kenapa lelaki suka bercerita masalah hidup kepada barber?",
          "Bagaimana pengalaman pertama menentukan kesetiaan pelanggan?",
          "Kenapa pelanggan sanggup membayar lebih untuk layanan yang baik?",
          "Kenapa sesetengah pelanggan tidak mengadu tetapi terus menghilang?",
          "Bagaimana muzik mempengaruhi pengalaman pelanggan di barbershop?",
          "Adakah bau kedai mempengaruhi persepsi pelanggan?",
          "Kenapa pelanggan lebih mempercayai cadangan rakan berbanding iklan?",
          "Kenapa sesetengah lelaki pergi ke barbershop apabila mengalami tekanan?"],
    "I": ["Bagaimana rambut tumbuh dari dalam kulit kepala?",
          "Adakah rambut manusia sebenarnya mempunyai tiga lapisan?",
          "Kenapa rambut menjadi kerinting atau lurus?",
          "Kenapa rambut berubah tekstur apabila basah?",
          "Apakah yang berlaku kepada rambut apabila terkena haba berlebihan?",
          "Kenapa rambut bercabang di bahagian hujung?",
          "Bagaimana genetik menentukan jenis rambut seseorang?",
          "Kenapa rambut menjadi mengembang selepas dikeringkan?",
          "Apakah peranan melanin dalam menentukan warna rambut?",
          "Kenapa rambut di bahagian kepala dan janggut mempunyai tekstur berbeza?"],
    "J": ["Apakah yang berlaku jika mesin gunting rambut tidak dibersihkan?",
          "Bolehkah jangkitan kulit merebak melalui peralatan barber?",
          "Perbezaan antara membersihkan, membasmi kuman dan mensterilkan peralatan.",
          "Kenapa barber perlu menukar pisau cukur bagi setiap pelanggan?",
          "Bagaimana bakteria boleh terkumpul pada sikat rambut?",
          "Kenapa penggunaan tuala bersih sangat penting?",
          "Apakah fungsi kertas pelindung leher di barbershop?",
          "Kenapa kulit kepala terasa gatal selepas menggunting rambut?",
          "Apakah tanda-tanda barbershop mengamalkan kebersihan yang baik?",
          "Apa yang perlu dilakukan jika kulit kepala terluka ketika menggunting rambut?"],
    "K": ["Apakah fungsi sebenar clipper lever?",
          "Perbezaan antara clipper, trimmer dan foil shaver.",
          "Bagaimana teknik Scissor Over Comb berfungsi?",
          "Kenapa garisan fade sukar dihilangkan?",
          "Apakah perbezaan antara Taper dan Fade?",
          "Bagaimana arah pertumbuhan rambut mempengaruhi potongan?",
          "Apakah fungsi guard pada mesin gunting rambut?",
          "Kenapa konsultasi rambut penting sebelum memulakan potongan?",
          "Apakah perbezaan antara tekstur, panjang dan volume rambut?",
          "Bagaimana juri profesional menilai hasil potongan rambut dalam pertandingan?"],
    "L": ["Jualan RM30,000 sebulan, tetapi berapa keuntungan sebenar?",
          "Buka cawangan kedua: Peluang atau perangkap?",
          "Apakah yang berlaku apabila seorang pekerja membawa pergi pelanggannya?",
          "Kenapa pemilik perniagaan tidak boleh menggunakan semua duit jualan?",
          "Bagaimana menentukan harga servis gunting rambut?",
          "Berapa orang pelanggan diperlukan untuk mencapai titik pulang modal?",
          "Barbershop murah berbanding barbershop premium.",
          "Kenapa setiap kerusi barber yang kosong mempunyai kos?",
          "Bagaimana meningkatkan jualan tanpa menaikkan harga gunting rambut?",
          "Kenapa pemilik barbershop perlu mempunyai dana kecemasan?"],
    "M": ["Kenapa barbershop moden memerlukan sistem POS?",
          "Bagaimana sistem POS membantu mengurangkan ketirisan wang?",
          "Tempahan dalam talian atau pelanggan walk-in?",
          "Bagaimana AI boleh membantu pemilik barbershop?",
          "Bagaimana sistem giliran digital berfungsi?",
          "Kenapa rekod pelanggan merupakan aset perniagaan?",
          "Bagaimana pemilik menguruskan beberapa cawangan melalui telefon?",
          "Bagaimana sistem kesetiaan digital meningkatkan pelanggan berulang?",
          "Apa yang berlaku jika barbershop kehilangan semua rekod jualannya?",
          "Adakah robot akan menggantikan barber pada masa hadapan?"],
    "N": ["Tidak cemerlang dalam akademik, adakah masa depan sudah berakhir?",
          "Apakah itu pendidikan TVET?",
          "Apakah laluan pendidikan untuk menjadi barber profesional di Malaysia?",
          "Apakah perbezaan antara SKM, DKM dan DLKM?",
          "Bagaimana kemahiran boleh mengubah kehidupan seseorang?",
          "Kenapa ibu bapa tidak sepatutnya memandang rendah pendidikan kemahiran?",
          "Adakah seorang barber boleh melanjutkan pengajian ke peringkat sarjana?",
          "Bagaimana seorang barber boleh menjadi tenaga pengajar?",
          "Apakah peluang kerjaya dalam industri rambut selain menggunting?",
          "Bagaimana membina kerjaya barber bertaraf antarabangsa?"],
    "O": ["Gunting pertama yang mengubah kehidupan seorang pemuda.",
          "Seorang ayah yang membesarkan keluarganya dengan menggunting rambut.",
          "Daripada pelajar tercicir kepada usahawan berjaya.",
          "Kisah seorang pekerja yang terlalu cepat mahu menjadi bos.",
          "Barber yang kehilangan segalanya tetapi bangkit semula.",
          "Seorang pelanggan yang mengubah pandangan hidup seorang barber.",
          "Apabila sahabat menjadi rakan kongsi perniagaan.",
          "Pengorbanan yang tidak dilihat di sebalik sebuah perniagaan.",
          "Kisah seorang anak yang meneruskan legasi kedai gunting ayahnya.",
          "Kejayaan yang mengambil masa sepuluh tahun untuk dibina."],
    "P": ["Bila pelanggan tunjuk gambar rambut artis Korea.",
          "Bila pelanggan tertidur semasa gunting rambut.",
          "Bila pelanggan datang lima minit sebelum kedai tutup.",
          "Bila pelanggan minta diskaun selepas selesai gunting.",
          "Bila mak pelanggan suruh potong pendek, tetapi anak mahu simpan panjang.",
          "Bila pelanggan kata, “Barber saya sebelum ini buat lain.”",
          "Bila barber baharu menerima pelanggan pertama.",
          "Bila pelanggan bergerak setiap kali barber mahu membuat garisan.",
          "Bila pelanggan kata sedang dalam perjalanan tetapi belum keluar rumah.",
          "Bila pemilik barbershop cuba mengambil cuti sehari."],
    "Q": ["Kenapa lelaki perlu menjaga penampilan walaupun sudah berkahwin?",
          "Perbezaan antara nampak mahal dan berpakaian mahal.",
          "Bagaimana membina keyakinan tanpa menjadi sombong?",
          "Kenapa kebersihan diri mencerminkan disiplin seseorang?",
          "Lima tabiat yang boleh meningkatkan imej profesional lelaki.",
          "Kenapa lelaki perlu belajar menguruskan emosi?",
          "Perbezaan antara bekerja keras dan bekerja secara sistematik.",
          "Kenapa kemahiran berkomunikasi penting untuk seorang lelaki?",
          "Bagaimana disiplin kecil boleh mengubah masa depan seseorang?",
          "Berhenti membandingkan perjalanan hidup anda dengan orang lain."],
}

# Owner's 15 priority titles (brief section 4), matched to topic ids by title text.
PRIORITY = ["Kenapa lelaki suka bercerita masalah hidup kepada barber",
            "Apakah yang berlaku jika mesin gunting rambut tidak dibersihkan",
            "Jualan RM30,000 sebulan, tetapi berapa keuntungan sebenar",
            "Kenapa pekerja yang bagus meninggalkan majikan",
            "Tidak cemerlang dalam akademik, adakah masa depan sudah berakhir",
            "Kenapa sesetengah pelanggan tidak mengadu tetapi terus menghilang",
            "Buka cawangan kedua: Peluang atau perangkap",
            "Adakah robot akan menggantikan barber",
            "Kenapa tiang barber berwarna merah, putih dan biru",
            "Kenapa setiap kerusi barber yang kosong mempunyai kos",
            "Kenapa potongan rambut anda tidak sama seperti dalam gambar",
            "Perbezaan antara nampak mahal dan berpakaian mahal",
            "Adakah seorang barber boleh melanjutkan pengajian ke peringkat sarjana",
            "Pengorbanan yang tidak dilihat di sebalik sebuah perniagaan",
            "Bagaimana juri profesional menilai hasil potongan rambut"]

# Topics whose facts must be sourced and checked before publishing (science, health, hygiene, TVET, psychology,
# competitions, product claims). Business numbers are labelled "contoh ilustrasi" instead.
# Hand-picked formats where the title rule picks the wrong one.
FORMAT_OVERRIDES = {"Kenapa rambut menjadi kerinting atau lurus?": "A",
                    "Kenapa pelanggan lebih mempercayai cadangan rakan berbanding iklan?": "A"}

FACT_CHECK_CATS = {"A", "E", "F", "H", "I", "J", "K", "N"}


def norm(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())


def pick_format(cat, title):
    """Storytelling format chosen from the title first, then the category default (brief section 7)."""
    t = title.lower()
    if re.search(r"^(perbezaan|.* atau .*\?$|.*berbanding)|\bvs\b", t) or " atau " in t and cat not in ("O", "P"):
        return "F"
    if re.search(r"^(apakah yang berlaku|apa yang berlaku|apa akan berlaku)", t) or t.startswith("adakah robot"):
        return "G"
    if cat == "A" and t.startswith(("adakah", "betulkah", "benarkah")):
        return "B"
    if cat in ("L", "D") and re.search(r"rm\d|berapa|harga|kos|untung|modal|dana", t):
        return "C"
    if cat == "Q" and t.startswith(("bagaimana disiplin", "kenapa lelaki perlu menjaga")):
        return "J"
    return CATS[cat]["format"]


def main():
    db = json.load(open(TOPICS))
    db.setdefault("version", "2.0")
    db["version"] = "2.0"
    db["groups"] = GROUPS
    if "mix" in db and "mix_v1" not in db:
        db["mix_v1"] = db.pop("mix")
    db["mix"] = {g: v["share"] for g, v in GROUPS.items()}
    if "weekday_plan" in db and "weekday_plan_v1" not in db:
        db["weekday_plan_v1"] = db["weekday_plan"]
    # Weekday themes (brief section 14); the planner picks within these by strategy-group balance.
    db["weekday_plan"] = {"Mon": ["A", "I"], "Tue": ["D", "L"], "Wed": ["H", "Q", "B"], "Thu": ["E", "M", "K", "N"],
                          "Fri": ["P", "C"], "Sat": ["F", "J"], "Sun": ["G", "O"]}
    for c, meta in CATS.items():
        cur = db["categories"].setdefault(c, {})
        for k in ("name", "subseries", "style"):
            if k in meta and k not in cur:
                cur[k] = meta[k]
        for k in ("group", "format", "duration", "voice", "renderer", "animation", "env", "chars"):
            cur[k] = meta[k]
    have = {norm(t["title"]) for t in db["topics"]}
    nid = max(t["id"] for t in db["topics"]) + 1
    added = 0
    for c in "HIJKLMNOPQ":
        for title in NEW[c]:
            if norm(title) in have:
                continue
            meta = db["categories"][c]
            db["topics"].append(dict(id=nid, category=c, category_name=meta["name"], subseries=meta["subseries"],
                                     style=meta["style"], title=title, status="Idea", slug=None,
                                     needs_fact_check=c in FACT_CHECK_CATS))
            have.add(norm(title)); nid += 1; added += 1
    for t in db["topics"]:
        meta = db["categories"][t["category"]]
        t.setdefault("group", meta["group"])
        t.setdefault("format", pick_format(t["category"], t["title"]))
        if t["title"] in FORMAT_OVERRIDES:
            t["format"] = FORMAT_OVERRIDES[t["title"]]
        t.setdefault("sources", [])
        t.setdefault("history", [])
    # priority ranks
    for t in db["topics"]:
        t.pop("priority", None)
    for rank, p in enumerate(PRIORITY, 1):
        hit = [t for t in db["topics"] if norm(p) in norm(t["title"]) or norm(t["title"]).rstrip("") .startswith(norm(p)[:40])]
        if hit:
            hit[0]["priority"] = rank
        else:
            print("priority title not found:", p)
    ids = [t["id"] for t in db["topics"]]
    assert len(ids) == len(set(ids)), "duplicate ids"
    assert len({norm(t["title"]) for t in db["topics"]}) == len(db["topics"]), "duplicate titles"
    json.dump(db, open(TOPICS, "w"), ensure_ascii=False, indent=1)
    print(f"added {added}; total {len(db['topics'])} topics in {len(db['categories'])} categories")


if __name__ == "__main__":
    main()
