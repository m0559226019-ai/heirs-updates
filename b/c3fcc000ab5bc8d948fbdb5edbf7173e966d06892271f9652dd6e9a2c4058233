// The player's own order of buttons: every one can be moved, made larger or smaller, or put away.
// A place is kept as a share of the glass (its middle, from the right and from the bottom), so it holds on any screen.
// id: [middle from the right, middle from the bottom, width, name] inside the corner where the buttons live, before scaling
const DEF = { hit: [50, 50, 90, 'الضربة'], dodge: [167, 36, 54, 'المراوغة'], chg: [55, 168, 54, 'القفز'], grd: [157, 99, 54, 'الدرع'], ult: [116, 148, 58, 'القاضية'], cor: [233, 34, 50, 'الشحن'], wak: [229, 95, 50, 'التحوّل'], run: [204, 150, 50, 'الجري'], eat: [163, 195, 50, 'التمر'], k0: [296, 32, 48, 'المهارة 1'], k1: [293, 94, 48, 'المهارة 2'], k2: [275, 153, 48, 'المهارة 3'], k3: [242, 205, 48, 'المهارة 4'], use: [387, 34, 110, 'التحدّث'] };
const SEL = { hit: ['#btns #hit'], dodge: ['#btns #dodge'], chg: ['#btns #chg', '#btns #shot'], grd: ['#btns #grd'], ult: ['#btns #ult'], cor: ['#lft #cor'], wak: ['#lft #wak'], run: ['#lft #run', '.lift #dn'], eat: ['#lft #eat', '.lift #up'], k0: ['#btns .arc[data-i="0"]'], k1: ['#btns .arc[data-i="1"]'], k2: ['#btns .arc[data-i="2"]'], k3: ['#btns .arc[data-i="3"]'], use: ['#wh #use', '#wh.hot #use'] };
const SRC = { k0: 'beam', k1: 's1', k2: 's1', k3: 's1' }, STAY = ['hit', 'use'], lim = (v, a, b) => Math.max(a, Math.min(b, v)), IDS = Object.keys(DEF);
export const makeKeys = ({ $, cfg, keep, W, H, bs, toP, ui, buzz }) => {
  const sheet = document.createElement('style'); sheet.id = 'lyS'; document.head.append(sheet); $('lft').before($('wh')); // the buttons lie above the cards of the world, wherever he puts them
  const edge = () => { const v = parseFloat(getComputedStyle($('btns')).right); return v >= 12 && v < 90 ? v : 12; };
  const base = () => { const o = {}, k = bs(), e = edge(); for (const id of IDS) { const [r, b] = DEF[id]; o[id] = { x: (e + r * k) / W(), y: (10 + b * k) / H(), s: 1, h: 0 }; } return o; };
  const good = l => l && typeof l === 'object' && ['x', 'y', 's'].every(p => Number.isFinite(l[p]));
  const now = () => { const o = base(); if (cfg.ly) for (const id of IDS) if (good(cfg.ly[id])) Object.assign(o[id], cfg.ly[id]); for (const id of STAY) o[id].h = 0; return o; };
  const size = (id, q) => DEF[id][2] * bs() * q.s, tall = (id, q) => id === 'use' ? 48 * bs() * q.s : size(id, q);
  // nothing may leave the glass, however small the screen
  const fit = (id, q) => { const w = size(id, q) / 2 + 3, h = tall(id, q) / 2 + 3; q.x = lim(q.x, w / W(), 1 - w / W()); q.y = lim(q.y, h / H(), 1 - h / H()); return q; };
  const apply = () => {
    if (!cfg.ly) { if (sheet.textContent) sheet.textContent = ''; return; }
    const o = now(), k = bs(); let c = '';
    for (const id of IDS) { const q = fit(id, o[id]), w = DEF[id][2] * q.s, s = SEL[id].join(','); if (q.h) { c += `${s}{display:none!important}`; continue; }
      if (id === 'use') { c += `${s}{right:${(q.x * W() - w * k / 2).toFixed(1)}px!important;bottom:${(q.y * H() - 24 * k * q.s).toFixed(1)}px!important;font-size:${(17 * q.s).toFixed(1)}px;min-height:${(48 * k * q.s).toFixed(0)}px}`; continue; }
      const p = (id === 'hit' ? 46 : 27) * q.s;
      c += `${s}{right:calc((${(q.x * W() - 12).toFixed(1)}px - var(--sr))/${k} - ${(w / 2).toFixed(1)}px)!important;bottom:${((q.y * H() - 10) / k - w / 2).toFixed(1)}px!important;width:${w.toFixed(1)}px!important;height:${w.toFixed(1)}px!important}${SEL[id].map(z => z + ' svg').join(',')}{width:${p.toFixed(1)}px!important;height:${p.toFixed(1)}px!important}${SEL[id].map(z => z + ' span').join(',')}{font-size:${lim(9.5 * q.s, 7.5, 14).toFixed(1)}px}`; }
    sheet.textContent = c;
  };
  /* the page where they are ordered */
  const pg = $('ly'), box = $('lyB'), bar = $('lyT'); let o = null, sel = null, past = [], back = null; const el = {};
  const save = () => { cfg.ly = {}; for (const id of IDS) { const q = o[id]; cfg.ly[id] = { x: +q.x.toFixed(4), y: +q.y.toFixed(4), s: +q.s.toFixed(2), h: q.h ? 1 : 0 }; } keep(); };
  const mark = () => { past.push(cfg.ly ? JSON.stringify(cfg.ly) : ''); if (past.length > 40) past.shift(); };
  const paint = () => { const near = new Set(), vis = IDS.filter(id => id !== 'use' && !o[id].h); for (let i = 0; i < vis.length; i++) for (let j = 0; j < i; j++) { const a = vis[i], b = vis[j]; if (Math.hypot((o[a].x - o[b].x) * W(), (o[a].y - o[b].y) * H()) < (size(a, o[a]) + size(b, o[b])) / 2 + 1) near.add(a).add(b); }
    for (const id of IDS) { const q = o[id], e = el[id], w = size(id, q), h = tall(id, q); e.style.width = w + 'px'; e.style.height = h + 'px'; e.style.right = q.x * W() - w / 2 + 'px'; e.style.bottom = q.y * H() - h / 2 + 'px'; e.style.setProperty('--w', w + 'px'); e.className = `ky${id === 'hit' ? ' big' : id === 'use' ? ' pill' : id[0] === 'k' ? ' sk1' : ''}${q.h ? ' gone' : ''}${near.has(id) ? ' hot' : ''}${sel === id ? ' sel' : ''}`; e.setAttribute('aria-pressed', sel === id); }
    $('lyN').textContent = sel ? DEF[sel][3] : 'كلّ الأزرار'; const m = sel ? o[sel].s : IDS.reduce((s, id) => s + o[id].s, 0) / IDS.length; $('lyP').textContent = Math.round(m * 100) + '%'; const hd = $('lyH'); hd.hidden = !sel || STAY.includes(sel); hd.textContent = sel && o[sel].h ? 'إظهار' : 'إخفاء'; $('lyU').disabled = !past.length; $('lyM').textContent = near.size ? 'الأزرار الحمراء متلاصقة، أبعِدها كي لا تضغطها خطأً' : 'المس زرًّا لتختاره، ثمّ اسحبه إلى حيث تريد'; };
  const load = () => { o = now(); for (const id of IDS) fit(id, o[id]); }, step = d => { ui(); mark(); for (const id of sel ? [sel] : IDS) { const q = o[id]; q.s = lim(Math.round((q.s + d) * 100) / 100, .5, 1.8); fit(id, q); } save(); paint(); };
  for (const id of IDS) { const e = el[id] = document.createElement('button'), s = $(SRC[id] || id), g = s && s.querySelector('svg'), t = document.createElement('span'); t.textContent = id === 'use' ? 'تحدّث' : DEF[id][3].replace(/^ال/, ''); if (id[0] === 'k' && id !== 'k0') { const n = document.createElement('em'); n.textContent = +id[1] + 1; e.append(n); t.textContent = 'مهارة'; } else if (g && id !== 'use') e.append(g.cloneNode(true)); if (id === 'k0') t.textContent = 'مهارة 1'; e.append(t); e.setAttribute('aria-label', DEF[id][3]);
    let pid = null, sx = 0, sy = 0, x0 = 0, y0 = 0, mv = false;
    e.addEventListener('pointerdown', v => { v.preventDefault(); v.stopPropagation(); if (pid !== null) return; pid = v.pointerId; try { e.setPointerCapture(pid); } catch (z) { } [sx, sy] = toP(v); x0 = o[id].x; y0 = o[id].y; mv = false; if (sel !== id) { sel = id; ui(); buzz(8); } paint(); });
    e.addEventListener('pointermove', v => { if (v.pointerId !== pid) return; const [x, y] = toP(v); if (!mv && Math.hypot(x - sx, y - sy) < 5) return; if (!mv) { mv = true; mark(); bar.classList.add('dim'); } o[id].x = x0 - (x - sx) / W(); o[id].y = y0 - (y - sy) / H(); fit(id, o[id]); paint(); });
    for (const u of ['pointerup', 'pointercancel', 'lostpointercapture']) e.addEventListener(u, v => { if (v.pointerId !== pid) return; pid = null; bar.classList.remove('dim'); if (!mv) return; mv = false;
      // never left under the bar of this page, or it could not be taken again
      const q = o[id], r = size(id, q) / 2, rr = tall(id, q) / 2, cx = W() - q.x * W(), cy = H() - q.y * H(), bw = bar.offsetLeft + bar.offsetWidth, bh = bar.offsetTop + bar.offsetHeight; if (cx < bw + r && cy - rr < bh) { q.y = 1 - (bh + rr + 4) / H(); fit(id, q); } save(); paint(); });
    box.append(e); }
  pg.addEventListener('pointerdown', e => { if (e.target === pg || e.target === box) { sel = null; paint(); } });
  $('lyD').onclick = () => step(-.1); $('lyA').onclick = () => step(.1); $('lyH').onclick = () => { if (!sel || STAY.includes(sel)) return; ui(); mark(); o[sel].h = o[sel].h ? 0 : 1; save(); paint(); };
  $('lyR').onclick = () => { ui(); mark(); cfg.ly = null; sel = null; keep(); load(); paint(); }; $('lyU').onclick = () => { if (!past.length) return; ui(); const p = past.pop(); cfg.ly = p ? JSON.parse(p) : null; keep(); load(); paint(); };
  const close = () => { document.body.classList.remove('lay'); const b = back; back = null; b && b(); }; $('lyX').onclick = () => { ui(); close(); };
  addEventListener('resize', () => { if (!pg.hidden) requestAnimationFrame(() => { load(); paint(); }); });
  return { apply, close, open: b => { back = b; past = []; sel = null; document.body.classList.add('lay'); load(); paint(); } };
};
