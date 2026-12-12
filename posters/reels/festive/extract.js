// Dump the festival artwork SVG + copy from posters/src/festive.html for the video generator.
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const { jobs, src } = require('../../render.js');
const KINDS = ['cny-2027', 'aidilfitri-2027', 'aidiladha-2027', 'merdeka-2027', 'hari-malaysia-2027', 'deepavali-2027'];
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1350 } }); const out = {};
  for (const [name, url] of jobs.filter(j => KINDS.some(k => j[0] === 'festive/' + k))) {
    await p.goto(src + '/' + url, { waitUntil: 'networkidle' });
    const q = Object.fromEntries(new URLSearchParams(url.split('?')[1]));
    out[name.replace('festive/', '')] = { svg: await p.evaluate(() => document.querySelector('#art svg').outerHTML), tag: q.tag, eb: q.eb, h1: q.h1, msg: q.msg };
  }
  fs.writeFileSync(path.join(__dirname, 'festivals.json'), JSON.stringify(out, null, 1)); await b.close(); console.log(Object.keys(out).join(' '));
})();
