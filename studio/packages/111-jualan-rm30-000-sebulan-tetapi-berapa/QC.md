# Laporan QC — #111 Jualan RM30,000 sebulan, tetapi berapa keuntungan sebenar?

Tarikh semakan: 1 Dis 2026. Semakan pada fail render sebenar (bukan pratonton sahaja).

| Perkara | Keputusan |
|---|---|
| Format 9:16 | 1080×1920, H.264 + AAC, 73.2 s ✅ (sasaran perniagaan 45–90 s) |
| Format 16:9 | 1920×1080 skrin penuh (bukan potret di tengah), 73.2 s ✅ |
| Google Business | `siri/renders/gbp/68-untung-sebenar-rm30k-30s.mp4`, 21.4 s (≤30 s) ✅ |
| Kekuatan bunyi | −15.1 LUFS, puncak −1.6 dBTP, tiada clipping ✅ (selepas loudnorm dua laluan + limiter) |
| Suara | ElevenLabs Brian, Bahasa Melayu; "Elas Barbershop" disebut betul ✅ |
| Sari kata | Kapsyen perkataan demi perkataan dalam video ikut Whisper; SRT guna teks skrip (Whisper salah eja "Utility", "service", "akun") ✅ |
| Hook 3 saat | "RM30,000 SEBULAN. BERAPA UNTUNG?" jelas dari 0.6 s; suara mula 0.15 s ✅ |
| Struktur Format C | Situasi → masalah → simulasi angka → visual kos → pengajaran → penyelesaian → CTA ✅ |
| Ketepatan kewangan | Semua angka berlabel "contoh ilustrasi"; jumlah kos RM22,500 + baki RM7,500 = RM30,000 ✅; jualan/untung kasar/untung bersih/aliran tunai dibezakan ✅; tiada angka sebenar Ela's ✅; tiada janji keuntungan ✅ |
| `hyperframes check` | 0 ralat. Amaran: kontras pada satu bingkai peralihan (positif palsu, disemak visual); label "Lain-lain RM1,200" dekat tepi kanan zon TikTok; kapsyen 3 perkataan < 1.05 s (gaya kapsyen siri sedia ada) |
| Logo outro | Outro terkunci dengan bunyi clipper ✅ |

## Isu ditemui dan dibaiki
1. Masa SRT bertindih dan nombor terpotong antara baris: dibaiki dalam `siri/tools/srt.py`.
2. "Bil utiliti RM1500" terkeluar zon selamat TikTok: label dipendekkan kepada "Utiliti".
3. Angka dalam segmen bar sempit terpotong (16:9): segmen sempit kini tidak memaparkan angka (`style_biz.py`).
4. Angka tanpa pemisah ribu: kini "RM12,000", "RM7,500".
5. Kekuatan bunyi −16.3 LUFS (loudnorm satu laluan): kini dua laluan + limiter (`brand/tools/loudnorm.py`, dipakai `finish.sh`).

## Nota untuk pemilik
- Babak pembuka memaparkan stickman risau dengan dompet "RM0" sebagai metafora (reka bentuk babak `shop` sedia ada). Simulasi sebenar kemudian menunjukkan baki RM7,500.
- Status: **Review**. Tidak dijadualkan; perlu kelulusan pemilik.
