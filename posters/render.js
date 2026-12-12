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

// Set 2: 5 tips sebelum potong rambut
const E2 = 'Tips sebelum potong';
const T2 = (n, cream, ic, h1, pts, note) => 'tip.html?' + new URLSearchParams(Object.assign({eb:E2, n:String(n), of:'5', ic, h1, pts, note: note || ''}, cream ? {cream:'1'} : {}));
fs.mkdirSync(path.join(__dirname, 'tips2'), { recursive: true });
jobs.push(
  ['tips2/00-cover', 'tips-cover.html?' + new URLSearchParams({eb:E2, h1:'5 tips<br>sebelum<br><em>potong rambut</em>', sub:'Supaya hasil lebih kena dengan gaya anda.', ics:'photo,clock,mirror,clipper,calendar'})],
  ['tips2/01-gambar-rujukan', T2(1, 0, 'photo', 'Bawa gambar<br><em>rujukan.</em>', 'Simpan 2–3 gambar gaya rambut yang anda suka.|Gambar dari depan, sisi dan belakang lebih membantu.|Barber lebih cepat faham gaya yang anda mahu.')],
  ['tips2/02-cerita-rutin', T2(2, 1, 'clock', 'Cerita rutin<br><em>anda.</em>', 'Berapa lama masa anda untuk styling setiap pagi?|Guna pomade, wax, atau tiada produk langsung?|Barber boleh cadangkan gaya yang sesuai dengan rutin anda.')],
  ['tips2/03-bentuk-muka', T2(3, 0, 'mirror', 'Tanya tentang<br><em>bentuk muka.</em>', 'Bentuk muka mempengaruhi gaya yang nampak sesuai.|Tanya barber gaya mana yang seimbang dengan bentuk muka anda.|Terbuka pada cadangan: mungkin lebih kena!')],
  ['tips2/04-sebut-panjang', T2(4, 1, 'clipper', 'Sebut panjang<br><em>dengan jelas.</em>', 'Guna nombor guard clipper jika tahu, contoh: nombor 2 di tepi.|“Trim sikit” bagi setiap orang berbeza: tunjuk dengan jari.|Bila ragu, potong panjang dulu. Pendekkan kemudian.')],
  ['tips2/05-tempah-awal', T2(5, 0, 'calendar', 'Tempah<br><em>awal.</em>', 'Elak menunggu lama pada waktu sibuk.|DM kami untuk tempah slot anda.|Datang 5 minit awal supaya tidak tergesa-gesa.')],
  ['tips2/06-simpan-kongsi', 'tips-end.html'],
);

// Festive greetings
fs.mkdirSync(path.join(__dirname, 'festive'), { recursive: true });
jobs.push(
  ['festive/krismas-2026', 'festive.html?' + new URLSearchParams({kind:'xmas', tag:'25.12', eb:"Season's greetings", h1:'Merry<br><em>Christmas</em>', msg:'Look sharp, celebrate sharper.<br>Have a joyful Christmas with your loved ones.', foot:"From all of us at Ela's Barbershop<span>www.elasbarbershop.com</span>"})],
  ['festive/tahun-baru-2027', 'festive.html?' + new URLSearchParams({kind:'ny', tag:'01.01', eb:'Cut the old. Style the new.', h1:'Happy <em>New Year</em>', msg:'Thank you for your support throughout 2026.<br>New year, fresh cut, new you!', foot:"From all of us at Ela's Barbershop<span>www.elasbarbershop.com</span>"})],
  ['festive/cny-2027', 'festive.html?' + new URLSearchParams({kind:'cny', tag:'06.02', eb:'Gong Xi Fa Cai', h1:'Happy Chinese<br><em>New Year</em>', hs:'96', msg:'Fresh cut, fresh start, fresh fortune.<br>Wishing you a prosperous Year of the Goat.', foot:"From all of us at Ela's Barbershop<span>www.elasbarbershop.com</span>"})],
  ['festive/aidilfitri-2027', 'festive.html?' + new URLSearchParams({kind:'raya', tag:'1448H', eb:'Maaf zahir & batin', h1:'Selamat Hari Raya<br><em>Aidilfitri</em>', hs:'84', msg:'Fresh cut, clean heart.<br>Wishing you and your family a blessed Raya.', foot:"From all of us at Ela's Barbershop<span>www.elasbarbershop.com</span>"})],
  ['festive/aidiladha-2027', 'festive.html?' + new URLSearchParams({kind:'haji', tag:'1448H', eb:'Eid al-Adha Mubarak', h1:'Selamat Hari Raya<br><em>Aidiladha</em>', hs:'84', msg:'Wishing you and your family a blessed Aidiladha,<br>full of gratitude and togetherness.', foot:"From all of us at Ela's Barbershop<span>www.elasbarbershop.com</span>"})],
  ['festive/merdeka-2027', 'festive.html?' + new URLSearchParams({kind:'merdeka', tag:'31.08', eb:'Malaysia National Day', h1:'Happy <em>Merdeka</em>', msg:'70 years of independence.<br>Proud to be Malaysian.', foot:"From all of us at Ela's Barbershop<span>www.elasbarbershop.com</span>"})],
  ['festive/hari-malaysia-2027', 'festive.html?' + new URLSearchParams({kind:'msday', tag:'16.09', eb:'Every style, one Malaysia', h1:'Happy<br><em>Malaysia Day</em>', msg:'Every style, every story, one Malaysia.<br>Proud to serve every Malaysian.', foot:"From all of us at Ela's Barbershop<span>www.elasbarbershop.com</span>"})],
  ['festive/deepavali-2027', 'festive.html?' + new URLSearchParams({kind:'deepavali', tag:'2027', eb:'Festival of lights', h1:'Happy <em>Deepavali</em>', hs:'90', msg:'Light up your look.<br>Wishing you a joyful festival of lights.', foot:"From all of us at Ela's Barbershop<span>www.elasbarbershop.com</span>"})],
);
// Landscape 16:9 downloads (Christmas + New Year)
fs.mkdirSync(path.join(__dirname, 'festive', 'landscape'), { recursive: true });
const landJobs = jobs.filter(j => /festive\/(krismas-2026|tahun-baru-2027)$/.test(j[0])).map(([n, u]) => {
  const q = new URLSearchParams(u.split('?')[1]); q.set('land', '1');
  if (n.includes('tahun')) { q.set('h1', 'Happy<br><em>New Year</em>'); q.set('z', '1.05'); }
  return [n.replace('festive/', 'festive/landscape/') + '-16x9', 'festive.html?' + q];
});
module.exports = { jobs, src, landJobs };
if (require.main === module) (async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
  for (const [name, url] of jobs) {
    await p.goto(src + '/' + url, { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: path.join(__dirname, name + '.png') });
    console.log(name);
  }
  await p.setViewportSize({ width: 1920, height: 1080 });
  for (const [name, url] of landJobs) {
    await p.goto(src + '/' + url, { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: path.join(__dirname, name + '.png') });
    console.log(name);
  }
  await b.close();
})();
