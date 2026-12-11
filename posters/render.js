// Render posters/src/*.html to posters/*.png at 1080x1350. Usage: node posters/render.js
const { chromium } = require('playwright');
const path = require('path');
const src = 'file://' + path.join(__dirname, 'src');
const jobs = [
  ['01-transformasi-wan', 'transformasi.html?' + new URLSearchParams({h1:'Kerinting <span class="hl">ke</span><br>lurus kemas', barber:'Wan', b:'img/wan-before.jpg', a:'img/wan-after.jpg', bpos:'55% 30%', apos:'45% 28%'})],
  ['02-transformasi-yoiey', 'transformasi.html?' + new URLSearchParams({h1:'Dari serabut<br><span class="hl">ke</span> kemas', barber:'Yoiey', b:'img/yoiey-before.jpg', a:'img/yoiey-after.jpg', bpos:'60% 30%', apos:'40% 30%'})],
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
