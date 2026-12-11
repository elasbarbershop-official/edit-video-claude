// Render posters/src/*.html to posters/*.png at 1080x1350. Usage: node posters/render.js
const { chromium } = require('playwright');
const path = require('path');
const src = 'file://' + path.join(__dirname, 'src');
const jobs = [
  ['01-tempah-slot', 'tempah.html'],
  ['02-pilih-fade', 'fade.html'],
  ['03-kemas-setiap-sudut', 'pair.html?' + new URLSearchParams({eb:'Detail itu penting', h1:'Kemas dari<br><em>setiap sudut.</em>', lb:'Proses', la:'Hasil', b:'img/back-process.jpg', a:'img/back-final.jpg', bpos:'60% 40%', apos:'40% 45%'})],
  ['04-siri-di-sebalik-kerusi', 'siri.html'],
];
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
