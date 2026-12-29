// Flight. He goes where the eye looks: look up and push, and he climbs; look down, and he dives; with the eye about level he keeps his height. Two buttons still lift and lower him on the spot. He carries his speed through a turn and leans into it, and the eye itself never rolls.
import * as T from 'three';
const V = (x = 0, y = 0, z = 0) => new T.Vector3(x, y, z), clamp = (v, a, b) => v < a ? a : v > b ? b : v, R = Math.random, rnd = (a, b) => a + R() * (b - a);
export const TOP = 70; // how high above the ground the air still carries him
export const makeFly = E => {
  const { fx, sfx } = E, a = V(), b = V();
  const s = { on: false, S: 0, d: V(0, 0, 1), h: V(), vy: 0, roll: 0, rr: 0, path: 0, cam: 0, boost: 0, spin: 0, tired: false, t: 0, lift: 0, keep: 2, sank: false };
  s.start = (f, burst, col) => { s.on = true; s.t = 0; s.vy = Math.max(f.v.y, burst ? 8 : 5); s.lift = .28; s.h.set(f.v.x, 0, f.v.z); s.S = s.h.length(); if (s.S > .5) s.d.copy(s.h).normalize(); else s.d.copy(f.dir).setY(0).normalize(); s.roll = s.rr = s.spin = s.boost = s.path = 0; s.ct = 9; s.clip = null; s.idle = 0; s.keep = 2; s.sank = false;
    b.copy(f.p); b.y += .1; fx.ring(b, col, 3.4, null, .45); fx.ring(b, '#ffffff', 2, null, .3); fx.dust(b, '#efe2c8', 9); sfx.jump(); sfx.rush(.6); };
  s.stop = () => { s.on = false; s.boost = 0; s.spin = 0; };
  // something solid in the way: he slips along its side with most of his speed instead of standing against it in the air
  s.graze = (nx, nz) => { const n = Math.hypot(nx, nz); if (n < .004) return; nx /= n; nz /= n; const into = s.d.x * nx + s.d.z * nz; if (into > -.05) return; let x = s.d.x - nx * into, z = s.d.z - nz * into; const l = Math.hypot(x, z); if (l < .3) { const k = (s.d.x * nz - s.d.z * nx) >= 0 ? 1 : -1; x = nz * k; z = -nx * k; } else { x /= l; z /= l; } s.d.set(x, 0, z); s.h.set(x * s.S * .97, 0, z * s.S * .97); };
  s.barrel = side => { s.spin = side || 1; s.rr = 0; };
  // in: m stick length, x z where it points on the ground, up / down / fast held, stam, top = gifts and forms, thrift
  s.step = (f, dt, i, ground) => { s.t += dt; const fast = i.fast && i.stam > 0, go = i.m > .08, high = f.p.y - Math.max(0, ground(f.p.x, f.p.z));
    // over the ground: he answers the stick at once, and stops when it is let go
    const top = (fast ? 36 : 4 + 14 * i.m) * i.top, hx = s.d.x, hz = s.d.z; let diff = go ? Math.atan2(s.d.z * i.x - s.d.x * i.z, s.d.x * i.x + s.d.z * i.z) : 0;
    if (s.S > 7 && go) { // at speed he draws a curve, wider the faster he is; a hard turn costs him some of it, and a turn right round is a brake first
      const q = clamp((s.S - 7) / 28, 0, 1), an = clamp(diff, -1, 1) * Math.min(1, dt * (7.5 - q * 3.6)) * 1.25, c = Math.cos(an), n = Math.sin(an), x = s.d.x * c + s.d.z * n, z = s.d.z * c - s.d.x * n, w = Math.hypot(x, z); s.d.set(x / w, 0, z / w); const want = top * (Math.abs(diff) > 2 ? 0 : clamp(1.12 - Math.abs(diff) * .32, .45, 1)); s.S += (want - s.S) * (1 - Math.exp(-dt * (want < s.S ? Math.abs(diff) > 2 ? 5.5 : 2.2 : fast ? 3.2 : 2.7))); s.h.set(s.d.x * s.S, 0, s.d.z * s.S); }
    else { const tx = go ? i.x * top : 0, tz = go ? i.z * top : 0, k = 1 - Math.exp(-dt * (go ? 3.6 : 2.6)); s.h.x += (tx - s.h.x) * k; s.h.z += (tz - s.h.z) * k; s.S = Math.hypot(s.h.x, s.h.z); if (s.S > .6 && (go || s.S > 2)) s.d.set(s.h.x / s.S, 0, s.h.z / s.S); }
    if (fast && !s.boost) { fx.ring(E.mid(f, a), i.col, 5.5, s.d, .42); fx.ring(a, '#ffffff', 3.2, s.d, .28); E.punch(.3, i.col); E.buzz(22); sfx.dash(); sfx.boom(.22); } if (fast && !s.boost && go) { s.S = Math.max(s.S, 21); s.h.copy(s.d).multiplyScalar(s.S); } s.boost = fast ? s.boost + dt : 0;
    // height: only the two buttons change it, and rising ground lifts him over itself
    if (s.lift > 0) s.lift -= dt; let vt = i.up || s.lift > 0 ? 9.5 : i.down ? -11 : 0; const room = clamp((TOP - high) / 8, 0, 1), face = go ? clamp((i.fw - .15) / .6, 0, 1) : 0, rise = i.look ? clamp((.05 - i.pitch) / .33, 0, 1) * face : 0, sink = i.look ? clamp((i.pitch - .44) / .55, 0, 1) * face : 0; if (vt === 0) vt = (rise * .8 - sink * .95) * s.S; if (vt === 0 && i.aim != null) vt = clamp((i.aim - f.p.y) * 1.6, -6, 6); if (vt > 0) vt *= room; const dvg = vt < 0 && !i.down;
    const L = clamp(s.S * .55, 0, 16); let g = Math.max(0, ground(f.p.x, f.p.z)); for (const u of [.35, .7, 1]) g = Math.max(g, ground(f.p.x + s.d.x * L * u, f.p.z + s.d.z * L * u) - (u > .9 ? .8 : 0)); const low = f.p.y - g; if (dvg) vt = Math.max(vt, -Math.max(0, low - 1.1) * 2.6); // the dive levels out by itself over the grass
    // near the ground he stays as low as he brought himself; only land rising ahead lifts him, and just by what it rises
    if (i.up || s.lift > 0) { s.keep = clamp(low, s.keep, 2); s.sank = false; } else if (sink > 0) { s.keep = Math.min(s.keep, clamp(low, 1, 2)); s.sank = true; } else if (rise > 0) { s.keep = clamp(low, s.keep, 2); s.sank = false; } else if (i.down) { s.keep = clamp(Math.min(low, high), .25, 2); s.sank = true; } if (!i.down && low < s.keep) vt = Math.max(vt, Math.min(16, (s.keep - low) * 6));
    // low and slow after coming down: his feet reach for the ground by themselves
    s.land = s.sank && !i.up && !go && !fast && high < 1.5 && s.S < 2.5 && i.aim == null; if (s.land) vt = -1.8;
    s.vy += (vt - s.vy) * (1 - Math.exp(-dt * (vt === 0 ? 7 : 4.2))); if (vt === 0 && Math.abs(s.vy) < .04) s.vy = 0; f.v.set(s.h.x, s.vy, s.h.z);
    // the body leans, the eye does not
    let turn = Math.atan2(s.d.x * hz - s.d.z * hx, s.d.x * hx + s.d.z * hz) / Math.max(dt, 1e-4); if (s.S < 3) turn = 0; s.roll += (clamp(-turn * s.S * .016, -.95, .95) - s.roll) * (1 - Math.exp(-dt * 5)); s.path += (clamp(Math.atan2(s.vy, Math.max(s.S, 6)), -.9, .8) * clamp(s.S / 8, 0, 1) - s.path) * (1 - Math.exp(-dt * 6)); s.cam = 0;
    let lz = s.roll; if (s.spin) { s.rr += dt / .42; lz += s.spin * 6.283 * (1 - (1 - Math.min(1, s.rr)) ** 2); if (s.rr >= 1) s.spin = 0; }
    const slow = s.S < 3.4, v = s.vy, w9 = slow ? v > 3.4 ? 'ascend' : v < -3.4 ? 'sink' : 'hover' : !go && !fast && s.S > 6.5 ? 'airBrake' : s.S > (s.clip === 'rush' ? 21 : 25) ? 'rush' : s.S > (s.clip === 'cruise' || s.clip === 'rush' ? 9.5 : 12) ? 'cruise' : 'fly'; s.ct += dt; if (w9 !== s.clip && (s.ct > .2 || !s.clip)) { s.clip = w9; s.ct = 0; } const clip = s.clip;
    const q = clamp((s.S - 13) / 24, 0, 1); if (q > 0) { sfx.rush(q); if (R() < dt * (8 + q * 34)) { E.mid(f, a); a.addScaledVector(s.d, rnd(3, 10)); a.x += rnd(-5.5, 5.5); a.y += rnd(-3.4, 4); a.z += rnd(-5.5, 5.5); fx.spark(a, b.copy(s.d).multiplyScalar(-s.S * .35), '#ffffff', .20 + q * .10, .08 + q * .08); } }
    if (R() < dt * (8 + q * 40)) { E.mid(f, a); a.addScaledVector(s.d, -.7); fx.spark(a, b.set(rnd(-1, 1), rnd(-1, .6), rnd(-1, 1)).addScaledVector(s.d, -2), i.col, .42, .34 + q * .5); }
    if (low < 5 && s.S > 12 && R() < dt * 26) { const wet = ground(f.p.x, f.p.z) <= -.2; b.set(f.p.x + rnd(-.6, .6), Math.max(g, 0) + .1, f.p.z + rnd(-.6, .6)); if (wet) for (let n = 0; n < 3; n++) fx.spark(b, a.set(rnd(-2.6, 2.6), rnd(2.5, 5.5), rnd(-2.6, 2.6)), '#dcfbff', .5, .34, -12); else fx.dust(b, '#ead9b4', 1); }
    return { use: (fast ? 6 : -4) * (fast ? i.thrift : 1), lx: -s.path * 1.0 + (slow ? clamp(s.S * .03, 0, .12) : 0), lz, clip, S: s.S }; };
  return s; };
