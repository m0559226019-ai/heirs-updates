// Flight. A body with weight: it leans into turns, trades height for speed, and needs room to stop.
import * as T from 'three';
const V = (x = 0, y = 0, z = 0) => new T.Vector3(x, y, z), clamp = (v, a, b) => v < a ? a : v > b ? b : v, R = Math.random, rnd = (a, b) => a + R() * (b - a);
export const TOP = 58; // how high above the ground the air still carries him
export const makeFly = E => {
  const { fx, sfx } = E, want = V(), a = V(), b = V(), ax = V();
  const s = { on: false, S: 0, d: V(0, 0, 1), vy: 0, roll: 0, rr: 0, path: 0, cam: 0, boost: 0, was: 0, spin: 0, tired: false, t: 0, hum: 0 };
  s.start = (f, burst, col) => { s.on = true; s.t = 0; s.tired = false; s.vy = Math.max(f.v.y, burst ? 7.5 : 2); const h = Math.hypot(f.v.x, f.v.z); s.S = Math.max(h, 3); if (h > .5) s.d.set(f.v.x / h, 0, f.v.z / h); else s.d.copy(f.dir).setY(0).normalize(); s.roll = s.rr = s.spin = s.boost = 0;
    b.copy(f.p); b.y += .1; fx.ring(b, col, 3.4, null, .45); fx.ring(b, '#ffffff', 2, null, .3); fx.dust(b, '#efe2c8', 9); sfx.jump(); sfx.rush(.6); };
  s.stop = () => { s.on = false; s.boost = 0; s.spin = 0; };
  s.barrel = side => { s.spin = side || 1; s.rr = 0; };
  // in: m stick length, x z where it points on the ground, fw how much of it is forward, pitch of the camera, up / down / fast held, stam, k = {top, thrift} from gifts and forms
  s.step = (f, dt, i, ground) => { s.t += dt; const lim = s.tired, fast = i.fast && !lim && i.stam > 0; let T0 = 0, use = .7;
    const high = f.p.y - Math.max(0, ground(f.p.x, f.p.z)), ceil = clamp((TOP - high) / 12, 0, 1);
    if (i.m > .08) { // the stick steers where the eye looks: forward climbs when you look up and falls when you look down
      const el = clamp((.17 - i.pitch) * 1.5, -1.05, .95) * clamp(i.fw, 0, 1); want.set(i.x, 0, i.z).normalize().multiplyScalar(Math.cos(el)); want.y = Math.sin(el); if (i.up) want.y += .75; if (i.down) want.y -= .9; if (lim) want.y = Math.min(want.y, -.16); if (want.y > 0) want.y *= ceil; want.normalize(); T0 = (fast ? 33 : 8 + 9.5 * i.m) * i.top * (lim ? .7 : 1); use = fast ? 7.5 : 1.7; }
    else if (fast) { want.copy(s.d); if (want.y > 0) want.y *= ceil; if (i.down) want.y -= .5; if (i.up) want.y += .5; want.normalize(); T0 = 26 * i.top; use = 7; } else want.copy(s.d);
    if (fast && !s.boost) { fx.ring(E.mid(f, a), i.col, 5.5, s.d, .42); fx.ring(a, '#ffffff', 3.2, s.d, .28); E.punch(.45, i.col); E.buzz(22); sfx.dash(); sfx.boom(.22); s.S = Math.max(s.S, 15); } s.boost = fast ? s.boost + dt : 0;
    // turning: the faster he goes the wider the curve
    const an = Math.acos(clamp(want.dot(s.d), -1, 1)), w = 4.6 - Math.min(1, s.S / 36) * 2.9; let turn = 0; if (i.m > .08 || fast) { const back = an > 2.1 && s.S > 5; if (back) { s.S *= Math.exp(-dt * 3); T0 = Math.min(T0, 6); } if (an > .001) { turn = Math.min(an, (back ? w * 1.35 : w) * dt, an * (1 - Math.exp(-dt * 7.5)) + .0004); ax.crossVectors(s.d, want); if (back || ax.lengthSq() < 1e-8) ax.set(0, ax.y < 0 ? -1 : 1, 0); s.d.applyAxisAngle(ax.normalize(), an > 2.1 && !back ? an : turn).normalize(); } }
    const yawR = turn / Math.max(dt, 1e-4) * ax.y * (an > .002 ? 1 : 0);
    s.S += (T0 - s.S) * (1 - Math.exp(-dt * (T0 > s.S ? fast ? 2.3 : 1.7 : i.m > .08 ? .75 : 1.5))); if (T0 > 0) s.S = clamp(s.S - s.d.y * 8.5 * dt, 0, 44);
    if (T0 === 0 && Math.abs(s.d.y) > .01) { s.d.y *= Math.exp(-dt * 2.4); s.d.normalize(); }
    const still = clamp(1 - s.S / 9, 0, 1), vt = i.m > .08 || fast ? 0 : (i.up && !lim ? 7.5 * ceil : 0) - (i.down ? 9 + Math.min(9, s.t) * 0 : 0) - (lim ? 3.2 : 0); s.vy += (vt - s.vy) * (1 - Math.exp(-dt * 4.2)); if (i.up && i.m <= .08) use += 1.2;
    f.v.copy(s.d).multiplyScalar(s.S); f.v.y += s.vy + Math.sin(s.t * 2.1) * .32 * still; if (high > TOP && f.v.y > 0) f.v.y *= clamp(1 - (high - TOP) / 6, 0, 1);
    // skim the ground instead of tripping on it, unless he means to land
    const gl = ground(f.p.x + s.d.x * Math.min(3, s.S * .12), f.p.z + s.d.z * Math.min(3, s.S * .12)), skim = 1.05, low = f.p.y - gl, down = i.down || lim || s.d.y < -.55; if (!down && low < skim) { f.v.y = Math.max(f.v.y, (skim - low) * 9); if (s.d.y < 0) { s.d.y *= Math.exp(-dt * 10); s.d.normalize(); } }
    // how the body sits in the air
    s.path += (Math.asin(clamp(s.d.y, -1, 1)) * clamp(s.S / 8, 0, 1) - s.path) * (1 - Math.exp(-dt * 7)); s.roll += (clamp(-yawR * s.S * .034, -1.05, 1.05) - s.roll) * (1 - Math.exp(-dt * 6)); s.cam += (s.roll * .20 - s.cam) * (1 - Math.exp(-dt * 3));
    let lz = s.roll; if (s.spin) { s.rr += dt / .42; lz += s.spin * 6.283 * (1 - (1 - Math.min(1, s.rr)) ** 2); if (s.rr >= 1) s.spin = 0; }
    const v = f.v.y, slow = s.S < 3.6, clip = slow ? v > 3.4 ? 'ascend' : v < -3.4 ? 'sink' : 'hover' : T0 === 0 && s.S > 6.5 ? 'airBrake' : s.S > 21 ? 'rush' : s.S > 12 && i.m > .5 ? 'cruise' : 'fly';
    // what the eye sees of speed: streaks, a wake over grass and water, a rumble in the ears
    const q = clamp((s.S - 11) / 24, 0, 1); if (q > 0) { sfx.rush(q); if (R() < dt * (14 + q * 60)) { E.mid(f, a); a.addScaledVector(s.d, rnd(2, 9)); a.x += rnd(-4.5, 4.5); a.y += rnd(-3, 3.4); a.z += rnd(-4.5, 4.5); fx.spark(a, b.copy(s.d).multiplyScalar(-s.S * .35), '#ffffff', .22 + q * .12, .10 + q * .10); } }
    if (R() < dt * (8 + q * 40)) { E.mid(f, a); a.addScaledVector(s.d, -.7); fx.spark(a, b.set(rnd(-1, 1), rnd(-1, .6), rnd(-1, 1)).addScaledVector(s.d, -2), i.col, .42, .34 + q * .5); }
    if (low < 5 && s.S > 12 && R() < dt * 26) { const wet = ground(f.p.x, f.p.z) <= -.2; b.set(f.p.x + rnd(-.6, .6), Math.max(gl, 0) + .1, f.p.z + rnd(-.6, .6)); if (wet) for (let k = 0; k < 3; k++) fx.spark(b, a.set(rnd(-2.6, 2.6), rnd(2.5, 5.5), rnd(-2.6, 2.6)), '#dcfbff', .5, .34, -12); else fx.dust(b, '#ead9b4', 1); }
    return { use: use * i.thrift, lx: -s.path * 1.02 + (slow ? clamp(s.S * .03, 0, .12) : 0), lz, clip, S: s.S }; };
  return s; };
