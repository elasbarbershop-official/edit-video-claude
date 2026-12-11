// Screenshot 9:16 reel stages for each tip: s0 = headline only, s1..s3 = bullets revealed, plus end slide.
// Usage: node posters/reels/slides.js  -> posters/reels/build/<set>-<nn>/img/s*.png
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
const { jobs, src } = require('../render.js');
const OUT = path.join(__dirname, 'build');
const TALL = () => {
  // extend the 4:5 page to 9:16: page background onto <html>, content block shifted down out of the top UI zone
  const bg = getComputedStyle(document.body).backgroundImage !== 'none' ? getComputedStyle(document.body).backgroundImage : '';
  const bc = getComputedStyle(document.body).backgroundColor;
  const st = document.createElement('style');
  st.textContent = `html{height:1920px!important;width:1080px;overflow:hidden;background:${bc} ${bg ? bg.replace(/radial-gradient\(120% 80% at 50% 100%/, 'radial-gradient(120% 60% at 50% 100%') : ''};}
    body{background:none!important;margin-top:210px!important;overflow:visible!important}
    body::after{position:fixed!important}`;
  document.head.appendChild(st);
};
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  for (const [name, url] of jobs) {
    const m = name.match(/^(tips\d?)\/0([1-5])-/);
    if (!m) continue;
    const dir = path.join(OUT, `${m[1]}-0${m[2]}`, 'img'); fs.mkdirSync(dir, { recursive: true });
    for (let k = 0; k <= 3; k++) {
      await p.goto(src + '/' + url, { waitUntil: 'networkidle' });
      await p.evaluate(() => document.fonts.ready);
      await p.evaluate(TALL);
      await p.evaluate(k => {
        document.querySelectorAll('.pts li').forEach((li, i) => { li.style.visibility = i < k ? 'visible' : 'hidden'; });
        document.querySelector('.note').style.visibility = k === 3 ? 'visible' : 'hidden';
      }, k);
      await p.screenshot({ path: path.join(dir, `s${k}.png`) });
    }
    const end = jobs.find(j => j[0] === `${m[1]}/06-simpan-kongsi`);
    await p.goto(src + '/' + end[1], { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready); await p.evaluate(TALL);
    await p.screenshot({ path: path.join(dir, 'end.png') });
    console.log(name);
  }
  await b.close();
})();
