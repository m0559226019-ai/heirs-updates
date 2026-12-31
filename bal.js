// Balance: every number that decides how hard, how long and how fast the adventure is lives here.
// A monster is measured against the hero the story expects at that level, so a fight keeps its weight from the first hour to the last.
import { RANKS, rankOf } from './grow.js';
export const MAXLV = 80;
export const toNext = l => Math.round(100 + l * 46 + l * l * 1.1);
export const hpMax = s => (110 + s.lv * 22 + s.up.h * 34) * (1 + (s.rk || 0) * .08);
export const atk = s => (8 + s.lv * 3.2 + s.up.a * 4.2) * (1 + (s.rk || 0) * .10) * (1 + s.st.length * .0025);
// the hero the story expects at a level: his stage, and a fair share of upgrades
const ref = l => ({ lv: l, rk: rankOf(l), up: { a: Math.min(3 + rankOf(l) * 3, l * .28), h: Math.min(3 + rankOf(l) * 3, l * .24) }, st: { length: Math.min(80, l) } });
export const refAtk = l => atk(ref(l)), refHp = l => hpMax(ref(l));
// how much tougher or gentler the player asked for: easy, balanced, hard, legendary
export const HARD = [{ n: 'هادئة', hp: .72, dm: .62 }, { n: 'متوازنة', hp: 1, dm: 1 }, { n: 'شاقّة', hp: 1.25, dm: 1.35 }, { n: 'أسطوريّة', hp: 1.5, dm: 1.8 }];
let H = HARD[1]; export const setHard = i => { H = HARD[i] || HARD[1]; };
// how much of a waking the story counts on at a level: a monster is a match for a hero who wakes now and then, not for one who never does
const along = (l, T) => { for (let i = 1; i < T.length; i++) if (l <= T[i][0]) { const [a, x] = T[i - 1], [b, y] = T[i]; return x + (y - x) * Math.max(0, (l - a) / (b - a)); } return T[T.length - 1][1]; };
export const wakeUp = l => along(l, [[0, 1], [10, 1], [16, 1.26], [18, 1.46], [22, 1.66], [30, 1.80], [42, 2.40], [55, 2.65], [66, 3.60], [80, 4.0]]), wakeDn = l => along(l, [[0, 1], [10, 1], [16, 1.06], [18, 1.13], [22, 1.19], [30, 1.24], [42, 1.38], [55, 1.42], [66, 1.52], [80, 1.6]]);
// the order of the lords, from the first world to the third. OVER: levels above the common top. PW: the power shown above his head, as a share of what his level is worth
export const OVER = { malik: 1, emperor: 2, riyah: 4, lahab: 5, jalid: 5, jabal: 6, zaman: 7, zalam: 8, salaf: 10 };
export const PW = { kirin: 1.28, fenix: 1.38, sadim: 1.58, aqrabn: 1.60, haris: 1.64, naslk: 1.66, imlaq: 1.70, draco: 1.84, malik: 1.96, emperor: 2.08, riyah: 2.10, lahab: 2.12, jalid: 2.14, jabal: 2.18, zaman: 2.22, zalam: 2.28, salaf: 2.55 };
export const standing = m => PW[m.cp && m.cp.beast] || (m.big ? 1.25 : (m.cp && m.cp.holy ? 1.45 : m.cp && m.cp.r === 'star' ? 1.12 : .85) * (m.el ? 1.15 : 1));
const ease = l => Math.min(1, .58 + l * .042) * (1 + Math.max(0, l - 14) * .011); // gentle first steps, then a slow climb to match new powers
export const mobHp = l => refAtk(l) * ease(l) * wakeUp(l) * H.hp;                 // times the monster's own number of blows (MOB.hp)
// a blow that lands is meant to be felt: a light one takes about a tenth of his health, a heavy one a fifth
const BITE = l => 1.12 + .73 * Math.min(1, l / 12) - .30 * Math.min(1, Math.max(0, l - 24) / 20);
export const mobDm = l => refHp(l) * Math.min(1, .55 + l * .024) * wakeDn(l) * BITE(l) * H.dm; // times the monster's own share (MOB.dm)
export const bossHp = l => mobHp(l) * (178 + Math.min(182, l * 7));
// blows between unequal levels
export const gapOut = (me, it) => Math.max(.5, Math.min(1.35, 1 - (it - me) * .035)), gapIn = (me, it) => Math.max(.55, Math.min(1.9, 1 + (it - me) * .05));
// experience: what is far below you teaches nothing
const fade = d => d >= 9 ? .03 : d >= 6 ? .12 : d >= 4 ? .35 : d >= 2 ? .7 : d <= -2 ? 1.35 : 1;
export const mobXp = (me, l, k) => Math.max(1, Math.round(toNext(l) * .0085 * k * fade(me - l)));
export const questXp = (me, l, share) => Math.round(toNext(l) * share * (me > l + 4 ? .25 : me > l + 1 ? .6 : me < l - 1 ? 1.5 : 1));
// the level of the story at a point between its first quest (0) and its last (1)
export const storyLv = u => Math.round(1 + 65 * Math.pow(u, .93));
// upgrades are bought with glimmer
// How long each skill rests, by what it does: a quick blow comes back quickly, what turns a whole fight takes its time.
export const REST = { snatch: 6, pulse: 8, horn: 9, coils: 13, rift: 13, wings: 15, flurry: 17, reap: 17, ava: 19, web: 21, rain: 21, wamid: 24, dbreath: 28, karm: 23, shield: 22, bast: 25, sword: 28, azure: 42, vthunder: 36, abyss: 18, bthunder: 32, sunfall: 34, winter: 32, mount: 29, gale: 28, hour: 38, dawn: 34, zero: 46 };
// a kill gives part of the rest back, a miss does not cost the whole of it, clean fighting shortens it, and out of a fight all rest is quick
export const BACK = { kill: .07, own: .11, max: .45, miss: .45, dodge: 1.1, blow: .22, calm: 2.6 };
export const UPS = { a: { n: 'قوّة الضرب', s: 'يزداد ضرر كلّ ضربة', ic: 'fist' }, h: { n: 'الصحّة', s: 'تحتمل ضرباتٍ أكثر', ic: 'heart' }, e: { n: 'الشحن', s: 'يعود الشحن أسرع ويصمد درعك أطول', ic: 'pulse' }, s: { n: 'الضربة الخاصّة', s: 'يزداد ضرر الخاصّة والقاضية والمهارات', ic: 'star' } };
export const upCost = n => 50 + n * 42 + n * n * 5, upCap = rk => 3 + rk * 3;
