// Render posters/src/*.html to posters/*.png at 1080x1350. Usage: node posters/render.js
const { chromium } = require('playwright');
const path = require('path');
const src = 'file://' + path.join(__dirname, 'src');
const jobs = [
  ['01-transformasi-wan', 'transformasi.html?' + new URLSearchParams({h1:'Kerinting ke<br><em>lurus kemas.</em>', barber:'Wan', b:'img/wan-before.jpg', a:'img/wan-after.jpg', bpos:'48% 40%', apos:'40% 40%'})],
  ['02-transformasi-yoiey', 'transformasi.html?' + new URLSearchParams({h1:'Dari serabut<br>ke <em>kemas.</em>', barber:'Yoiey', b:'img/yoiey-before.jpg', a:'img/yoiey-after2.jpg', bpos:'45% 40%', apos:'40% 40%'})],
  ['03-tempah-slot', 'tempah.html'],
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
