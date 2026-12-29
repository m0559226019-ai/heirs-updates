import { ARTS } from './relic.js';
// How an heir grows. Eight stages in the life of a star; each holds its level under a seal until a trial breaks it.
export const RANKS = [
  { n: 'غبار', cap: 5, c: '#b9b3a6' }, { n: 'حصاة', cap: 10, c: '#7fd0c4' }, { n: 'جمرة', cap: 16, c: '#ff7a45' }, { n: 'نيزك', cap: 22, c: '#ff4a5c' },
  { n: 'كوكب', cap: 30, c: '#6fa8ff' }, { n: 'نجم', cap: 42, c: '#ffd35c' }, { n: 'سديم', cap: 55, c: '#b07bff' }, { n: 'وارث', cap: 80, c: '#fff3c8' }];
export const FORM_AT = [0, 0, 1, 2, 2, 3, 3, 4]; // the highest waking each stage can hold
// everything there is to learn, in order: by level (lv) or by breaking a seal (rk)
export const LADDER = [
  { id: 'base', lv: 1, k: 'move', n: 'أوّل الطريق', s: 'ثلاث لكمات وقفزة ومراوغة. لا شيء غيرها.', ic: 'fist' },
  { id: 'shot', lv: 2, k: 'move', n: 'طلقة الشظيّة', s: 'شظيّة ضوءٍ تلاحق أقرب عدوّ. تنطلق وحدها حين تضرب وعدوّك بعيد.', ic: 'shot' },
  { id: 'ki', lv: 2, k: 'move', n: 'الشحن', s: 'اضغط «شحن» مطوّلًا لتملأ طاقتك ونواتك في لحظات. لكنّك تقف مكشوفًا وأنت تشحن.', ic: 'form' },
  { id: 'lift', lv: 3, k: 'move', n: 'الرفعة', s: 'اضغط القبضة مطوّلًا أثناء الضرب لترفع العدوّ وتلحق به.', ic: 'up' },
  { id: 'jump2', lv: 4, k: 'move', n: 'القفزة الثانية', s: 'اقفز مرّةً أخرى وأنت في الهواء.', ic: 'jump' },
  { id: 'beam', lv: 5, k: 'move', n: 'الضربة الخاصّة', s: 'لكلّ بطلٍ ضربته. زرّها «خاصّة» في القوس حول زرّ الضرب، وتحتاج طاقة.', ic: 'star' },
  { id: 'fly', rk: 1, k: 'move', n: 'التحليق', s: 'اضغط القفز مطوّلًا في الهواء لتطير. تطير إلى حيث تنظر، وزرّا «ارتفاع» و«هبوط» يغيّران علوّك.', ic: 'fly' },
  { id: 'five', lv: 7, k: 'move', n: 'الضربات الخمس', s: 'تكتمل سلسلتك: الخامسة تُطيّرهم.', ic: 'fist' },
  { id: 'dive', lv: 8, k: 'move', n: 'هبوط النيزك', s: 'اضرب من علوٍّ لتسقط فوقهم وتشقّ الأرض.', ic: 'down' },
  { id: 'form1', rk: 2, k: 'form', n: 'التحوّل الأوّل', s: 'قوّتك ×1.6، وسرعتك +12%، وضرباتك تُحرق، وقد يخطئك العدوّ من تلقاء نفسك. اضغط «شحن» مطوّلًا حتّى يضيء زرّ «تحوّل» بجانبه، ثمّ اضغطه. تنقص النواة على مهلٍ وأنت متحوّل، وأبطأ من ذلك في القتال.', ic: 'form' },
  { id: 'ult', lv: 13, k: 'move', n: 'الضربة القاضية', s: 'اضرب حتّى يمتلئ الإطار حول صورتك، ثمّ اضغط «القاضية».', ic: 'ult' },
  { id: 'wind', lv: 18, k: 'pass', n: 'أجنحة الريح', s: 'تطير أسرع، وتتعب أقلّ.', ic: 'fly' },
  { id: 'mend', lv: 17, k: 'pass', n: 'خيط النور', s: 'كلّ عدوٍّ يسقط يردّ إليك شيئًا من صحّتك.', ic: 'heart' },
  { id: 'twin', lv: 24, k: 'pass', n: 'الطلقة المثلّثة', s: 'كلّ طلقةٍ تصير ثلاثًا.', ic: 'shot' },
  { id: 'form2', rk: 3, k: 'form', n: 'التحوّل الثاني', s: 'قوّتك ×2.4، وسرعتك +25%، ومراوغتك أخفّ وأطول، وبرقٌ يقفز بين خصومك. تتنقّل بين هيئاتك متى شئت.', ic: 'form' },
  { id: 'revive', rk: 4, k: 'pass', n: 'قلبٌ لا ينطفئ', s: 'حين تسقط تنهض مرّةً واحدة كلّ ثماني دقائق.', ic: 'heart' },
  { id: 'form3', rk: 5, k: 'form', n: 'التحوّل الثالث', s: 'قوّتك ×3.4، وسرعتك +38%، وتختفي لحظةً حين تراوغ، وضربتك تصيب كلّ من حولك وتجذبهم.', ic: 'form' },
  { id: 'echo', lv: 48, k: 'pass', n: 'صدى الضوء', s: 'المراوغة المثالية تطلق نبضةً من مكانك.', ic: 'pulse' },
  { id: 'form4', rk: 7, k: 'form', n: 'وارث الشهب', s: 'قوّتك ×5، وسرعتك +55%، وشهابٌ يسقط مع كلّ ضربةٍ ثقيلة. لم يبلغها أحدٌ قبلك.', ic: 'form' }];
// arts of the ring: every fighter of the duels has them, but the open world no longer hands them out
const RING = [
  { id: 'pulse', lv: 6, k: 'skill', n: 'نبضة النواة', s: 'موجةٌ من صدرك تدفع كلّ من حولك.', ic: 'pulse', cd: 9, en: 18 },
  { id: 'snatch', lv: 9, k: 'skill', n: 'خطفة الشهاب', s: 'تخترق الصفّ كالبرق وتجرح كلّ من في طريقك.', ic: 'dash', cd: 8, en: 15 },
  { id: 'shield', lv: 14, k: 'skill', n: 'درع النجم', s: 'قشرةٌ من ضوء تتلقّى الضربات عنك.', ic: 'shield', cd: 24, en: 25 },
  { id: 'rain', lv: 19, k: 'skill', n: 'مطر الشهب', s: 'تنادي السماء فتسقط شهبها على خصومك.', ic: 'rain', cd: 22, en: 40 },
  { id: 'rift', lv: 33, k: 'skill', n: 'صدع الأرض', s: 'تضرب الأرض فينشقّ أمامك صدعٌ من ضوء يرفع كلّ من عليه.', ic: 'down', cd: 14, en: 30 },
  { id: 'flurry', lv: 38, k: 'skill', n: 'عاصفة القبضات', s: 'تختفي وتظهر حول خصمك عشر مرّات، وفي كلّ مرّةٍ ضربة.', ic: 'fist', cd: 18, en: 35 },
  { id: 'zero', rk: 6, k: 'skill', n: 'لحظة الصفر', s: 'يتجمّد الزمن حولك، وتبقى وحدك تتحرّك.', ic: 'clock', cd: 45, en: 45 }];
export const LAD = Object.fromEntries([...LADDER, ...RING, ...ARTS].map(e => [e.id, e]));
export const HONE = [0, 12, 35, 80, 160]; // uses needed for each degree of mastery
export const degree = n => { let d = 1; for (let i = 1; i < HONE.length; i++) if ((n || 0) >= HONE[i]) d = i + 1; return d; };
export const rankOf = lv => { const i = RANKS.findIndex(r => lv <= r.cap); return i < 0 ? RANKS.length - 1 : i; };
const P = { flag: 'M6 21V4M6 4c4-2 6 2 12 0v9c-6 2-8-2-12 0', fist: 'M6 11.500V8.200a1.900 1.900 0 0 1 3.800 0V7a1.900 1.900 0 0 1 3.800 0v1a1.900 1.900 0 0 1 3.800 .3v4.500c0 4-2.600 6.700-6 6.700-3.700 0-6-2.500-6.400-5.800', shot: 'M12 8a4 4 0 1 0 8 0 4 4 0 1 0-8 0M12.500 11.500L4 20M9.500 9.500L4 15M14.500 14.500L9 20', up: 'M12 20V5M6 11l6-6 6 6M5 20h14', down: 'M12 3v13M6 10l6 6 6-6M4 20l3-2 3 2 2-2 2 2 3-2 3 2', jump: 'M6 12l6-6 6 6M6 18l6-6 6 6', star: 'M12 2.500l2.300 6.700 7.200.3-5.700 4.300 2 6.900L12 16.600 6.200 20.700l2-6.900L2.500 9.500l7.200-.3z', pulse: 'M9.500 12a2.500 2.500 0 1 0 5 0 2.500 2.500 0 1 0-5 0M6 12a6 6 0 1 0 12 0 6 6 0 1 0-12 0M2.500 12a9.500 9.500 0 1 0 19 0 9.500 9.500 0 1 0-19 0', dash: 'M3 17L17 7M11 6h7v7M3 11l5-4M9 20l5-4', form: 'M12 2c4 4 6 7 6 11a6 6 0 0 1-12 0c0-2 1-4 3-5 0 2 1 3 2 3 1-3 0-6 1-9z', fly: 'M12 13C8 6 4 6 2 7c1 5 4 8 10 8M12 13c4-7 8-7 10-6-1 5-4 8-10 8M12 13v7', shield: 'M12 2.500l8 3v6c0 5-3.500 8.500-8 10-4.500-1.500-8-5-8-10v-6z', ult: 'M12 1.800l2 5.600 5.400-2.300-2.400 5.300 5.200 1.600-5.200 1.600 2.400 5.300-5.400-2.300-2 5.600-2-5.600-5.400 2.300L7 13.600 1.800 12 7 10.400 4.600 5.100 10 7.400z', heart: 'M12 20C5 15 3 11 4 8c1-3 5-4 8 0 3-4 7-3 8 0 1 3-1 7-8 12z', rain: 'M19 3l-4 6M13 3L7 12M20 10l-6 9M10 14l-4 6', clock: 'M3 12a9 9 0 1 0 18 0 9 9 0 1 0-18 0M12 7v5l3 3', lock: 'M6 11h12v9H6zM9 11V8a3 3 0 0 1 6 0v3' };
export const icon = k => `<svg viewBox="0 0 24 24" aria-hidden="true"><path d="${P[k] || P.star}"/></svg>`;
// what waits inside each trial: two waves, then the keeper of the seal
export const TRIALS = [
  { w: [['shard', 'shard', 'hound'], ['hound', 'shard', 'hound', 'shard']], g: ['golem', 'born', .62], say: [['star', 'وصلتَ إلى آخر ما يحتمله الغبار.'], ['me', 'وماذا بعد الغبار؟'], ['star', 'اكسر الختم… وسترى.']] },
  { w: [['scorp', 'hound', 'shard', 'hound'], ['golem', 'scorp', 'shard']], g: ['golem', 'thorn', .62], say: [['star', 'الحصاة لا تكبر. إمّا أن تنكسر وإمّا أن تشتعل.'], ['me', 'أختار الثانية.']] },
  { w: [['lamp', 'lamp', 'scorp', 'shade'], ['golem', 'shade', 'lamp', 'shade']], g: ['scorp', 'sand', .64], say: [['star', 'الجمرة التي لا تحترق تصير رمادًا.'], ['me', 'إذن دعنا نحترق.']] },
  { w: [['rust', 'hound', 'rust', 'hound'], ['rust', 'golem', 'rust', 'lamp']], g: ['rust', 'warden', .66], say: [['star', 'كلّ نيزكٍ يسقط. قلّةٌ منها تختار أين.'], ['me', 'سأسقط واقفًا.']] },
  { w: [['moth', 'golem', 'moth', 'hound'], ['golem', 'golem', 'moth', 'moth']], g: ['golem', 'titan', .68], say: [['star', 'الكواكب تدور حول غيرها.'], ['me', 'تعبتُ من الدوران.']] },
  { w: [['shade', 'rust', 'shade', 'lamp'], ['shade', 'golem', 'rust', 'shade', 'lamp']], g: ['hound', 'moon', .72], say: [['star', 'النجم يضيء لأنّه يأكل نفسه. أتقبل؟'], ['me', 'إن كان الضوء لغيري… نعم.']] },
  { w: [['shade', 'golem', 'shade', 'rust', 'moth'], ['golem', 'shade', 'rust', 'shade', 'golem']], g: ['shade', 'hush', .78], say: [['star', 'لا ختم بعد هذا الختم.'], ['me', 'ومن الذي وضعه؟'], ['star', 'أنت. كي لا تخاف من نفسك.']] }];
