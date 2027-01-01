// The hands: what the two thumbs find on the glass, always in the same places.
// The left thumb has the stick alone. Round the blow lie three arcs: moves; charge, wake, run, eat; and the skills, outermost.
// Away from danger the guard, the final blow and the skills are away; they come with the fight and stay until it is over.
const SK = ['beam', 's1', 's2', 's3'];
export const makeHand = ({ $, act, world, mode, strip, stripOn, list, hero, take, say, drag, rot, charge, buzz, ui, menu }) => {
  const B = $('btns'), C = $('cor'), K = $('wak'), lit = k => { const e = $(k); return !e.hidden && !e.classList.contains('off') && !(+e.dataset.r > 0); };
  let on = false, off = -1e9, war = 0, want = null, rise1 = null, key = '';
  // a skill asked for in the middle of a blow is remembered for a moment, so that no touch is lost
  B.addEventListener('pointerdown', e => { const b = e.target.closest && e.target.closest('button'), k = b && b.id; if (!k) return; war = 5; if (SK.includes(k)) want = lit(k) ? { k, t: .5, en: hero().en, st: hero().st } : null; }, true);
  const done = f => f.en < want.en - 3 || ['sk', 'beam', 'beamup', 'shot'].includes(f.st) && f.st !== want.st;
  // waking is deaf while he charges and for a moment after
  const wakeT = () => { const f = hero(), l = list(); if (!l || l.length < 2 || on || performance.now() - off < 120) return; ui(); const up = l.filter(q => q.i > f.form && q.ok); if (!f.form && l.length === 2) { if (up.length) rise1 = { i: up[0].i, t: .8 }; else say(`النواة ${Math.floor(f.core)}%. اشحن حتّى تبلغ ${l[1].need}% ثمّ اضغط «تحوّل»`); return; } strip(!stripOn()); };
  K.addEventListener('pointerdown', e => { e.preventDefault(); e.stopPropagation(); K.classList.add('on'); buzz(8); }); for (const u of ['pointerup', 'pointercancel', 'pointerleave']) K.addEventListener(u, () => { const w = K.classList.contains('on'); K.classList.remove('on'); if (w && u === 'pointerup') wakeT(); });
  // charging: nothing but charging, for as long as it is held
  { let id = null, px = 0, py = 0, far = 0; C.addEventListener('pointerdown', e => { e.preventDefault(); e.stopPropagation(); id = e.pointerId; px = e.clientX; py = e.clientY; far = 0; try { C.setPointerCapture(id); } catch (q) { } C.classList.add('on'); K.classList.add('nap'); on = true; strip(false); charge(true); });
    C.addEventListener('pointermove', e => { if (e.pointerId !== id || !world()) return; let dx = e.clientX - px, dy = e.clientY - py; px = e.clientX; py = e.clientY; if (rot()) [dx, dy] = [dy, -dx]; far += Math.hypot(dx, dy); if (far > 12) drag(dx, dy); });
    for (const u of ['pointerup', 'pointercancel', 'lostpointercapture']) C.addEventListener(u, e => { if (e.pointerId !== id) return; id = null; C.classList.remove('on'); K.classList.remove('nap'); on = false; off = performance.now(); charge(false); }); }
  $('mnB').addEventListener('click', () => { ui(); menu(); }); $('mini').addEventListener('click', () => $('mapB').click());
  const set = (e, c, v) => e.classList.toggle(c, !!v);
  return {
    close() { if (on) { on = false; off = performance.now(); C.classList.remove('on'); K.classList.remove('nap'); } want = rise1 = null; war = 0; }, wake(i) { rise1 = { i, t: .8 }; },
    // called with every frame that shows the buttons. calm: no foe near and feet on the ground; air: flying
    sync(dt, { calm, full, up, fight, air }) {
      const d = !world(), f = hero(), l = list(), wake = !!(l && l.length > 1 && f.maxForm), rise = wake && l.some(q => q.i > f.form && q.ok), kiOff = !d && $('ki').hidden; war = d || fight ? 5 : Math.max(0, war - dt); const quiet = !d && calm && war <= 0, all = SK.filter(k => !$(k).hidden);
      const k = [d, quiet, air, full, up, wake, rise, f.form, f.id, kiOff, all.join()].join('|');
      if (k !== key) { key = k; set(B, 'calm', quiet); set($('wh'), 'hot', !quiet); set(B, 'duel', d); set(B, 'air', air); set($('eat'), 'full', full); set($('mnB'), 'new', up); all.forEach((q, i) => { $(q).dataset.at = i + (4 - all.length >> 1); $(q).dataset.i = i; });
        C.hidden = kiOff && !wake; K.hidden = !wake; const t = f.form ? 'الهيئة' : 'تحوّل', kc = wake ? (f.d.forms[Math.min(f.maxForm, Math.max(1, f.form))] || f.d.forms[0]).c : '#ffb45c'; if ($('wakT').textContent !== t) $('wakT').textContent = t; set(K, 'rdy', rise && !f.form); set(K, 'in', f.form); K.style.setProperty('--k', kc); C.style.setProperty('--k', kc); B.style.setProperty('--fk', f.form ? kc : '#7fe9ff'); }
      const u = Math.round(wake ? f.core : f.en); if (C.dataset.u !== '' + u) { C.dataset.u = u; C.style.setProperty('--u', u); set(C, 'low', wake && f.form > 0 && u < 26); set(C, 'fu', u >= 100); }
      if (rise1 && ((rise1.t -= dt) < 0 || take(rise1.i))) rise1 = null;
      if (want) { want.t -= dt; if (want.t <= 0 || done(f)) want = null; else if (!['play', 'world'].includes(mode())) want = null; else act(want.k); }
    } };
};
