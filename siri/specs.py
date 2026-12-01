# Elas Barbershop tips series: one entry per video.
# Scene types: hook, point, rows, compare, tip, cta; business/story: shop, chart, split, morph, follow (tools/style_biz.py).
# Optional "tts" on a scene overrides the spoken text (e.g. to add <break> tags) while captions use "vo". Each scene has one voiceover line ("vo").
# Cue words ("cs", "cue") are words in the voiceover that trigger an on-screen element.

def hook(vo, lines, hl, icon, sub): return dict(t="hook", vo=vo, lines=lines, hl=hl, icon=icon, sub=sub)
def point(vo, title, sub, icon, cs=None): return dict(t="point", vo=vo, title=title, sub=sub, icon=icon, cs=cs)
def tip(vo, title, sub, icon="check", cs=None): return dict(t="tip", vo=vo, title=title, sub=sub, icon=icon, cs=cs)
def rows(vo, head, items): return dict(t="rows", vo=vo, head=head, items=items)
def row(icon, label, desc, cue): return dict(icon=icon, label=label, desc=desc, cue=cue)
def compare(vo, L, R): return dict(t="compare", vo=vo, L=L, R=R)
def side(label, icon, items, cue): return dict(label=label, icon=icon, items=items, cue=cue)
def cta(vo, ask, word, reply): return dict(t="cta", vo=vo, ask=ask, word=word, reply=reply)

A, B, C = "TIPS RAMBUT", "GAYA LELAKI", "REALITI BARBER"
BASE_TT = ["#elasbarbershop", "#fyp"]
BASE_IG = ["#elasbarbershop", "#barbershopmalaysia", "#reelsmalaysia"]

VIDEOS = [
 dict(slug="01-air-panas-sejuk", series=A, music="lofi",
  tags=["#tipsrambut", "#rambutsihat", "#penjagaanrambut", "#hairtipsmalaysia", "#lelakimalaysia"],
  scenes=[
   hook("Air panas atau air sejuk? Mana lebih baik untuk rambut anda?", ["AIR PANAS", "ATAU", "AIR SEJUK?"], [2], "shower", "Mana lebih baik untuk rambut?"),
   compare("Air panas memang selesa, tapi boleh buang minyak semula jadi dan buat kulit kepala kering. Air sejuk lebih lembut, tapi kurang berkesan tanggalkan minyak dan kotoran.",
     side("AIR PANAS", "steam", [("-", "Buang minyak semula jadi"), ("-", "Kulit kepala kering")], "panas"),
     side("AIR SEJUK", "snow", [("+", "Lebih lembut"), ("-", "Kurang tanggal minyak")], "sejuk")),
   tip("Jawapannya, guna air suam untuk syampu. Ia bersihkan tanpa buat kulit kepala terlalu kering.", ["GUNA", "AIR SUAM"], "Untuk syampu & cuci kulit kepala", "thermo", "bersihkan"),
   tip("Kemudian, bilas akhir dengan air sejuk. Ramai rasa rambut nampak lebih licin dan kemas.", ["BILAS AKHIR", "AIR SEJUK"], "Rambut nampak lebih licin & kemas", "drop", "ramai"),
   cta("Ada soalan pasal rambut? Komen RAMBUT, kami jawab.", ["Ada soalan", "pasal rambut?"], "RAMBUT", "Kami jawab!"),
  ]),
 dict(slug="02-kulit-kepala-berminyak", series=A, music="lofi",
  tags=["#kulitkepala", "#rambutberminyak", "#tipsrambut", "#hairtipsmalaysia", "#penjagaanrambut"],
  scenes=[
   hook("Kenapa kulit kepala cepat berminyak, walaupun baru cuci pagi tadi?", ["KENAPA KULIT", "KEPALA CEPAT", "BERMINYAK?"], [2], "oil", "Walaupun baru cuci pagi tadi"),
   point("Pertama, faktor semula jadi. Hormon dan genetik buat sesetengah orang memang lebih berminyak.", ["HORMON &", "GENETIK"], "Ada orang memang lebih berminyak", "dna", "hormon"),
   point("Kedua, cuaca panas dan peluh. Di Malaysia, ini memang biasa.", ["CUACA PANAS", "& PELUH"], "Biasa di cuaca Malaysia", "sun", "malaysia"),
   point("Ketiga, selalu sentuh rambut. Minyak dari tangan pindah ke rambut.", ["SELALU SENTUH", "RAMBUT"], "Minyak tangan pindah ke rambut", "hand", "minyak"),
   point("Keempat, produk berat yang tak dibilas sampai bersih.", ["PRODUK", "TAK DIBILAS"], "Pomade & gel berat tertinggal", "jar", "dibilas"),
   tip("Tipnya, guna syampu lembut, air suam, dan tukar sarung bantal selalu.", ["SYAMPU LEMBUT", "+ AIR SUAM"], "Dan tukar sarung bantal selalu", "check", "tukar"),
   cta("Nak tahu produk yang sesuai? Komen MINYAK, kami cadangkan.", ["Nak produk", "yang sesuai?"], "MINYAK", "Kami cadangkan!"),
  ]),
 dict(slug="03-stres-rambut-gugur", series=A, music="lofi",
  tags=["#rambutgugur", "#stres", "#tipsrambut", "#kesihatanrambut", "#hairtipsmalaysia"],
  scenes=[
   hook("Adakah tekanan hidup boleh menyebabkan rambut gugur?", ["STRES BOLEH", "BUAT RAMBUT", "GUGUR?"], [2], "stress", "Ini jawapannya"),
   point("Ya, boleh. Tekanan yang teruk boleh buat lebih banyak rambut masuk fasa rehat, kemudian gugur.", ["YA,", "BOLEH"], "Lebih banyak rambut masuk fasa rehat", "hairfall", "tekanan"),
   point("Biasanya, rambut mula gugur dua hingga tiga bulan selepas tempoh tertekan.", ["2–3 BULAN", "KEMUDIAN"], "Gugur selalunya datang lewat", "calendar", "bulan"),
   point("Berita baiknya, ia selalunya sementara, dan rambut boleh tumbuh semula.", ["SELALUNYA", "SEMENTARA"], "Rambut boleh tumbuh semula", "sprout", "tumbuh"),
   tip("Tidur cukup, makan seimbang, dan kalau gugur berterusan, jumpa doktor.", ["TIDUR CUKUP,", "MAKAN SEIMBANG"], "Gugur berterusan? Jumpa doktor.", "check", "berterusan"),
   cta("Pernah alami? Komen GUGUR, kami kongsi lebih banyak tips.", ["Pernah alami", "rambut gugur?"], "GUGUR", "Kami kongsi tips!"),
  ]),
 dict(slug="04-gaya-ikut-bentuk-muka", series=B, music="lofi",
  tags=["#gayarambut", "#bentukmuka", "#rambutlelaki", "#menshairstyle", "#haircutmalaysia"],
  scenes=[
   hook("Gaya rambut yang sama boleh nampak lain pada muka yang berbeza. Ini cara pilih.", ["PILIH GAYA", "IKUT BENTUK", "MUKA"], [2], "face-oval", "5 bentuk, 5 pilihan"),
   point("Muka bujur. Bertuah, hampir semua gaya sesuai.", ["MUKA", "BUJUR"], "Hampir semua gaya sesuai", "face-oval", "hampir"),
   point("Muka bulat. Pilih tepi pendek dan volume di atas, macam quiff atau fade.", ["MUKA", "BULAT"], "Tepi pendek, volume atas: quiff, fade", "face-round", "tepi"),
   point("Muka segi empat. Textured crop atau side part nampak kemas dan maskulin.", ["MUKA SEGI", "EMPAT"], "Textured crop, side part", "face-square", "textured"),
   point("Muka bentuk hati. Fringe atau rambut panjang sederhana, untuk imbangkan dahi yang luas.", ["MUKA BENTUK", "HATI"], "Fringe, panjang sederhana", "face-heart", "fringe"),
   point("Muka panjang. Elakkan terlalu tinggi di atas. Fringe dan tepi yang sedikit penuh lebih sesuai.", ["MUKA", "PANJANG"], "Elak terlalu tinggi; fringe lebih sesuai", "face-long", "elakkan"),
   cta("Tak pasti bentuk muka anda? Komen MUKA, kami bantu.", ["Tak pasti", "bentuk muka?"], "MUKA", "Kami bantu nilai!"),
  ]),
 dict(slug="05-gaya-nampak-muda", series=B, music="lofi",
  tags=["#gayarambut", "#rambutlelaki", "#menshairstyle", "#haircutmalaysia", "#nampakmuda"],
  scenes=[
   hook("Lima gaya rambut yang boleh buat lelaki nampak lebih muda dan segar.", ["5 GAYA", "NAMPAK LEBIH", "MUDA"], [2], "star", "Segar & kemas"),
   point("Satu, textured crop. Ringkas, bertekstur, dan senang urus.", ["TEXTURED", "CROP"], "Ringkas & senang urus", "cut-crop", "ringkas"),
   point("Dua, quiff. Volume di depan beri tenaga pada wajah.", ["QUIFF"], "Volume depan, wajah lebih bertenaga", "cut-quiff", "volume"),
   point("Tiga, side part dengan low fade. Kemas, sesuai untuk kerja.", ["SIDE PART +", "LOW FADE"], "Kemas untuk kerja", "cut-sidepart", "kemas"),
   point("Empat, crew cut. Pendek, bersih, dan sentiasa nampak terurus.", ["CREW", "CUT"], "Pendek & sentiasa terurus", "cut-crew", "pendek"),
   point("Lima, messy fringe. Santai dan muda, sesuai untuk dahi yang luas.", ["MESSY", "FRINGE"], "Santai, sesuai dahi luas", "cut-fringe", "santai"),
   cta("Yang mana sesuai untuk anda? Komen MUDA, kami cadangkan.", ["Nak cuba", "yang mana?"], "MUDA", "Kami cadangkan!"),
  ]),
 dict(slug="06-kenapa-tak-sama-gambar", series=B, music="lofi",
  tags=["#haircut", "#rambutlelaki", "#barberlife", "#haircutmalaysia", "#tipsrambut"],
  scenes=[
   hook("Bawa gambar ke barber, tapi hasilnya tak sama? Ini sebabnya.", ["KENAPA TAK", "SAMA MACAM", "GAMBAR?"], [2], "photo", "4 sebab utama"),
   point("Pertama, jenis rambut berbeza. Tebal, nipis, lurus atau kerinting, semuanya beri hasil lain.", ["JENIS RAMBUT", "BERBEZA"], "Tebal, nipis, lurus, kerinting", "hair-texture", "tebal"),
   point("Kedua, bentuk kepala dan muka tak sama dengan model dalam gambar.", ["BENTUK KEPALA", "LAIN"], "Tak sama dengan model", "face-oval", "model"),
   point("Ketiga, gambar dah di-styling, ada lampu cantik, kadang-kadang diedit.", ["GAMBAR DAH", "DI-STYLING"], "Lampu, produk, kadang diedit", "camera", "lampu"),
   point("Keempat, rambut anda mungkin belum cukup panjang untuk gaya itu.", ["PANJANG", "TAK CUKUP"], "Perlu tunggu rambut tumbuh", "ruler", "panjang"),
   tip("Tipnya, bawa gambar, dan tanya barber apa yang realistik untuk rambut anda.", ["TANYA APA YANG", "REALISTIK"], "Gambar + bincang = hasil lebih tepat", "chat", "tanya"),
   cta("Ada gambar gaya idaman? Komen GAMBAR, kami bantu nilai.", ["Ada gaya", "idaman?"], "GAMBAR", "Kami bantu nilai!"),
  ]),
 dict(slug="07-low-mid-high-fade", series=B, music="lofi",
  tags=["#fade", "#lowfade", "#midfade", "#highfade", "#haircutmalaysia", "#menshairstyle"],
  scenes=[
   hook("Low fade, mid fade, high fade. Apa bezanya?", ["LOW, MID", "ATAU HIGH", "FADE?"], [2], "clipper", "Bezanya pada ketinggian"),
   rows("Low fade bermula sedikit atas telinga, nampak halus dan profesional. Mid fade bermula di paras pelipis, lebih seimbang. High fade bermula tinggi, dekat bahagian atas kepala, nampak berani dan kontras.",
     "Fade bermula di mana?",
     [row("fade-low", "LOW FADE", "Sedikit atas telinga. Halus & profesional.", "low"),
      row("fade-mid", "MID FADE", "Paras pelipis. Seimbang.", "mid"),
      row("fade-high", "HIGH FADE", "Tinggi, dekat atas. Berani & kontras.", "high")]),
   tip("Pertama kali cuba? Mula dengan low atau mid fade dulu.", ["MULA DENGAN", "LOW / MID"], "Untuk kali pertama", "check", "mula"),
   cta("Anda geng fade yang mana? Komen low, mid atau high.", ["Anda geng", "fade mana?"], "MID", "Kami tunggu!"),
  ]),
 dict(slug="08-gaya-rambut-nipis", series=B, music="lofi",
  tags=["#rambutnipis", "#gayarambut", "#rambutlelaki", "#menshairstyle", "#haircutmalaysia"],
  scenes=[
   hook("Rambut nipis? Gaya yang betul boleh buat ia nampak lebih penuh.", ["RAMBUT", "NIPIS?"], [1], "hair-thin", "Gaya betul, nampak lebih penuh"),
   point("Satu, potong lebih pendek. Crew cut atau buzz cut buat rambut nampak lebih tebal.", ["POTONG LEBIH", "PENDEK"], "Crew cut, buzz cut", "cut-crew", "crew"),
   point("Dua, textured crop. Tekstur di atas sorok bahagian yang jarang.", ["TEXTURED", "CROP"], "Tekstur sorok bahagian jarang", "cut-crop", "tekstur"),
   point("Tiga, tepi pendek. Bila tepi rapat, bahagian atas nampak lebih penuh.", ["TEPI", "PENDEK"], "Atas nampak lebih penuh", "clipper", "bila"),
   point("Empat, guna produk matte, bukan gel berkilat yang buat rambut nampak melekat.", ["PRODUK", "MATTE"], "Elak gel berkilat", "jar", "bukan"),
   cta("Rambut anda nipis juga? Komen NIPIS, kami cadangkan gaya.", ["Rambut anda", "nipis juga?"], "NIPIS", "Kami cadangkan!"),
  ]),
 dict(slug="09-lima-kesilapan-lelaki", series=B, music="lofi",
  tags=["#grooming", "#penampilan", "#lelakimalaysia", "#mensgrooming", "#tipslelaki"],
  scenes=[
   hook("Lima kesilapan lelaki bila jaga penampilan. Anda buat yang mana?", ["5 KESILAPAN", "LELAKI"], [0], "cross", "Bila jaga penampilan"),
   point("Satu, tunggu terlalu lama untuk potong rambut.", ["TUNGGU", "TERLALU LAMA"], "Potongan hilang bentuk", "calendar", "potong"),
   point("Dua, janggut dan garisan leher tak dikemas.", ["JANGGUT", "TAK DIKEMAS"], "Garisan leher pun penting", "beard", "garisan"),
   point("Tiga, letak gel atau pomade terlalu banyak.", ["PRODUK", "TERLALU BANYAK"], "Sikit dah cukup", "jar", "terlalu"),
   point("Empat, abaikan kulit kepala dan kelemumur.", ["ABAIKAN", "KULIT KEPALA"], "Kelemumur jejas penampilan", "scalp", "kelemumur"),
   point("Lima, pilih gaya yang tak sesuai dengan bentuk muka.", ["GAYA TAK", "SESUAI MUKA"], "Pilih ikut bentuk muka", "face-oval", "bentuk"),
   cta("Anda pernah buat nombor berapa? Komen nombornya.", ["Anda pernah", "buat yang mana?"], "3", "Jom betulkan!"),
  ]),
 dict(slug="10-cantik-di-kedai", series=B, music="lofi",
  tags=["#stylingrambut", "#rambutlelaki", "#menshairstyle", "#tipsrambut", "#hairtipsmalaysia"],
  scenes=[
   hook("Kenapa rambut nampak cantik di kedai, tapi tak menjadi bila di rumah?", ["CANTIK DI", "KEDAI, TAPI", "DI RUMAH?"], [2], "mirror", "Ini sebabnya"),
   point("Pertama, barber guna blow dryer untuk bentuk rambut dari akar.", ["BLOW", "DRYER"], "Bentuk rambut dari akar", "hairdryer", "akar"),
   point("Kedua, produk dan jumlah yang betul.", ["PRODUK", "YANG BETUL"], "Jenis & jumlah", "jar", "jumlah"),
   point("Ketiga, teknik. Arah sikat dan cara letak produk.", ["TEKNIK", "STYLING"], "Arah sikat, cara letak produk", "comb", "arah"),
   tip("Tipnya, minta barber ajar cara styling. Tiga minit pun cukup.", ["MINTA BARBER", "AJAR"], "3 minit pun cukup", "chat", "tiga"),
   cta("Nak tips styling di rumah? Komen STYLING.", ["Nak tips", "styling?"], "STYLING", "Kami ajar!"),
  ]),
 dict(slug="11-berapa-kerap-potong", series=B, music="lofi",
  tags=["#haircut", "#rambutlelaki", "#grooming", "#haircutmalaysia", "#tipsrambut"],
  scenes=[
   hook("Berapa kerap lelaki perlu potong rambut?", ["BERAPA KERAP", "PERLU", "POTONG?"], [2], "calendar", "Bergantung pada gaya"),
   rows("Untuk fade dan rambut pendek, setiap dua hingga tiga minggu. Panjang sederhana, empat hingga enam minggu. Rambut panjang, enam hingga lapan minggu, untuk kemaskan hujung.",
     "Secara umum:",
     [row("fade-mid", "FADE / PENDEK", "Setiap 2–3 minggu", "fade"),
      row("cut-crop", "SEDERHANA", "Setiap 4–6 minggu", "sederhana"),
      row("cut-long", "PANJANG", "Setiap 6–8 minggu", "panjang")]),
   tip("Ada janggut? Kemaskan setiap satu hingga dua minggu.", ["JANGGUT:", "1–2 MINGGU"], "Supaya garisan kekal kemas", "beard", "kemaskan"),
   cta("Bila kali terakhir anda potong? Komen POTONG.", ["Bila kali", "terakhir potong?"], "POTONG", "Jom tempah slot!"),
  ]),
 dict(slug="12-janggut-ikut-muka", series=B, music="lofi",
  tags=["#janggut", "#beardstyle", "#grooming", "#mensgrooming", "#lelakimalaysia"],
  scenes=[
   hook("Janggut yang sesuai boleh ubah bentuk wajah anda. Ini panduannya.", ["JANGGUT", "IKUT BENTUK", "MUKA"], [0], "beard", "Panduan ringkas"),
   point("Muka bulat. Janggut lebih panjang di dagu, tepi pendek, supaya nampak lebih panjang.", ["MUKA", "BULAT"], "Panjang di dagu, tepi pendek", "face-round-b", "tepi"),
   point("Muka segi empat. Janggut penuh dengan hujung dibulatkan, untuk lembutkan rahang.", ["MUKA SEGI", "EMPAT"], "Penuh, hujung dibulatkan", "face-square-b", "hujung"),
   point("Muka panjang. Tepi lebih penuh, dagu lebih pendek.", ["MUKA", "PANJANG"], "Tepi penuh, dagu pendek", "face-long-b", "tepi"),
   point("Muka bentuk hati. Janggut penuh di dagu, untuk imbangkan dagu yang runcing.", ["MUKA BENTUK", "HATI"], "Penuh di dagu", "face-heart-b", "janggut"),
   cta("Nak bentuk janggut yang sesuai? Komen JANGGUT.", ["Nak janggut", "yang kemas?"], "JANGGUT", "Kami bantu!"),
  ]),
 dict(slug="13-rambut-dan-keyakinan", series=B, music="lofi",
  tags=["#keyakinandiri", "#gayarambut", "#grooming", "#lelakimalaysia", "#motivasi"],
  scenes=[
   hook("Potongan rambut boleh ubah keyakinan diri. Kenapa?", ["RAMBUT &", "KEYAKINAN", "DIRI"], [1], "confident", "Kenapa ia berkait?"),
   point("Pertama, bila nampak kemas, ramai rasa lebih yakin, dan ia nampak pada postur dan senyuman.", ["NAMPAK KEMAS,", "RASA YAKIN"], "Nampak pada postur & senyuman", "mirror", "postur"),
   point("Kedua, tanggapan pertama. Rambut antara benda pertama yang orang perasan.", ["TANGGAPAN", "PERTAMA"], "Antara yang orang perasan dulu", "person", "rambut"),
   point("Ketiga, gaya yang sesuai kurang leceh. Anda tak perlu risau tentang rambut sepanjang hari.", ["KURANG", "RISAU"], "Gaya sesuai, kurang leceh", "clock", "risau"),
   cta("Anda rasa paling yakin bila? Komen YAKIN.", ["Bila anda", "paling yakin?"], "YAKIN", "Lepas potong, kan?"),
  ]),
 dict(slug="14-apa-barber-nak-anda-tahu", series=C, music="trap",
  tags=["#barberlife", "#barbermalaysia", "#realitibarber", "#haircut", "#barbershop"],
  scenes=[
   hook("Lima perkara yang barber nak sangat pelanggan tahu.", ["APA BARBER", "NAK ANDA", "TAHU"], [2], "scissors", "5 perkara"),
   point("Satu, bawa gambar. Ia lebih jelas daripada penerangan panjang.", ["BAWA", "GAMBAR"], "Lebih jelas dari penerangan", "photo", "jelas"),
   point("Dua, beritahu rutin anda. Guna produk atau tak, dan berapa kerap styling.", ["BERITAHU", "RUTIN ANDA"], "Produk, styling, kerja", "chat", "produk"),
   point("Tiga, datang tepat pada masa temujanji.", ["DATANG", "TEPAT MASA"], "Supaya tak kejar masa", "clock", "temujanji"),
   point("Empat, cakap awal kalau nak ubah sesuatu. Lebih awal, lebih mudah.", ["CAKAP", "AWAL-AWAL"], "Lebih awal, lebih mudah ubah", "mirror", "lebih"),
   point("Lima, kalau tak puas hati, beritahu. Barber yang baik nak betulkan.", ["TAK PUAS HATI?", "BERITAHU"], "Barber yang baik nak betulkan", "thumb", "barber"),
   cta("Ada soalan untuk barber? Komen BARBER, kami jawab.", ["Ada soalan", "untuk barber?"], "BARBER", "Kami jawab!"),
  ]),
 dict(slug="15-potong-sikit-sahaja", series=C, music="trap",
  tags=["#barberlife", "#potongsikit", "#barbermalaysia", "#haircut", "#lawak"],
  scenes=[
   hook("Pelanggan cakap, potong sikit sahaja ya. Barber pula tertanya, sikit tu berapa?", ['"POTONG SIKIT', 'SAHAJA."'], [1], "scissors", "Sikit tu berapa?"),
   point("Masalahnya, sikit bagi setiap orang tak sama. Ada yang maksudkan satu sentimeter, ada yang lima.", ['"SIKIT"', "TAK SAMA"], "1 cm? 5 cm?", "ruler", "sentimeter"),
   point("Jadi, tunjuk dengan jari berapa panjang nak buang.", ["TUNJUK", "DENGAN JARI"], "Berapa panjang nak buang", "hand", "berapa"),
   point("Atau sebut nombor clipper untuk bahagian tepi.", ["SEBUT NOMBOR", "CLIPPER"], "Contoh: nombor 2 di tepi", "clipper", "bahagian"),
   point("Paling senang, tunjuk gambar rambut masa baru potong dulu.", ["TUNJUK", "GAMBAR LAMA"], "Masa baru potong dulu", "photo", "gambar"),
   cta("Pernah cakap potong sikit je? Komen SIKIT.", ["Pernah cakap", "potong sikit?"], "SIKIT", "Kami faham!"),
  ]),
 dict(slug="16-kenapa-potong-lama", series=C, music="trap",
  tags=["#barberlife", "#fade", "#barbermalaysia", "#haircut", "#detail"],
  scenes=[
   hook("Kenapa barber ambil masa lama untuk satu potongan?", ["KENAPA", "POTONG", "LAMA SANGAT?"], [2], "clock", "Ini yang berlaku"),
   point("Pertama, konsultasi. Faham apa yang anda nak sebelum mula.", ["KONSULTASI"], "Faham kehendak anda dulu", "chat", "faham"),
   point("Kedua, blending fade perlukan banyak lapisan supaya licin tanpa garisan.", ["BLENDING", "FADE"], "Licin tanpa garisan", "clipper", "licin"),
   point("Ketiga, semak kiri dan kanan supaya simetri.", ["KIRI-KANAN", "SIMETRI"], "Semak berulang kali", "mirror", "simetri"),
   point("Keempat, detail. Garisan, leher, dan styling akhir.", ["DETAIL", "AKHIR"], "Garisan, leher, styling", "razor", "garisan"),
   cta("Anda lebih suka cepat atau kemas? Komen jawapan anda.", ["Cepat atau", "kemas?"], "KEMAS", "Kami setuju!"),
  ]),
 dict(slug="17-lima-jenis-pelanggan", series=C, music="trap",
  tags=["#barberlife", "#lawak", "#barbermalaysia", "#pelanggan", "#barbershop"],
  scenes=[
   hook("Lima jenis pelanggan di barbershop. Anda yang mana?", ["5 JENIS", "PELANGGAN"], [0], "person", "Anda yang mana?"),
   point("Satu, si ikut suka abang. Percaya penuh pada barber.", ['"IKUT SUKA', 'ABANG"'], "Percaya penuh", "thumb", "percaya"),
   point("Dua, si bawa sepuluh gambar, semua gaya lain-lain.", ["SI 10", "GAMBAR"], "Semua gaya lain-lain", "photo", "semua"),
   point("Tiga, si tidur. Duduk sahaja, terus lena.", ["SI", "TIDUR"], "Duduk, terus lena", "sleep", "duduk"),
   point("Empat, si bercerita. Sesi potong jadi sesi luahan.", ["SI", "BERCERITA"], "Sesi potong, sesi luahan", "talk", "sesi"),
   point("Lima, si potong sikit je. Kita dah tahu ceritanya.", ['SI "SIKIT', 'JE"'], "Kita dah tahu ceritanya", "scissors", "kita"),
   cta("Anda yang mana? Komen nombornya.", ["Anda", "yang mana?"], "2", "Haha, kami tahu!"),
  ]),
 dict(slug="18-kenapa-harga-naik", series=C, music="trap",
  tags=["#barberlife", "#barbermalaysia", "#hargagunting", "#barbershop", "#realitibarber"],
  scenes=[
   hook("Kenapa harga gunting rambut semakin naik?", ["KENAPA HARGA", "GUNTING", "NAIK?"], [2], "tag", "Kos di sebalik tabir"),
   point("Pertama, sewa kedai dan bil elektrik terus meningkat.", ["SEWA &", "BIL"], "Terus meningkat", "shop", "bil"),
   point("Kedua, alatan berkualiti. Clipper, blade, dan alat sterilisasi.", ["ALATAN", "BERKUALITI"], "Clipper, blade, sterilisasi", "clipper", "clipper"),
   point("Ketiga, produk penjagaan dan kebersihan yang lebih baik.", ["PRODUK &", "KEBERSIHAN"], "Untuk keselesaan anda", "spray", "kebersihan"),
   point("Keempat, kemahiran. Latihan dan pengalaman ambil masa bertahun.", ["KEMAHIRAN", "& LATIHAN"], "Bertahun-tahun belajar", "trophy", "latihan"),
   cta("Bagi anda, apa paling penting? Komen jawapan anda.", ["Apa paling", "penting?"], "KUALITI", "Kami setuju!"),
  ]),
 dict(slug="19-sebelum-pelanggan-datang", series=C, music="trap",
  tags=["#barberlife", "#behindthescenes", "#barbermalaysia", "#barbershop", "#kebersihan"],
  scenes=[
   hook("Apa yang berlaku di barbershop sebelum pelanggan pertama datang?", ["SEBELUM", "PELANGGAN", "DATANG"], [1], "shop", "Di sebalik tabir"),
   point("Mula-mula, kedai dibersihkan dan disusun.", ["BERSIH &", "SUSUN"], "Lantai, kerusi, cermin", "broom", "disusun"),
   point("Kemudian, semua alat dicuci dan disterilkan.", ["STERILKAN", "ALAT"], "Setiap alat, setiap hari", "spray", "disterilkan"),
   point("Clipper diminyakkan, dan blade diperiksa supaya tajam.", ["MINYAK &", "SEMAK BLADE"], "Supaya potongan licin", "clipper", "blade"),
   point("Akhir sekali, semak senarai temujanji hari itu.", ["SEMAK", "TEMUJANJI"], "Supaya semua tepat masa", "calendar", "temujanji"),
   cta("Nak tempah slot? Komen TEMPAH.", ["Nak tempah", "slot?"], "TEMPAH", "Kami bersedia!"),
  ]),
 dict(slug="20-barber-lama-vs-baru", series=C, music="trap",
  tags=["#barberlife", "#barbermalaysia", "#pengalaman", "#barbershop", "#realitibarber"],
  scenes=[
   hook("Barber berpengalaman dan barber baharu. Apa bezanya?", ["BARBER LAMA", "VS", "BARBER BARU"], [1], "scissors", "Semua bermula dari baharu"),
   compare("Barber baharu biasanya ambil masa lebih lama, dan masih membina teknik. Barber berpengalaman lebih pantas, blending lebih licin, dan konsisten.",
     side("BAHARU", "sprout", [("o", "Masa lebih lama"), ("o", "Masih bina teknik")], "baharu"),
     side("PENGALAMAN", "trophy", [("+", "Lebih pantas"), ("+", "Blending licin"), ("+", "Konsisten")], "berpengalaman")),
   tip("Barber berpengalaman juga pandai baca rambut, dan beri nasihat styling.", ["BACA RAMBUT", "& NASIHAT"], "Bukan sekadar potong", "chat", "nasihat"),
   tip("Tapi ingat, setiap barber hebat pernah jadi barber baharu. Beri mereka peluang.", ["SEMUA PERNAH", "JADI BAHARU"], "Beri mereka peluang", "sprout", "beri"),
   cta("Ada barber kegemaran? Komen dan tag mereka.", ["Barber", "kegemaran anda?"], "BARBER", "Tag mereka!"),
  ]),
]


# ---------------------------------------------------------------- Di Sebalik Kerusi Barber (studio/)
def shop(vo, lines, hl): return dict(t="shop", vo=vo, lines=lines, hl=hl)
def chart(vo, title, tts=None): return dict(t="chart", vo=vo, title=title, **({"tts": tts} if tts else {}))
def split(vo, title, costs, **kw): return dict(t="split", vo=vo, title=title, costs=costs, **kw)
def morph(vo, title, sub, tts=None): return dict(t="morph", vo=vo, title=title, sub=sub, **({"tts": tts} if tts else {}))
def follow(vo, ask, cardsub="Ilmu & rahsia industri barber"): return dict(t="follow", vo=vo, ask=ask, cardsub=cardsub)

DSKB = "DI SEBALIK KERUSI BARBER"
VIDEOS.append(dict(
 slug="21-kedai-penuh-tapi-rugi", series=DSKB, music="lofi", topic_id=31,
 handle="@elasbarbershop.official", tagline="Lebih daripada sekadar gunting rambut.",
 tags=["#bisnesbarber", "#usahawanmalaysia", "#barbershopmalaysia", "#tipsbisnes", "#lelakimalaysia"],
 scenes=[
  shop("Pernah tak anda tengok kedai gunting rambut sentiasa penuh dengan pelanggan, tetapi akhirnya terpaksa tutup?",
       ["PENUH PELANGGAN,", "TAPI RUGI?"], [1]),
  chart("Ramai orang menyangka jualan yang tinggi bermaksud keuntungan yang tinggi. Hakikatnya, dua perkara ini sangat berbeza.",
        ["JUALAN TINGGI", "≠ UNTUNG TINGGI"],
        tts='Ramai orang menyangka jualan yang tinggi bermaksud keuntungan yang tinggi. <break time="0.5s" /> Hakikatnya, dua perkara ini sangat berbeza.'),
  split("Setiap ringgit yang diterima perlu menampung gaji pekerja, sewa kedai, bil elektrik, peralatan, produk dan kos operasi. Jika kos tidak dikawal, semakin banyak pelanggan belum tentu semakin banyak keuntungan.",
        ["KE MANA PERGI", "WANG JUALAN?"],
        [("Gaji pekerja", 40), ("Sewa kedai", 15), ("Bil elektrik", 6), ("Peralatan", 8), ("Produk", 12), ("Kos operasi", 9)]),
  morph("Untuk berjaya dalam industri barber, anda bukan sahaja perlu pandai menggunting rambut. Anda juga perlu pandai menguruskan perniagaan.",
        ["PANDAI GUNTING", "+ PANDAI URUS"], "Urus kewangan, pekerja & kos",
        tts='Untuk berjaya dalam industri barber, anda bukan sahaja perlu pandai menggunting rambut. <break time="0.5s" /> Anda juga perlu pandai menguruskan perniagaan.'),
  follow("Ikuti kami untuk lebih banyak ilmu dan rahsia industri barber.", ["Ikuti kami untuk", "ilmu & rahsia", "industri barber"]),
 ],
 caption="""# Caption — 21-kedai-penuh-tapi-rugi (Di Sebalik Kerusi Barber #1)

## TikTok

Kedai gunting penuh pelanggan, tapi kenapa masih rugi? 🤔
Tengok sampai habis 👇

Pernah nampak kedai macam ni? Komen "BISNES" ✂️

#bisnesbarber #usahawanmalaysia #tipsbisnes #elasbarbershop #fyp #barbershopmalaysia

## Instagram

Kedai gunting penuh pelanggan, tapi kenapa masih rugi? 👇

✂️ Jualan tinggi tak semestinya untung tinggi
✨ Setiap ringgit kena tampung gaji, sewa, bil elektrik, peralatan, produk & kos operasi
⏳ Kos tak dikawal = lebih ramai pelanggan belum tentu lebih untung

Kesimpulannya: pandai gunting saja tak cukup, kena pandai urus bisnes juga.

Ada soalan pasal bisnes barber? Komen "BISNES" atau DM kami 📩
Ikuti @elasbarbershop.official untuk siri Di Sebalik Kerusi Barber.

*Angka dalam video ialah contoh ilustrasi, bukan angka sebenar Ela's Barbershop.

#bisnesbarber #usahawanmalaysia #tipsbisnes #barbershopmalaysia #barbermalaysia #bisneskecil #pengurusankewangan #usahawanmuda #lelakimalaysia #barberlife #reelsmalaysia #elasbarbershop
""",
))

VIDEOS += [
 dict(slug="22-tiang-barber", series="RAHSIA DUNIA BARBER", music="lofi", topic_id=41,
  handle="@elasbarbershop.official", tagline="Lebih daripada sekadar gunting rambut.",
  tags=["#sejarahbarber", "#tiangbarber", "#faktamenarik", "#barbershopmalaysia", "#lelakimalaysia"],
  scenes=[
   hook("Kenapa tiang barber berwarna merah, putih dan biru? Jawapannya lebih ngeri daripada yang anda sangka.",
        ["KENAPA TIANG", "BARBER MERAH,", "PUTIH & BIRU?"], [2], "pole", "Jawapannya agak ngeri"),
   point("Pada zaman pertengahan di Eropah, barber bukan sahaja menggunting rambut. Mereka juga mencabut gigi dan melakukan bekam darah.",
         ["BARBER", "ZAMAN DAHULU"], "Gunting, cabut gigi & bekam darah", "razor", "mencabut"),
   point("Warna merah melambangkan darah daripada rawatan tersebut.", ["MERAH", "= DARAH"], "Daripada rawatan bekam", "drop", "darah"),
   point("Warna putih pula melambangkan kain pembalut. Kain yang sudah dibasuh dijemur pada tiang di luar kedai, lalu berpusing ditiup angin.",
         ["PUTIH", "= PEMBALUT"], "Kain dijemur pada tiang di luar kedai", "bandage", "pembalut"),
   point("Biru pula dipercayai ditambah di Amerika Syarikat, mengikut warna bendera negara itu.", ["BIRU", "= AMERIKA?"], "Dipercayai ikut warna bendera AS", "flag", "amerika"),
   tip("Hari ini, barber tidak lagi melakukan rawatan begitu. Tiang itu kekal sebagai simbol kedai gunting rambut di seluruh dunia.",
       ["KINI CUMA", "SIMBOL"], "Tanda kedai gunting di seluruh dunia", "pole", "simbol"),
   follow("Ikuti kami untuk lebih banyak fakta menarik dunia barber.", ["Ikuti kami untuk", "fakta menarik", "dunia barber"], "Fakta & sejarah dunia barber"),
  ],
  caption="""# Caption — 22-tiang-barber (Di Sebalik Kerusi Barber: Rahsia Dunia Barber)

## TikTok

Kenapa tiang barber merah, putih & biru? 💈
Tengok sampai habis 👇

Tahu fakta ni sebelum ni? Komen "TIANG" ✂️

#sejarahbarber #tiangbarber #faktamenarik #elasbarbershop #fyp #barbershopmalaysia

## Instagram

Kenapa tiang barber berwarna merah, putih & biru? 💈👇

✂️ Barber zaman pertengahan di Eropah juga mencabut gigi & melakukan bekam darah
✨ Merah = darah, putih = kain pembalut yang dijemur pada tiang
⏳ Biru dipercayai ditambah di Amerika Syarikat, ikut warna bendera

Hari ini, tiang itu kekal sebagai simbol kedai gunting rambut di seluruh dunia.

Tahu fakta ni sebelum ni? Komen "TIANG" atau DM kami 📩
Ikuti @elasbarbershop.official untuk siri Di Sebalik Kerusi Barber.

#sejarahbarber #tiangbarber #faktamenarik #barberpole #barbershopmalaysia #barbermalaysia #sejarah #tahukahanda #lelakimalaysia #reelsmalaysia #elasbarbershop
"""),
 dict(slug="23-pomade-vs-wax", series="SEMINIT ILMU BARBER", music="lofi", topic_id=51,
  handle="@elasbarbershop.official", tagline="Lebih daripada sekadar gunting rambut.",
  tags=["#pomade", "#hairwax", "#produkrambut", "#rambutlelaki", "#menshairstyle"],
  scenes=[
   hook("Pomade atau wax? Ramai lelaki tersalah pilih, sebab itu gaya rambut tak menjadi.",
        ["POMADE", "ATAU", "WAX?"], [2], "jar", "Ramai tersalah pilih"),
   compare("Pomade memberi rambut nampak berkilat dan licin, sesuai untuk gaya kemas seperti slick back dan side part. Wax pula memberi hasil matte dan bertekstur, sesuai untuk gaya santai seperti textured crop.",
     side("POMADE", "jar", [("+", "Berkilat & licin"), ("+", "Slick back, side part")], "pomade"),
     side("WAX", "hair-texture", [("+", "Matte & bertekstur"), ("+", "Textured crop, santai")], "wax")),
   point("Satu lagi beza. Pomade berasaskan air lebih mudah dibilas. Wax pula biasanya boleh dibentuk semula sepanjang hari.",
         ["BILAS &", "BENTUK SEMULA"], "Senang bilas vs boleh restyle", "drop", "berasaskan"),
   tip("Jadi, pilih ikut gaya yang anda mahu. Nak kemas dan berkilat, pilih pomade. Nak natural dan bertekstur, pilih wax.",
       ["PILIH IKUT", "GAYA ANDA"], "Kemas: pomade. Natural: wax.", "check", "pilih"),
   tip("Dan ingat, mula dengan sedikit sahaja. Terlalu banyak produk buat rambut nampak berat dan berminyak.",
       ["MULA DENGAN", "SEDIKIT"], "Terlalu banyak = berat & berminyak", "hand", "sedikit"),
   cta("Anda geng pomade atau wax? Komen di bawah.", ["Geng pomade", "atau wax?"], "WAX", "Kongsi pilihan anda!"),
  ],
  caption="""# Caption — 23-pomade-vs-wax (Di Sebalik Kerusi Barber: Seminit Ilmu Barber)

## TikTok

Pomade atau wax? Ramai tersalah pilih 😅
Tengok sampai habis 👇

Anda geng mana? Komen "POMADE" atau "WAX" ✂️

#pomade #hairwax #produkrambut #elasbarbershop #fyp #haircutmalaysia

## Instagram

Pomade atau wax? Ramai lelaki tersalah pilih 👇

✂️ Pomade: berkilat & licin, sesuai slick back dan side part
✨ Wax: matte & bertekstur, sesuai textured crop dan gaya santai
⏳ Pomade berasaskan air lebih mudah dibilas; wax biasanya boleh dibentuk semula sepanjang hari

Kesimpulannya: pilih ikut gaya yang anda mahu, dan mula dengan sedikit sahaja.

Anda geng pomade atau wax? Komen di bawah atau DM kami 📩

#pomade #hairwax #produkrambut #rambutlelaki #menshairstyle #gayarambut #tipsrambut #haircutmalaysia #hairtipsmalaysia #barbershopmalaysia #reelsmalaysia #elasbarbershop
"""),
 dict(slug="24-barber-bukan-sekadar", series="BARBER BUKAN BIASA", music="lofi", topic_id=61,
  handle="@elasbarbershop.official", tagline="Lebih daripada sekadar gunting rambut.",
  tags=["#barberlife", "#kerjayabarber", "#motivasi", "#barbershopmalaysia", "#lelakimalaysia"],
  scenes=[
   hook("Ramai orang fikir barber cuma tukang gunting rambut. Hakikatnya, kerja seorang barber jauh lebih besar.",
        ["BARBER CUMA", "TUKANG", "GUNTING?"], [2], "confident", "Hakikatnya, jauh lebih besar"),
   point("Pertama, barber ialah artis. Setiap potongan perlukan mata yang tajam, teknik dan latihan bertahun-tahun.",
         ["SEORANG", "ARTIS"], "Mata tajam, teknik & latihan", "scissors", "artis"),
   point("Kedua, barber ialah pendengar. Ramai pelanggan berkongsi cerita hidup mereka di kerusi ini.",
         ["SEORANG", "PENDENGAR"], "Tempat pelanggan berkongsi cerita", "talk", "pendengar"),
   point("Ketiga, barber membina keyakinan. Bila rambut kemas, cara seseorang berjalan pun berubah.",
         ["PEMBINA", "KEYAKINAN"], "Rambut kemas, lebih yakin", "person", "keyakinan"),
   point("Keempat, ramai barber juga pendidik dan usahawan. Mereka melatih barber baharu dan menguruskan perniagaan sendiri.",
         ["PENDIDIK &", "USAHAWAN"], "Melatih barber & urus bisnes", "book", "pendidik"),
   tip("Jadi, lain kali anda duduk di kerusi barber, ingat, anda sedang berjumpa seorang profesional.",
       ["HORMATI", "PROFESION INI"], "Barber ialah seorang profesional", "check", "profesional"),
   follow("Ikuti kami untuk lebih banyak cerita di sebalik kerusi barber.", ["Ikuti kami untuk", "cerita di sebalik", "kerusi barber"], "Cerita & inspirasi dunia barber"),
  ],
  caption="""# Caption — 24-barber-bukan-sekadar (Di Sebalik Kerusi Barber: Barber Bukan Biasa)

## TikTok

Barber cuma tukang gunting? Fikir semula 💈
Tengok sampai habis 👇

Tag barber kegemaran anda & komen "BARBER" ✂️

#barberlife #kerjayabarber #motivasi #elasbarbershop #fyp #barbershopmalaysia

## Instagram

Ramai fikir barber cuma tukang gunting rambut. Hakikatnya, jauh lebih besar 👇

✂️ Artis: mata tajam, teknik & latihan bertahun-tahun
✨ Pendengar: tempat pelanggan berkongsi cerita
⏳ Pembina keyakinan: rambut kemas, lebih yakin
💡 Pendidik & usahawan: melatih barber baharu & urus bisnes

Lain kali anda duduk di kerusi barber, ingat: anda sedang berjumpa seorang profesional.

Tag barber kegemaran anda atau DM kami untuk tempah slot 📩
Ikuti @elasbarbershop.official untuk siri Di Sebalik Kerusi Barber.

#barberlife #kerjayabarber #motivasi #barbermalaysia #barbershopmalaysia #profesionbarber #inspirasi #usahawanmalaysia #lelakimalaysia #reelsmalaysia #elasbarbershop
"""),
]

# ---------------------------------------------------------------- 30-day calendar batch (3–24 Dec 2026)
E_, F_, G_, D_ = "RAHSIA DUNIA BARBER", "SEMINIT ILMU BARBER", "BARBER BUKAN BIASA", "BISNES DI SEBALIK GUNTING"
def V(slug, series, topic, tags, scenes, music="lofi", **kw):
    return dict(slug=slug, series=series, music=music, topic_id=topic, tags=tags, scenes=scenes, **kw)

def tts(scene, text):
    scene["tts"] = text; return scene

VIDEOS += [
 V("25-barber-pembedahan", E_, 42, ["#sejarahbarber", "#faktamenarik", "#barbersurgeon", "#tahukahanda", "#lelakimalaysia"], [
   hook("Tahukah anda, suatu masa dahulu barber juga melakukan pembedahan?", ["BARBER JUGA", "BUAT", "PEMBEDAHAN?"], [2], "razor", "Kisah benar zaman dahulu"),
   point("Di Eropah zaman pertengahan, barber bukan sahaja menggunting rambut. Mereka juga mencabut gigi, merawat luka dan melakukan bekam darah.",
         ["BARBER-", "SURGEON"], "Cabut gigi, rawat luka, bekam", "bandage", "mencabut"),
   point("Kenapa barber? Kerana mereka mahir menggunakan pisau tajam, dan doktor pada masa itu sedikit dan mahal.",
         ["KENAPA", "BARBER?"], "Mahir pisau, doktor pula mahal", "scissors", "mahir"),
   tts(point("Di England, pada tahun 1540, barber dan pakar bedah disatukan dalam satu persatuan rasmi.",
         ["TAHUN", "1540"], "Barber & pakar bedah, satu persatuan", "book", "england"),
       "Di England, pada tahun seribu lima ratus empat puluh, barber dan pakar bedah disatukan dalam satu persatuan rasmi."),
   tts(point("Hanya pada tahun 1745, pakar bedah berpisah dan membentuk persatuan mereka sendiri.",
         ["BERPISAH", "TAHUN 1745"], "Pakar bedah bawa haluan sendiri", "calendar", "berpisah"),
       "Hanya pada tahun seribu tujuh ratus empat puluh lima, pakar bedah berpisah dan membentuk persatuan mereka sendiri."),
   tip("Hari ini, barber fokus pada rambut dan janggut. Tetapi warisan itu masih ada pada tiang barber merah dan putih.",
       ["WARISAN", "MASIH ADA"], "Lihat pada tiang barber", "pole", "warisan"),
   cta("Nak lagi fakta macam ni? Komen FAKTA.", ["Nak lagi", "fakta menarik?"], "FAKTA", "Kami kongsi lagi!"),
 ]),
 V("26-styling-powder", F_, 52, ["#stylingpowder", "#produkrambut", "#rambutnipis", "#rambutlelaki", "#menshairstyle"], [
   hook("Rambut nampak leper walaupun dah guna produk? Mungkin anda perlukan hair styling powder.", ["RAMBUT", "NAMPAK", "LEPER?"], [2], "powder", "Cuba hair styling powder"),
   point("Hair styling powder ialah serbuk ringan yang memberi volume dan tekstur, terutamanya di bahagian akar rambut.",
         ["VOLUME DI", "AKAR RAMBUT"], "Serbuk ringan, rambut lebih naik", "powder", "volume"),
   point("Hasilnya matte, tidak berkilat, dan rambut tidak terasa berat.", ["MATTE &", "RINGAN"], "Tak berkilat, tak berat", "hair-texture", "matte"),
   point("Ia sangat sesuai untuk rambut nipis atau halus yang susah naik.", ["SESUAI RAMBUT", "NIPIS"], "Rambut halus yang susah naik", "hair-thin", "nipis"),
   tip("Cara guna, tabur sedikit pada akar rambut yang kering, kemudian urut dengan hujung jari dan bentukkan.",
       ["TABUR DI AKAR,", "URUT & BENTUK"], "Pada rambut yang kering", "hand", "tabur"),
   tip("Ingat, sedikit pun dah cukup. Terlalu banyak boleh buat rambut rasa kesat.", ["SEDIKIT", "DAH CUKUP"], "Terlalu banyak = kesat", "check", "sedikit"),
   cta("Pernah cuba styling powder? Komen POWDER.", ["Pernah cuba", "styling powder?"], "POWDER", "Kongsi pengalaman!"),
 ]),
 V("27-barber-jutawan", G_, 62, ["#kerjayabarber", "#usahawanmalaysia", "#motivasi", "#barbermalaysia", "#lelakimalaysia"], [
   hook("Bolehkah seorang barber menjadi jutawan? Boleh, tetapi bukan dengan menggunting rambut sahaja.", ["BARBER JADI", "JUTAWAN?"], [1], "coin", "Boleh, tapi bukan dengan gunting sahaja"),
   point("Satu kerusi ada had. Masa anda terhad, jadi pendapatan daripada menggunting sahaja juga terhad.",
         ["SATU KERUSI", "ADA HAD"], "Masa terhad, pendapatan terhad", "clock", "kerusi"),
   point("Ramai yang berkembang dengan membuka lebih banyak cawangan dan membina pasukan.", ["CAWANGAN &", "PASUKAN"], "Bina sistem, bukan kerja seorang", "shop", "cawangan"),
   point("Ada juga yang mengajar, membuka akademi, atau melancarkan produk sendiri.", ["AKADEMI &", "PRODUK"], "Ilmu & jenama jadi sumber baharu", "book", "mengajar"),
   point("Semua ini memerlukan ilmu kewangan, disiplin, dan masa bertahun-tahun.", ["ILMU, DISIPLIN", "& MASA"], "Tiada jalan pintas", "calendar", "disiplin"),
   tip("Jadi, kemahiran gunting ialah permulaan. Perniagaan yang membawa anda lebih jauh.", ["GUNTING ITU", "PERMULAAN"], "Bisnes bawa anda lebih jauh", "trophy", "permulaan"),
   cta("Apa impian anda dalam industri barber? Komen IMPIAN.", ["Apa impian", "anda?"], "IMPIAN", "Kami nak dengar!"),
 ], music="trap", footnote="*Tiada jaminan pendapatan. Kejayaan bergantung pada usaha dan keadaan masing-masing."),
 V("28-untung-satu-potongan", D_, 32, ["#bisnesbarber", "#usahawanmalaysia", "#tipsbisnes", "#barbershopmalaysia", "#lelakimalaysia"], [
   hook("Berapa sebenarnya untung kedai daripada satu potongan rambut? Jawapannya mungkin mengejutkan anda.", ["BERAPA UNTUNG", "SATU", "POTONGAN?"], [2], "coin", "Jawapannya mungkin mengejutkan"),
   split("Katakan satu potongan berharga dua puluh lima ringgit. Hampir separuh pergi kepada gaji atau komisen barber. Kemudian sewa dan bil, produk dan alatan, dan kos lain seperti pemasaran. Bakinya, keuntungan mungkin cuma beberapa ringgit.",
         ["KE MANA PERGI", "RM25 ANDA?"], [("Gaji / komisen", 12), ("Sewa & bil", 5), ("Produk & alat", 3), ("Kos lain", 2)],
         base=25, lead_text="Daripada satu potongan RM25, baki untuk kedai:"),
   tip("Sebab itu, kedai perlu ramai pelanggan tetap, dan kawalan kos yang ketat, untuk terus untung.", ["PELANGGAN TETAP", "+ KAWAL KOS"], "Kunci untung yang stabil", "check", "pelanggan"),
   cta("Terkejut dengan angka ni? Komen UNTUNG.", ["Terkejut dengan", "angka ni?"], "UNTUNG", "Kami kongsi lagi!"),
 ], footnote="*Angka dalam video ialah contoh ilustrasi, bukan angka sebenar Ela's Barbershop."),
 V("29-sejarah-barber", E_, 43, ["#sejarahbarber", "#faktamenarik", "#barberlife", "#tahukahanda", "#lelakimalaysia"], [
   hook("Pekerjaan barber antara yang tertua di dunia. Jom lihat sejarahnya.", ["ANTARA KERJA", "TERTUA", "DI DUNIA"], [1], "razor", "Sejarah ribuan tahun"),
   point("Di Mesir purba, barber sudah wujud ribuan tahun dahulu, mencukur dengan pisau daripada batu dan gangsa.", ["MESIR", "PURBA"], "Pisau batu & gangsa", "sun", "mesir"),
   point("Di Rom purba, kedai barber menjadi tempat lelaki berkumpul, berbual dan berkongsi berita.", ["ROM", "PURBA"], "Tempat lelaki berkumpul & berbual", "talk", "rom"),
   point("Di Eropah zaman pertengahan, barber juga merawat luka dan mencabut gigi.", ["ZAMAN", "PERTENGAHAN"], "Barber juga merawat luka", "bandage", "eropah"),
   point("Kini, barber moden menggabungkan seni, teknik dan perniagaan.", ["BARBER", "MODEN"], "Seni, teknik & bisnes", "clipper", "moden"),
   cta("Suka sejarah macam ni? Komen SEJARAH.", ["Suka sejarah", "macam ni?"], "SEJARAH", "Kami kongsi lagi!"),
 ]),
 V("30-hair-spray-keras", F_, 53, ["#hairspray", "#produkrambut", "#tipsrambut", "#rambutlelaki", "#menshairstyle"], [
   hook("Kenapa rambut jadi keras macam plastik selepas guna hair spray?", ["KENAPA RAMBUT", "JADI KERAS?"], [1], "spray", "Selepas guna hair spray"),
   point("Hair spray membentuk lapisan nipis apabila ia kering. Lapisan inilah yang mengunci bentuk rambut.", ["LAPISAN", "PENGUNCI"], "Bentuk lapisan bila kering", "spray", "lapisan"),
   point("Jika disembur terlalu banyak atau terlalu dekat, lapisan jadi tebal dan rambut terasa keras.", ["TERLALU BANYAK,", "TERLALU DEKAT"], "Lapisan tebal = keras", "cross", "dekat"),
   tip("Sembur dari jarak kira-kira dua puluh hingga tiga puluh sentimeter, dengan semburan yang nipis.", ["SEMBUR", "20–30 CM"], "Semburan nipis dan rata", "ruler", "jarak"),
   tip("Pilih flexible hold jika anda mahu rambut kekal kemas, tetapi masih boleh bergerak.", ["PILIH", "FLEXIBLE HOLD"], "Kemas tapi masih bergerak", "check", "flexible"),
   cta("Ada soalan pasal produk rambut? Komen SPRAY.", ["Soalan pasal", "produk rambut?"], "SPRAY", "Kami jawab!"),
 ]),
 V("31-kemahiran-vs-ego", G_, 63, ["#barberlife", "#motivasi", "#kerjayabarber", "#barbermalaysia", "#lelakimalaysia"], [
   hook("Dalam dunia barber, ego boleh menghalang anda menjadi lebih baik.", ["KEMAHIRAN", "ATAU", "EGO?"], [2], "mirror", "Ego boleh menghalang anda"),
   point("Barber yang ego rasa dia sudah tahu semua, jadi dia berhenti belajar.", ["BERHENTI", "BELAJAR"], "Rasa dah tahu semua", "cross", "ego"),
   point("Barber yang mahu berkembang terima teguran, sama ada daripada pelanggan atau rakan sekerja.", ["TERIMA", "TEGURAN"], "Daripada pelanggan & rakan", "talk", "teguran"),
   point("Malah, kadang-kadang kita boleh belajar teknik baharu daripada barber yang lebih muda.", ["BELAJAR DARI", "YANG MUDA"], "Ilmu tak kenal umur", "sprout", "muda"),
   point("Pelanggan pun lebih percaya barber yang mendengar, bukan yang bercakap sahaja.", ["DENGAR", "PELANGGAN"], "Dengar dulu, baru potong", "chat", "mendengar"),
   tip("Ingat, ego membuat kita berhenti. Kemahiran membuat kita terus naik.", ["TURUNKAN EGO,", "NAIKKAN SKILL"], "Kemahiran bawa anda jauh", "trophy", "kemahiran"),
   cta("Setuju atau tidak? Komen SETUJU.", ["Setuju", "atau tidak?"], "SETUJU", "Kongsi pendapat!"),
 ], music="trap"),
 V("32-modal-buka-kedai", D_, 33, ["#bisnesbarber", "#bukakedai", "#usahawanmalaysia", "#barbershopmalaysia", "#lelakimalaysia"], [
   hook("Nak buka barbershop sendiri? Ini perkara yang perlu ada dalam bajet modal anda.", ["MODAL BUKA", "BARBERSHOP"], [1], "shop", "Senarai semak sebelum mula"),
   point("Pertama, sewa dan deposit kedai, serta kos ubah suai.", ["SEWA &", "UBAH SUAI"], "Deposit, sewa awal, renovasi", "shop", "sewa"),
   point("Kedua, kerusi barber, cermin, sinki dan perabot.", ["KERUSI &", "PERABOT"], "Kerusi, cermin, sinki", "mirror", "kerusi"),
   point("Ketiga, alatan seperti clipper, trimmer, gunting dan alat sterilisasi.", ["ALATAN", "BARBER"], "Clipper, trimmer, sterilisasi", "clipper", "alatan"),
   point("Keempat, lesen perniagaan dan permit daripada pihak berkuasa tempatan.", ["LESEN &", "PERMIT"], "Ikut syarat PBT anda", "book", "lesen"),
   point("Kelima, dan ramai terlupa, modal pusingan untuk beberapa bulan pertama.", ["MODAL", "PUSINGAN"], "Gaji, bil & stok bulan awal", "calendar", "pusingan"),
   tip("Jumlah modal bergantung pada lokasi dan saiz kedai. Buat bajet terperinci sebelum mula.", ["BUAT BAJET", "DULU"], "Ikut lokasi & saiz kedai", "check", "bajet"),
   cta("Ada soalan pasal modal? Komen MODAL.", ["Ada soalan", "pasal modal?"], "MODAL", "Kami bantu jawab!"),
 ]),
 V("33-pencipta-clipper", E_, 44, ["#sejarahbarber", "#clipper", "#faktamenarik", "#barberlife", "#lelakimalaysia"], [
   hook("Siapa yang mencipta mesin gunting rambut? Ceritanya bermula lebih seratus tahun lalu.", ["SIAPA CIPTA", "MESIN", "GUNTING?"], [2], "clipper", "Lebih 100 tahun lalu"),
   point("Sebelum ada mesin, barber hanya menggunakan gunting, sikat dan pisau cukur.", ["DULU CUMA", "GUNTING"], "Gunting, sikat & pisau cukur", "scissors", "sebelum"),
   tts(point("Sekitar tahun 1850-an, seorang tukang gunting dari Serbia, Nikola Bizumić, dipercayai mencipta mesin gunting manual.",
         ["CLIPPER", "MANUAL"], "Dipercayai Nikola Bizumić, 1850-an", "hand", "manual"),
       "Sekitar tahun lapan belas lima puluhan, seorang tukang gunting dari Serbia, Nikola Bizumich, dipercayai mencipta mesin gunting manual."),
   tts(point("Kemudian pada tahun 1919, Leo J. Wahl dari Amerika Syarikat memperkenalkan mesin gunting elektrik yang praktikal.",
         ["CLIPPER", "ELEKTRIK"], "Leo J. Wahl, 1919", "bolt", "elektrik"),
       "Kemudian pada tahun sembilan belas sembilan belas, Leo Wahl dari Amerika Syarikat memperkenalkan mesin gunting elektrik yang praktikal."),
   tip("Sejak itu, clipper menjadi alat utama setiap barber, terutamanya untuk gaya fade.", ["ALAT UTAMA", "BARBER"], "Terutamanya untuk fade", "clipper", "utama"),
   cta("Barber, clipper apa yang anda guna? Komen CLIPPER.", ["Barber, clipper", "apa anda guna?"], "CLIPPER", "Kongsi pilihan anda!"),
 ]),
 V("34-cara-guna-serum", F_, 54, ["#hairserum", "#produkrambut", "#tipsrambut", "#rambutlelaki", "#menshairstyle"], [
   hook("Ramai guna hair serum, tapi cara yang salah buat rambut nampak berminyak.", ["CARA BETUL", "GUNA HAIR", "SERUM"], [2], "dropper", "Elak rambut berminyak"),
   point("Hair serum membantu mengurangkan rambut kembang dan memberi kilauan.", ["KURANG KEMBANG,", "LEBIH BERKILAT"], "Fungsi utama serum", "drop", "kembang"),
   tip("Pertama, ambil satu atau dua titis sahaja.", ["1–2 TITIS", "SAHAJA"], "Sedikit dah cukup", "dropper", "titis"),
   tip("Kedua, gosok di tapak tangan, kemudian sapu pada bahagian tengah hingga hujung rambut.", ["TENGAH HINGGA", "HUJUNG"], "Gosok di tapak tangan dulu", "hand", "hujung"),
   tip("Ketiga, elakkan kulit kepala, supaya akar rambut tidak nampak berminyak.", ["ELAK KULIT", "KEPALA"], "Akar tak nampak berminyak", "scalp", "elakkan"),
   point("Serum boleh digunakan pada rambut lembap atau kering. Ikut arahan pada produk anda.", ["LEMBAP ATAU", "KERING"], "Ikut arahan produk", "check", "lembap"),
   cta("Pernah tersalah guna serum? Komen SERUM.", ["Pernah tersalah", "guna serum?"], "SERUM", "Kami bantu!"),
 ]),
 V("35-pembantu-ke-pemilik", G_, 64, ["#kerjayabarber", "#motivasi", "#barberlife", "#usahawanmalaysia", "#lelakimalaysia"], [
   hook("Dari menyapu lantai kedai, sehingga memiliki barbershop sendiri. Begini perjalanannya.", ["PEMBANTU", "KE PEMILIK"], [1], "broom", "Perjalanan biasa dalam industri"),
   point("Ramai bermula sebagai pembantu. Menyapu lantai, mencuci rambut, dan memerhati barber senior bekerja.", ["MULA SEBAGAI", "PEMBANTU"], "Sapu, cuci & perhati", "broom", "pembantu"),
   point("Kemudian, belajar dan berlatih sehingga dipercayai memegang pelanggan sendiri.", ["BELAJAR &", "BERLATIH"], "Sampai dipercayai pelanggan", "scissors", "berlatih"),
   point("Selepas beberapa tahun, membina nama, pelanggan tetap, dan kemahiran yang matang.", ["BINA NAMA &", "PELANGGAN"], "Pelanggan tetap ikut anda", "star", "nama"),
   point("Sebelum buka kedai, belajar asas bisnes dan kumpul modal sedikit demi sedikit.", ["BELAJAR BISNES", "& KUMPUL MODAL"], "Sedikit demi sedikit", "coin", "modal"),
   tip("Perjalanan ini panjang. Tetapi setiap pemilik barbershop pernah bermula dari bawah.", ["SEMUA BERMULA", "DARI BAWAH"], "Sabar & konsisten", "sprout", "bawah"),
   cta("Kongsi perjalanan anda. Komen MULA.", ["Kongsi perjalanan", "anda!"], "MULA", "Semangat!"),
 ], music="trap"),
 V("36-kesilapan-pemilik", D_, 34, ["#bisnesbarber", "#usahawanmalaysia", "#tipsbisnes", "#barbershopmalaysia", "#lelakimalaysia"], [
   hook("Lima kesilapan yang selalu dilakukan oleh pemilik barbershop baharu.", ["5 KESILAPAN", "PEMILIK", "BAHARU"], [2], "shop", "Elakkan dari awal"),
   point("Satu, letak harga terlalu murah semata-mata untuk menarik pelanggan.", ["HARGA TERLALU", "MURAH"], "Susah naik harga kemudian", "tag", "harga"),
   point("Dua, tiada rekod kewangan. Tak tahu sebenarnya untung atau rugi.", ["TIADA REKOD", "KEWANGAN"], "Untung atau rugi pun tak tahu", "book", "rekod"),
   point("Tiga, campur duit peribadi dengan duit perniagaan.", ["CAMPUR DUIT", "PERIBADI"], "Asingkan akaun dari hari pertama", "coin", "campur"),
   point("Empat, abaikan pemasaran. Kedai yang bagus pun perlu dikenali.", ["ABAIKAN", "PEMASARAN"], "Kedai bagus pun perlu dikenali", "camera", "pemasaran"),
   point("Lima, tiada SOP dan latihan untuk pekerja.", ["TIADA SOP", "& LATIHAN"], "Servis jadi tak konsisten", "check", "latihan"),
   cta("Pemilik kedai, pernah buat yang mana? Komen nombornya.", ["Pernah buat", "yang mana?"], "3", "Kongsi pengalaman!"),
 ]),
 V("37-gaya-100-tahun", E_, 45, ["#gayarambut", "#sejarahrambut", "#menshairstyle", "#rambutlelaki", "#lelakimalaysia"], [
   tts(hook("Bagaimana gaya rambut lelaki berubah dalam tempoh 100 tahun?", ["100 TAHUN", "GAYA RAMBUT", "LELAKI"], [0], "cut-sidepart", "Dari 1920-an hingga kini"),
       "Bagaimana gaya rambut lelaki berubah dalam tempoh seratus tahun?"),
   tts(point("Tahun 1920-an hingga 1940-an, rambut disikat licin ke belakang atau belah tepi dengan pomade.", ["1920-AN", "SLICK BACK"], "Licin, kemas, berkilat", "cut-sidepart", "licin"),
       "Tahun sembilan belas dua puluhan hingga empat puluhan, rambut disikat licin ke belakang atau belah tepi dengan pomade."),
   tts(point("Tahun 1950-an, gaya pompadour dan quiff yang tinggi di depan menjadi ikutan.", ["1950-AN", "POMPADOUR"], "Tinggi di bahagian depan", "cut-quiff", "pompadour"),
       "Tahun sembilan belas lima puluhan, gaya pompadour dan quiff yang tinggi di depan menjadi ikutan."),
   tts(point("Tahun 1960-an dan 1970-an, rambut lebih panjang dan bebas mula popular.", ["1960–70-AN", "RAMBUT PANJANG"], "Lebih bebas & santai", "cut-long", "panjang"),
       "Tahun sembilan belas enam puluhan dan tujuh puluhan, rambut lebih panjang dan bebas mula popular."),
   tts(point("Tahun 1980-an dan 1990-an, kita nampak mullet, belah tengah dan rambut tercacak.", ["1980–90-AN", "MULLET & SPIKY"], "Belah tengah pun popular", "cut-fringe", "mullet"),
       "Tahun sembilan belas lapan puluhan dan sembilan puluhan, kita nampak mullet, belah tengah dan rambut tercacak."),
   point("Kini, fade, textured crop dan gaya bertekstur paling banyak diminta.", ["KINI:", "FADE & TEKSTUR"], "Kemas tapi santai", "fade-mid", "fade"),
   cta("Gaya era mana yang anda suka? Komen ERA.", ["Gaya era mana", "anda suka?"], "ERA", "Kongsi pilihan!"),
 ]),
]

# ---------------------------------------------------------------- January 2027 batch (26 Dec – 31 Jan, every free day)
A_ = "SAINS RAMBUT"; C_ = "BARBER BERCERITA"
MED = "*Maklumat umum, bukan nasihat perubatan. Jumpa doktor atau pakar kulit jika masalah berterusan."
VIDEOS += [
 V("38-pomade-gugur", F_, 55, ["#pomade", "#rambutgugur", "#produkrambut", "#tipsrambut", "#lelakimalaysia"], [
   hook("Adakah pomade menyebabkan rambut gugur? Ramai risau, jom tengok faktanya.", ["POMADE BUAT", "RAMBUT", "GUGUR?"], [2], "jar", "Jom tengok faktanya"),
   point("Setakat ini, tiada bukti kukuh bahawa penggunaan pomade yang biasa menyebabkan rambut gugur.", ["TIADA BUKTI", "KUKUH"], "Untuk penggunaan biasa", "check", "bukti"),
   point("Tetapi, jika produk tidak dibilas dan terkumpul di kulit kepala, ia boleh menyebabkan gatal dan kerengsaan.", ["PRODUK", "TERKUMPUL"], "Boleh buat gatal & rengsa", "scalp", "terkumpul"),
   tip("Jadi, bilas sampai bersih, dan jangan tidur dengan pomade di rambut.", ["BILAS SAMPAI", "BERSIH"], "Jangan tidur dengan pomade", "shower", "bilas"),
   tip("Jika rambut gugur berterusan atau kulit kepala merah, jumpa doktor atau pakar kulit.", ["GUGUR BERTERUSAN?", "JUMPA DOKTOR"], "Atau pakar kulit", "check", "doktor"),
   cta("Ada soalan pasal produk rambut? Komen POMADE.", ["Soalan pasal", "produk rambut?"], "POMADE", "Kami jawab!"),
 ], footnote=MED),
 V("39-sikap-barber-pro", G_, 65, ["#barberlife", "#barberprofesional", "#kerjayabarber", "#barbermalaysia", "#lelakimalaysia"], [
   hook("Apa beza barber biasa dengan barber profesional? Lima sikap ini.", ["BARBER BIASA", "VS", "PROFESIONAL"], [2], "scissors", "Lima sikap yang membezakan"),
   point("Satu, tepati masa. Pelanggan tak perlu menunggu tanpa sebab.", ["TEPATI", "MASA"], "Hormati masa pelanggan", "clock", "tepati"),
   point("Dua, kebersihan. Alat disterilkan, tempat kerja kemas.", ["JAGA", "KEBERSIHAN"], "Alat steril, tempat kemas", "broom", "kebersihan"),
   point("Tiga, mendengar sebelum memotong.", ["DENGAR", "DULU"], "Faham kehendak pelanggan", "talk", "mendengar"),
   point("Empat, jujur. Beritahu jika gaya itu tidak sesuai.", ["NASIHAT", "JUJUR"], "Beritahu jika tak sesuai", "chat", "jujur"),
   point("Lima, terus belajar teknik baharu.", ["TERUS", "BELAJAR"], "Ilmu tak pernah habis", "book", "belajar"),
   cta("Mana paling penting bagi anda? Komen nombornya.", ["Mana paling", "penting?"], "4", "Kongsi pendapat!"),
 ], music="trap"),
 V("40-kedai-tutup-setahun", D_, 35, ["#bisnesbarber", "#usahawanmalaysia", "#tipsbisnes", "#barbershopmalaysia", "#lelakimalaysia"], [
   hook("Kenapa ada barbershop yang tutup selepas setahun? Ini antara sebabnya.", ["TUTUP", "SELEPAS", "SETAHUN?"], [2], "shop", "Antara sebab biasa"),
   point("Pertama, lokasi kurang sesuai, dengan sewa yang terlalu tinggi.", ["LOKASI &", "SEWA"], "Sewa tinggi, pelanggan kurang", "shop", "lokasi"),
   point("Kedua, tiada modal simpanan untuk bulan-bulan awal yang perlahan.", ["TIADA MODAL", "SIMPANAN"], "Bulan awal biasanya perlahan", "coin", "simpanan"),
   point("Ketiga, pelanggan datang sekali, tapi tidak kembali.", ["TIADA PELANGGAN", "TETAP"], "Datang sekali, tak kembali", "cross", "kembali"),
   point("Keempat, tiada rekod kewangan, jadi masalah lambat dikesan.", ["TIADA REKOD", "KEWANGAN"], "Masalah lambat dikesan", "book", "rekod"),
   tip("Rancang awal, simpan modal, dan jaga pelanggan sejak hari pertama.", ["RANCANG", "DARI AWAL"], "Modal, rekod & pelanggan tetap", "check", "rancang"),
   cta("Ada pengalaman sendiri? Komen BISNES.", ["Ada pengalaman", "sendiri?"], "BISNES", "Kongsi cerita!"),
 ]),
 V("41-rambut-tentera", E_, 46, ["#sejarahrambut", "#rambuttentera", "#faktamenarik", "#crewcut", "#lelakimalaysia"], [
   hook("Kenapa potongan rambut tentera sangat pendek? Ada sebab praktikalnya.", ["KENAPA RAMBUT", "TENTERA", "PENDEK?"], [2], "cut-crew", "Ada sebab praktikalnya"),
   point("Pertama, kebersihan. Rambut pendek lebih mudah dijaga semasa latihan, dan mengurangkan masalah kutu.", ["LEBIH", "BERSIH"], "Mudah dijaga, kurang kutu", "shower", "kebersihan"),
   point("Kedua, keselamatan. Topi keledar dan topeng gas lebih padat dipakai.", ["LEBIH", "SELAMAT"], "Topi keledar lebih padat", "check", "keselamatan"),
   point("Ketiga, disiplin dan keseragaman. Semua kelihatan sama dan kemas.", ["DISIPLIN &", "SERAGAM"], "Semua nampak kemas & sama", "star", "disiplin"),
   tip("Hari ini, gaya crew cut dan buzz cut pun popular dalam kalangan orang awam.", ["KINI JADI", "TREND"], "Crew cut & buzz cut", "clipper", "popular"),
   cta("Pernah cuba potongan ala tentera? Komen BUZZ.", ["Pernah cuba", "gaya tentera?"], "BUZZ", "Kongsi gambar!"),
 ]),
 V("42-mousse-vs-gel", F_, 56, ["#hairmousse", "#hairgel", "#produkrambut", "#rambutlelaki", "#menshairstyle"], [
   hook("Hair mousse atau hair gel? Ramai tak tahu bezanya.", ["MOUSSE", "ATAU", "GEL?"], [2], "spray", "Ramai tak tahu bezanya"),
   compare("Mousse berbentuk buih ringan, memberi volume dan pegangan lembut. Gel pula memberi pegangan lebih kuat, dengan kesan basah dan berkilat.",
     side("MOUSSE", "spray", [("+", "Ringan & ada volume"), ("+", "Pegangan lembut")], "mousse"),
     side("GEL", "drop", [("+", "Pegangan kuat"), ("o", "Kesan basah & berkilat")], "gel")),
   tip("Rambut nipis dan mahu nampak lebih tebal? Cuba mousse. Mahu gaya kemas yang tahan lama? Pilih gel.", ["PILIH IKUT", "GAYA"], "Nipis: mousse. Kemas: gel.", "check", "nipis"),
   tip("Untuk kedua-duanya, sapu pada rambut yang lembap, dan gunakan sedikit sahaja.", ["RAMBUT LEMBAP,", "SEDIKIT SAHAJA"], "Elak rambut jadi keras", "hand", "lembap"),
   cta("Anda geng mousse atau gel? Komen GEL atau MOUSSE.", ["Geng mousse", "atau gel?"], "GEL", "Kongsi pilihan!"),
 ]),
 V("43-terus-belajar", G_, 66, ["#barberlife", "#kerjayabarber", "#motivasi", "#barbermalaysia", "#lelakimalaysia"], [
   hook("Dah bertahun jadi barber, perlu belajar lagi? Jawapannya, ya.", ["DAH PAKAR,", "PERLU BELAJAR", "LAGI?"], [2], "book", "Jawapannya, ya"),
   point("Trend rambut sentiasa berubah. Gaya yang popular hari ini mungkin berbeza tahun depan.", ["TREND", "BERUBAH"], "Gaya popular sentiasa bertukar", "calendar", "trend"),
   point("Alat dan teknik baharu sentiasa muncul, dan boleh buat kerja lebih cepat dan kemas.", ["ALAT & TEKNIK", "BAHARU"], "Kerja lebih cepat & kemas", "clipper", "alat"),
   point("Pelanggan pun makin bijak. Mereka tengok video, dan mahu hasil yang lebih tepat.", ["PELANGGAN", "MAKIN BIJAK"], "Jangkaan makin tinggi", "camera", "pelanggan"),
   tip("Ikuti kursus, sertai pertandingan, dan belajar daripada barber lain.", ["KURSUS &", "PERTANDINGAN"], "Belajar daripada barber lain", "trophy", "kursus"),
   follow("Ikuti kami untuk lebih banyak ilmu dunia barber.", ["Ikuti kami untuk", "ilmu dunia", "barber"], "Ilmu & inspirasi barber"),
 ], music="trap", handle="@elasbarbershop.official", tagline="Lebih daripada sekadar gunting rambut."),
 V("44-gaji-vs-komisen", D_, 36, ["#bisnesbarber", "#gajibarber", "#usahawanmalaysia", "#barbershopmalaysia", "#lelakimalaysia"], [
   hook("Gaji tetap atau komisen? Ini persoalan besar untuk barber dan pemilik kedai.", ["GAJI TETAP", "ATAU", "KOMISEN?"], [2], "coin", "Untuk barber & pemilik kedai"),
   compare("Gaji tetap memberi pendapatan yang stabil, tetapi kurang ganjaran bila ramai pelanggan. Komisen pula ikut jumlah kerja, tetapi pendapatan boleh naik turun.",
     side("GAJI TETAP", "calendar", [("+", "Pendapatan stabil"), ("-", "Kurang ganjaran prestasi")], "gaji"),
     side("KOMISEN", "coin", [("+", "Ikut jumlah kerja"), ("-", "Boleh naik turun")], "komisen")),
   point("Ramai kedai kini guna gabungan, iaitu gaji asas ditambah komisen.", ["GAJI ASAS", "+ KOMISEN"], "Gabungan dua sistem", "check", "gabungan"),
   tip("Yang penting, sistem itu adil, jelas, dan dipersetujui dari awal.", ["ADIL &", "JELAS"], "Setuju dari awal", "book", "adil"),
   cta("Barber, anda pilih yang mana? Komen GAJI atau KOMISEN.", ["Anda pilih", "yang mana?"], "GAJI", "Kongsi pendapat!"),
 ]),
 V("45-pisau-cukur", E_, 47, ["#sejarahbarber", "#straightrazor", "#faktamenarik", "#barberlife", "#lelakimalaysia"], [
   hook("Sebelum ada pisau cukur pakai buang, barber menggunakan pisau cukur tradisional. Ini sejarahnya.", ["SEJARAH", "PISAU CUKUR", "TRADISIONAL"], [2], "razor", "Sebelum pakai buang"),
   point("Pisau cukur lurus, atau straight razor, digunakan barber selama beratus tahun.", ["STRAIGHT", "RAZOR"], "Digunakan beratus tahun", "razor", "lurus"),
   point("Ia perlu diasah dan dijaga dengan teliti, dan memerlukan tangan yang sangat mahir.", ["PERLU", "KEMAHIRAN"], "Diasah & dijaga teliti", "hand", "diasah"),
   point("Pada awal abad ke-20, pisau cukur keselamatan dengan bilah boleh tukar mula popular.", ["PISAU", "KESELAMATAN"], "Bilah boleh tukar, awal 1900-an", "check", "keselamatan"),
   tip("Hari ini, barber masih guna pisau cukur lurus, tetapi dengan bilah pakai buang untuk kebersihan.", ["BILAH", "PAKAI BUANG"], "Untuk kebersihan pelanggan", "check", "kebersihan"),
   cta("Pernah bercukur dengan pisau cukur lurus? Komen CUKUR.", ["Pernah cukur", "dengan razor?"], "CUKUR", "Kongsi pengalaman!"),
 ]),
 V("46-produk-tak-tahan", F_, 57, ["#produkrambut", "#stylingrambut", "#tipsrambut", "#rambutlelaki", "#menshairstyle"], [
   hook("Pagi rambut kemas, tengah hari dah jatuh? Ini sebabnya.", ["PRODUK", "TAK TAHAN", "LAMA?"], [2], "jar", "Pagi kemas, tengah hari jatuh"),
   point("Pertama, produk disapu pada rambut yang terlalu basah, jadi pegangannya lemah.", ["RAMBUT TERLALU", "BASAH"], "Pegangan jadi lemah", "drop", "basah"),
   point("Kedua, jenis produk tidak sesuai dengan jenis rambut anda.", ["PRODUK", "TAK SESUAI"], "Ikut jenis rambut", "cross", "jenis"),
   point("Ketiga, cuaca panas dan peluh di Malaysia memang mencabar.", ["PANAS &", "PELUH"], "Cuaca Malaysia mencabar", "sun", "panas"),
   point("Keempat, selalu sentuh dan betulkan rambut dengan tangan.", ["SELALU", "SENTUH"], "Bentuk rambut rosak", "hand", "sentuh"),
   tip("Keringkan rambut dengan blow dryer dulu, kemudian baru sapu produk.", ["BLOW DRY", "DULU"], "Baru sapu produk", "hairdryer", "blow"),
   cta("Rambut anda tahan berapa jam? Komen JAM.", ["Tahan berapa", "jam?"], "JAM", "Kongsi jawapan!"),
 ]),
 V("47-sijil-vs-pengalaman", G_, 67, ["#kerjayabarber", "#skm", "#barberlife", "#barbermalaysia", "#lelakimalaysia"], [
   hook("Sijil kemahiran atau pengalaman, mana lebih penting untuk seorang barber?", ["SIJIL ATAU", "PENGALAMAN?"], [1], "book", "Mana lebih penting?"),
   compare("Sijil memberi asas yang betul dan menambah kepercayaan pelanggan. Pengalaman pula mengasah kemahiran dan kepantasan, melalui ribuan potongan.",
     side("SIJIL", "book", [("+", "Asas yang betul"), ("+", "Tambah kepercayaan")], "sijil"),
     side("PENGALAMAN", "scissors", [("+", "Kemahiran diasah"), ("+", "Lebih pantas")], "pengalaman")),
   point("Di Malaysia, contohnya, ada Sijil Kemahiran Malaysia untuk bidang dandanan rambut.", ["CONTOH:", "SKM"], "Sijil Kemahiran Malaysia", "check", "malaysia"),
   tip("Jawapannya, kedua-duanya penting. Sijil membuka pintu, pengalaman membawa anda jauh.", ["KEDUA-DUANYA", "PENTING"], "Sijil buka pintu", "trophy", "kedua"),
   cta("Anda setuju? Komen SETUJU.", ["Anda", "setuju?"], "SETUJU", "Kongsi pendapat!"),
 ], music="trap"),
 V("48-pekerja-bagus-pergi", D_, 37, ["#bisnesbarber", "#pengurusan", "#usahawanmalaysia", "#barbershopmalaysia", "#lelakimalaysia"], [
   hook("Kenapa barber yang bagus selalu meninggalkan kedai? Pemilik kedai, dengar sini.", ["KENAPA PEKERJA", "BAGUS", "PERGI?"], [2], "person", "Pemilik kedai, dengar sini"),
   point("Pertama, tiada peluang untuk berkembang atau naik pangkat.", ["TIADA", "PELUANG"], "Tak nampak masa depan", "sprout", "peluang"),
   point("Kedua, bayaran tidak adil berbanding hasil kerja.", ["BAYARAN", "TAK ADIL"], "Tak setimpal dengan kerja", "coin", "bayaran"),
   point("Ketiga, usaha mereka tidak dihargai.", ["TIDAK", "DIHARGAI"], "Pujian pun jarang", "thumb", "dihargai"),
   point("Keempat, suasana kerja yang tidak sihat.", ["SUASANA", "TAK SIHAT"], "Tekanan & konflik", "stress", "suasana"),
   tip("Beri latihan, bayaran yang adil, dan penghargaan. Pekerja bagus akan kekal.", ["LATIH, BAYAR,", "HARGAI"], "Pekerja bagus akan kekal", "trophy", "latihan"),
   cta("Pernah alami sendiri? Komen nombornya.", ["Pernah alami", "sendiri?"], "2", "Kongsi cerita!"),
 ]),
 V("49-rambut-menipis", A_, 1, ["#rambutnipis", "#rambutgugur", "#kesihatanrambut", "#tipsrambut", "#lelakimalaysia"], [
   hook("Kenapa rambut lelaki semakin menipis? Ini sebab yang paling biasa.", ["KENAPA RAMBUT", "MAKIN", "MENIPIS?"], [2], "hair-thin", "Sebab paling biasa"),
   point("Sebab paling biasa ialah faktor genetik dan hormon, yang dipanggil keguguran rambut corak lelaki.", ["GENETIK &", "HORMON"], "Keguguran rambut corak lelaki", "dna", "genetik"),
   point("Ia biasanya bermula di pelipis atau di bahagian atas kepala, secara perlahan-lahan.", ["PELIPIS &", "UBUN-UBUN"], "Bermula perlahan-lahan", "scalp", "pelipis"),
   point("Faktor lain seperti tekanan, pemakanan dan masalah kesihatan juga boleh menyumbang.", ["FAKTOR", "LAIN"], "Tekanan, pemakanan, kesihatan", "stress", "tekanan"),
   tip("Jika rambut menipis dengan cepat, jumpa doktor atau pakar kulit untuk pilihan rawatan.", ["JUMPA", "PAKAR"], "Ada pilihan rawatan", "check", "doktor"),
   tip("Sementara itu, potongan yang betul boleh buat rambut nampak lebih penuh.", ["POTONGAN", "YANG BETUL"], "Rambut nampak lebih penuh", "scissors", "potongan"),
   cta("Nak cadangan gaya untuk rambut nipis? Komen NIPIS.", ["Nak cadangan", "gaya?"], "NIPIS", "Kami bantu!"),
 ], footnote=MED),
 V("50-budaya-rambut", E_, 48, ["#budaya", "#sejarahrambut", "#faktamenarik", "#rambutlelaki", "#lelakimalaysia"], [
   hook("Bagi sesetengah budaya, rambut bukan sekadar gaya. Ia membawa makna.", ["RAMBUT &", "BUDAYA"], [1], "flag", "Bukan sekadar gaya"),
   point("Bagi lelaki Sikh, rambut tidak dipotong sebagai sebahagian daripada amalan agama, dan dililit dengan serban.", ["SIKH:", "KESH"], "Rambut tak dipotong, berserban", "person", "sikh"),
   point("Dalam masyarakat Melayu, ada adat cukur jambul untuk bayi, sebagai tanda kesyukuran.", ["MELAYU:", "CUKUR JAMBUL"], "Tanda kesyukuran untuk bayi", "razor", "jambul"),
   point("Di Jepun zaman dahulu, samurai mempunyai gaya rambut khas yang dipanggil chonmage.", ["JEPUN:", "CHONMAGE"], "Gaya rambut samurai", "star", "samurai"),
   tip("Sebab itu, barber yang baik menghormati budaya dan kepercayaan setiap pelanggan.", ["HORMATI", "BUDAYA"], "Setiap pelanggan berbeza", "check", "menghormati"),
   cta("Ada adat rambut dalam keluarga anda? Komen ADAT.", ["Ada adat rambut", "dalam keluarga?"], "ADAT", "Kongsi cerita!"),
 ]),
 V("51-cabaran-10-tahun", C_, 28, ["#barberlife", "#realitibarber", "#kerjayabarber", "#barbermalaysia", "#lelakimalaysia"], [
   hook("Sepuluh tahun menjadi barber. Apa cabaran yang orang jarang nampak?", ["CABARAN", "10 TAHUN", "JADI BARBER"], [1], "clock", "Yang orang jarang nampak"),
   point("Berdiri berjam-jam setiap hari boleh memberi kesan kepada belakang dan kaki.", ["BERDIRI", "BERJAM-JAM"], "Belakang & kaki terkesan", "person", "berdiri"),
   point("Trend sentiasa berubah, jadi barber perlu terus belajar.", ["TREND", "BERUBAH"], "Perlu terus belajar", "calendar", "trend"),
   point("Setiap pelanggan berbeza, dan ada hari yang memang menguji kesabaran.", ["UJIAN", "KESABARAN"], "Setiap pelanggan berbeza", "chat", "kesabaran"),
   point("Persaingan pun semakin ramai, terutamanya di kawasan bandar.", ["PERSAINGAN", "SENGIT"], "Kedai baharu di mana-mana", "shop", "persaingan"),
   tip("Tapi bagi yang bertahan, kemahiran dan pelanggan setia ialah ganjaran terbesar.", ["GANJARAN", "TERBESAR"], "Kemahiran & pelanggan setia", "trophy", "ganjaran"),
   cta("Barber, apa cabaran terbesar anda? Komen CABARAN.", ["Cabaran", "terbesar anda?"], "CABARAN", "Kongsi cerita!"),
 ]),
 V("52-terlalu-banyak-produk", F_, 58, ["#produkrambut", "#tipsrambut", "#rambutlelaki", "#menshairstyle", "#lelakimalaysia"], [
   hook("Apa jadi kalau guna produk rambut terlalu banyak?", ["TERLALU BANYAK", "PRODUK", "RAMBUT?"], [2], "jar", "Ini yang berlaku"),
   point("Rambut nampak berminyak dan berat, bukannya kemas.", ["BERMINYAK", "& BERAT"], "Bukannya kemas", "oil", "berminyak"),
   point("Gaya jadi leper, sebab rambut tak mampu menahan berat produk.", ["GAYA JADI", "LEPER"], "Rambut tak tahan berat", "cross", "leper"),
   point("Produk terkumpul di kulit kepala, dan boleh menyebabkan gatal atau serpihan putih.", ["TERKUMPUL DI", "KULIT KEPALA"], "Gatal & serpihan putih", "scalp", "terkumpul"),
   tip("Mula dengan sebesar hujung jari, dan tambah sedikit jika perlu.", ["MULA", "SEDIKIT"], "Tambah jika perlu", "hand", "hujung"),
   tip("Bila guna produk setiap hari, cuci rambut sampai bersih.", ["CUCI SAMPAI", "BERSIH"], "Elak produk terkumpul", "shower", "cuci"),
   cta("Pernah terlebih produk? Komen PRODUK.", ["Pernah terlebih", "produk?"], "PRODUK", "Kongsi pengalaman!"),
 ]),
 V("53-kerjaya-anak-muda", G_, 68, ["#kerjayabarber", "#anakmuda", "#motivasi", "#barbermalaysia", "#lelakimalaysia"], [
   hook("Kenapa golongan muda patut pertimbangkan kerjaya sebagai barber?", ["KERJAYA BARBER", "UNTUK ANAK", "MUDA?"], [2], "scissors", "Ini sebabnya"),
   point("Permintaan sentiasa ada. Rambut sentiasa tumbuh, dan orang perlukan barber.", ["PERMINTAAN", "SENTIASA ADA"], "Rambut sentiasa tumbuh", "calendar", "permintaan"),
   point("Ia kerja kreatif. Setiap potongan ialah hasil seni anda.", ["KERJA", "KREATIF"], "Setiap potongan hasil seni", "star", "kreatif"),
   point("Ada laluan untuk menjadi usahawan, dengan kedai dan pasukan sendiri.", ["LALUAN", "USAHAWAN"], "Kedai & pasukan sendiri", "shop", "usahawan"),
   point("Tetapi ia perlukan latihan, disiplin dan kerja keras.", ["PERLU", "KERJA KERAS"], "Latihan & disiplin", "book", "latihan"),
   follow("Ikuti kami untuk lebih banyak kisah kerjaya barber.", ["Ikuti kami untuk", "kisah kerjaya", "barber"], "Kerjaya & inspirasi barber"),
 ], music="trap", handle="@elasbarbershop.official", tagline="Lebih daripada sekadar gunting rambut.",
   footnote="*Pendapatan bergantung pada kemahiran, lokasi dan usaha masing-masing."),
 V("54-cepat-beruban", A_, 2, ["#uban", "#kesihatanrambut", "#tipsrambut", "#faktarambut", "#lelakimalaysia"], [
   hook("Kenapa ada orang cepat beruban, walaupun masih muda?", ["KENAPA CEPAT", "BERUBAN?"], [1], "hair-texture", "Walaupun masih muda"),
   point("Uban terjadi apabila pigmen warna rambut, iaitu melanin, semakin berkurangan.", ["MELANIN", "BERKURANG"], "Pigmen warna rambut", "drop", "melanin"),
   point("Faktor terbesar ialah genetik. Jika ibu bapa awal beruban, anda juga mungkin begitu.", ["FAKTOR", "GENETIK"], "Ikut keturunan", "dna", "genetik"),
   point("Merokok, dan kekurangan nutrien seperti vitamin B12, juga dikaitkan dengan uban awal.", ["MEROKOK &", "NUTRIEN"], "Contohnya vitamin B12", "cross", "merokok"),
   point("Mitos, cabut satu uban akan buat dua tumbuh. Itu tidak benar, tapi elakkan mencabut kerana ia boleh merosakkan folikel.", ["MITOS", "CABUT UBAN"], "Tak tumbuh dua, tapi elak cabut", "hand", "mitos"),
   tip("Jika uban muncul sangat awal atau tiba-tiba, dapatkan nasihat doktor.", ["NASIHAT", "DOKTOR"], "Jika terlalu awal", "check", "doktor"),
   cta("Bila anda nampak uban pertama? Komen UBAN.", ["Bila uban", "pertama anda?"], "UBAN", "Kongsi cerita!"),
 ], footnote=MED),
 V("55-perang-harga", D_, 38, ["#bisnesbarber", "#hargagunting", "#usahawanmalaysia", "#barbershopmalaysia", "#lelakimalaysia"], [
   hook("Kedai sebelah turunkan harga. Patutkah anda ikut?", ["PERANG", "HARGA"], [1], "tag", "Patutkah anda ikut?"),
   point("Bila semua kedai berlumba menurunkan harga, keuntungan semua orang semakin kecil.", ["UNTUNG", "MENGECIL"], "Semua kedai terjejas", "coin", "keuntungan"),
   point("Kualiti mula terjejas, sebab barber terpaksa memotong lebih cepat untuk menampung kos.", ["KUALITI", "TERJEJAS"], "Kerja terburu-buru", "clock", "kualiti"),
   point("Pelanggan yang datang kerana harga murah, akan pergi bila jumpa yang lebih murah.", ["PELANGGAN", "TAK SETIA"], "Pergi bila jumpa lebih murah", "cross", "murah"),
   tip("Bersaing dengan nilai, iaitu servis, pengalaman dan hasil yang konsisten.", ["BERSAING", "DENGAN NILAI"], "Servis, pengalaman & konsisten", "trophy", "nilai"),
   cta("Harga atau kualiti, mana anda pilih? Komen KUALITI.", ["Harga atau", "kualiti?"], "KUALITI", "Kongsi pendapat!"),
 ]),
 V("56-punca-kelemumur", A_, 3, ["#kelemumur", "#kulitkepala", "#kesihatanrambut", "#tipsrambut", "#lelakimalaysia"], [
   hook("Apa sebenarnya yang menyebabkan kelemumur? Bukan semestinya sebab rambut kotor.", ["PUNCA", "KELEMUMUR"], [1], "scalp", "Bukan semestinya kotor"),
   point("Kelemumur sering dikaitkan dengan sejenis yis yang hidup di kulit kepala, dan minyak semula jadi.", ["YIS &", "MINYAK"], "Biasa ada di kulit kepala", "oil", "yis"),
   point("Kulit kepala yang kering, atau sensitif kepada produk tertentu, juga boleh menyebabkan serpihan.", ["KULIT KERING", "& SENSITIF"], "Reaksi pada produk", "cross", "kering"),
   point("Cuaca, tekanan, dan jarang mencuci rambut boleh menjadikannya lebih teruk.", ["CUACA &", "TEKANAN"], "Boleh jadi lebih teruk", "stress", "cuaca"),
   tip("Cuba syampu anti-kelemumur, dan ikut arahan pada botol.", ["SYAMPU", "ANTI-KELEMUMUR"], "Ikut arahan pada botol", "check", "syampu"),
   tip("Jika gatal teruk, merah, atau tidak sembuh, jumpa doktor atau pakar kulit.", ["TAK SEMBUH?", "JUMPA PAKAR"], "Gatal teruk atau merah", "check", "doktor"),
   cta("Ada masalah kelemumur? Komen KELEMUMUR.", ["Ada masalah", "kelemumur?"], "KELEMUMUR", "Kami kongsi tips!"),
 ], footnote=MED),
 V("57-barbershop-sosial", E_, 49, ["#barbershop", "#komuniti", "#faktamenarik", "#barberlife", "#lelakimalaysia"], [
   hook("Kenapa barbershop sejak dulu menjadi tempat lelaki bersembang?", ["BARBERSHOP", "TEMPAT", "BERSEMBANG?"], [2], "talk", "Sejak dulu lagi"),
   point("Lelaki datang secara berkala, jadi mereka kenal barber dan pelanggan lain.", ["DATANG", "BERKALA"], "Kenal barber & pelanggan lain", "calendar", "berkala"),
   point("Di kerusi barber, ramai rasa selesa untuk bercerita tentang kerja, keluarga dan bola.", ["RUANG", "SELESA"], "Kerja, keluarga & bola", "chat", "selesa"),
   point("Sejak zaman Rom purba, kedai barber memang menjadi tempat bertukar berita.", ["TRADISI", "LAMA"], "Sejak zaman Rom purba", "book", "rom"),
   tip("Sebab itu, barbershop bukan sekadar kedai. Ia sebahagian daripada komuniti.", ["SEBAHAGIAN", "KOMUNITI"], "Bukan sekadar kedai", "shop", "komuniti"),
   cta("Apa topik paling kerap di kerusi barber? Komen TOPIK.", ["Topik paling", "kerap?"], "TOPIK", "Kongsi jawapan!"),
 ]),
 V("58-barber-burnout", C_, 29, ["#barberlife", "#burnout", "#realitibarber", "#barbermalaysia", "#lelakimalaysia"], [
   hook("Barber pun boleh mengalami burnout. Tapi ramai tak bercakap mengenainya.", ["BARBER PUN", "BOLEH", "BURNOUT"], [2], "stress", "Ramai tak bercakap mengenainya"),
   point("Waktu kerja panjang, dan kadang-kadang tiada hari cuti yang betul.", ["WAKTU KERJA", "PANJANG"], "Cuti pun jarang", "clock", "waktu"),
   point("Badan penat kerana berdiri sepanjang hari.", ["PENAT", "FIZIKAL"], "Berdiri sepanjang hari", "person", "badan"),
   point("Emosi juga penat, kerana sentiasa melayan dan mendengar pelanggan.", ["PENAT", "EMOSI"], "Sentiasa melayan pelanggan", "talk", "emosi"),
   tip("Ambil rehat yang cukup, tetapkan had waktu kerja, dan jaga kesihatan.", ["REHAT &", "HAD KERJA"], "Jaga kesihatan diri", "sleep", "rehat"),
   tip("Jika tekanan berterusan, jangan malu untuk dapatkan bantuan profesional.", ["DAPATKAN", "BANTUAN"], "Jangan malu", "check", "bantuan"),
   cta("Barber, bila kali terakhir anda bercuti? Komen CUTI.", ["Bila kali terakhir", "anda bercuti?"], "CUTI", "Jaga diri!"),
 ]),
 V("59-fungsi-keratin", F_, 59, ["#keratin", "#keratintreatment", "#rambutlicin", "#rambutkembang", "#lelakimalaysia"], [
   hook("Apa sebenarnya fungsi keratin pada rambut? Ramai salah faham.", ["APA FUNGSI", "KERATIN?"], [1], "hair-texture", "Ramai salah faham"),
   point("Keratin ialah sejenis protein yang membentuk struktur rambut anda.", ["PROTEIN", "RAMBUT"], "Bina struktur rambut", "dna", "protein"),
   point("Bila rambut rosak atau kembang, lapisan luarnya terbuka dan kasar.", ["RAMBUT", "KEMBANG"], "Lapisan luar terbuka", "hairfall", "kembang"),
   point("Rawatan keratin membantu melicinkan rambut dan mengurangkan kembang, untuk tempoh beberapa bulan.", ["RAWATAN", "KERATIN"], "Licin untuk beberapa bulan", "check", "rawatan"),
   tip("Ia tidak kekal. Ikut penjagaan selepas rawatan, dan guna syampu yang sesuai.", ["TIDAK", "KEKAL"], "Ikut penjagaan selepas rawatan", "shower", "kekal"),
   cta("Nak tahu lebih pasal rawatan keratin? Komen KERATIN.", ["Nak tahu lebih", "pasal keratin?"], "KERATIN", "Kami jawab!"),
 ], footnote="*Hasil dan tempoh bergantung pada jenis rambut."),
 V("60-gunting-ke-syarikat", G_, 69, ["#usahawanmalaysia", "#bisnesbarber", "#kepimpinan", "#barbermalaysia", "#lelakimalaysia"], [
   hook("Daripada memegang mesin gunting, kepada menguruskan sebuah syarikat. Apa yang berubah?", ["DARI GUNTING", "KE SYARIKAT"], [1], "clipper", "Apa yang berubah?"),
   point("Dulu, fokus pada setiap pelanggan di kerusi anda sendiri.", ["DULU: SATU", "KERUSI"], "Fokus pada kerja sendiri", "scissors", "dulu"),
   point("Kini, perlu membina sistem supaya kedai boleh berjalan tanpa anda.", ["BINA", "SISTEM"], "Kedai jalan tanpa anda", "book", "sistem"),
   point("Perlu memilih, melatih dan memimpin pasukan.", ["PIMPIN", "PASUKAN"], "Pilih, latih & pimpin", "person", "pasukan"),
   point("Perlu memahami kewangan, pemasaran dan jenama.", ["KEWANGAN &", "JENAMA"], "Bukan lagi kerja gunting", "coin", "kewangan"),
   tip("Kemahiran gunting membuka jalan. Kemahiran memimpin membawa anda lebih jauh.", ["DARI TANGAN", "KE KEPIMPINAN"], "Pimpin membawa lebih jauh", "trophy", "memimpin"),
   follow("Ikuti kami untuk lebih banyak ilmu bisnes barber.", ["Ikuti kami untuk", "ilmu bisnes", "barber"], "Bisnes & kepimpinan barber"),
 ], music="trap", handle="@elasbarbershop.official", tagline="Lebih daripada sekadar gunting rambut."),
 V("61-topi-botak", A_, 4, ["#mitosrambut", "#rambutgugur", "#kesihatanrambut", "#tipsrambut", "#lelakimalaysia"], [
   hook("Adakah memakai topi setiap hari boleh menyebabkan botak?", ["TOPI BUAT", "BOTAK?"], [1], "cap", "Mitos atau fakta?"),
   point("Untuk kebanyakan orang, memakai topi biasa tidak menyebabkan botak.", ["KEBANYAKANNYA", "MITOS"], "Topi biasa tak buat botak", "check", "kebanyakan"),
   point("Tetapi topi yang terlalu ketat, dipakai lama setiap hari, boleh menarik rambut dan merosakkannya.", ["TERLALU", "KETAT"], "Tarikan berterusan", "cross", "ketat"),
   point("Topi yang kotor dan berpeluh juga boleh merengsakan kulit kepala.", ["KOTOR &", "BERPELUH"], "Boleh rengsakan kulit kepala", "scalp", "kotor"),
   tip("Pilih saiz yang selesa, cuci topi selalu, dan beri kulit kepala bernafas.", ["SELESA &", "BERSIH"], "Cuci topi selalu", "check", "selesa"),
   cta("Anda geng topi? Komen TOPI.", ["Anda geng", "topi?"], "TOPI", "Kongsi gaya!"),
 ], footnote=MED),
 V("62-pelanggan-tetap", D_, 39, ["#bisnesbarber", "#pelanggantetap", "#tipsbisnes", "#barbershopmalaysia", "#lelakimalaysia"], [
   hook("Macam mana nak jadikan pelanggan baharu, pelanggan tetap?", ["BAHARU JADI", "PELANGGAN", "TETAP"], [2], "person", "Ini caranya"),
   point("Ingat nama dan gaya kegemaran mereka.", ["INGAT", "NAMA"], "Dan gaya kegemaran", "chat", "nama"),
   point("Beri hasil yang konsisten setiap kali mereka datang.", ["HASIL", "KONSISTEN"], "Setiap kali datang", "check", "konsisten"),
   point("Hantar peringatan bila tiba masa untuk potong lagi.", ["HANTAR", "PERINGATAN"], "Bila tiba masa potong", "calendar", "peringatan"),
   point("Beri sebab untuk kembali, seperti kad kesetiaan.", ["KAD", "KESETIAAN"], "Sebab untuk kembali", "star", "kesetiaan"),
   tip("Pelanggan tetap ialah aset paling berharga untuk sebuah barbershop.", ["ASET PALING", "BERHARGA"], "Untuk setiap barbershop", "trophy", "aset"),
   cta("Barber, apa tips anda? Komen TIPS.", ["Apa tips", "anda?"], "TIPS", "Kongsi tips!"),
 ]),
 V("63-cukur-lebih-tebal", A_, 5, ["#mitosrambut", "#cukurkepala", "#faktarambut", "#tipsrambut", "#lelakimalaysia"], [
   hook("Betulkah mencukur kepala buat rambut tumbuh lebih tebal?", ["CUKUR KEPALA,", "RAMBUT", "LEBIH TEBAL?"], [2], "razor", "Mitos popular"),
   point("Ini mitos. Mencukur tidak mengubah bilangan atau ketebalan folikel rambut.", ["MITOS", "SEMATA"], "Folikel tak berubah", "cross", "mitos"),
   point("Rambut yang baru tumbuh terasa kasar, kerana hujungnya tumpul selepas dicukur.", ["HUJUNG", "TUMPUL"], "Sebab itu terasa kasar", "hair-texture", "tumpul"),
   point("Ia juga nampak lebih gelap, kerana belum terdedah kepada matahari.", ["NAMPAK", "GELAP"], "Belum terdedah matahari", "sun", "gelap"),
   tip("Nak rambut nampak lebih penuh? Pilih potongan dan produk yang sesuai.", ["POTONGAN", "YANG SESUAI"], "Nampak lebih penuh", "scissors", "potongan"),
   cta("Pernah percaya mitos ni? Komen MITOS.", ["Pernah percaya", "mitos ni?"], "MITOS", "Kongsi mitos lain!"),
 ]),
 V("64-evolusi-barbershop", E_, 50, ["#barbershop", "#sejarahbarber", "#barbermoden", "#barberlife", "#lelakimalaysia"], [
   hook("Dari kedai gunting tepi jalan, kepada barbershop moden. Beginilah evolusinya.", ["EVOLUSI", "BARBERSHOP"], [1], "shop", "Dulu dan kini"),
   point("Dulu, kedai gunting kecil dengan kerusi besi, dan pilihan gaya yang terhad.", ["DULU:", "RINGKAS"], "Kerusi besi, gaya terhad", "scissors", "dulu"),
   point("Kemudian, datang trend fade, skin fade, dan potongan yang lebih detail.", ["TREND", "FADE"], "Potongan lebih detail", "fade-mid", "fade"),
   point("Kini, tempahan dibuat dalam talian, dan ada servis grooming yang lengkap.", ["TEMPAHAN", "ONLINE"], "Servis grooming lengkap", "calendar", "talian"),
   point("Barbershop juga membina jenama sendiri, melalui media sosial.", ["JENAMA &", "MEDIA SOSIAL"], "Barbershop jadi jenama", "camera", "jenama"),
   cta("Anda suka barbershop lama atau moden? Komen MODEN.", ["Lama atau", "moden?"], "MODEN", "Kongsi pilihan!"),
 ]),
 V("65-jangan-pandang-rendah", C_, 30, ["#barberlife", "#hormatibarber", "#realitibarber", "#barbermalaysia", "#lelakimalaysia"], [
   hook("Jangan pandang rendah pekerjaan seorang barber. Ini sebabnya.", ["JANGAN", "PANDANG", "RENDAH"], [2], "confident", "Ini sebabnya"),
   point("Setiap potongan memerlukan kemahiran yang diasah bertahun-tahun.", ["KEMAHIRAN", "BERTAHUN"], "Bukan kerja sehari", "scissors", "kemahiran"),
   point("Barber bertanggungjawab terhadap kebersihan dan keselamatan pelanggan.", ["KEBERSIHAN &", "KESELAMATAN"], "Alat tajam setiap hari", "check", "keselamatan"),
   point("Ramai barber menyara keluarga, dan membina perniagaan sendiri.", ["MENYARA", "KELUARGA"], "Bina perniagaan sendiri", "shop", "keluarga"),
   tip("Setiap kerja yang jujur dan mahir, layak dihormati.", ["LAYAK", "DIHORMATI"], "Kerja jujur & mahir", "trophy", "dihormati"),
   cta("Tag barber yang anda hormati. Komen BARBER.", ["Tag barber", "anda!"], "BARBER", "Hargai mereka!"),
 ]),
 V("66-produk-ikut-rambut", F_, 60, ["#produkrambut", "#jenisrambut", "#tipsrambut", "#rambutlelaki", "#menshairstyle"], [
   hook("Produk rambut yang sama, hasil yang berbeza. Kenapa? Sebab jenis rambut anda.", ["PILIH PRODUK", "IKUT JENIS", "RAMBUT"], [2], "jar", "Hasil berbeza ikut rambut"),
   point("Rambut nipis dan halus, pilih produk ringan seperti mousse atau styling powder.", ["RAMBUT", "NIPIS"], "Mousse atau styling powder", "powder", "nipis"),
   point("Rambut tebal dan kasar, perlukan pegangan kuat seperti wax atau pomade.", ["RAMBUT", "TEBAL"], "Wax atau pomade", "jar", "tebal"),
   point("Rambut kerinting, cuba krim yang melembutkan dan mengawal kembang.", ["RAMBUT", "KERINTING"], "Krim untuk kawal kembang", "hair-texture", "kerinting"),
   point("Kulit kepala berminyak, elakkan produk yang terlalu berat.", ["KULIT KEPALA", "BERMINYAK"], "Elak produk berat", "oil", "berminyak"),
   cta("Tak pasti jenis rambut anda? Komen JENIS, kami bantu.", ["Tak pasti", "jenis rambut?"], "JENIS", "Kami bantu!"),
 ]),
 V("67-ai-dan-barber", G_, 70, ["#ai", "#masadepan", "#barberlife", "#barbermalaysia", "#lelakimalaysia"], [
   hook("Adakah AI akan mengambil alih kerja barber?", ["AI GANTI", "BARBER?"], [1], "bolt", "Ini pandangan kami"),
   point("AI sudah membantu barbershop dengan tempahan, pemasaran, dan cadangan gaya.", ["AI SEBAGAI", "PEMBANTU"], "Tempahan, pemasaran, cadangan gaya", "camera", "tempahan"),
   point("Malah, video ini sendiri dihasilkan dengan bantuan AI.", ["VIDEO INI", "PUN AI"], "Dengan bantuan AI", "check", "video"),
   point("Tetapi AI tidak boleh menggunting rambut, atau memahami pelanggan seperti manusia.", ["SENTUHAN", "MANUSIA"], "Tak boleh diganti", "scissors", "menggunting"),
   tip("Barber yang menggunakan AI dengan bijak, akan lebih maju ke hadapan.", ["GUNA AI", "DENGAN BIJAK"], "Barber akan lebih maju", "trophy", "bijak"),
   follow("Ikuti kami untuk lebih banyak cerita di sebalik kerusi barber.", ["Ikuti kami untuk", "cerita di sebalik", "kerusi barber"], "Lebih daripada sekadar gunting rambut"),
 ], handle="@elasbarbershop.official", tagline="Lebih daripada sekadar gunting rambut."),
]

# ---------------------------------------------------------------- Studio v2 demo (topic 111, format C: business simulation)
VIDEOS += [
 V("68-untung-sebenar-rm30k", D_, 111, ["#bisnesbarber", "#usahawanmalaysia", "#tipsbisnes", "#barbershopmalaysia", "#pengurusankewangan"], [
   dict(t="shop", vo="Jualan tinggi belum tentu untung besar. Bayangkan kedai gunting anda buat jualan tiga puluh ribu ringgit sebulan. Berapa sebenarnya yang tinggal?",
        lines=["RM30,000 SEBULAN.", "BERAPA UNTUNG?"], hl=[1],
        tts="Jualan tinggi, belum tentu untung besar. <break time=\"0.5s\" /> Bayangkan kedai gunting anda buat jualan tiga puluh ribu ringgit sebulan. Berapa sebenarnya yang tinggal?"),
   dict(t="chart", vo="Jualan ialah semua wang yang masuk ke kaunter. Keuntungan ialah baki selepas semua kos dibayar. Dua perkara ini sangat berbeza.",
        title=["JUALAN", "≠ UNTUNG"]),
   dict(t="split", vo="Ini contoh ilustrasi. Gaji dan komisen barber, dua belas ribu. Sewa kedai, empat ribu lima ratus. Produk, dua ribu empat ratus. Utiliti, seribu lima ratus. Peralatan, sembilan ratus. Lain-lain, seribu dua ratus. Baki keuntungan operasi, tujuh ribu lima ratus ringgit.",
        title=["KE MANA PERGI", "RM30,000?"], base=30000, lead_text="Contoh ilustrasi: daripada RM30,000 jualan sebulan, baki:",
        costs=[["Gaji barber", 12000], ["Sewa kedai", 4500], ["Produk", 2400], ["Utiliti", 1500], ["Peralatan", 900], ["Lain-lain", 1200]]),
   dict(t="rows", vo="Untung pun ada tiga jenis. Untung kasar ialah jualan tolak kos langsung servis. Untung bersih ialah baki selepas semua kos, cukai dan bayaran pinjaman. Aliran tunai pula ialah wang sebenar yang ada dalam akaun.",
        head="Untung pun ada tiga jenis", items=[
            dict(icon="coin", label="UNTUNG KASAR", desc="Jualan tolak kos langsung servis.", cue="kasar"),
            dict(icon="tag", label="UNTUNG BERSIH", desc="Selepas semua kos, cukai & pinjaman.", cue="bersih"),
            dict(icon="calendar", label="ALIRAN TUNAI", desc="Wang sebenar dalam akaun.", cue="aliran")]),
   tts(tip("Penyelesaiannya, asingkan duit kedai daripada duit peribadi. Bayar gaji diri sendiri, dan simpan dana kecemasan setiap bulan.",
           ["ASINGKAN", "DUIT KEDAI"], "Gaji diri sendiri + dana kecemasan", "coin", "asingkan"),
       "Penyelesaiannya, <break time=\"0.4s\" /> asingkan duit kedai daripada duit peribadi. Bayar gaji diri sendiri, dan simpan dana kecemasan setiap bulan."),
   cta("Ada soalan pasal bisnes barber? Komen UNTUNG, kami jawab.", ["Ada soalan", "bisnes barber?"], "UNTUNG", "Kami jawab!"),
 ], caption="""# Caption — 68-untung-sebenar-rm30k (Bisnes Di Sebalik Gunting · Studio v2 #111)

## TikTok

Jualan RM30,000 sebulan… tapi berapa untung sebenar? 🤔
Tengok sampai habis 👇
Ada soalan bisnes barber? Komen "UNTUNG" ✂️

#BisnesBarber #UsahawanMalaysia #ElasBarbershop #DiSebalikKerusiBarber #fyp #barbershopmalaysia

## Instagram

Jualan RM30,000 sebulan, tapi berapa yang sebenarnya tinggal? 👇

✂️ Jualan = semua wang masuk. Untung = baki selepas semua kos.
✨ Contoh ilustrasi: gaji & komisen, sewa, produk, bil, peralatan… baki operasi RM7,500
⏳ Untung kasar ≠ untung bersih ≠ aliran tunai
💡 Asingkan duit kedai & duit peribadi, bayar gaji sendiri, simpan dana kecemasan

Save untuk rujukan & share pada kawan yang nak buka kedai. Ada soalan? Komen "UNTUNG" atau DM kami 📩

*Angka dalam video ialah contoh ilustrasi, bukan angka sebenar Ela's Barbershop.

#BisnesBarber #UsahawanMalaysia #DiSebalikKerusiBarber #ElasBarbershop #barbershopmalaysia #barbermalaysia #tipsbisnes #pengurusankewangan #bisneskecil #usahawanmuda #reelsmalaysia

## Facebook

Ramai yang tengok kedai gunting penuh pelanggan dan terus fikir, "Untungnya kedai ni!" Tapi jualan dan keuntungan dua perkara berbeza.

Dalam video ini kami buat simulasi mudah: kedai dengan jualan RM30,000 sebulan. Selepas gaji & komisen barber, sewa, produk, bil utiliti, peralatan dan kos lain, baki keuntungan operasi cuma sekitar RM7,500, sebelum cukai dan bayaran pinjaman. (Contoh ilustrasi sahaja, bukan angka sebenar Ela's Barbershop.)

Kalau anda pemilik kedai, berapa peratus jualan yang betul-betul tinggal untuk anda? Jom kongsi pengalaman di ruangan komen 👇

#BisnesBarber #UsahawanMalaysia #ElasBarbershop

## YouTube Shorts

Tajuk: Jualan RM30,000 Sebulan, Berapa Untung Sebenar? | Bisnes Barber
Penerangan: Simulasi kewangan ringkas untuk pemilik barbershop: beza jualan, untung kasar, untung bersih dan aliran tunai. Angka ialah contoh ilustrasi. Siri Di Sebalik Kerusi Barber oleh Ela's Barbershop.
Tag: bisnes barber, untung kedai gunting, usahawan Malaysia, aliran tunai, barbershop Malaysia

## Threads

Jualan RM30,000 sebulan… tapi berapa untung sebenar? 🤔
Tengok sampai habis 👇
Ada soalan bisnes barber? Komen "UNTUNG" ✂️

#BisnesBarber #UsahawanMalaysia #ElasBarbershop #DiSebalikKerusiBarber
"""),
]

# ---------------------------------------------------------------- Studio v2 priority batch 1 (topics 73, 91, 131, 112)
H_, J_, N_ = "PSIKOLOGI DI SEBALIK KERUSI", "BARBER BERSIH, PELANGGAN SELAMAT", "DARI KEMAHIRAN KE KEJAYAAN"
VIDEOS += [
 V("69-cerita-pada-barber", H_, 73, ["#psikologi", "#kesihatanmental", "#barberlife", "#lelakimalaysia", "#DiSebalikKerusiBarber"], [
   hook("Pernah tak anda terfikir, kenapa ramai lelaki rasa selesa bercerita masalah hidup kepada barber?",
        ["KENAPA LELAKI", "BERCERITA", "PADA BARBER?"], [2], "talk", "Ini sebabnya"),
   point("Pertama, kerusi barber ialah ruang yang santai. Bagi sesetengah orang, bercakap tanpa perlu bertentang mata terasa lebih mudah.",
         ["RUANG", "SANTAI"], "Tak perlu bertentang mata", "mirror", "santai"),
   point("Kedua, kepercayaan dibina perlahan-lahan. Ramai pelanggan berjumpa barber yang sama setiap bulan, selama bertahun-tahun.",
         ["KEPERCAYAAN", "BERTAHUN"], "Barber yang sama setiap bulan", "thumb", "kepercayaan"),
   point("Satu kajian di United Kingdom mendapati ramai barber perasan perubahan kesihatan mental pelanggan mereka. Barbershop juga dilihat sesuai untuk menggalakkan kesihatan mental yang baik.",
         ["KAJIAN", "DI UK"], "Barbershop: ruang sokongan", "book", "kajian"),
   tts(tip("Barber bukan kaunselor, tetapi boleh menjadi pendengar yang baik. Jika masalah terasa berat, dapatkan bantuan profesional.",
           ["PENDENGAR", "YANG BAIK"], "Masalah berat? Jumpa profesional", "chat", "pendengar"),
       "Barber bukan kaunselor, <break time=\"0.4s\" /> tetapi boleh menjadi pendengar yang baik. Jika masalah terasa berat, dapatkan bantuan profesional."),
   cta("Pernah bercerita dengan barber anda? Komen PERNAH.", ["Pernah bercerita", "dengan barber?"], "PERNAH", "Kongsi pengalaman!"),
 ], voice="psikologi", caption="""# Caption — 69-cerita-pada-barber (Psikologi Di Sebalik Kerusi · #73)

## TikTok

Kenapa ramai lelaki selesa bercerita masalah hidup pada barber? 💈
Tengok sampai habis 👇
Pernah bercerita dengan barber anda? Komen "PERNAH" ✂️

#DiSebalikKerusiBarber #ElasBarbershop #kesihatanmental #lelakimalaysia #fyp #barbermalaysia

## Instagram

Kenapa ramai lelaki selesa bercerita masalah hidup pada barber? 👇

✂️ Ruang santai: bagi sesetengah orang, tak perlu bertentang mata buat lebih mudah bercakap
✨ Kepercayaan dibina bertahun-tahun dengan barber yang sama
⏳ Kajian di UK: ramai barber perasan perubahan kesihatan mental pelanggan, dan barbershop dilihat sesuai untuk menggalakkan kesihatan mental yang baik

Barber bukan kaunselor, tetapi boleh jadi pendengar yang baik. Kalau masalah terasa berat, dapatkan bantuan profesional 🤝

Save & share pada kawan. Pernah bercerita dengan barber anda? Komen "PERNAH" 📩

Sumber: Ogborn et al. (2022), BJPsych Open.

#DiSebalikKerusiBarber #ElasBarbershop #kesihatanmental #mentalhealthmalaysia #lelakimalaysia #barbermalaysia #barbershopmalaysia #psikologi #DuniaBarber #reelsmalaysia

## Facebook

Ada pelanggan yang datang potong rambut, dan dalam 30 minit di kerusi, dia bercerita tentang kerja, keluarga dan tekanan hidup. Kenapa ramai lelaki lebih selesa bercerita dengan barber?

Ruang yang santai, tak perlu bertentang mata, dan kepercayaan yang dibina bertahun-tahun. Satu kajian di UK (Ogborn et al., 2022) juga mendapati ramai barber perasan perubahan kesihatan mental pelanggan mereka.

Barber bukan kaunselor, tetapi boleh jadi pendengar yang baik. Kalau anda atau rakan anda rasa terbeban, dapatkan bantuan profesional.

Pernah bercerita dengan barber anda? Kongsi di komen 👇

#DiSebalikKerusiBarber #ElasBarbershop #kesihatanmental

## YouTube Shorts

Tajuk: Kenapa Lelaki Bercerita Masalah Hidup Kepada Barber? | Psikologi Barbershop
Penerangan: Kerusi barber, kepercayaan dan kesihatan mental lelaki. Barber bukan kaunselor, tetapi boleh jadi pendengar yang baik. Sumber: Ogborn et al. (2022), BJPsych Open. Siri Di Sebalik Kerusi Barber oleh Ela's Barbershop.
Tag: psikologi barbershop, kesihatan mental lelaki, barber Malaysia, Di Sebalik Kerusi Barber

## Threads

Kenapa ramai lelaki selesa bercerita masalah hidup pada barber? 💈
Tengok sampai habis 👇
Pernah bercerita dengan barber anda? Komen "PERNAH" ✂️

#DiSebalikKerusiBarber #ElasBarbershop #kesihatanmental #lelakimalaysia
"""),
 V("70-mesin-tak-dibersihkan", J_, 91, ["#kebersihan", "#barbershop", "#kesihatankulit", "#tipsrambut", "#DiSebalikKerusiBarber"], [
   hook("Apa yang sebenarnya berlaku jika mesin gunting rambut tidak dibersihkan?",
        ["MESIN GUNTING", "TAK", "DIBERSIHKAN?"], [2], "clipper", "Ini risikonya"),
   rows("Selepas setiap potongan, sisa rambut dan kulit mati boleh tertinggal pada bilah. Begitu juga minyak dan peluh dari kulit kepala. Kajian pada peralatan barber pernah menemui kuman seperti bakteria Staphylococcus, dan kulat penyebab kurap.",
        "Apa yang terkumpul pada mesin?", [
            dict(icon="hair-texture", label="SISA RAMBUT", desc="Serpihan rambut & kulit mati.", cue="sisa"),
            dict(icon="drop", label="MINYAK & PELUH", desc="Dari kulit kepala pelanggan.", cue="minyak"),
            dict(icon="dna", label="KUMAN & KULAT", desc="Bakteria & kulat kurap.", cue="kuman")]),
   point("Di Jerman, satu kajian mengaitkan jangkitan kurap pada kulit kepala dan janggut beberapa pelanggan dengan sebuah barbershop yang sama.",
         ["KES", "DI JERMAN"], "Kurap dikaitkan dengan barbershop", "flag", "jerman"),
   point("Sebab itu, peralatan perlu dibersihkan dan dibasmi kuman selepas setiap pelanggan, bukan sekali sehari sahaja.",
         ["SETIAP", "PELANGGAN"], "Bersihkan + basmi kuman", "spray", "setiap"),
   tts(tip("Sebagai pelanggan, perhatikan sama ada barber membersihkan peralatan sebelum mula. Kalau ragu, tanya sahaja. Jika kulit kepala gatal dan bersisik selepas potong rambut, jumpa doktor.",
           ["PERHATIKAN", "& TANYA"], "Gatal & bersisik? Jumpa doktor", "check", "perhatikan"),
       "Sebagai pelanggan, <break time=\"0.3s\" /> perhatikan sama ada barber membersihkan peralatan sebelum mula. Kalau ragu, tanya sahaja. Jika kulit kepala gatal dan bersisik selepas potong rambut, jumpa doktor."),
   cta("Barbershop anda bersih? Komen BERSIH.", ["Barbershop anda", "bersih?"], "BERSIH", "Kongsi pengalaman!"),
 ], voice="pendidikan", caption="""# Caption — 70-mesin-tak-dibersihkan (Barber Bersih, Pelanggan Selamat · #91)

## TikTok

Apa jadi kalau mesin gunting rambut tak dibersihkan? 😬
Tengok sampai habis 👇
Barbershop anda bersih? Komen "BERSIH" ✂️

#DiSebalikKerusiBarber #ElasBarbershop #kebersihan #IlmuBarber #fyp #barbershopmalaysia

## Instagram

Apa sebenarnya terkumpul pada mesin gunting yang tak dibersihkan? 👇

✂️ Sisa rambut, kulit mati, minyak & peluh tertinggal pada bilah
✨ Kajian pada peralatan barber pernah menemui bakteria Staphylococcus & kulat penyebab kurap
⏳ Di Jerman, satu kajian mengaitkan jangkitan kurap kulit kepala & janggut dengan sebuah barbershop
💡 Peralatan perlu dibersihkan & dibasmi kuman selepas SETIAP pelanggan

Sebagai pelanggan, perhatikan & tanya. Kulit kepala gatal dan bersisik selepas potong rambut? Jumpa doktor.

Save & share. Barbershop anda bersih? Komen "BERSIH" 📩

Sumber: ulasan jangkitan di barbershop (PMC11836655); kajian kes Jerman 2021 (Trichophyton tonsurans).

#DiSebalikKerusiBarber #ElasBarbershop #kebersihan #IlmuBarber #PenjagaanRambut #kesihatankulit #barbershopmalaysia #barbermalaysia #tipsrambut #reelsmalaysia

## Facebook

Pernah tengok barber terus guna mesin yang sama dari pelanggan sebelum tanpa dibersihkan? Selepas setiap potongan, sisa rambut, kulit mati, minyak dan peluh boleh tertinggal pada bilah.

Kajian pada peralatan barber pernah menemui bakteria dan kulat penyebab kurap, dan di Jerman satu kajian mengaitkan jangkitan kurap beberapa pelanggan dengan barbershop yang sama. Sebab itu peralatan perlu dibersihkan dan dibasmi kuman selepas setiap pelanggan.

Sebagai pelanggan, anda berhak bertanya. Dan jika kulit kepala gatal dan bersisik selepas potong rambut, jumpa doktor.

Apa yang anda perhatikan bila masuk barbershop? Kongsi di komen 👇

#DiSebalikKerusiBarber #ElasBarbershop #kebersihan

## YouTube Shorts

Tajuk: Apa Jadi Kalau Mesin Gunting Tak Dibersihkan? | Kebersihan Barbershop
Penerangan: Sisa rambut, minyak, bakteria dan kulat pada peralatan barber, dan kenapa peralatan perlu dibersihkan selepas setiap pelanggan. Bukan nasihat perubatan: jumpa doktor jika ada masalah kulit kepala. Siri Di Sebalik Kerusi Barber oleh Ela's Barbershop.
Tag: kebersihan barbershop, mesin gunting rambut, kurap kulit kepala, barber Malaysia

## Threads

Apa jadi kalau mesin gunting rambut tak dibersihkan? 😬
Tengok sampai habis 👇
Barbershop anda bersih? Komen "BERSIH" ✂️

#DiSebalikKerusiBarber #ElasBarbershop #kebersihan #IlmuBarber
"""),
 V("71-tak-cemerlang-akademik", N_, 131, ["#TVETMalaysia", "#kemahiran", "#kerjaya", "#motivasi", "#DiSebalikKerusiBarber"], [
   hook("Tidak cemerlang dalam akademik. Adakah masa depan sudah berakhir?",
        ["TAK CEMERLANG", "AKADEMIK,", "MASA DEPAN TAMAT?"], [2], "book", "Jawapannya: tidak"),
   tts(point("Akademik hanyalah satu jalan. Di Malaysia, ada laluan pendidikan kemahiran yang dipanggil TVET.",
             ["ADA JALAN", "LAIN: TVET"], "Pendidikan teknikal & vokasional", "flag", "akademik"),
       "Akademik hanyalah satu jalan. <break time=\"0.4s\" /> Di Malaysia, ada laluan pendidikan kemahiran yang dipanggil, tivet."),
   rows("Persijilan dikeluarkan oleh Jabatan Pembangunan Kemahiran. Sijil Kemahiran Malaysia tahap satu hingga tiga, Diploma Kemahiran Malaysia tahap empat, dan Diploma Lanjutan Kemahiran Malaysia tahap lima.",
        "Tahap persijilan kemahiran", [
            dict(icon="book", label="SKM 1–3", desc="Sijil Kemahiran Malaysia", cue="sijil"),
            dict(icon="trophy", label="DKM · TAHAP 4", desc="Diploma Kemahiran Malaysia", cue="diploma"),
            dict(icon="star", label="DLKM · TAHAP 5", desc="Diploma Lanjutan Kemahiran", cue="lanjutan")]),
   point("Bidang dandanan rambut juga mempunyai standard kemahiran kebangsaan, di bawah jabatan yang sama.",
         ["DANDANAN", "RAMBUT"], "Ada standard kemahiran kebangsaan", "scissors", "dandanan"),
   tip("Yang penting bukan di mana anda bermula, tetapi kesungguhan untuk terus belajar dan mengasah kemahiran.",
       ["TERUS", "BELAJAR"], "Kemahiran membuka peluang", "sprout", "kesungguhan"),
   follow("Ikuti kami untuk lebih banyak cerita di sebalik kerusi barber.", ["Ikuti kami untuk", "cerita di sebalik", "kerusi barber"], "Lebih daripada sekadar gunting rambut"),
 ], voice="motivasi", handle="@elasbarbershop.official", tagline="Lebih daripada sekadar gunting rambut.", caption="""# Caption — 71-tak-cemerlang-akademik (Dari Kemahiran Ke Kejayaan · #131)

## TikTok

Tak cemerlang dalam akademik… masa depan dah tamat? Jawapannya: TIDAK 💪
Tengok sampai habis 👇
Tag kawan yang perlu dengar ni ✂️

#TVETMalaysia #DiSebalikKerusiBarber #ElasBarbershop #kerjaya #fyp #motivasi

## Instagram

Tak cemerlang dalam akademik, adakah masa depan sudah berakhir? 👇

✂️ Akademik hanyalah satu jalan. Ada laluan kemahiran: TVET
✨ Persijilan Jabatan Pembangunan Kemahiran (JPK): SKM tahap 1–3, DKM tahap 4, DLKM tahap 5
⏳ Bidang dandanan rambut juga ada standard kemahiran kebangsaan (NOSS)

Yang penting bukan di mana anda bermula, tetapi kesungguhan untuk terus belajar 🌱

Save & share pada adik, anak atau kawan yang sedang mencari arah.

Sumber: Jabatan Pembangunan Kemahiran (dsd.gov.my).

#TVETMalaysia #DiSebalikKerusiBarber #ElasBarbershop #kemahiran #SKM #kerjaya #motivasi #BarberMalaysia #pendidikan #reelsmalaysia

## Facebook

Ramai anak muda rasa masa depan mereka gelap hanya kerana keputusan peperiksaan tidak cemerlang. Hakikatnya, akademik hanyalah satu jalan.

Di Malaysia ada laluan pendidikan kemahiran (TVET). Jabatan Pembangunan Kemahiran mengeluarkan Sijil Kemahiran Malaysia (SKM) tahap 1 hingga 3, Diploma Kemahiran Malaysia (DKM) tahap 4 dan Diploma Lanjutan Kemahiran Malaysia (DLKM) tahap 5. Bidang dandanan rambut pun ada standard kemahiran kebangsaan.

Yang penting bukan di mana kita bermula, tetapi kesungguhan untuk terus belajar. Kongsi kisah anda atau orang yang anda kenal di komen 👇

#TVETMalaysia #DiSebalikKerusiBarber #ElasBarbershop

## YouTube Shorts

Tajuk: Tak Cemerlang Akademik, Masa Depan Tamat? Laluan TVET di Malaysia
Penerangan: Laluan pendidikan kemahiran (TVET) di Malaysia: SKM tahap 1–3, DKM tahap 4 dan DLKM tahap 5 oleh Jabatan Pembangunan Kemahiran. Sumber: dsd.gov.my. Siri Di Sebalik Kerusi Barber oleh Ela's Barbershop.
Tag: TVET Malaysia, SKM, DKM, DLKM, kerjaya kemahiran, barber

## Threads

Tak cemerlang dalam akademik… masa depan dah tamat? Jawapannya: TIDAK 💪
Tengok sampai habis 👇
Tag kawan yang perlu dengar ni ✂️

#TVETMalaysia #DiSebalikKerusiBarber #ElasBarbershop #kerjaya
"""),
 V("72-cawangan-kedua", D_, 112, ["#bisnesbarber", "#usahawanmalaysia", "#tipsbisnes", "#barbershopmalaysia", "#DiSebalikKerusiBarber"], [
   dict(t="shop", vo="Buka cawangan kedua. Peluang untuk berkembang, atau perangkap yang membebankan?",
        lines=["CAWANGAN KEDUA:", "PELUANG ATAU", "PERANGKAP?"], hl=[2]),
   compare("Sebagai peluang, cawangan kedua boleh mengembangkan jualan dan jenama, serta memberi ruang barber senior naik pangkat. Sebagai perangkap, kos sewa, gaji dan peralatan berganda sebelum cawangan baharu mula untung, dan kualiti servis lebih sukar dikawal.",
           dict(label="PELUANG", icon="trophy", items=[["+", "Jualan & jenama berkembang"], ["+", "Barber senior naik pangkat"]], cue="peluang"),
           dict(label="PERANGKAP", icon="stress", items=[["-", "Kos berganda dulu"], ["-", "Kualiti sukar dikawal"]], cue="perangkap")),
   rows("Sebelum buka, semak tiga perkara. Kedai pertama sudah stabil dan untung secara konsisten. Ada pasukan yang boleh dipercayai untuk urus apabila anda tiada. Dan cukup modal, termasuk dana kecemasan untuk beberapa bulan pertama.",
        "Semak sebelum buka", [
            dict(icon="check", label="KEDAI PERTAMA STABIL", desc="Untung konsisten, bukan sebulan dua.", cue="stabil"),
            dict(icon="person", label="PASUKAN DIPERCAYAI", desc="Ada orang urus bila anda tiada.", cue="pasukan"),
            dict(icon="coin", label="MODAL & DANA KECEMASAN", desc="Cukup untuk bulan-bulan awal.", cue="modal")]),
   tts(tip("Kesimpulannya, kembangkan sistem dahulu, baru kembangkan kedai. Prosedur kerja, sistem jualan dan laporan kewangan yang jelas memudahkan anda mengurus dua lokasi.",
           ["SISTEM DULU,", "BARU CAWANGAN"], "SOP, sistem jualan & laporan", "check", "sistem"),
       "Kesimpulannya, <break time=\"0.4s\" /> kembangkan sistem dahulu, baru kembangkan kedai. Prosedur kerja, sistem jualan dan laporan kewangan yang jelas memudahkan anda mengurus dua lokasi."),
   cta("Anda rancang buka cawangan? Komen CAWANGAN, kami jawab.", ["Rancang buka", "cawangan?"], "CAWANGAN", "Kami jawab!"),
 ], voice="perniagaan", caption="""# Caption — 72-cawangan-kedua (Bisnes Di Sebalik Gunting · #112)

## TikTok

Buka cawangan kedua: peluang atau perangkap? 🤔
Tengok sampai habis 👇
Rancang buka cawangan? Komen "CAWANGAN" ✂️

#BisnesBarber #UsahawanMalaysia #DiSebalikKerusiBarber #ElasBarbershop #fyp #barbershopmalaysia

## Instagram

Buka cawangan kedua: peluang atau perangkap? 👇

✂️ Peluang: jualan & jenama berkembang, barber senior boleh naik pangkat
✨ Perangkap: kos sewa, gaji & peralatan berganda sebelum cawangan baharu untung; kualiti lebih sukar dikawal
⏳ Semak dulu: kedai pertama stabil, pasukan boleh dipercayai, modal + dana kecemasan
💡 Kembangkan sistem dahulu, baru kembangkan kedai

Save untuk rujukan & share pada rakan usahawan. Komen "CAWANGAN" atau DM kami 📩

#BisnesBarber #UsahawanMalaysia #DiSebalikKerusiBarber #ElasBarbershop #barbershopmalaysia #barbermalaysia #tipsbisnes #bisneskecil #usahawanmuda #reelsmalaysia

## Facebook

Bila kedai pertama mula ramai pelanggan, ramai pemilik terus terfikir: "Dah masa buka cawangan kedua." Tapi cawangan kedua boleh jadi peluang, dan boleh juga jadi perangkap.

Ia boleh kembangkan jualan dan jenama, tetapi kos sewa, gaji dan peralatan berganda dulu sebelum cawangan baharu mula untung, dan kualiti lebih sukar dikawal. Sebelum buka, pastikan kedai pertama stabil, ada pasukan yang boleh dipercayai, dan cukup modal termasuk dana kecemasan.

Pada pendapat anda, bila masa yang sesuai untuk buka cawangan? Kongsi di komen 👇

#BisnesBarber #UsahawanMalaysia #ElasBarbershop

## YouTube Shorts

Tajuk: Buka Cawangan Kedua: Peluang atau Perangkap? | Bisnes Barber
Penerangan: Kelebihan dan risiko membuka cawangan kedua barbershop, dan tiga perkara untuk disemak dahulu. Siri Di Sebalik Kerusi Barber oleh Ela's Barbershop.
Tag: bisnes barber, cawangan kedua, usahawan Malaysia, pengurusan barbershop

## Threads

Buka cawangan kedua: peluang atau perangkap? 🤔
Tengok sampai habis 👇
Rancang buka cawangan? Komen "CAWANGAN" ✂️

#BisnesBarber #UsahawanMalaysia #DiSebalikKerusiBarber #ElasBarbershop
"""),
]

# ---------------------------------------------------------------- Studio v2 batch 2 (6-12 Feb 2027: topics 92, 148, 6, 118, 76, 130, 151)
O_, M_, P_, A_ = "KISAH DI SEBALIK GUNTING", "BARBER DIGITAL", "DRAMA BARBERSHOP", "SAINS RAMBUT"
VIDEOS += [
 V("73-jangkitan-peralatan", J_, 92, ["#kebersihan", "#barbershop", "#kesihatankulit", "#DiSebalikKerusiBarber", "#IlmuBarber"], [
   hook("Bolehkah jangkitan kulit merebak melalui peralatan barber?", ["JANGKITAN KULIT", "MELALUI", "ALAT BARBER?"], [2], "razor", "Jawapannya: boleh"),
   rows("Jabatan kesihatan New South Wales di Australia menyatakan, jangkitan kulit seperti kurap dan impetigo boleh merebak apabila peralatan tidak dibersihkan antara pelanggan. Ulasan kajian juga menyatakan, pisau cukur yang digunakan semula tanpa dibasmi kuman meningkatkan risiko jangkitan melalui darah, seperti hepatitis B dan C.",
        "Apa yang boleh merebak?", [
            dict(icon="scalp", label="KURAP", desc="Jangkitan kulat kulit kepala & janggut.", cue="kurap"),
            dict(icon="bandage", label="IMPETIGO", desc="Jangkitan bakteria pada kulit.", cue="impetigo"),
            dict(icon="razor", label="PISAU GUNA SEMULA", desc="Risiko jangkitan melalui darah.", cue="pisau")]),
   point("Ramai pembawa kuman nampak sihat. Sebab itu langkah kebersihan perlu untuk setiap pelanggan, bukan hanya yang nampak sakit.",
         ["NAMPAK", "SIHAT"], "Kebersihan untuk SEMUA pelanggan", "person", "pembawa"),
   tts(tip("Cara selamat: bilah dibersihkan dan dibasmi kuman antara pelanggan, dan pisau cukur pakai buang untuk setiap pelanggan. Jika ada ruam atau luka yang tidak sembuh selepas bercukur, jumpa doktor.",
           ["PISAU BARU", "SETIAP PELANGGAN"], "Ruam tak sembuh? Jumpa doktor", "check", "pakai"),
       "Cara selamat: <break time=\"0.3s\" /> bilah dibersihkan dan dibasmi kuman antara pelanggan, dan pisau cukur pakai buang untuk setiap pelanggan. Jika ada ruam atau luka yang tidak sembuh selepas bercukur, jumpa doktor."),
   cta("Barber anda guna pisau baru setiap kali? Komen BARU.", ["Barber anda guna", "pisau baru?"], "BARU", "Kongsi pengalaman!"),
 ], voice="pendidikan", caption="""# Caption — 73-jangkitan-peralatan (Barber Bersih, Pelanggan Selamat · #92)

## TikTok

Boleh ke jangkitan kulit merebak melalui alat barber? 😳
Tengok sampai habis 👇
Barber anda guna pisau baru setiap kali? Komen "BARU" ✂️

#DiSebalikKerusiBarber #ElasBarbershop #kebersihan #IlmuBarber #fyp #barbershopmalaysia

## Instagram

Bolehkah jangkitan kulit merebak melalui peralatan barber? 👇

✂️ NSW Health (Australia): kurap & impetigo boleh merebak bila alat tak dibersihkan antara pelanggan
✨ Pisau cukur guna semula tanpa dibasmi kuman: risiko jangkitan melalui darah (hepatitis B & C)
⏳ Ramai pembawa kuman nampak sihat, jadi kebersihan untuk SETIAP pelanggan
💡 Bilah dibasmi kuman + pisau cukur pakai buang setiap pelanggan

Ruam atau luka tak sembuh selepas bercukur? Jumpa doktor.

Save & share. Barber anda guna pisau baru? Komen "BARU" 📩

Sumber: NSW Health; ulasan jangkitan di barbershop (PMC11836655).

#DiSebalikKerusiBarber #ElasBarbershop #kebersihan #IlmuBarber #PenjagaanRambut #kesihatankulit #barbershopmalaysia #barbermalaysia #reelsmalaysia #tipsrambut

## Facebook

Anda pernah terfikir, adakah alat yang barber guna pada pelanggan sebelum anda betul-betul bersih?

Jabatan kesihatan NSW di Australia menyatakan jangkitan kulit seperti kurap dan impetigo boleh merebak apabila peralatan tidak dibersihkan antara pelanggan. Ulasan kajian pula menyatakan pisau cukur yang digunakan semula tanpa dibasmi kuman meningkatkan risiko jangkitan melalui darah. Dan ramai pembawa kuman nampak sihat.

Sebab itu bilah perlu dibasmi kuman dan pisau cukur pakai buang perlu ditukar untuk setiap pelanggan. Apa yang anda perhatikan bila bercukur di barbershop? Kongsi di komen 👇

#DiSebalikKerusiBarber #ElasBarbershop #kebersihan

## YouTube Shorts

Tajuk: Jangkitan Kulit Boleh Merebak Melalui Alat Barber? | Kebersihan Barbershop
Penerangan: Kurap, impetigo dan risiko pisau cukur guna semula, serta langkah kebersihan antara pelanggan. Bukan nasihat perubatan. Sumber: NSW Health; PMC11836655. Siri Di Sebalik Kerusi Barber oleh Ela's Barbershop.
Tag: kebersihan barbershop, jangkitan kulit, pisau cukur, barber Malaysia

## Threads

Boleh ke jangkitan kulit merebak melalui alat barber? 😳
Tengok sampai habis 👇
Barber anda guna pisau baru setiap kali? Komen "BARU" ✂️

#DiSebalikKerusiBarber #ElasBarbershop #kebersihan #IlmuBarber
"""),
 V("74-pengorbanan-bisnes", O_, 148, ["#kisah", "#usahawan", "#bisneskecil", "#DiSebalikKerusiBarber", "#motivasi"], [
   dict(t="shop", vo="Ini kisah rekaan, tetapi mungkin dekat dengan kehidupan ramai pemilik kedai. Hafiz membuka kedai gunting rambut pertamanya di sebuah taman perumahan.",
        lines=["KISAH REKAAN:", "DI SEBALIK", "SEBUAH KEDAI"], hl=[2]),
   point("Orang nampak kedainya penuh. Tetapi tiada siapa nampak dia membuka kedai seawal pagi, dan menutupnya lewat malam.",
         ["BUKA AWAL,", "TUTUP LEWAT"], "Yang orang tak nampak", "clock", "awal"),
   point("Bila jualan perlahan, gaji pekerja dibayar dahulu. Gajinya sendiri, kemudian.",
         ["GAJI PEKERJA", "DAHULU"], "Gaji sendiri, kemudian", "coin", "gaji"),
   point("Hari jadi anak, majlis keluarga, cuti hujung minggu. Banyak yang terlepas, demi pelanggan yang sudah menempah.",
         ["MASA YANG", "TERLEPAS"], "Majlis keluarga & cuti", "calendar", "keluarga"),
   tts(tip("Di sebalik setiap perniagaan kecil, ada pengorbanan yang tidak dilihat. Hargailah mereka, dan sokonglah perniagaan tempatan.",
           ["SOKONG BISNES", "TEMPATAN"], "Hargai pengorbanan mereka", "thumb", "sokonglah"),
       "Di sebalik setiap perniagaan kecil, <break time=\"0.5s\" /> ada pengorbanan yang tidak dilihat. Hargailah mereka, dan sokonglah perniagaan tempatan."),
   follow("Ikuti kami untuk lebih banyak cerita di sebalik kerusi barber.", ["Ikuti kami untuk", "cerita di sebalik", "kerusi barber"], "Lebih daripada sekadar gunting rambut"),
 ], voice="emosi", handle="@elasbarbershop.official", tagline="Lebih daripada sekadar gunting rambut.", caption="""# Caption — 74-pengorbanan-bisnes (Kisah Di Sebalik Gunting · #148)

## TikTok

Orang nampak kedai penuh… tapi tak nampak pengorbanannya 🥲
Tengok sampai habis 👇
Tag pemilik bisnes kecil yang anda hargai ✂️

#DiSebalikKerusiBarber #ElasBarbershop #UsahawanMalaysia #bisneskecil #fyp #motivasi

## Instagram

Pengorbanan yang tidak dilihat di sebalik sebuah perniagaan 👇
(Kisah rekaan, tetapi dekat dengan ramai pemilik kedai.)

✂️ Buka kedai seawal pagi, tutup lewat malam
✨ Bila jualan perlahan: gaji pekerja dahulu, gaji sendiri kemudian
⏳ Hari jadi anak, majlis keluarga, cuti hujung minggu… banyak yang terlepas

Di sebalik setiap perniagaan kecil, ada pengorbanan yang tidak dilihat. Hargai mereka & sokong bisnes tempatan 🤝

Save & share pada pemilik bisnes yang anda kenal.

#DiSebalikKerusiBarber #ElasBarbershop #UsahawanMalaysia #bisneskecil #sokongbisnestempatan #motivasi #barbermalaysia #kisahinspirasi #BarberMalaysia #reelsmalaysia

## Facebook

Ini kisah rekaan tentang Hafiz, pemilik sebuah kedai gunting rambut di taman perumahan. Orang nampak kedainya penuh. Tapi tiada siapa nampak dia buka kedai seawal pagi dan tutup lewat malam. Bila jualan perlahan, gaji pekerja dibayar dulu, gajinya sendiri kemudian. Hari jadi anak dan majlis keluarga banyak yang terlepas.

Kisah ini rekaan, tetapi ramai pemilik bisnes kecil akan rasa dekat dengannya. Siapa pemilik bisnes kecil yang anda nak hargai hari ini? Tag atau ceritakan di komen 👇

#DiSebalikKerusiBarber #ElasBarbershop #UsahawanMalaysia

## YouTube Shorts

Tajuk: Pengorbanan Yang Tidak Dilihat Di Sebalik Sebuah Perniagaan | Kisah Rekaan
Penerangan: Kisah rekaan tentang seorang pemilik kedai gunting rambut dan pengorbanan di sebalik perniagaan kecil. Siri Di Sebalik Kerusi Barber oleh Ela's Barbershop.
Tag: kisah usahawan, bisnes kecil, pemilik kedai, motivasi

## Threads

Orang nampak kedai penuh… tapi tak nampak pengorbanannya 🥲
Tengok sampai habis 👇
Tag pemilik bisnes kecil yang anda hargai ✂️

#DiSebalikKerusiBarber #ElasBarbershop #UsahawanMalaysia #bisneskecil
"""),
 V("75-tak-cuci-7-hari", A_, 6, ["#penjagaanrambut", "#kulitkepala", "#tipsrambut", "#DiSebalikKerusiBarber", "#SainsRambut"], [
   hook("Apa yang berlaku jika anda tidak mencuci rambut selama tujuh hari?", ["7 HARI", "TAK CUCI", "RAMBUT?"], [2], "shower", "Ini yang berlaku"),
   rows("Kulit kepala menghasilkan minyak semula jadi yang dipanggil sebum. Bila tidak dicuci, minyak ini mula terkumpul. Lama-kelamaan, rambut nampak leper dan berminyak. Bersama peluh dan kotoran, ia boleh menyebabkan bau dan rasa gatal.",
        "Hari demi hari", [
            dict(icon="oil", label="MINYAK TERKUMPUL", desc="Sebum kulit kepala bertambah.", cue="minyak"),
            dict(icon="hair-texture", label="LEPER & BERMINYAK", desc="Rambut hilang isipadu.", cue="leper"),
            dict(icon="scalp", label="BAU & GATAL", desc="Minyak + peluh + kotoran.", cue="bau")]),
   point("Tetapi kekerapan mencuci bergantung pada jenis kulit kepala. Menurut Akademi Dermatologi Amerika, kulit kepala yang berminyak mungkin perlu dicuci setiap hari.",
         ["IKUT JENIS", "KULIT KEPALA"], "Berminyak: mungkin setiap hari", "drop", "bergantung"),
   point("Dan kelemumur bukan semestinya tanda tidak menjaga kebersihan. Ia boleh berpunca daripada kulit berminyak dan faktor lain.",
         ["KELEMUMUR", "≠ KOTOR"], "Banyak faktor lain", "scalp", "kelemumur"),
   tip("Cuci ikut keperluan kulit kepala anda. Jika gatal atau bersisik berpanjangan, jumpa doktor kulit.",
       ["CUCI IKUT", "KEPERLUAN"], "Berpanjangan? Jumpa doktor kulit", "shower", "keperluan"),
   cta("Anda cuci rambut berapa kali seminggu? Komen BERAPA.", ["Cuci rambut", "berapa kali?"], "BERAPA", "Kongsi rutin anda!"),
 ], voice="pendidikan", caption="""# Caption — 75-tak-cuci-7-hari (Sains Rambut · #6)

## TikTok

7 hari tak cuci rambut… apa jadi? 😬
Tengok sampai habis 👇
Anda cuci rambut berapa kali seminggu? Komen "BERAPA" ✂️

#DiSebalikKerusiBarber #ElasBarbershop #PenjagaanRambut #SainsRambut #fyp #tipsrambut

## Instagram

Apa berlaku kalau tak cuci rambut selama 7 hari? 👇

✂️ Sebum (minyak semula jadi kulit kepala) terkumpul
✨ Rambut nampak leper & berminyak; bersama peluh & kotoran boleh jadi bau & gatal
⏳ Kekerapan mencuci ikut jenis kulit kepala: yang berminyak mungkin perlu setiap hari (American Academy of Dermatology)
💡 Kelemumur bukan semestinya tanda kotor, banyak faktor lain

Gatal atau bersisik berpanjangan? Jumpa doktor kulit.

Save & share. Anda cuci berapa kali seminggu? Komen "BERAPA" 📩

Sumber: American Academy of Dermatology (aad.org).

#DiSebalikKerusiBarber #ElasBarbershop #PenjagaanRambut #SainsRambut #tipsrambut #kulitkepala #rambutlelaki #hairtipsmalaysia #lelakimalaysia #reelsmalaysia

## Facebook

Ada orang cuci rambut setiap hari, ada yang seminggu sekali. Jadi apa sebenarnya berlaku kalau 7 hari tak cuci?

Kulit kepala hasilkan minyak semula jadi (sebum). Bila tak dicuci, ia terkumpul, rambut nampak leper dan berminyak, dan bersama peluh boleh jadi bau dan gatal. Tapi kekerapan mencuci bergantung pada jenis kulit kepala. American Academy of Dermatology menyatakan kulit kepala berminyak mungkin perlu dicuci setiap hari. Dan kelemumur bukan semestinya sebab kotor.

Anda pula, berapa kali seminggu cuci rambut? Kongsi di komen 👇

#DiSebalikKerusiBarber #ElasBarbershop #PenjagaanRambut

## YouTube Shorts

Tajuk: Apa Jadi Kalau 7 Hari Tak Cuci Rambut? | Sains Rambut
Penerangan: Sebum, rambut berminyak, bau dan gatal, serta berapa kerap patut cuci ikut jenis kulit kepala. Sumber: American Academy of Dermatology. Bukan nasihat perubatan. Siri Di Sebalik Kerusi Barber oleh Ela's Barbershop.
Tag: cuci rambut, kulit kepala berminyak, kelemumur, penjagaan rambut lelaki

## Threads

7 hari tak cuci rambut… apa jadi? 😬
Tengok sampai habis 👇
Anda cuci rambut berapa kali seminggu? Komen "BERAPA" ✂️

#DiSebalikKerusiBarber #ElasBarbershop #PenjagaanRambut #SainsRambut
"""),
 V("76-kerusi-kosong-ada-kos", D_, 118, ["#bisnesbarber", "#usahawanmalaysia", "#tipsbisnes", "#DiSebalikKerusiBarber", "#barbershopmalaysia"], [
   dict(t="shop", vo="Kerusi barber yang kosong nampak tidak merugikan apa-apa. Hakikatnya, setiap kerusi kosong ada kosnya.",
        lines=["KERUSI KOSONG,", "ADA KOSNYA?"], hl=[1]),
   rows("Ini contoh ilustrasi. Sewa ruang untuk satu kerusi, seribu dua ratus ringgit sebulan. Gaji asas barber, seribu lapan ratus. Utiliti dan peralatan, lima ratus.",
        "Kos tetap 1 kerusi (contoh ilustrasi)", [
            dict(icon="shop", label="SEWA RUANG", desc="RM1,200 sebulan", cue="sewa"),
            dict(icon="coin", label="GAJI ASAS", desc="RM1,800 sebulan", cue="gaji"),
            dict(icon="bolt", label="UTILITI & ALAT", desc="RM500 sebulan", cue="utiliti")]),
   tts(point("Jumlahnya tiga ribu lima ratus ringgit sebulan. Jika kedai dibuka dua puluh enam hari, kerusi itu kos kira-kira seratus tiga puluh lima ringgit sehari, ada pelanggan atau tidak.",
             ["±RM135", "SEHARI"], "Contoh ilustrasi: ada pelanggan atau tidak", "clock", "sehari"),
       "Jumlahnya tiga ribu lima ratus ringgit sebulan. Jika kedai dibuka dua puluh enam hari, kerusi itu kos kira-kira seratus tiga puluh lima ringgit sehari, <break time=\"0.4s\" /> ada pelanggan atau tidak."),
   point("Pada harga dua puluh lima ringgit satu potongan, kerusi itu perlukan kira-kira enam pelanggan sehari, hanya untuk menampung kos tetapnya.",
         ["±6 PELANGGAN", "SEHARI"], "Baru tampung kos tetap (ilustrasi)", "person", "enam"),
   tip("Penyelesaiannya, isi waktu lengang dengan tempahan, promosi waktu sunyi, dan servis tambahan.",
       ["ISI WAKTU", "LENGANG"], "Tempahan, promosi sunyi, servis tambahan", "calendar", "lengang"),
   cta("Berapa pelanggan sehari untuk satu kerusi di kedai anda? Komen KERUSI.", ["Berapa pelanggan", "sehari?"], "KERUSI", "Kami jawab!"),
 ], voice="perniagaan", caption="""# Caption — 76-kerusi-kosong-ada-kos (Bisnes Di Sebalik Gunting · #118)

## TikTok

Kerusi barber kosong pun ada kos? 😮
Tengok sampai habis 👇
Berapa pelanggan sehari untuk satu kerusi? Komen "KERUSI" ✂️

#BisnesBarber #UsahawanMalaysia #DiSebalikKerusiBarber #ElasBarbershop #fyp #barbershopmalaysia

## Instagram

Kenapa setiap kerusi barber yang kosong ada kosnya? 👇

✂️ Contoh ilustrasi kos tetap satu kerusi: sewa RM1,200 + gaji asas RM1,800 + utiliti & alat RM500 = RM3,500 sebulan
✨ Buka 26 hari → kira-kira RM135 sehari, ada pelanggan atau tidak
⏳ Pada RM25 satu potongan → kira-kira 6 pelanggan sehari hanya untuk tampung kos tetap
💡 Isi waktu lengang: tempahan, promosi waktu sunyi, servis tambahan

Save untuk rujukan & share pada rakan usahawan. Komen "KERUSI" atau DM kami 📩

*Semua angka ialah contoh ilustrasi, bukan angka sebenar Ela's Barbershop.

#BisnesBarber #UsahawanMalaysia #DiSebalikKerusiBarber #ElasBarbershop #barbershopmalaysia #barbermalaysia #tipsbisnes #bisneskecil #pengurusankewangan #reelsmalaysia

## Facebook

Kerusi kosong nampak macam tak rugi apa-apa. Tapi sewa, gaji asas, utiliti dan peralatan tetap perlu dibayar, ada pelanggan atau tidak.

Dalam contoh ilustrasi kami, satu kerusi kos sekitar RM3,500 sebulan, atau kira-kira RM135 sehari jika kedai dibuka 26 hari. Pada RM25 satu potongan, kerusi itu perlukan kira-kira 6 pelanggan sehari hanya untuk tampung kos tetapnya. (Contoh ilustrasi sahaja, bukan angka sebenar Ela's Barbershop.)

Pemilik kedai, macam mana anda isi waktu lengang? Kongsi idea di komen 👇

#BisnesBarber #UsahawanMalaysia #ElasBarbershop

## YouTube Shorts

Tajuk: Kenapa Kerusi Barber Kosong Pun Ada Kos? | Bisnes Barber
Penerangan: Simulasi kos tetap satu kerusi barber dan berapa pelanggan sehari diperlukan untuk menampungnya. Angka ialah contoh ilustrasi. Siri Di Sebalik Kerusi Barber oleh Ela's Barbershop.
Tag: bisnes barber, kos tetap, pulang modal, usahawan Malaysia

## Threads

Kerusi barber kosong pun ada kos? 😮
Tengok sampai habis 👇
Berapa pelanggan sehari untuk satu kerusi? Komen "KERUSI" ✂️

#BisnesBarber #UsahawanMalaysia #DiSebalikKerusiBarber #ElasBarbershop
"""),
 V("77-pelanggan-menghilang", H_, 76, ["#psikologi", "#servispelanggan", "#barberlife", "#DiSebalikKerusiBarber", "#bisnesbarber"], [
   hook("Kenapa sesetengah pelanggan tidak mengadu, tetapi terus menghilang?", ["TAK MENGADU,", "TERUS", "MENGHILANG?"], [2], "stress", "Kenapa ini berlaku?"),
   point("Satu kajian peruncitan yang dilaporkan oleh Wharton mendapati ramai pelanggan yang tidak berpuas hati memilih untuk diam, kerana mengadu terasa terlalu menyusahkan.",
         ["MENGADU", "MENYUSAHKAN"], "Lebih mudah diam", "chat", "kajian"),
   point("Daripada pemerhatian di kedai, ada juga yang segan, tidak mahu bergaduh, atau rasa tiada apa yang akan berubah.",
         ["SEGAN &", "TAK MAHU GADUH"], "Pemerhatian biasa di kedai", "talk", "segan"),
   point("Mereka tidak berkata apa-apa. Mereka cuma tidak kembali, dan mungkin bercerita kepada kawan.",
         ["DIAM,", "TAK KEMBALI"], "Senyap tetapi merugikan", "cross", "kembali"),
   tts(tip("Jadi, jangan tunggu aduan. Tanya pendapat pelanggan selepas setiap potongan, dan permudahkan mereka memberi maklum balas.",
           ["TANYA", "DULU"], "Mudahkan maklum balas", "check", "tanya"),
       "Jadi, <break time=\"0.4s\" /> jangan tunggu aduan. Tanya pendapat pelanggan selepas setiap potongan, dan permudahkan mereka memberi maklum balas."),
   cta("Pernah diam dan tak kembali ke barber? Komen SENYAP.", ["Pernah diam", "& tak kembali?"], "SENYAP", "Kongsi cerita!"),
 ], voice="psikologi", caption="""# Caption — 77-pelanggan-menghilang (Psikologi Di Sebalik Kerusi · #76)

## TikTok

Pelanggan tak puas hati… tapi tak cakap apa-apa, terus hilang 🤐
Tengok sampai habis 👇
Pernah diam dan tak kembali ke barber? Komen "SENYAP" ✂️

#DiSebalikKerusiBarber #ElasBarbershop #BisnesBarber #psikologi #fyp #barbershopmalaysia

## Instagram

Kenapa sesetengah pelanggan tak mengadu, tapi terus menghilang? 👇

✂️ Kajian peruncitan (dilaporkan Wharton): ramai yang tak puas hati pilih diam, sebab mengadu terasa menyusahkan
✨ Pemerhatian di kedai: segan, tak mahu bergaduh, atau rasa tiada apa akan berubah
⏳ Mereka tak cakap apa-apa, cuma tak kembali, dan mungkin bercerita pada kawan
💡 Jangan tunggu aduan: tanya pendapat selepas setiap potongan & mudahkan maklum balas

Save & share pada rakan pemilik kedai. Komen "SENYAP" kalau anda pernah buat begini 📩

Sumber: Knowledge at Wharton, Retail Customer Dissatisfaction Study (2006).

#DiSebalikKerusiBarber #ElasBarbershop #BisnesBarber #psikologi #servispelanggan #barbermalaysia #barbershopmalaysia #UsahawanMalaysia #DuniaBarber #reelsmalaysia

## Facebook

Pernah tak anda kurang puas hati dengan potongan rambut, tapi senyap sahaja… dan lepas tu tak datang lagi ke kedai tu?

Satu kajian peruncitan yang dilaporkan oleh Wharton mendapati ramai pelanggan yang tidak berpuas hati memilih untuk diam, kerana mengadu terasa terlalu menyusahkan. Di kedai pula, ada yang segan atau tak mahu bergaduh. Mereka cuma tak kembali.

Untuk pemilik kedai: jangan tunggu aduan. Tanya pendapat selepas setiap potongan. Untuk pelanggan: barber yang baik memang mahu tahu. Anda pernah senyap dan tak kembali? Kongsi di komen 👇

#DiSebalikKerusiBarber #ElasBarbershop #BisnesBarber

## YouTube Shorts

Tajuk: Kenapa Pelanggan Tak Mengadu Tapi Terus Hilang? | Psikologi Pelanggan
Penerangan: Kenapa ramai pelanggan yang tidak berpuas hati memilih untuk diam, dan cara barbershop boleh mendapatkan maklum balas. Sumber: Knowledge at Wharton (2006). Siri Di Sebalik Kerusi Barber oleh Ela's Barbershop.
Tag: psikologi pelanggan, servis pelanggan, maklum balas, bisnes barber

## Threads

Pelanggan tak puas hati… tapi tak cakap apa-apa, terus hilang 🤐
Tengok sampai habis 👇
Pernah diam dan tak kembali ke barber? Komen "SENYAP" ✂️

#DiSebalikKerusiBarber #ElasBarbershop #BisnesBarber #psikologi
"""),
 V("78-robot-ganti-barber", M_, 130, ["#teknologi", "#AI", "#masadepan", "#DiSebalikKerusiBarber", "#BarberDigital"], [
   hook("Apa akan berlaku jika robot menggantikan barber?", ["ROBOT", "GANTI", "BARBER?"], [2], "bolt", "Jom fikir sejenak"),
   rows("Teknologi sudah membantu barbershop hari ini, melalui tempahan dan giliran digital, rekod pelanggan, dan aplikasi cadangan gaya rambut.",
        "Teknologi yang sudah membantu", [
            dict(icon="calendar", label="TEMPAHAN & GILIRAN", desc="Tempah dan tunggu giliran secara digital.", cue="tempahan"),
            dict(icon="book", label="REKOD PELANGGAN", desc="Sejarah potongan & pilihan gaya.", cue="rekod"),
            dict(icon="camera", label="CADANGAN GAYA", desc="Aplikasi cuba gaya rambut.", cue="aplikasi")]),
   point("Tetapi menggunting rambut memerlukan tangan yang mahir, mata yang teliti, dan keupayaan menyesuaikan gaya dengan bentuk kepala setiap orang.",
         ["TANGAN &", "MATA MAHIR"], "Setiap kepala berbeza", "scissors", "tangan"),
   point("Dan ramai pelanggan datang bukan sekadar untuk potongan, tetapi untuk perbualan dan layanan.",
         ["SENTUHAN", "MANUSIA"], "Perbualan & layanan", "talk", "perbualan"),
   tts(tip("Masa depan yang lebih mungkin: barber yang menggunakan teknologi akan mendahului barber yang tidak.",
           ["BARBER +", "TEKNOLOGI"], "Guna teknologi, kekal relevan", "bolt", "mungkin"),
       "Masa depan yang lebih mungkin: <break time=\"0.5s\" /> barber yang menggunakan teknologi akan mendahului barber yang tidak."),
   cta("Anda percaya robot boleh potong rambut? Komen ROBOT.", ["Robot boleh", "potong rambut?"], "ROBOT", "Kongsi pendapat!"),
 ], voice="teknologi", caption="""# Caption — 78-robot-ganti-barber (Barber Digital · #130)

## TikTok

Robot akan ganti barber? 🤖✂️
Tengok sampai habis 👇
Anda percaya robot boleh potong rambut? Komen "ROBOT"

#BarberDigital #DiSebalikKerusiBarber #ElasBarbershop #AI #fyp #teknologi

## Instagram

Adakah robot akan menggantikan barber pada masa hadapan? 👇

✂️ Teknologi sudah membantu hari ini: tempahan & giliran digital, rekod pelanggan, aplikasi cadangan gaya
✨ Tapi menggunting perlukan tangan mahir, mata teliti & gaya yang disesuaikan dengan setiap kepala
⏳ Ramai pelanggan datang untuk perbualan & layanan, bukan sekadar potongan
💡 Lebih mungkin: barber yang guna teknologi akan mendahului yang tidak

Apa pendapat anda? Komen "ROBOT" 📩 Save & share.

#BarberDigital #DiSebalikKerusiBarber #ElasBarbershop #AI #teknologi #masadepan #BisnesBarber #barbermalaysia #DuniaBarber #reelsmalaysia

## Facebook

Hari ini, ramai barbershop sudah guna sistem tempahan, giliran digital dan rekod pelanggan. Ada juga aplikasi untuk "cuba" gaya rambut. Jadi, adakah satu hari nanti robot akan menggunting rambut kita?

Pada pandangan kami, menggunting rambut perlukan tangan yang mahir, mata yang teliti dan pertimbangan untuk setiap bentuk kepala. Dan ramai pelanggan datang juga untuk berbual dan dilayan. Yang lebih mungkin: barber yang menggunakan teknologi akan mendahului barber yang tidak.

Anda setuju? Kongsi pendapat di komen 👇

#BarberDigital #DiSebalikKerusiBarber #ElasBarbershop

## YouTube Shorts

Tajuk: Adakah Robot Akan Ganti Barber? | Barber Digital
Penerangan: Teknologi yang sudah membantu barbershop hari ini, dan kenapa sentuhan manusia masih penting. Pandangan Ela's Barbershop. Siri Di Sebalik Kerusi Barber.
Tag: robot barber, AI barbershop, teknologi barbershop, masa depan barber

## Threads

Robot akan ganti barber? 🤖✂️
Tengok sampai habis 👇
Anda percaya robot boleh potong rambut? Komen "ROBOT"

#BarberDigital #DiSebalikKerusiBarber #ElasBarbershop #AI
"""),
 V("79-gambar-artis-korea", P_, 151, ["#komedi", "#barberlife", "#gayarambut", "#DiSebalikKerusiBarber", "#DramaBarbershop"], [
   dict(t="shop", vo="Pelanggan masuk, terus tunjuk telefon. Bang, nak potong macam artis Korea ni.",
        lines=["“BANG, NAK MACAM", "ARTIS KOREA NI!”"], hl=[1]),
   point("Barber tengok gambar. Rambut artis: lurus, lebat, digayakan oleh stylist profesional. Rambut pelanggan: kerinting, dan baru bangun tidur.",
         ["GAMBAR", "VS REALITI"], "Lurus vs kerinting", "photo", "gambar"),
   point("Barber tetap buat yang terbaik. Potong, gaya, siap. Pelanggan tengok cermin, lama.",
         ["TENGOK", "CERMIN…"], "Suspens…", "mirror", "cermin"),
   tts(tip("Bang, ini lagi sesuai dengan muka saya. Terima kasih!",
           ["“LAGI SESUAI", "DENGAN SAYA!”"], "Gaya terbaik: yang sesuai dengan anda", "thumb", "sesuai"),
       "<break time=\"0.4s\" /> Bang, ini lagi sesuai dengan muka saya. Terima kasih!"),
   cta("Pernah bawa gambar artis ke barber? Komen KOREA.", ["Pernah bawa", "gambar artis?"], "KOREA", "Kongsi cerita!"),
 ], voice="komedi", music="trap", caption="""# Caption — 79-gambar-artis-korea (Drama Barbershop · #151)

## TikTok

Bila pelanggan tunjuk gambar artis Korea 📱😂
Tengok sampai habis, ada twist 👇
Pernah bawa gambar artis ke barber? Komen "KOREA" ✂️

#DramaBarbershop #DiSebalikKerusiBarber #ElasBarbershop #barberlife #fyp #komedi

## Instagram

Bila pelanggan tunjuk gambar rambut artis Korea… 😂👇

✂️ Gambar: lurus, lebat, digayakan stylist profesional
✨ Realiti: kerinting & baru bangun tidur
⏳ Barber tetap buat yang terbaik… pelanggan tengok cermin, lama…
💡 Twist: "Bang, ini lagi sesuai dengan muka saya!"

Gaya terbaik ialah yang sesuai dengan anda. Tag kawan yang selalu bawa gambar artis 😆

#DramaBarbershop #DiSebalikKerusiBarber #ElasBarbershop #barberlife #komedi #gayarambut #DuniaBarber #barbermalaysia #lelakimalaysia #reelsmalaysia

## Facebook

Siapa pernah masuk kedai gunting, terus tunjuk gambar rambut artis Korea? 😂

Gambar: lurus, lebat, digayakan stylist profesional. Realiti: kerinting dan baru bangun tidur. Tapi barber tetap buat yang terbaik… dan hasilnya? Tengok video sampai habis.

Gaya terbaik ialah gaya yang sesuai dengan muka dan jenis rambut anda. Tag kawan yang selalu bawa gambar artis 👇

#DramaBarbershop #DiSebalikKerusiBarber #ElasBarbershop

## YouTube Shorts

Tajuk: Bila Pelanggan Tunjuk Gambar Artis Korea 😂 | Drama Barbershop
Penerangan: Situasi lucu di barbershop: gambar artis vs realiti, dengan twist di hujung. Siri Di Sebalik Kerusi Barber oleh Ela's Barbershop.
Tag: komedi barbershop, rambut artis Korea, barber Malaysia, drama barbershop

## Threads

Bila pelanggan tunjuk gambar artis Korea 📱😂
Tengok sampai habis, ada twist 👇
Pernah bawa gambar artis ke barber? Komen "KOREA" ✂️

#DramaBarbershop #DiSebalikKerusiBarber #ElasBarbershop #barberlife
"""),
]

# ---------------------------------------------------------------- Studio v2 batch 3 (13-19 Feb 2027: topics 93, 141, 7, 40, 162, 121, 152)
Q_ = "LELAKI BERKUALITI"
VIDEOS += [
 V("80-bersih-basmi-steril", J_, 93, ["#kebersihan", "#barbershop", "#IlmuBarber", "#DiSebalikKerusiBarber"], [
   hook("Bersih, basmi kuman, dan steril. Sama ke?", ["BERSIH, BASMI", "KUMAN, STERIL:", "SAMA KE?"], [2], "spray", "Ramai yang keliru"),
   rows("Menurut CDC Amerika Syarikat, membersihkan bermaksud membuang kotoran dan sebahagian kuman, biasanya dengan sabun dan air. Membasmi kuman menggunakan bahan kimia untuk membunuh kebanyakan kuman. Mensterilkan pula memusnahkan semua mikroorganisma, termasuk spora bakteria.",
        "Tiga tahap kebersihan", [
            dict(icon="broom", label="BERSIHKAN", desc="Buang kotoran & sebahagian kuman.", cue="membersihkan"),
            dict(icon="spray", label="BASMI KUMAN", desc="Bunuh kebanyakan kuman.", cue="membasmi"),
            dict(icon="check", label="STERILKAN", desc="Musnahkan semua, termasuk spora.", cue="mensterilkan")]),
   point("Langkah pertama tetap membersihkan. Kotoran yang tertinggal boleh menghalang bahan pembasmi kuman daripada berfungsi.",
         ["BERSIHKAN", "DULU"], "Kotoran halang pembasmi kuman", "broom", "pertama"),
   point("Di barbershop, sikat dan bilah dibersihkan, kemudian dibasmi kuman. Pisau cukur pakai buang pula ditukar untuk setiap pelanggan.",
         ["DI", "BARBERSHOP"], "Bersih, basmi kuman, pisau baru", "comb", "sikat"),
   tts(tip("Ingat, bersih belum tentu bebas kuman. Tanya barber anda bagaimana peralatan dijaga.",
           ["BERSIH ≠", "BEBAS KUMAN"], "Tanya cara alat dijaga", "check", "ingat"),
       "Ingat, <break time=\"0.4s\" /> bersih belum tentu bebas kuman. Tanya barber anda bagaimana peralatan dijaga."),
   cta("Barber anda basmi kuman alat? Komen KUMAN.", ["Barber anda", "basmi kuman alat?"], "KUMAN", "Kongsi pengalaman!"),
 ], voice="pendidikan", caption="""# Caption — 80-bersih-basmi-steril (Barber Bersih, Pelanggan Selamat · #93)

## TikTok

Bersih, basmi kuman, steril… sama ke? 🤔
Tengok sampai habis 👇
Barber anda basmi kuman alat? Komen "KUMAN" ✂️

#DiSebalikKerusiBarber #ElasBarbershop #kebersihan #IlmuBarber #fyp #barbershopmalaysia

## Instagram

Bersih, basmi kuman dan steril: apa bezanya? 👇

✂️ Bersihkan: buang kotoran & sebahagian kuman (sabun & air)
✨ Basmi kuman: bahan kimia bunuh kebanyakan kuman
⏳ Sterilkan: musnahkan semua mikroorganisma, termasuk spora bakteria
💡 Bersihkan DULU, sebab kotoran boleh halang pembasmi kuman daripada berfungsi

Bersih belum tentu bebas kuman. Save & share. Komen "KUMAN" 📩

Sumber: CDC (cdc.gov), Guideline for Disinfection and Sterilization.

#DiSebalikKerusiBarber #ElasBarbershop #kebersihan #IlmuBarber #PenjagaanRambut #barbershopmalaysia #barbermalaysia #DuniaBarber #reelsmalaysia #tipsrambut

## Facebook

Ramai sangka "bersih" bermaksud bebas kuman. Sebenarnya ada tiga tahap: membersihkan (buang kotoran dan sebahagian kuman), membasmi kuman (bunuh kebanyakan kuman dengan bahan kimia), dan mensterilkan (musnahkan semua mikroorganisma termasuk spora), menurut CDC.

Di barbershop, sikat dan bilah perlu dibersihkan dahulu, kemudian dibasmi kuman, dan pisau cukur pakai buang ditukar untuk setiap pelanggan. Anda pernah tanya barber anda bagaimana alat dijaga? Kongsi di komen 👇

#DiSebalikKerusiBarber #ElasBarbershop #kebersihan

## YouTube Shorts

Tajuk: Bersih vs Basmi Kuman vs Steril: Apa Bezanya? | Kebersihan Barbershop
Penerangan: Tiga tahap kebersihan peralatan menurut CDC, dan apa maksudnya di barbershop. Sumber: CDC. Siri Di Sebalik Kerusi Barber oleh Ela's Barbershop.
Tag: kebersihan barbershop, basmi kuman, steril, barber Malaysia

## Threads

Bersih, basmi kuman, steril… sama ke? 🤔
Tengok sampai habis 👇
Barber anda basmi kuman alat? Komen "KUMAN" ✂️

#DiSebalikKerusiBarber #ElasBarbershop #kebersihan #IlmuBarber
"""),
 V("81-gunting-pertama", O_, 141, ["#kisah", "#motivasi", "#barberlife", "#DiSebalikKerusiBarber"], [
   dict(t="shop", vo="Ini kisah rekaan. Amir, lapan belas tahun, tidak tahu arah selepas tamat sekolah.",
        lines=["KISAH REKAAN:", "GUNTING", "PERTAMA"], hl=[2]),
   point("Suatu hari, seorang barber di kedai kampungnya menawarkan dia belajar. Mula-mula, menyapu lantai dan memerhati.",
         ["MULA", "DARI BAWAH"], "Sapu lantai & perhati", "broom", "menyapu"),
   point("Berbulan-bulan dia berlatih, sehingga dibenarkan memegang gunting buat kali pertama.",
         ["GUNTING", "PERTAMA"], "Hasil latihan berbulan-bulan", "scissors", "gunting"),
   tts(point("Tangannya menggigil. Potongan pertamanya tidak sempurna. Tetapi pelanggan itu tersenyum, dan berkata, terima kasih.",
             ["TIDAK", "SEMPURNA"], "Tapi ada yang menghargai", "thumb", "menggigil"),
       "Tangannya menggigil. Potongan pertamanya tidak sempurna. <break time=\"0.5s\" /> Tetapi pelanggan itu tersenyum, dan berkata, terima kasih."),
   tip("Setiap kemahiran besar bermula dengan langkah kecil yang tidak sempurna. Jangan takut untuk bermula.",
       ["JANGAN TAKUT", "BERMULA"], "Langkah kecil, kemahiran besar", "sprout", "bermula"),
   follow("Ikuti kami untuk lebih banyak cerita di sebalik kerusi barber.", ["Ikuti kami untuk", "cerita di sebalik", "kerusi barber"], "Lebih daripada sekadar gunting rambut"),
 ], voice="emosi", handle="@elasbarbershop.official", tagline="Lebih daripada sekadar gunting rambut.", caption="""# Caption — 81-gunting-pertama (Kisah Di Sebalik Gunting · #141)

## TikTok

Gunting pertama yang mengubah hidup seorang pemuda ✂️🥲
Tengok sampai habis 👇
Tag kawan yang sedang mula sesuatu yang baru

#DiSebalikKerusiBarber #ElasBarbershop #motivasi #barberlife #fyp #kisahinspirasi

## Instagram

Gunting pertama yang mengubah kehidupan seorang pemuda 👇
(Kisah rekaan.)

✂️ Amir, 18 tahun, tak tahu arah selepas sekolah
✨ Mula dari bawah: sapu lantai & perhati
⏳ Berbulan-bulan berlatih sebelum pegang gunting buat kali pertama
💡 Potongan pertama tak sempurna, tapi pelanggan tersenyum & ucap terima kasih

Setiap kemahiran besar bermula dengan langkah kecil yang tak sempurna. Jangan takut bermula 🌱

Save & share pada yang perlukan semangat.

#DiSebalikKerusiBarber #ElasBarbershop #motivasi #barberlife #kisahinspirasi #BarberMalaysia #TVETMalaysia #kemahiran #DuniaBarber #reelsmalaysia

## Facebook

Ini kisah rekaan tentang Amir, 18 tahun, yang tak tahu arah selepas tamat sekolah. Seorang barber di kampungnya menawarkan dia belajar: mula-mula menyapu lantai dan memerhati. Berbulan-bulan berlatih, akhirnya dia pegang gunting buat kali pertama. Tangannya menggigil, potongannya tak sempurna, tapi pelanggan itu tersenyum dan berkata, "Terima kasih."

Setiap kemahiran besar bermula dengan langkah kecil yang tak sempurna. Apa "gunting pertama" dalam hidup anda? Kongsi di komen 👇

#DiSebalikKerusiBarber #ElasBarbershop #motivasi

## YouTube Shorts

Tajuk: Gunting Pertama Yang Mengubah Hidup Seorang Pemuda | Kisah Rekaan
Penerangan: Kisah rekaan tentang seorang pemuda yang belajar menjadi barber dari bawah. Siri Di Sebalik Kerusi Barber oleh Ela's Barbershop.
Tag: kisah barber, motivasi, kemahiran, kisah rekaan

## Threads

Gunting pertama yang mengubah hidup seorang pemuda ✂️🥲
Tengok sampai habis 👇
Tag kawan yang sedang mula sesuatu yang baru

#DiSebalikKerusiBarber #ElasBarbershop #motivasi #barberlife
"""),
 V("82-rambut-gugur-mandi", A_, 7, ["#rambutgugur", "#penjagaanrambut", "#SainsRambut", "#DiSebalikKerusiBarber"], [
   hook("Rambut gugur masa mandi. Perlu risau?", ["RAMBUT GUGUR", "MASA", "MANDI?"], [2], "hairfall", "Perlu risau?"),
   point("Ramai yang terkejut melihat rambut di lantai bilik mandi. Hakikatnya, menurut Akademi Dermatologi Amerika, gugur antara lima puluh hingga seratus helai sehari adalah normal.",
         ["50–100", "HELAI SEHARI"], "Normal, menurut AAD", "hairfall", "hakikatnya"),
   point("Rambut yang sudah longgar dalam fasa rehat mudah tertanggal ketika dicuci dan disikat. Sebab itu ia terkumpul di bilik mandi.",
         ["SUDAH", "LONGGAR"], "Tertanggal semasa dicuci", "shower", "longgar"),
   point("Tetapi jika rambut gugur jauh lebih banyak daripada biasa untuk tempoh yang lama, ia mungkin keguguran berlebihan.",
         ["LEBIH", "DARIPADA BIASA?"], "Perhati perubahan berpanjangan", "stress", "jauh"),
   tip("Jika anda risau, jumpa doktor kulit untuk pemeriksaan. Jangan teka sendiri.",
       ["JUMPA", "DOKTOR KULIT"], "Untuk pemeriksaan", "check", "doktor"),
   cta("Rambut anda banyak gugur masa mandi? Komen GUGUR.", ["Banyak gugur", "masa mandi?"], "GUGUR", "Kongsi pengalaman!"),
 ], voice="pendidikan", caption="""# Caption — 82-rambut-gugur-mandi (Sains Rambut · #7)

## TikTok

Rambut gugur masa mandi… perlu risau? 😰
Tengok sampai habis 👇
Banyak gugur masa mandi? Komen "GUGUR" ✂️

#DiSebalikKerusiBarber #ElasBarbershop #rambutgugur #SainsRambut #fyp #tipsrambut

## Instagram

Kenapa rambut gugur masa mandi? Perlu risau? 👇

✂️ Gugur 50–100 helai sehari adalah normal (American Academy of Dermatology)
✨ Rambut yang sudah longgar (fasa rehat) mudah tertanggal ketika dicuci & disikat
⏳ Gugur jauh lebih banyak daripada biasa untuk tempoh lama? Mungkin keguguran berlebihan
💡 Risau? Jumpa doktor kulit untuk pemeriksaan, jangan teka sendiri

Save & share. Komen "GUGUR" 📩

Sumber: American Academy of Dermatology (aad.org/hair-shedding).

#DiSebalikKerusiBarber #ElasBarbershop #rambutgugur #SainsRambut #PenjagaanRambut #rambutlelaki #hairtipsmalaysia #kulitkepala #lelakimalaysia #reelsmalaysia

## Facebook

Pernah terkejut tengok banyak rambut di lantai bilik mandi? Menurut American Academy of Dermatology, gugur antara 50 hingga 100 helai sehari adalah normal. Rambut yang sudah longgar dalam fasa rehat mudah tertanggal ketika dicuci dan disikat, sebab itu ia terkumpul di bilik mandi.

Tapi kalau rambut gugur jauh lebih banyak daripada biasa untuk tempoh yang lama, jumpa doktor kulit untuk pemeriksaan. Anda pernah risau pasal ni? Kongsi di komen 👇

#DiSebalikKerusiBarber #ElasBarbershop #rambutgugur

## YouTube Shorts

Tajuk: Kenapa Rambut Gugur Masa Mandi? | Sains Rambut
Penerangan: Berapa helai rambut gugur sehari yang normal, kenapa ia terkumpul di bilik mandi, dan bila perlu jumpa doktor. Sumber: American Academy of Dermatology. Bukan nasihat perubatan. Siri Di Sebalik Kerusi Barber oleh Ela's Barbershop.
Tag: rambut gugur, gugur masa mandi, penjagaan rambut, sains rambut

## Threads

Rambut gugur masa mandi… perlu risau? 😰
Tengok sampai habis 👇
Banyak gugur masa mandi? Komen "GUGUR" ✂️

#DiSebalikKerusiBarber #ElasBarbershop #rambutgugur #SainsRambut
"""),
 V("83-barber-jadi-usahawan", D_, 40, ["#bisnesbarber", "#usahawanmalaysia", "#barberlife", "#DiSebalikKerusiBarber"], [
   dict(t="shop", vo="Ramai barber mahir menggunting. Tetapi untuk menjadi usahawan, ada kemahiran lain yang perlu dibina.",
        lines=["DARI BARBER", "KE USAHAWAN"], hl=[1]),
   rows("Pertama, kewangan. Faham kos, untung dan aliran tunai. Kedua, pasukan. Latih dan urus barber lain. Ketiga, jenama. Bina servis yang konsisten, dan hadir di media sosial.",
        "Kemahiran yang perlu dibina", [
            dict(icon="coin", label="KEWANGAN", desc="Faham kos, untung & aliran tunai.", cue="kewangan"),
            dict(icon="person", label="PASUKAN", desc="Latih & urus barber lain.", cue="pasukan"),
            dict(icon="star", label="JENAMA", desc="Servis konsisten & media sosial.", cue="jenama")]),
   point("Mula kecil. Simpan rekod jualan sejak hari pertama, dan asingkan duit perniagaan daripada duit peribadi.",
         ["MULA", "KECIL"], "Rekod jualan sejak hari pertama", "book", "kecil"),
   point("Terus belajar. Kursus kemahiran, pengurusan dan kewangan membuka peluang yang lebih besar.",
         ["TERUS", "BELAJAR"], "Kemahiran + pengurusan", "trophy", "belajar"),
   tts(tip("Tiada jalan pintas. Kejayaan dibina dengan disiplin, sedikit demi sedikit.",
           ["TIADA JALAN", "PINTAS"], "Disiplin, sedikit demi sedikit", "clock", "pintas"),
       "Tiada jalan pintas. <break time=\"0.5s\" /> Kejayaan dibina dengan disiplin, sedikit demi sedikit."),
   cta("Anda barber yang nak buka kedai sendiri? Komen USAHAWAN.", ["Nak buka", "kedai sendiri?"], "USAHAWAN", "Kami sokong!"),
 ], voice="perniagaan", caption="""# Caption — 83-barber-jadi-usahawan (Bisnes Di Sebalik Gunting · #40)

## TikTok

Dari barber ke usahawan: apa yang perlu dibina? ✂️💼
Tengok sampai habis 👇
Nak buka kedai sendiri? Komen "USAHAWAN"

#BisnesBarber #UsahawanMalaysia #DiSebalikKerusiBarber #ElasBarbershop #fyp #barberlife

## Instagram

Bagaimana seorang barber boleh jadi usahawan? 👇

✂️ Kewangan: faham kos, untung & aliran tunai
✨ Pasukan: latih & urus barber lain
⏳ Jenama: servis konsisten & hadir di media sosial
💡 Mula kecil: rekod jualan sejak hari pertama, asingkan duit bisnes & peribadi, terus belajar

Tiada jalan pintas, kejayaan dibina dengan disiplin sedikit demi sedikit.

Save & share pada barber yang ada impian. Komen "USAHAWAN" atau DM kami 📩

#BisnesBarber #UsahawanMalaysia #DiSebalikKerusiBarber #ElasBarbershop #barbermalaysia #barbershopmalaysia #usahawanmuda #bisneskecil #barberlife #reelsmalaysia

## Facebook

Ramai barber sangat mahir menggunting, tapi menjadi usahawan perlukan kemahiran lain: kewangan (faham kos, untung dan aliran tunai), pasukan (latih dan urus barber lain) dan jenama (servis konsisten dan hadir di media sosial).

Mula kecil, simpan rekod jualan sejak hari pertama, asingkan duit bisnes daripada duit peribadi, dan terus belajar. Tiada jalan pintas. Barber di luar sana, apa impian anda? Kongsi di komen 👇

#BisnesBarber #UsahawanMalaysia #ElasBarbershop

## YouTube Shorts

Tajuk: Dari Barber Ke Usahawan: Apa Yang Perlu Dibina? | Bisnes Barber
Penerangan: Tiga kemahiran (kewangan, pasukan, jenama) dan langkah awal untuk barber yang mahu menjadi usahawan. Siri Di Sebalik Kerusi Barber oleh Ela's Barbershop.
Tag: barber usahawan, bisnes barber, buka kedai gunting, usahawan Malaysia

## Threads

Dari barber ke usahawan: apa yang perlu dibina? ✂️💼
Tengok sampai habis 👇
Nak buka kedai sendiri? Komen "USAHAWAN"

#BisnesBarber #UsahawanMalaysia #DiSebalikKerusiBarber #ElasBarbershop
"""),
 V("84-nampak-mahal", Q_, 162, ["#gayalelaki", "#penampilan", "#grooming", "#DiSebalikKerusiBarber"], [
   hook("Nampak mahal, dan pakai mahal. Apa bezanya?", ["NAMPAK MAHAL", "VS", "PAKAI MAHAL"], [2], "confident", "Ini bezanya"),
   compare("Berpakaian mahal bermaksud memakai jenama besar dengan harga tinggi, tetapi tidak semestinya sesuai dengan badan. Nampak mahal pula datang daripada pakaian yang muat dan kemas, serta rambut dan janggut yang terjaga.",
           dict(label="PAKAI MAHAL", icon="tag", items=[["-", "Jenama besar, harga tinggi"], ["-", "Tak semestinya muat"]], cue="berpakaian"),
           dict(label="NAMPAK MAHAL", icon="star", items=[["+", "Pakaian muat & kemas"], ["+", "Rambut & janggut terjaga"]], cue="nampak")),
   rows("Rahsianya pada perkara kecil. Potongan rambut yang rapi dan berkala, kasut yang bersih, dan wangian yang tidak berlebihan.",
        "Rahsia nampak mahal", [
            dict(icon="cut-crop", label="POTONGAN RAPI", desc="Gunting secara berkala.", cue="potongan"),
            dict(icon="check", label="KASUT BERSIH", desc="Dilap & dijaga.", cue="kasut"),
            dict(icon="drop", label="WANGIAN RINGAN", desc="Tidak berlebihan.", cue="wangian")]),
   tts(tip("Nampak mahal bukan soal harga, tetapi soal penjagaan.",
           ["BUKAN HARGA,", "PENJAGAAN"], "Perkara kecil, kesan besar", "confident", "penjagaan"),
       "Nampak mahal bukan soal harga, <break time=\"0.5s\" /> tetapi soal penjagaan."),
   cta("Setuju? Komen KEMAS.", ["Anda setuju?", "Nampak mahal = jaga"], "KEMAS", "Kongsi tips anda!"),
 ], voice="motivasi", caption="""# Caption — 84-nampak-mahal (Lelaki Berkualiti · #162)

## TikTok

Nampak mahal vs pakai mahal: apa bezanya? 👔✨
Tengok sampai habis 👇
Setuju? Komen "KEMAS" ✂️

#GayaLelaki #DiSebalikKerusiBarber #ElasBarbershop #grooming #fyp #lelakimalaysia

## Instagram

Nampak mahal ≠ pakai mahal 👇

✂️ Pakai mahal: jenama besar, harga tinggi, tapi tak semestinya muat badan
✨ Nampak mahal: pakaian muat & kemas, rambut & janggut terjaga
⏳ Rahsianya pada perkara kecil: potongan rambut rapi & berkala, kasut bersih, wangian tak berlebihan
💡 Nampak mahal bukan soal harga, tapi soal penjagaan

Save & share pada kawan. Komen "KEMAS" 📩

#GayaLelaki #DiSebalikKerusiBarber #ElasBarbershop #grooming #penampilan #menstyle #lelakimalaysia #rambutlelaki #barbermalaysia #reelsmalaysia

## Facebook

Ada orang pakai jenama mahal tapi nampak biasa. Ada pula yang pakai baju biasa tapi nampak sangat kemas dan "mahal". Bezanya?

Pakaian yang muat dan kemas, rambut dan janggut yang terjaga, kasut yang bersih dan wangian yang tidak berlebihan. Nampak mahal bukan soal harga, tetapi soal penjagaan. Apa satu tabiat kecil yang buat anda nampak lebih kemas? Kongsi di komen 👇

#GayaLelaki #DiSebalikKerusiBarber #ElasBarbershop

## YouTube Shorts

Tajuk: Nampak Mahal vs Pakai Mahal: Apa Bezanya? | Lelaki Berkualiti
Penerangan: Kenapa penampilan "mahal" datang daripada penjagaan, bukan harga: pakaian yang muat, potongan rambut berkala, kasut bersih dan wangian ringan. Siri Di Sebalik Kerusi Barber oleh Ela's Barbershop.
Tag: gaya lelaki, penampilan lelaki, grooming, nampak kemas

## Threads

Nampak mahal vs pakai mahal: apa bezanya? 👔✨
Tengok sampai habis 👇
Setuju? Komen "KEMAS" ✂️

#GayaLelaki #DiSebalikKerusiBarber #ElasBarbershop #grooming
"""),
 V("85-kenapa-perlu-pos", M_, 121, ["#BarberDigital", "#sistemPOS", "#bisnesbarber", "#DiSebalikKerusiBarber"], [
   hook("Kenapa barbershop moden memerlukan sistem POS?", ["BARBERSHOP", "PERLU", "SISTEM POS?"], [2], "bolt", "Sebelum vs selepas"),
   compare("Tanpa sistem POS, jualan ditulis tangan, dan sukar mengira komisen barber serta baki stok. Dengan sistem POS, setiap jualan direkod, dan laporan boleh dilihat setiap hari.",
           dict(label="TANPA POS", icon="book", items=[["-", "Jualan ditulis tangan"], ["-", "Sukar kira komisen & stok"]], cue="tanpa"),
           dict(label="DENGAN POS", icon="check", items=[["+", "Setiap jualan direkod"], ["+", "Laporan setiap hari"]], cue="dengan")),
   rows("Ia membantu mengira komisen setiap barber, memantau stok produk, dan mengenali pelanggan tetap.",
        "Apa yang sistem POS bantu", [
            dict(icon="coin", label="KOMISEN", desc="Kira komisen setiap barber.", cue="komisen"),
            dict(icon="jar", label="STOK PRODUK", desc="Pantau produk yang dijual.", cue="stok"),
            dict(icon="person", label="PELANGGAN TETAP", desc="Kenal pelanggan setia.", cue="pelanggan")]),
   point("Rekod yang jelas juga memudahkan pemilik membuat keputusan berdasarkan data, bukan meneka.",
         ["KEPUTUSAN", "IKUT DATA"], "Bukan meneka", "tag", "keputusan"),
   tip("Pilih sistem yang mudah digunakan oleh barber, dan pastikan data pelanggan dijaga dengan selamat.",
       ["MUDAH &", "SELAMAT"], "Jaga privasi data pelanggan", "bolt", "mudah"),
   cta("Kedai anda dah guna sistem POS? Komen POS.", ["Kedai anda dah", "guna POS?"], "POS", "Kongsi pengalaman!"),
 ], voice="teknologi", caption="""# Caption — 85-kenapa-perlu-pos (Barber Digital · #121)

## TikTok

Barbershop masih tulis jualan dalam buku? 📒➡️💻
Tengok sampai habis 👇
Kedai anda dah guna POS? Komen "POS" ✂️

#BarberDigital #BisnesBarber #DiSebalikKerusiBarber #ElasBarbershop #fyp #barbershopmalaysia

## Instagram

Kenapa barbershop moden perlukan sistem POS? 👇

✂️ Tanpa POS: jualan ditulis tangan, sukar kira komisen & stok
✨ Dengan POS: setiap jualan direkod, laporan boleh dilihat setiap hari
⏳ Bantu kira komisen barber, pantau stok produk & kenal pelanggan tetap
💡 Keputusan ikut data, bukan meneka. Pilih sistem yang mudah & jaga data pelanggan dengan selamat

Save & share pada rakan pemilik kedai. Komen "POS" 📩

#BarberDigital #BisnesBarber #DiSebalikKerusiBarber #ElasBarbershop #sistemPOS #UsahawanMalaysia #barbershopmalaysia #barbermalaysia #bisneskecil #reelsmalaysia

## Facebook

Masih ada barbershop yang catat jualan dalam buku, kira komisen barber dengan kalkulator dan semak stok produk secara manual. Sistem POS boleh rekod setiap jualan, bantu kira komisen, pantau stok dan kenal pelanggan tetap, supaya pemilik boleh buat keputusan ikut data, bukan meneka.

Tapi pilih sistem yang mudah digunakan oleh barber, dan pastikan data pelanggan dijaga dengan selamat. Kedai anda guna sistem apa? Kongsi di komen 👇

#BarberDigital #BisnesBarber #ElasBarbershop

## YouTube Shorts

Tajuk: Kenapa Barbershop Moden Perlukan Sistem POS? | Barber Digital
Penerangan: Beza barbershop tanpa dan dengan sistem POS: rekod jualan, komisen, stok dan pelanggan tetap, serta kepentingan privasi data. Siri Di Sebalik Kerusi Barber oleh Ela's Barbershop.
Tag: sistem POS barbershop, bisnes barber, digital barbershop, pengurusan kedai

## Threads

Barbershop masih tulis jualan dalam buku? 📒➡️💻
Tengok sampai habis 👇
Kedai anda dah guna POS? Komen "POS" ✂️

#BarberDigital #BisnesBarber #DiSebalikKerusiBarber #ElasBarbershop
"""),
 V("86-pelanggan-tertidur", P_, 152, ["#komedi", "#barberlife", "#DramaBarbershop", "#DiSebalikKerusiBarber"], [
   dict(t="shop", vo="Lima minit selepas duduk, pelanggan mula tersengguk.",
        lines=["PELANGGAN", "TERTIDUR…"], hl=[1]),
   point("Kepala ke kiri, barber ikut ke kiri. Kepala ke kanan, barber ikut ke kanan.",
         ["KIRI…", "KANAN…"], "Barber ikut rentak", "sleep", "kiri"),
   point("Barber tahan nafas, dan buat garisan paling teliti dalam hidupnya.",
         ["GARISAN", "PALING TELITI"], "Fokus maksimum", "razor", "garisan"),
   tts(tip("Pelanggan terjaga, tengok cermin. Eh, dah siap? Kemasnya!",
           ["“DAH SIAP?", "KEMASNYA!”"], "Pelanggan puas hati", "thumb", "terjaga"),
       "<break time=\"0.4s\" /> Pelanggan terjaga, tengok cermin. Eh, dah siap? Kemasnya!"),
   cta("Pernah tertidur masa gunting rambut? Komen TIDUR.", ["Pernah tertidur", "masa gunting?"], "TIDUR", "Kongsi cerita!"),
 ], voice="komedi", music="trap", caption="""# Caption — 86-pelanggan-tertidur (Drama Barbershop · #152)

## TikTok

Bila pelanggan tertidur masa gunting rambut 😴✂️
Tengok sampai habis 👇
Pernah tertidur masa gunting? Komen "TIDUR"

#DramaBarbershop #DiSebalikKerusiBarber #ElasBarbershop #barberlife #fyp #komedi

## Instagram

Bila pelanggan tertidur masa gunting rambut… 😴👇

✂️ Lima minit duduk, mula tersengguk
✨ Kepala ke kiri, barber ikut ke kiri. Kepala ke kanan, barber ikut ke kanan
⏳ Barber tahan nafas, buat garisan paling teliti dalam hidupnya
💡 Pelanggan terjaga: "Eh, dah siap? Kemasnya!"

Tag kawan yang selalu tertidur di kerusi barber 😆

#DramaBarbershop #DiSebalikKerusiBarber #ElasBarbershop #barberlife #komedi #DuniaBarber #barbermalaysia #lelakimalaysia #barbershopmalaysia #reelsmalaysia

## Facebook

Siapa yang selalu tertidur di kerusi barber? 😴

Lima minit duduk, terus tersengguk. Kepala ke kiri, barber ikut ke kiri. Kepala ke kanan, barber ikut ke kanan. Barber tahan nafas buat garisan paling teliti dalam hidupnya… dan bila pelanggan terjaga: "Eh, dah siap? Kemasnya!"

Tag kawan yang selalu tertidur masa gunting rambut 👇

#DramaBarbershop #DiSebalikKerusiBarber #ElasBarbershop

## YouTube Shorts

Tajuk: Bila Pelanggan Tertidur Masa Gunting Rambut 😴 | Drama Barbershop
Penerangan: Situasi lucu di barbershop: pelanggan tertidur, barber terpaksa ikut rentak. Siri Di Sebalik Kerusi Barber oleh Ela's Barbershop.
Tag: komedi barbershop, pelanggan tertidur, barber Malaysia, drama barbershop

## Threads

Bila pelanggan tertidur masa gunting rambut 😴✂️
Tengok sampai habis 👇
Pernah tertidur masa gunting? Komen "TIDUR"

#DramaBarbershop #DiSebalikKerusiBarber #ElasBarbershop #barberlife
"""),
]
