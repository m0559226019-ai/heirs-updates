// The hand: what the thumb finds on the glass. Few buttons, each doing the work of several.
// «مهارات» gathers every skill in a fan: tap to open it, or press, slide to a skill and let go. «شحن» fills the core while held, and one touch wakes the body.
const SK = ['shot', 'beam', 's1', 's2', 's3'], SLOT = [[268, 52], [257, 121], [222, 181], [168, 225]], USE = { 2: [1, 2], 3: [1, 2, 3], 4: [0, 1, 2, 3] }; // where the open skills lie: outside the other buttons, so nothing is covered
export const makeHand = ({ $, cfg, act, btn, world, mode, strip, stripOn, list, hero, take, say, drag, rot, charge, buzz, ui }) => {
  const B = $('btns'), S = $('skl'), C = $('cor'), M = $('wt'), few = () => !!cfg.fw;
  let fan = false, fanT = 0, war = 0, kept = false, L = [], key = '', hot = null, want = null, menu = 0;
  const open = v => { v = v && L.length > 1; if (v === fan) return; fan = v; fanT = 5; B.classList.toggle('fan', v); document.body.classList.toggle('fanned', v); if (!v) heat(null); }, heat = k => { if (k === hot) return; if (hot) $(hot).classList.remove('hot'); hot = k; if (k) { $(k).classList.add('hot'); buzz(8); } };
  const lit = k => { const e = $(k); return !e.classList.contains('off') && !(+e.dataset.r > 0); };
  // a skill asked for in the middle of a blow is remembered for a moment, so that no touch is lost
  let rise1 = null; const pick = k => { const f = hero(); want = lit(k) ? { k, t: .5, en: f.en, st: f.st } : null; act(k); fanT = 5; }, done = f => f.en < want.en - 3 || ['sk', 'beam', 'beamup', 'shot'].includes(f.st) && f.st !== want.st;
  B.addEventListener('pointerdown', e => { const b = e.target.closest && e.target.closest('button'), k = b && b.id; if (!few() || !SK.includes(k)) return; if (lit(k)) want = { k, t: .5, en: hero().en, st: hero().st }; fanT = 5; }, true);
  const near = e => { let b = null, bd = 1e9; for (const k of L) { const r = $(k).getBoundingClientRect(), d = Math.hypot(e.clientX - r.x - r.width / 2, e.clientY - r.y - r.height / 2); if (d < bd) { bd = d; b = k; if (d < r.width * .2) break; } } return b && bd < $(b).getBoundingClientRect().width * .82 ? b : null; };
  { let id = null, was = false, far = 0, x0 = 0, y0 = 0; S.addEventListener('pointerdown', e => { e.preventDefault(); e.stopPropagation(); id = e.pointerId; try { S.setPointerCapture(id); } catch (q) { } was = fan; far = 0; x0 = e.clientX; y0 = e.clientY; S.classList.add('on'); strip(false); open(true); fanT = 5; ui(); });
    S.addEventListener('pointermove', e => { if (e.pointerId !== id) return; far = Math.max(far, Math.hypot(e.clientX - x0, e.clientY - y0)); fanT = 5; if (far > 22) heat(near(e)); });
    for (const u of ['pointerup', 'pointercancel']) S.addEventListener(u, e => { if (e.pointerId !== id) return; id = null; S.classList.remove('on'); const k = hot; heat(null); if (u === 'pointercancel') return was || open(false); if (k) { pick(k); if (!was) open(false); return; } if (far > 22 || was) open(false); kept = fan; }); }
  // the core
  const tapC = () => { const f = hero(), l = list(); if (!l || l.length < 2) return say('اضغط مطوّلًا لتشحن'); const up = l.filter(q => q.i > f.form && q.ok); if (!f.form && l.length === 2) { if (up.length) rise1 = { i: up[0].i, t: .8 }; else say(`النواة ${Math.floor(f.core)}%. اضغط مطوّلًا حتّى تبلغ ${l[1].need}% ثمّ المس لتتحوّل`); return; } strip(!stripOn()); };
  { let id = null, tm = 0, on = false, px = 0, py = 0, far = 0; C.addEventListener('pointerdown', e => { e.preventDefault(); e.stopPropagation(); id = e.pointerId; px = e.clientX; py = e.clientY; far = 0; try { C.setPointerCapture(id); } catch (q) { } C.classList.add('on'); clearTimeout(tm); tm = setTimeout(() => { if (id === null) return; on = true; strip(false); charge(true); }, 170); });
    C.addEventListener('pointermove', e => { if (e.pointerId !== id || !world()) return; let dx = e.clientX - px, dy = e.clientY - py; px = e.clientX; py = e.clientY; if (rot()) [dx, dy] = [dy, -dx]; far += Math.hypot(dx, dy); if (far > 12) drag(dx, dy); });
    for (const u of ['pointerup', 'pointercancel', 'lostpointercapture']) C.addEventListener(u, e => { if (e.pointerId !== id) return; id = null; clearTimeout(tm); C.classList.remove('on'); if (on) { on = false; charge(false); } else if (u === 'pointerup') tapC(); }); }
  // the four top buttons wait behind one
  const menuTo = v => { menu = v ? 6 : 0; M.classList.toggle('open', !!v); };
  $('mnB').addEventListener('click', () => { ui(); menuTo(!menu); }); for (const k of ['mapB', 'logB', 'bagB', 'setB']) $(k).addEventListener('click', () => menuTo(0)); $('mini').addEventListener('click', () => $('mapB').click());
  return {
    get fan() { return fan; }, close() { open(false); menuTo(0); want = rise1 = null; }, open, wake(i) { rise1 = { i, t: .8 }; },
    // called with every frame that shows the buttons. calm: no foe near and feet on the ground
    sync(dt, { calm, full, up, fight }) {
      const w = few(), d = !world(), cl = document.body.classList; if (!!cl.contains('few') !== w) { cl.toggle('few', w); if (!w) { open(false); menuTo(0); } } if (!w) return;
      let all = SK.filter(k => !(d && k === 'shot') && !$(k).hidden); if (all.length > 4) all = all.slice(-4); const f = hero(), l = list(), wake = !!(l && l.length > 1 && f.maxForm), rise = wake && l.some(q => q.i > f.form && q.ok), kiOff = !d && $('ki').hidden, n = all.filter(lit).length;
      const k = [d, all.join(), calm, full, up, wake, rise, f.form, f.id, kiOff, n, fan].join('|');
      if (k !== key) { key = k; L = all; if (all.length < 2 && fan) open(false); B.classList.toggle('calm', !!calm); B.classList.toggle('duel', d); $('eat').classList.toggle('full', !!full); $('mnB').classList.toggle('new', !!up);
        const at = USE[all.length] || []; for (const q of SK) { const e = $(q), i = all.indexOf(q); e.classList.toggle('sf', i >= 0 && all.length > 1); e.classList.toggle('solo', i >= 0 && all.length === 1); e.classList.toggle('spare', i < 0); if (i < 0 || all.length < 2) continue; const [x, y] = SLOT[at[i]]; e.style.setProperty('--fx', x - 28 + 'px'); e.style.setProperty('--fy', y - 28 + 'px'); }
        S.hidden = all.length < 2; S.classList.toggle('off', !n); $('skD').innerHTML = all.map((_, i) => `<b${i < n ? ' class="y"' : ''}></b>`).join('');
        C.hidden = kiOff && !wake; const t = !wake ? 'شحن' : f.form ? 'الهيئة' : rise ? 'تحوَّل' : 'شحن'; if ($('corT').textContent !== t) $('corT').textContent = t; C.classList.toggle('rdy', rise && !f.form); C.classList.toggle('in', !!f.form); C.style.setProperty('--k', wake ? (f.d.forms[Math.min(f.maxForm, Math.max(1, f.form))] || f.d.forms[0]).c : '#ffb45c'); }
      const u = Math.round(wake ? f.core : f.en); if (C.dataset.u !== '' + u) { C.dataset.u = u; C.style.setProperty('--u', u); C.classList.toggle('low', wake && f.form > 0 && u < 26); }
      // in a fight the skills stay open until he closes them; a few quiet seconds later they fold by themselves, and the next fight finds them as he left them
      { const w0 = war > 0; war = d || fight ? 5 : Math.max(0, war - dt); if (war > 0 && !w0 && kept) open(true); if (w0 && war <= 0) fanT = .5; }
      if (fan && war <= 0 && (fanT -= dt) < 0) open(false); if (menu && (menu -= dt) <= 0) menuTo(0);
      if (rise1 && ((rise1.t -= dt) < 0 || take(rise1.i))) rise1 = null;
      if (want) { want.t -= dt; if (want.t <= 0 || done(f)) want = null; else if (!['play', 'world'].includes(mode())) want = null; else act(want.k); }
    } };
};
