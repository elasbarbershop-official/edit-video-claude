// Render posters/src/*.html to posters/*.png at 1080x1350. Usage: node posters/render.js
const { chromium } = require('playwright');
const path = require('path');
const src = 'file://' + path.join(__dirname, 'src');
const fs = require('fs'); fs.mkdirSync(path.join(__dirname, 'tips'), { recursive: true });
const jobs = [
  ['01-tempah-slot', 'tempah.html'],
  ['02-pilih-fade', 'fade.html'],
  ['03-kemas-setiap-sudut', 'pair.html?' + new URLSearchParams({eb:'Detail itu penting', h1:'Kemas dari<br><em>setiap sudut.</em>', lb:'Proses', la:'Hasil', b:'img/back-process.jpg', a:'img/back-final.jpg', bpos:'60% 40%', apos:'40% 45%'})],
  ['04-siri-di-sebalik-kerusi', 'siri.html'],
];

const T = (n, cream, ic, h1, pts, note) => 'tip.html?' + new URLSearchParams(Object.assign({n:String(n), of:'5', ic, h1, pts, note: note || ''}, cream ? {cream:'1'} : {}));
jobs.push(
  ['tips/00-cover', 'tips-cover.html'],
  ['tips/01-air-suam', T(1, 0, 'thermo', 'Syampu guna<br><em>air suam.</em>', 'Air panas boleh buang minyak semula jadi dan buat kulit kepala kering.|Air suam bersihkan tanpa terlalu keringkan.|Bilas akhir dengan air sejuk: ramai rasa rambut nampak lebih licin.')],
  ['tips/02-syampu-ikut-keperluan', T(2, 1, 'shower', 'Syampu ikut<br><em>keperluan.</em>', 'Kekerapan cuci rambut ikut tahap minyak kulit kepala anda.|Kulit kepala berminyak mungkin perlu dicuci lebih kerap.|Pilih syampu lembut untuk kegunaan harian.', '* Bergantung pada jenis rambut dan kulit kepala.')],
  ['tips/03-keringkan-lembut', T(3, 0, 'hairdryer', 'Keringkan<br><em>dengan lembut.</em>', 'Tepuk rambut dengan tuala, jangan gosok kuat.|Guna tuala yang bersih setiap kali.|Guna hair dryer pada suhu sederhana, jangan terlalu dekat.')],
  ['tips/04-produk-sedikit', T(4, 1, 'jar', 'Produk?<br><em>Sikit dulu.</em>', 'Mula dengan sedikit pomade atau wax, tambah jika perlu.|Ratakan di tapak tangan dahulu, baru sapu ke rambut.|Terlalu banyak produk buat rambut nampak berat dan berminyak.')],
  ['tips/05-trim-berkala', T(5, 0, 'scissors', 'Trim<br><em>secara berkala.</em>', 'Gaya pendek dan fade cepat hilang bentuk bila rambut tumbuh.|Trim berkala, biasanya setiap 3–4 minggu, supaya gaya kekal kemas.|Tanya barber anda jadual yang sesuai dengan gaya anda.', '* Bergantung pada gaya dan kadar pertumbuhan rambut.')],
  ['tips/06-simpan-kongsi', 'tips-end.html'],
);
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
  for (const [name, url] of jobs) {
    await p.goto(src + '/' + url, { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: path.join(__dirname, name + '.png') });
    console.log(name);
  }
  await b.close();
})();
