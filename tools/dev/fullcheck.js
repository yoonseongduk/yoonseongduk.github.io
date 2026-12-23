// 전체 회귀 검사: 시작 화면 카드 + 합친 모드 파일 + 나머지 모든 .html 을 360px 라이트·다크로 열어 본다.
// 사용: 저장소 루트에서 python3 -m http.server 8765 를 띄운 뒤  node tools/dev/fullcheck.js [파일...]
// 검사: 페이지 오류·콘솔 오류, 가로 넘침(라이트·다크), 위쪽 줄(🏠·👤·🎮·💬)이 화면 밖으로 나가지 않음,
//       🔀 모드 링크 파일 존재, 페이지를 열 때 바깥 주소(다른 사이트)로 나가는 요청이 없는지.
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const REPO = path.resolve(__dirname, '..', '..'); const U = 'http://localhost:8765/';
(async () => {
  const b = await chromium.launch(); const probs = []; const add = (f, m) => probs.push(f + ': ' + m);
  // 시작 화면에서 카드·모드 목록
  const c0 = await b.newContext({ viewport: { width: 360, height: 800 } }); const p0 = await c0.newPage();
  await p0.goto(U + 'index.html'); await p0.waitForTimeout(500);
  const info = await p0.evaluate(() => ({ cards: GAMES.map(g => g[0]), modes: (window.MODES || []).flat().map(x => x[0]) }));
  await c0.close();
  const modes = info.modes.length ? info.modes : JSON.parse(fs.readFileSync(REPO + '/home.js', 'utf8').match(/var MODES = (\[.*?\]);\/\*\/MODES/)[1]).flat().map(x => x[0]);
  const all = fs.readdirSync(REPO).filter(f => f.endsWith('.html'));
  let files = process.argv.slice(2).length ? process.argv.slice(2) : all;
  const cards = new Set(info.cards), mset = new Set(modes);
  for (const f of cards) if (!fs.existsSync(REPO + '/' + f)) add(f, '시작 화면 카드 파일 없음');
  for (const f of mset) if (!fs.existsSync(REPO + '/' + f)) add(f, '모드 파일 없음');
  const ext = new Map(); let n = 0;
  for (const f of files) {
    for (const scheme of ['light', 'dark']) {
      const c = await b.newContext({ viewport: { width: 360, height: 800 }, colorScheme: scheme, serviceWorkers: 'block' });
      const p = await c.newPage(); const errs = [];
      await c.route(u => !u.href.startsWith(U) && !/^(data|blob|about):/.test(u.href), r => { const h = new URL(r.request().url()).host; if (!ext.has(f)) ext.set(f, new Set()); ext.get(f).add(h); r.abort(); });
      p.on('pageerror', e => errs.push('pageerror ' + e.message.slice(0, 120)));
      p.on('console', m => { if (m.type() === 'error') { const l = (m.location() || {}).url || ''; if (!l.startsWith(U) && l) return; if (/net::ERR_FAILED|Failed to load resource/.test(m.text())) return; errs.push('console ' + m.text().slice(0, 120)); } });
      p.on('dialog', d => d.dismiss().catch(() => {}));
      try { await p.goto(U + f, { waitUntil: 'load', timeout: 20000 }); } catch (e) { errs.push('열기 실패 ' + e.message.slice(0, 80)); }
      await p.waitForTimeout(scheme === 'light' ? 700 : 300);
      const r = await p.evaluate(() => {
        const W = innerWidth, o = {};
        o.ovf = document.documentElement.scrollWidth > W + 1 ? document.documentElement.scrollWidth : 0;
        o.top = ['fg-home', 'fg-who', 'fg-gpt', 'fg-fbbtn'].map(id => { const e = document.getElementById(id); if (!e || !e.offsetParent) return null; const q = e.getBoundingClientRect(); return q.right > W + 1 || q.left < -1 ? id + '(' + Math.round(q.left) + '~' + Math.round(q.right) + ')' : null; }).filter(Boolean);
        const m = document.getElementById('fg-modes'); o.modes = m ? [...m.querySelectorAll('a[href]')].map(a => a.getAttribute('href')) : [];
        o.has = { home: !!document.getElementById('fg-home'), fb: !!document.getElementById('fg-fbbtn') };
        return o;
      }).catch(e => ({ err: e.message }));
      if (r.err) errs.push('검사 실패 ' + r.err.slice(0, 80));
      else {
        if (r.ovf) add(f, scheme + ' 가로 넘침 ' + r.ovf + 'px');
        if (r.top.length) add(f, scheme + ' 위쪽 줄 화면 밖: ' + r.top.join(','));
        for (const h of r.modes) { const fn = h.split(/[?#]/)[0]; if (fn && !fs.existsSync(REPO + '/' + fn)) add(f, '모드 링크 파일 없음 ' + h); }
        if (scheme === 'light' && mset.has(f) && !r.modes.length) add(f, '🔀 모드 줄이 없음');
      }
      if (scheme === 'light') for (const e of [...new Set(errs)]) add(f, e);
      await c.close();
    }
    if (++n % 40 === 0) console.log('...', n, '/', files.length);
  }
  for (const [f, hs] of ext) add(f, '열 때 바깥 요청: ' + [...hs].join(','));
  console.log('검사 파일', files.length, '(카드', cards.size, '· 모드 파일', mset.size, ') 라이트·다크 360px');
  console.log(probs.length ? '문제 ' + probs.length + '건\n' + probs.join('\n') : '문제 없음');
  await b.close();
})();
