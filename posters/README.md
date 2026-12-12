# Poster media sosial (1080×1350, 4:5: IG/FB/Threads feed)

Owner, 11 Dec 2026: the transformation videos are already out, so posters **do not show customers' faces**. Use the
faceless Elas 2D character (`siri/tools/character.py`, SVGs in `src/img/char-*.svg`) or real shots from behind
(hair detail only).

Edit `src/*.html`, then render with `node posters/render.js` (Playwright, Montserrat from Google Fonts).
Design: eyebrow + big headline with one yellow phrase, hairline footer with logo, film grain. No prices, offers or address.
Nothing is scheduled without owner approval.

| File | Isi | Cadangan kapsyen |
|---|---|---|
| 01-tempah-slot.png | "Gaya baru. Yakin baru.": gunting, fade, styling, DM untuk tempah | Gaya baru, yakin baru 💈 DM kami untuk tempah slot anda. #elasbarbershop #barbermalaysia |
| 02-pilih-fade.png | Low, mid atau high fade? (komen pilihan) | Low, mid atau high fade? Komen pilihan anda 👇 #elasbarbershop #fadehaircut |
| 03-kemas-setiap-sudut.png | Proses → hasil dari belakang (Barber Yoiey footage, tiada muka) | Detail itu penting. Kemas dari setiap sudut ✂️ DM untuk tempah. #elasbarbershop #gayarambut |
| 04-siri-di-sebalik-kerusi.png | Pengenalan siri "Di Sebalik Kerusi Barber — by Ela's" | Siri baru! Di Sebalik Kerusi Barber: lebih daripada sekadar gunting rambut. Follow untuk episod seterusnya 🎬 #elasbarbershop |

## Carousel: 5 tips jaga rambut ala barber (`tips/`, 7 slides, tanpa muka)

Post as one Instagram/Facebook carousel in order 00 → 06 (or single slides on Threads). Claims match the published
siri videos (#8 air panas/suam, #51 pomade vs wax) and topic #6's AAD source on wash frequency; footnotes
"bergantung pada jenis rambut" kept. No medical claims.

**Kapsyen cadangan (IG/FB):**
5 tips jaga rambut ala barber 💈 Simple, tapi ramai terlepas pandang 👇
🚿 Syampu guna air suam
🧴 Syampu ikut keperluan kulit kepala
🌬️ Keringkan dengan lembut
✨ Produk? Sikit dulu
✂️ Trim berkala (biasanya 3–4 minggu untuk gaya pendek)
*Bergantung pada jenis rambut. Simpan & kongsi dengan kawan! Nak potongan kemas? DM untuk tempah.
#tipsrambut #penjagaanrambut #rambutlelaki #hairtipsmalaysia #barbermalaysia #haircutmalaysia #gayarambut #menshaircare #reelsmalaysia #elasbarbershop

## Carousel 2: 5 tips sebelum potong rambut (`tips2/`, 7 slides, tanpa muka)

Service/booking advice only (no health claims). Tip 3 matches the published siri video #11 (bentuk muka).

**Kapsyen cadangan (IG/FB):**
5 tips sebelum potong rambut ✂️ Supaya hasil lebih kena dengan gaya anda 👇
📸 Bawa gambar rujukan (depan, sisi, belakang)
⏳ Cerita rutin styling anda
🪞 Tanya tentang bentuk muka
✂️ Sebut panjang dengan jelas: bila ragu, potong panjang dulu
📅 Tempah awal & datang 5 minit awal
Simpan & kongsi dengan kawan! DM untuk tempah slot anda 📩
#tipsrambut #potongrambut #rambutlelaki #barbermalaysia #haircutmalaysia #gayarambut #menshairstyle #hairtipsmalaysia #reelsmalaysia #elasbarbershop

## Poster perayaan (Festive)

| Fail | Cadangan masa |
|---|---|
| `festive/krismas-2026.png` | Jumaat 25 Dis 2026, 08:00 (IG, FB, Threads) |
| `festive/tahun-baru-2027.png` | Jumaat 1 Jan 2027, 00:05 (IG, FB, Threads) |

Krismas dan Tahun Baru dijadualkan di Metricool (owner approved 12 Dis); id dalam `studio/content/JADUAL.md`. Poster perayaan Malaysia 2027 belum dijadualkan.

Poster perayaan menggunakan bahasa **English** dan mesti nampak jelas sebagai barbershop (owner, 11 Dis 2026): pokok Krismas daripada sikat bertingkat + batang tiang barber + hiasan gunting; Tahun Baru = gunting memotong "2026", konfeti potongan rambut.

**Christmas (IG/FB):**
Merry Christmas 🎄✨

Look sharp, celebrate sharper. Have a joyful Christmas with your loved ones.

From all of us at Ela's Barbershop 💈

#merrychristmas #christmas2026 #seasonsgreetings #elasbarbershop #barbermalaysia #malaysia

**New Year (IG/FB):**
Happy New Year 2027 🎉

Cut the old, style the new ✂️ Thank you for your support throughout 2026. New year, fresh cut, new you!

From all of us at Ela's Barbershop 💈

#happynewyear #hello2027 #newyear2027 #elasbarbershop #barbermalaysia #malaysia

Threads: same caption, hashtags cut down to 3.

### Perayaan Malaysia 2027 (English, tema barber)

Prinsip (owner, 12 Dis): gaya grafik rata sama seperti poster Krismas/Tahun Baru; objek perayaan itu sendiri **dibina daripada alat barber** (sikat, gunting, pisau cukur, clipper, berus cukur, tiang barber). Tiada watak manusia / ilustrasi orang.

| Fail | Perayaan | Tarikh 2027 | Elemen barber |
|---|---|---|---|
| `festive/cny-2027.png` | Tahun Baru Cina | Sab 6 Feb | tanglung daripada sikat bertingkat, jumbai = berus cukur, gunting tergantung |
| `festive/aidilfitri-2027.png` | Hari Raya Aidilfitri (1448H) | ~10 Mac (ikut pengumuman rasmi) | ketupat berbingkai 4 sikat (gigi ke dalam), anyaman di tengah |
| `festive/aidiladha-2027.png` | Hari Raya Aidiladha (1448H) | ~17 Mei (ikut pengumuman rasmi) | lantera berbentuk mesin clipper (mata clipper = jumbai, api di tingkap) |
| `festive/merdeka-2027.png` | Hari Kebangsaan (70 tahun) | Sel 31 Ogos | Jalur Gemilang pada tiang barber merah-putih-biru + "70 YEARS" |
| `festive/hari-malaysia-2027.png` | Hari Malaysia | Kha 16 Sep | bintang 14 bucu daripada 14 pisau cukur |
| `festive/deepavali-2027.png` | Deepavali | ~28/29 Okt (ikut pengumuman rasmi) | kolam daripada 8 gunting (bilah = kelopak) + pelita diya di tengah |

Poster yang tarikhnya bergantung pada anak bulan / kalendar rasmi tidak tulis tarikh (guna "1448H" / "2027").
Sahkan tarikh cuti umum rasmi sebelum menjadualkan.

**Kapsyen ringkas (IG/FB; Threads: sama, 3 hashtag):**
- CNY: Gong Xi Fa Cai 🧧 Fresh cut, fresh start, fresh fortune. Wishing you a prosperous Year of the Goat. From all of us at Ela's Barbershop 💈 #gongxifacai #chinesenewyear2027 #cny2027 #elasbarbershop #barbermalaysia #malaysia
- Aidilfitri: Selamat Hari Raya Aidilfitri, maaf zahir & batin 🌙 Fresh cut, clean heart. Wishing you and your family a blessed Raya. #selamatharirayaaidilfitri #hariraya2027 #raya2027 #elasbarbershop #barbermalaysia #malaysia
- Aidiladha: Selamat Hari Raya Aidiladha 🌙 Wishing you and your family a blessed Aidiladha, full of gratitude and togetherness. #aidiladha #eidaladha #hariraya2027 #elasbarbershop #barbermalaysia #malaysia
- Merdeka: Happy Merdeka, Malaysia! 🇲🇾 70 years of independence. Proud to be Malaysian. #merdeka #harikebangsaan #malaysia70 #elasbarbershop #barbermalaysia #malaysia
- Hari Malaysia: Happy Malaysia Day 🇲🇾 Every style, every story, one Malaysia. Proud to serve every Malaysian. #harimalaysia #malaysiaday #elasbarbershop #barbermalaysia #malaysia
- Deepavali: Happy Deepavali 🪔 Light up your look. Wishing you a joyful festival of lights. #happydeepavali #deepavali2027 #festivaloflights #elasbarbershop #barbermalaysia #malaysia

### Reel Krismas (9:16, 16.3 s)
`posters/reels/renders/krismas-2026.mp4`, dibina dengan `python3 posters/reels/festive/xmas.py && posters/reels/render.sh krismas-2026`.
Animasi: tiang barber naik (jalur berputar), 4 sikat jatuh ikut beat, hiasan gunting/bola pop, bintang berpusing + cahaya,
"Merry / Christmas" dihentak masuk, salji sepanjang video, outro logo Elas. Muzik `elas-trap-100.mp3` (100 BPM), −14.9 LUFS, puncak −2.8 dBFS.

### Versi landscape 16:9 (1920×1080, untuk muat turun sahaja)
`posters/festive/landscape/krismas-2026-16x9.png`, `posters/festive/landscape/tahun-baru-2027-16x9.png`:
grafik di kiri, teks di kanan (`festive.html?...&land=1`, dijana oleh `node posters/render.js`). Tidak dijadualkan.

### Video animasi landscape 16:9 (12 s, untuk muat turun)
`posters/reels/renders/krismas-2026-16x9.mp4`, `posters/reels/renders/tahun-baru-2027-16x9.mp4`
(`python3 posters/reels/festive/land.py && posters/reels/render.sh krismas-2026-16x9 tahun-baru-2027-16x9`).
Krismas: tiang barber, sikat jatuh ikut beat, hiasan, bintang, teks. Tahun Baru: gunting memotong "2026" sepanjang garis,
separuh bawah jatuh, "2027" dihentak masuk + konfeti potongan rambut, teks. Animasi 7.8 s + outro Elas 16:9 4.2 s.
Muzik `elas-trap-100.mp3`, −15 LUFS, puncak ≈ −3.5 dBFS. **Dijadualkan** (menggantikan poster gambar) 25 Dis 08:00 dan 1 Jan 00:05 di IG, FB, Threads; id dalam `studio/content/JADUAL.md`.

### Festival videos (12 s, 9:16 + 16:9) — 12 Dec 2026

- `posters/reels/renders/{cny,aidilfitri,aidiladha,merdeka,hari-malaysia,deepavali}-2027[-16x9].mp4`
  built by `posters/reels/festive/fest_video.py` (art from `extract.js` → `festivals.json`), rendered with `render.sh`.
- Music per festival, synthesised in code by `brand/tools/festive_music.py` (100 BPM, 13 s) → `brand/music/fest-*.mp3`:
  CNY `fest-cny` (pentatonic plucks, gong, drums) · Aidilfitri `fest-raya` (rebana/kompang, accordion) ·
  Aidiladha `fest-haji` (calm flute, pad, soft frame drum) · Merdeka `fest-merdeka` (march brass, snare) ·
  Hari Malaysia `fest-msday` (bright mixed band) · Deepavali `fest-deepavali` (sitar-like pluck, tabla, bells).
- Loudness ≈ −14.6 LUFS, peaks −1.5 to −2.0 dBFS. Not scheduled: Raya, Aidiladha and Deepavali dates
  must be confirmed by the owner first.
