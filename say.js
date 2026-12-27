// Spoken lines: the narrator and every character. The clips lie in packs, in the order of the tale; snd/say.json tells where each one is.
import { bus, duck, startAudio } from './sound.js';
const canon = w => { w = w.startsWith('f_') ? w.slice(2) : w; return w === 'shihab' ? 'me' : w; }, enc = new TextEncoder();
const key = (w, s) => { let h = 0x811c9dc5; for (const b of enc.encode(canon(w) + '|' + s)) h = Math.imul(h ^ b, 0x01000193) >>> 0; return h.toString(36); };
let IX = {}, on = 1, tok = 0, cur = null; const packs = new Map(), wait = {}, clips = new Map();
const ready = fetch('./snd/say.json').then(r => r.ok ? r.json() : {}).then(j => { IX = j; }).catch(() => { });
// three packs stay in memory; the files are small and lie on the phone itself
const pack = n => { if (packs.has(n)) { const b = packs.get(n); packs.delete(n); packs.set(n, b); return Promise.resolve(b); } return wait[n] || (wait[n] = fetch(`./snd/say${String(n).padStart(2, '0')}.bin`).then(r => { if (!r.ok) throw 0; return r.arrayBuffer(); }).then(b => { delete wait[n]; packs.set(n, b); while (packs.size > 3) packs.delete(packs.keys().next().value); return b; }).catch(e => { delete wait[n]; throw e; })); };
const clip = async k => { if (clips.has(k)) return clips.get(k); const [n, o, l] = IX[k], b = await pack(n), { A } = bus(), q = await A.decodeAudioData(b.slice(o, o + l)); clips.set(k, q); while (clips.size > 8) clips.delete(clips.keys().next().value); return q; };
const live = () => { const q = bus(); return on && q && !q.mute; };
export const speech = {
  ready, on(v) { on = v ? 1 : 0; if (!on) this.stop(); },
  // how long a line takes to say; nothing when it will not be heard
  dur(w, s) { const q = live() && IX[key(w, s)]; return q ? q[3] : 0; },
  play(w, s, v = 1) { this.stop(); if (typeof s !== 'string') return 0; const k = key(w, s), q = IX[k]; if (!q || !live()) return 0; startAudio(); const me = ++tok; clip(k).then(b => { if (me !== tok) return; const { A, out } = bus(); if (A.state !== 'running') return; const n = A.createBufferSource(), g = A.createGain(); n.buffer = b; g.gain.value = v; n.connect(g).connect(out); n.start(); cur = { n, g }; duck(.34, Math.max(.3, b.duration - .3)); n.onended = () => { g.disconnect(); if (cur && cur.n === n) cur = null; }; }).catch(() => { }); return q[3]; },
  stop() { tok++; const c = cur, q = bus(); cur = null; if (c && q) { const t = q.A.currentTime; c.g.gain.setTargetAtTime(0, t, .025); try { c.n.stop(t + .12); } catch (e) { } duck(1, .01); } },
  // made ready before it is needed
  prime(l) { if (!live()) return Promise.resolve(); return Promise.all(l.slice(0, 4).map(([w, s]) => { const k = typeof s === 'string' && key(w, s); return k && IX[k] ? clip(k).catch(() => { }) : 0; })); },
  get talking() { return !!cur; }, has: (w, s) => !!IX[key(w, s)], key,
};
