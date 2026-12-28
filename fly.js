// Flight. He keeps the height he is at, even a hand's breadth above the grass. The stick moves him over the ground, two buttons take him up and down, and the eye stays level.
import * as T from 'three';
const V = (x = 0, y = 0, z = 0) => new T.Vector3(x, y, z), clamp = (v, a, b) => v < a ? a : v > b ? b : v, R = Math.random, rnd = (a, b) => a + R() * (b - a);
export const TOP = 70; // how high above the ground the air still carries him
export const makeFly = E => {
  const { fx, sfx } = E, a = V(), b = V();
  const s = { on: false, S: 0, d: V(0, 0, 1), h: V(), vy: 0, roll: 0, rr: 0, path: 0, cam: 0, boost: 0, spin: 0, tired: false, t: 0, lift: 0, keep: 2, sank: false };
  s.start = (f, burst, col) => { s.on = true; s.t = 0; s.vy = Math.max(f.v.y, burst ? 8 : 5); s.lift = .28; s.h.set(f.v.x, 0, f.v.z); s.S = s.h.length(); if (s.S > .5) s.d.copy(s.h).normalize(); else s.d.copy(f.dir).setY(0).normalize(); s.roll = s.rr = s.spin = s.boost = s.path = 0; s.keep = 2; s.sank = false;
    b.copy(f.p); b.y += .1; fx.ring(b, col, 3.4, null, .45); fx.ring(b, '#ffffff', 2, null, .3); fx.dust(b, '#efe2c8', 9); sfx.jump(); sfx.rush(.6); };
  s.stop = () => { s.on = false; s.boost = 0; s.spin = 0; };
  s.barrel = side => { s.spin = side || 1; s.rr = 0; };
  // in: m stick length, x z where it points on the ground, up / down / fast held, stam, top = gifts and forms, thrift
  s.step = (f, dt, i, ground) => { s.t += dt; const fast = i.fast && i.stam > 0, go = i.m > .08, high = f.p.y - Math.max(0, ground(f.p.x, f.p.z));
    // over the ground: he answers the stick at once, and stops when it is let go
    const top = (fast ? 32 : 4 + 13 * i.m) * i.top, tx = go ? i.x * top : fast ? s.d.x * top * .8 : 0, tz = go ? i.z * top : fast ? s.d.z * top * .8 : 0, k = 1 - Math.exp(-dt * (go || fast ? s.S > top + 2 ? 2.6 : 5.2 : 3.6)), hx = s.d.x, hz = s.d.z; s.h.x += (tx - s.h.x) * k; s.h.z += (tz - s.h.z) * k; s.S = Math.hypot(s.h.x, s.h.z); if (s.S > .6) s.d.set(s.h.x / s.S, 0, s.h.z / s.S);
    if (fast && !s.boost) { fx.ring(E.mid(f, a), i.col, 5.5, s.d, .42); fx.ring(a, '#ffffff', 3.2, s.d, .28); E.punch(.3, i.col); E.buzz(22); sfx.dash(); sfx.boom(.22); } s.boost = fast ? s.boost + dt : 0;
    // height: only the two buttons change it, and rising ground lifts him over itself
    if (s.lift > 0) s.lift -= dt; let vt = i.up || s.lift > 0 ? 9.5 : i.down ? -11 : 0; const room = clamp((TOP - high) / 8, 0, 1); if (vt === 0 && i.aim != null) vt = clamp((i.aim - f.p.y) * 1.6, -6, 6); if (vt > 0) vt *= room;
    const L = clamp(s.S * .55, 0, 16); let g = Math.max(0, ground(f.p.x, f.p.z)); for (const u of [.35, .7, 1]) g = Math.max(g, ground(f.p.x + s.d.x * L * u, f.p.z + s.d.z * L * u) - (u > .9 ? .8 : 0)); const low = f.p.y - g;
    // near the ground he stays as low as he brought himself; only land rising ahead lifts him, and just by what it rises
    if (i.up || s.lift > 0) { s.keep = clamp(low, s.keep, 2); s.sank = false; } else if (i.down) { s.keep = clamp(Math.min(low, high), .25, 2); s.sank = true; } if (!i.down && low < s.keep) vt = Math.max(vt, Math.min(16, (s.keep - low) * 6));
    // low and slow after coming down: his feet reach for the ground by themselves
    s.land = s.sank && !i.up && !go && !fast && high < .75 && s.S < 2.5 && i.aim == null; if (s.land) vt = -1.8;
    s.vy += (vt - s.vy) * (1 - Math.exp(-dt * (vt === 0 ? 9 : 7))); if (vt === 0 && Math.abs(s.vy) < .04) s.vy = 0; f.v.set(s.h.x, s.vy, s.h.z);
    // the body leans, the eye does not
    let turn = Math.atan2(s.d.x * hz - s.d.z * hx, s.d.x * hx + s.d.z * hz) / Math.max(dt, 1e-4); if (s.S < 3) turn = 0; s.roll += (clamp(-turn * s.S * .012, -.5, .5) - s.roll) * (1 - Math.exp(-dt * 6)); s.path += (clamp(s.vy / 14, -.5, .5) * clamp(s.S / 10, 0, 1) - s.path) * (1 - Math.exp(-dt * 6)); s.cam = 0;
    let lz = s.roll; if (s.spin) { s.rr += dt / .42; lz += s.spin * 6.283 * (1 - (1 - Math.min(1, s.rr)) ** 2); if (s.rr >= 1) s.spin = 0; }
    const slow = s.S < 3.4, v = s.vy, clip = slow ? v > 3.4 ? 'ascend' : v < -3.4 ? 'sink' : 'hover' : !go && !fast && s.S > 6.5 ? 'airBrake' : s.S > 23 ? 'rush' : s.S > 11 ? 'cruise' : 'fly';
    const q = clamp((s.S - 13) / 24, 0, 1); if (q > 0) { sfx.rush(q); if (R() < dt * (8 + q * 34)) { E.mid(f, a); a.addScaledVector(s.d, rnd(3, 10)); a.x += rnd(-5.5, 5.5); a.y += rnd(-3.4, 4); a.z += rnd(-5.5, 5.5); fx.spark(a, b.copy(s.d).multiplyScalar(-s.S * .35), '#ffffff', .20 + q * .10, .08 + q * .08); } }
    if (R() < dt * (8 + q * 40)) { E.mid(f, a); a.addScaledVector(s.d, -.7); fx.spark(a, b.set(rnd(-1, 1), rnd(-1, .6), rnd(-1, 1)).addScaledVector(s.d, -2), i.col, .42, .34 + q * .5); }
    if (low < 5 && s.S > 12 && R() < dt * 26) { const wet = ground(f.p.x, f.p.z) <= -.2; b.set(f.p.x + rnd(-.6, .6), Math.max(g, 0) + .1, f.p.z + rnd(-.6, .6)); if (wet) for (let n = 0; n < 3; n++) fx.spark(b, a.set(rnd(-2.6, 2.6), rnd(2.5, 5.5), rnd(-2.6, 2.6)), '#dcfbff', .5, .34, -12); else fx.dust(b, '#ead9b4', 1); }
    return { use: (fast ? 6 : -4) * (fast ? i.thrift : 1), lx: -s.path * .9 + (slow ? clamp(s.S * .03, 0, .12) : 0), lz, clip, S: s.S }; };
  return s; };
