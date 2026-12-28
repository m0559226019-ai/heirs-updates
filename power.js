// What each waking is worth. One table rules the open world, another the duels, and the screens that explain them read the same numbers.
import { atk, hpMax, refAtk, refHp, wakeUp } from './bal.js';
// what a waking gives the body: dg what a dodge costs, iv how much longer it shields, ev the chance that a blow finds no one there, rg how fast charge returns, p the words that tell it
// dm harm dealt, df harm taken, sp speed on foot and in the air, as quickness of blows, need how full the core must be, drain what it burns each second
export const WAKE = [
  { dm: 1, df: 1, sp: 1, as: 1, need: 0, drain: 0, dg: 1, iv: 0, ev: 0, rg: 1, p: '', q: '', t: 'هيئتك الأولى. لا تأخذ من النواة شيئًا' },
  { dm: 1.6, df: .82, sp: 1.12, as: 1.08, need: 25, drain: 1.9, dg: .80, iv: .05, ev: .05, rg: 1.15, p: 'السرعة +12% · مراوغةٌ أطول وأخفّ · تفادٍ تلقائيّ 5%', q: 'سرعة +12% · تفادٍ 5%', t: 'ضرباتك تُشعل خصمك فيحترق' },
  { dm: 2.4, df: .68, sp: 1.25, as: 1.16, need: 40, drain: 2.7, dg: .65, iv: .09, ev: .10, rg: 1.3, p: 'السرعة +25% · مراوغةٌ أطول وأخفّ · تفادٍ تلقائيّ 10%', q: 'سرعة +25% · تفادٍ 10%', t: 'برقٌ يقفز من خصمٍ إلى جيرانه' },
  { dm: 3.4, df: .55, sp: 1.38, as: 1.24, need: 55, drain: 3.5, dg: .50, iv: .13, ev: .16, rg: 1.5, p: 'السرعة +38% · مراوغةٌ خاطفة تختفي فيها · تفادٍ تلقائيّ 16%', q: 'سرعة +38% · تفادٍ 16%', t: 'ضربتك تتّسع وتجذب من حولك' },
  { dm: 5.0, df: .44, sp: 1.55, as: 1.34, need: 70, drain: 4.4, dg: .35, iv: .17, ev: .22, rg: 1.8, p: 'السرعة +55% · مراوغةٌ خاطفة تختفي فيها · تفادٍ تلقائيّ 22%', q: 'سرعة +55% · تفادٍ 22%', t: 'شهابٌ يسقط مع كلّ ضربةٍ ثقيلة، وجراحك تلتئم' }];
// in a duel both sides wake, so the steps are smaller; what a high waking gains in force it pays in how fast charge returns
export const DUEL = [{ dm: 1, df: 1, sp: 1, as: 1, en: 1 }, { dm: 1.22, df: .92, sp: 1.08, as: 1.05, en: .94 }, { dm: 1.45, df: .85, sp: 1.16, as: 1.10, en: .88 }, { dm: 1.70, df: .78, sp: 1.24, as: 1.15, en: .82 }, { dm: 2.0, df: .71, sp: 1.32, as: 1.20, en: .75 }];
// heroes with a single waking carry in it all the strength the road has earned
export const tier = (f, top) => !f.form ? 0 : f.d.forms.length > 2 ? f.form : Math.max(1, top || 1);
export const thrift = (t, top) => 1 - .19 * Math.max(0, top - t); // a lower waking, once outgrown, costs almost nothing to hold
export const powOf = (s, t = 0) => Math.round((atk(s) * 8 + hpMax(s)) * WAKE[t].dm);
export const powAt = (l, k = 1) => Math.round((refAtk(l) * 8 + refHp(l)) * wakeUp(l) * k);
export const fmt = n => Math.round(n).toLocaleString('en-US');
