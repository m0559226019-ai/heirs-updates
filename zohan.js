// The tale of Zohan: the Demonic Emperor betrayed on his own ground, and the dead lad he woke in. Six chapters after the player's own story, played as another man in the same land.
// The words are read by saga.js; the filmed scenes by acts.js. Its people and places appear only while the tale is being played.
import { widen } from './land.js';
import { ZCH2, ZNUM2, ZPL2, ZNPC2, ZWHO2, ZSTAGE2, ZT2, ZPLAYS2 } from './zohan2.js';
export const SEVEN9 = ['salaf', 'zalam', 'lahab', 'jalid', 'jabal', 'riyah', 'zaman'];
export const ZCH = ['عرش الأرض المقدّسة الثالثة', 'حلف الأباطرة', 'طعنة سيف ملك الشظايا', 'سقوط الروح في غابة العالم الأوّل', 'ظلٌّ في عائلة فيو', 'شرارة حرب العائلات ونهايتها', ...ZCH2];
export const ZNUM = ['الأوّل', 'الثاني', 'الثالث', 'الرابع', 'الخامس', 'السادس', ...ZNUM2];
// quest -> its chapter
export const ZOF = [0, 1, 2, 3, 4, 4, 5, 5, 6, 6, 7, 8, 9];
// where it happens in the land: added when the world is already built, so nothing of the old world moves
export const ZPL = {
  zpath: { n: 'مفرق الحصاد', x: -42, z: 70, r: 8, zo: 1 }, zwood: { n: 'الغابة الموحشة', x: 98, z: -140, r: 10, zo: 1 }, vio: { n: 'دار فيو', x: -72, z: 184.5, r: 7, lk: 3.7, zo: 1 }, zbridge: { n: 'جسر البحيرة', x: -7, z: 160, r: 13, zo: 1 }, zmead: { n: 'مرج الحصاد', x: -170, z: 20, r: 18, zo: 1 }, zcamp: { n: 'معسكر دريك', x: 60, z: -190, r: 16, zo: 1 }, ...ZPL2,
};
for (const k in ZPL) widen(ZPL[k]);
export const ZNPC = { ...ZNPC2,
  sila: { zo: 1, n: 'ليرا فيو', md: 'sila', at: 'vio', o: [0, -1.2], s: 1, say: 'كلّ ورقةٍ في هذه الدار تحمل دَينًا. وأنا أحمل الورق كلّه.' },
  layan: { zo: 1, n: 'كين فيو', md: 'kin', at: 'vio', o: [6.8, -1.2], s: .95, say: 'أشعلتُ فانوسك كلّ ليلة. قلتُ: من يعرف الطريق يعود.' },
  harun: { zo: 1, zb: 'z10', n: 'هارون الوكيل', md: 'vm2', at: 'vio', o: [-3.2, .8], s: 1, say: 'خدمتُ والدها ثلاثين سنة. الدور القديمة تُثقل من يحملها.' },
};
export const ZWHO = { ...ZWHO2,
  zohan: ['زوهان', 'العائد من الرماد', '#b07bff'], shi9: ['شهاب', 'تلميذ الإمبراطور', '#4fead6'], zsalaf: ['الإمبراطور الشيطانيّ', 'سيّد الأرض المقدّسة الثالثة', '#a45cff'], zzalam: ['إمبراطور البرق الأسود', 'صاحب فكرة الحلف', '#ff3a50'], zlahab: ['إمبراطور اللهب', 'حارس النار الأولى', '#ff9a3c'],
  e_jalid: ['إمبراطورة الجليد', 'القلب الذي لا يذوب', '#9fe0ff'], e_jabal: ['إمبراطور الجبال', 'الذي لا يتراجع', '#8fdc8a'], e_riyah: ['إمبراطور الرياح', 'يسمع كلّ همس', '#8affd8'], e_zaman: ['إمبراطور الزمن', 'رأى النهاية قبل البداية', '#ffd98a'],
  sila: ['ليرا فيو', 'وريثة عائلة فيو', '#7df0c0'], layan: ['كين فيو', 'الأخ الأصغر', '#ffd890'], harun: ['هارون', 'وكيل الدار', '#b8c4cc'], drake: ['دريك الأكبر', 'سيّد عائلة دريك', '#ff5a6a'], zcap: ['قائد المرتزقة', 'سيفٌ لمن يدفع', '#c8b8a0'],
};
// quest:step -> the scene it is filmed in
export const ZSTAGE = { 'z5:0': 'zo_vio', 'z6:2': 'zo_spy', ...ZSTAGE2 };
export const ZT = `
Q z1 | عرش الأرض المقدّسة الثالثة | 1 | sila
> كان الإمبراطور الشيطانيّ المقياس الذي تُقاس به القوّة. ولم يفتح بابه لأحدٍ إلّا لتلميذٍ واحد: شهاب.
< علّم الإمبراطور تلميذه شهابًا أسرار القتال، وفتح له أبوابًا لم يقترب منها أحد. وكانت تلك أوّل أخطائه في ألف عام.
F zo_throne | شاهد كيف بدأ كلّ شيء
d shihab void zwood p=zsalaf now=1 mf=1 ef=2 lv=.42 pow=1.15 pp=111000 bp=71000 | علِّم تلميذك الدرس الأخير
zsalaf: أرِني ما تعلّمتَ يا شهاب. ولا ترحمني.
shihab: وهل سترحمني أنت؟
zsalaf: الرحمة درسٌ آخر.
==
shihab: ما زلتُ بعيدًا عنك.
zsalaf: البُعد مسافة، والمسافة تُقطع. قُم. لدينا ضيوفٌ لم يُدعوا.
Q z2 | حلف الأباطرة | 1 | sila
> لم تحتمل بقيّة الأباطرة بقاء القمّة في يد رجلٍ واحد، فانشقّت السماء بهالاتهم.
< حاصر ستّة أباطرةٍ الإمبراطور الشيطانيّ. وكلّما سقط صفٌّ منهم ارتفع مجده، حتّى بدا أنّ الحصار لن ينتهي إلّا بهزيمة الجميع.
F zo_siege | الأباطرة قادمون
d zzalam void zwood p=zsalaf now=1 mf=1 ef=1 lv=.46 pow=1.12 pp=111000 bp=97000 mu=boss | اكسر إمبراطور البرق الأسود
zzalam: البرق لا ينتظر دوره.
zsalaf: ولا يختار أين يسقط.
==
zzalam: مستحيل... ضربتُك بصواعقي كلّها!
zsalaf: ضربتَ الهاوية. والهاوية لا قاع لها.
d zlahab tower zwood p=zsalaf now=1 mf=1 ef=1 lv=.50 pow=1.10 pp=111000 bp=88000 mu=boss | أطفئ إمبراطور اللهب
zlahab: ناري أحرقت من هم أعظم منك.
zsalaf: إذن تعرف رائحة الرماد.
==
zlahab: كلّما سقط منّا واحدٌ ازددتَ قوّة! أيّ شيءٍ أنت؟
zsalaf: أنا السبب الذي جعلكم تتحالفون.
Q z3 | طعنة سيف ملك الشظايا | 1 | sila
> ظنّ الجميع أنّ المعركة حُسمت. إلّا واحدًا كان يقف خلف سيّده.
< استلّ شهاب سيف ملك الشظايا وغرسه في ظهر سيّده. فختم الإمبراطور قوّته في روحه بسبعة أختامٍ كي لا ينالها أحد، وأقسم أن يعود.
F zo_stab | اللحظة الأخيرة
Q z4 | رمادٌ يفتح عينيه | 2 | sila
> سقطت الروح المختومة في أضعف جسدٍ في العالم الأوّل: شابٌّ في الثامنة عشرة اسمه زوهان، فارق الحياة في غابةٍ موحشة.
< فتح زوهان عينيه بذاكرة إمبراطورٍ وندبة خيانةٍ لا تبرد. وعرف أنّ صاحب الجسد لم يمت وحده، بل قُتل، وأنّه كان من خدم عائلة فيو.
F zo_fall | روحٌ تسقط في الغابة
l zwood | ابحث حولك: من كان صاحب هذا الجسد؟
me: سلّةٌ مقلوبة، وفيها أعشابٌ للحمّى. كان يجمع الدواء لأحدٍ ما.
--
me: ختمٌ من فضّة عليه زهرةٌ وقلم. عائلة فيو. كان يحمل القناديل في دارهم.
--
me: آثار أحذيةٍ ثقيلة، وخيطٌ أحمر من عباءة. لم تسقط وحدك أيّها الفتى. قتلوك.
w zwood hound*2,hound*3 | ذئابٌ شمّت رائحة الموت. أثبِت لها أنّها أخطأت
k any valley 6 | جرّب ما بقي لك من قوّة: اهزم ستّة وحوشٍ في الوادي
go zbridge | اتبع الطريق إلى مدينة البحيرة، حيث دار فيو
me: مدينةٌ فوق الماء. بيوتٌ كبيرة، وديونٌ أكبر منها.
me: لا أحتاج إلى جيشٍ لأعود. أحتاج إلى بابٍ واحدٍ يُفتح لي. وهذا بابٌ يوشك أن يسقط.
Q z5 | ظلٌّ في عائلة فيو | 4 | sila
> عائلة فيو تترنّح تحت الديون والمكائد، وعائلة دريك تنتظر سقوطها. وزوهان لا يبحث عن الشفقة.
< كشف زوهان أنّ دَين دريك مزوّر، وأنّ سفن فيو غرقت بخيانةٍ من داخل الدار. وفي أوّل قتالٍ من أجلهم انكسر الختم الأوّل.
go vio | اصعد إلى دار فيو في مدينة البحيرة
sila: زوهان؟! قالوا إنّك متَّ في الغابة!
l vio | افحص دفاتر الدَّين في الدار
me: هذا التوقيع مزوّر. الحبر أحدث من موت صاحبه بشهرين.
--
me: ثلاث سفنٍ غرقت في شهرٍ واحد. وكلّها أبحرت بعد رسالةٍ خرجت من هذه الدار.
--
me: إذن فاللصّ لا يطرق الباب. اللصّ معه مفتاح.
t sila | أخبر ليرا بما وجدت
me: دَينكم كذبة. والذي كتبها يعرف خطّ أبيكِ جيّدًا.
sila: ...كنتُ أظنّ أنّني أنا التي أخطأت. راجعتُ الأرقام كلّ ليلة.
? الأرقام لا تكذب، الناس تكذب / نامي الليلة. سأسهر أنا
1 sila: كنتَ لا ترفع عينيك عن الأرض يا زوهان. ما الذي تغيّر؟
2 sila: كنتَ تخاف من الظلام يا زوهان. ما الذي تغيّر؟
me: متُّ. ثمّ مللتُ الموت.
h rust zbridge جابي_دريك mod=plate with=shade n=3 | جُباة دريك يغلقون الجسر على الدار. أبعِدهم
t layan | طمئن كين
layan: رأيتُك من النافذة! يدك كانت تحترق نارًا سوداء!
me: وهل خفتَ؟
layan: قليلًا. ثمّ رأيتُ أنّها تحرقهم هم، لا نحن.
me: ...لاحظتَ في لحظةٍ ما لم يلاحظه إمبراطورٌ في ألف عام.
Q z6 | الجاسوس الذي لم يسأل | 7 | sila
> في الدار جاسوسٌ يبيعها غرفةً غرفة. وزوهان يعرف كيف يُصطاد من يظنّ نفسه الصيّاد.
< كان الجاسوس هارون، وكيل الدار. لم يقتله زوهان، بل جعله يكتب لدريك ما يريد زوهان أن يقرأه دريك. ثمّ سرق رسائل الحلف من معسكرهم.
t layan | كين رأى شيئًا في الليل
layan: كلّ ليلةٍ يرفع أحدهم فانوسًا فوق السطح ثلاث مرّات. ظننتُ أنّه يناديك.
me: ومن كان يحمل مفتاح السطح؟
layan: أنت... والعمّ هارون.
f harun zpath zmead | اتبع هارون من بعيد، ولا تدعه يراك
go zmead | واجِه الجاسوس
harun: من... من هناك؟!
w zmead shade*3,rust*2+shade*2 | رجال دريك جاؤوا لإسكات الجاسوس. احمِه، فأنت تحتاجه حيًّا
g 4 zcamp رسالةٌ من رسائل الحلف | خذ رسائل الحلف من معسكر دريك
h rust zcamp حارس_الرسائل mod=swift with=hound n=4 | قائد الحرس رآك. لا تدعه يُنذر أحدًا
t sila | أعطِ ليرا أوراق الضغط
sila: هذه رسائل بين دريك وأربع عائلات! كلّ واحدةٍ منها وعدها بميناء البحيرة وحدها!
me: وعد أربعةً بالشيء نفسه. فلنُخبر الأربعة.
sila: سيتقاتلون قبل أن يصلوا إلينا.
me: هذا هو معنى أن تربح الحرب قبل أن تبدأ.
Q z7 | شبكة الفخاخ | 10 | sila
> اشتعلت حرب العائلات. وزوهان لا يستعرض قوّته، بل يحوّل المرج كلّه إلى فخّ.
< زرع زوهان المرج بفخاخ اللهب الأسود، وأوقع بين قادة التحالف حتّى قاتل بعضهم بعضًا، ثمّ كسر هجومهم على مرج الحصاد.
t sila | دريك أعلن الحرب
sila: يخرجون عند الغروب. هم مئتان، ونحن أحد عشر رجلًا وطبّاخة.
me: ممتاز. الطبّاخة تعرف متى يغلي الماء.
sila: زوهان، هذا ليس وقت المزاح!
me: لا أمزح. لا أحد يقاتل وهو يحترق.
l zmead | ازرع فخاخ اللهب في مرج الحصاد
me: الأوّل تحت العشب الطويل. سيدخلون من هنا لأنّه أسهل طريق. لذلك تركتُه سهلًا.
--
me: الثاني عند الصخرة. حين يحترق الأوّلون سيحتمي الباقون بها.
--
me: والثالث خلفهم. لأنّ آخر ما يفعله الخائف أن يهرب من حيث جاء.
h shade zcamp قائد_المرتزقة mod=leech with=rust n=4 | اضرب قائد المرتزقة، واترك في يده رسالة دريك إلى خصومه
go zmead | عُد إلى المرج قبل الغروب
me: وصلت الرسالة. الآن يعرف كلّ قائدٍ أنّ دريك باعه للآخر.
me: عائلتان انسحبتا. والثالثة تقاتل الرابعة. لم يبقَ لدريك إلّا دريك.
p zmead hound*4,rust*3+hound*2,rust*4+shade*2,golem*2+rust*2 | احمِ المرج حتّى ينكسر الهجوم
Q z8 | آخر حجر | 13 | sila
> بقي دريك الأكبر وحده في قلب المرج المحترق. وضربةٌ واحدةٌ لا تترك مجالًا للرجوع.
< انكسرت شوكة عائلة دريك، وخرجت عائلة فيو منتصرةً مهيبة. وكان ذلك النصر أوّل حجرٍ في طريق زوهان إلى أختامه، وإلى شهاب.
F zo_war | دريك في قلب المرج
d drake tower zmead now=1 mf=2 ef=1 mu=boss | احسم الحرب: اهزم دريك الأكبر
drake: مئتا رجلٍ كسرهم حامل قناديل! من علّمك هذا؟
me: خسارةٌ واحدة. كانت تكفي.
==
drake: لن... تنتهي الحرب هكذا...
me: انتهت قبل أن تخرج من بيتك يا دريك. أنت فقط آخر من عرف.
F zo_end | الطريق إلى الأختام
` + ZT2;
// who: key: [model, x, z, facing in degrees, clip, options]. A shot: camera | words | gestures | seconds. (acts.js)
const SIX = { zzalam: ['zzalam', -5.4, 7.5, 145, 'rest', { off: 1 }], zlahab: ['zlahab', 5.4, 7.5, 215, 'rest', { off: 1 }], e_jalid: ['e_jalid', -8.6, 4.0, 118, 'rest', { off: 1 }], e_jabal: ['e_jabal', 8.6, 4.0, 242, 'rest', { off: 1, s: 1.12 }], e_riyah: ['e_riyah', -7.8, -1.5, 80, 'rest', { off: 1 }], e_zaman: ['e_zaman', 7.8, -1.5, 280, 'rest', { off: 1 }] };
export const ZPLAYS = { ...ZPLAYS2,
  zo_throne: { holy: 's_salaf', throne: 1, o: [0, -6], hr: 1, mu: 'void', who: { zsalaf: ['zsalaf', 0, -2.0, 0, 'ul_still', { s: 1.12 }], shihab: ['shihab', 0, 1.9, 180, 'kneel', { crack: .5 }] }, sh: [
    'wd 24 9 28 | zohan: في قمّة الأرض المقدّسة الثالثة كان يتربّع رجلٌ واحد. إذا ذُكر اسمه تراجعت الجيوش. | |',
    'wd 11 2.2 10 | zohan: لم يكن حاكمًا فحسب. كان المقياس الذي تُقاس به القوّة. | sfx rise |',
    'lo zsalaf R 2.6 | zohan: سمّوه الإمبراطور الشيطانيّ. وأعرفه جيّدًا... لأنّني كنتُ هو. | zsalaf card; zsalaf black 3 |',
    'tw zsalaf shihab R | zsalaf: انهض يا شهاب. من يسقط أمامي مرّتين لا يسقط أمام غيري أبدًا. | shihab card |',
    'cu shihab L | shihab: علّمتَني سبعة فنونٍ يا سيّدي. ولم أُتقن منها إلّا ثلاثة. | shihab clip rest |',
    'cu zsalaf R | zsalaf: والثلاثة تكفي لتخافك الأقاليم. أمّا الباقي فبابه لا يُفتح بالقوّة. | |',
    'ov zsalaf shihab R | shihab: وبمَ يُفتح؟ | |',
    'xc zsalaf L | zsalaf: بالثقة. ولم أفتحه لأحدٍ قبلك. | |',
    'bk shihab R 3 | zohan: كان ذلك أوّل خطأٍ ارتكبتُه في ألف عام. | zsalaf black 4; bam .2 |'] },
  zo_siege: { holy: 's_salaf', throne: 1, o: [0, -6], hr: 1, mu: 'boss', who: { zsalaf: ['zsalaf', 0, .3, 0, 'rest', { s: 1.12 }], shihab: ['shihab', 2.0, -.5, 0, 'rest', { crack: .5 }], ...SIX }, sh: [
    'up zsalaf R | zohan: وفي ذلك اليوم انشقّت السماء بالهالات. | .4: flash .7; .4: sfx boom; .4: bam .7; stars 18; 1.4: flash .4; 1.4: bam .4 | 3',
    'wd 20 6 14 | | .2: zzalam land #ff2040; .7: zlahab land #ff9a2c; 1.2: e_jalid land #9fe0ff; 1.7: e_jabal land #8fdc6a; 2.2: e_riyah land #8affd8; 2.7: e_zaman land #ffd98a | 4.2',
    'lo zzalam L 2.4 | zzalam: ستّة عروشٍ تحت ظلّ عرشٍ واحد. طال هذا الليل يا سيّد الهاوية. | zzalam card; zzalam ring #ff2040 5 |',
    'md e_jalid R | e_jalid: سلّمنا جوهر قوّتك، نتركك تموت واقفًا. | e_jalid card |',
    'md zlahab L | zlahab: أو نأخذه من رمادك. | zlahab card; zlahab burst #ff9a2c 60 |',
    'cu e_zaman R | e_zaman: رأيتُ هذا اليوم ألف مرّة. وفي كلّ مرّةٍ تسقط. | e_zaman card |',
    'lo zsalaf R 2.2 | zsalaf: ستّةٌ فقط؟ كنتُ أظنّكم تقدّرونني أكثر من ذلك. | zsalaf black 4 |',
    'tw shihab zsalaf R | shihab: سأقف معك يا سيّدي. | shihab turn zsalaf |',
    'xc zsalaf R | zsalaf: قِف خلفي. وراقب كيف يُكسر العدد. | |',
    'wd 13 2.6 0 | | zsalaf aura 1; zsalaf clip ul_rise; zsalaf hover 1.6; void 0 9 -5 9 3.4; .5: flash .5; .5: bam 1; .5: sfx roar 4 .6; .6: zsalaf ring #8a2cff 18; .6: zsalaf black 14 | 3.4'] },
  zo_stab: { holy: 's_salaf', throne: 1, o: [0, -6], hr: 1, mu: 'heart', who: { zsalaf: ['zsalaf', 0, 0, 0, 'rest', { s: 1.12, aura: .5 }], shihab: ['shihab', 3.6, -3.4, 0, 'rest', { crack: .5 }], ...Object.fromEntries(Object.entries(SIX).map(([k, v], i) => [k, [v[0], v[1] * .92, v[2], v[3], ['kneel', 'lie', 'kneel', 'stag', 'lie', 'kneel'][i], { s: v[5].s }]])) }, sh: [
    'wd 17 7 20 | zohan: سقط صفٌّ بعد صفّ. وظنّ الجميع أنّ المعركة حُسمت لي. | fires 7 |',
    'lo zsalaf R 2.3 | zsalaf: انتهى الدرس. من بقي منكم واقفًا فليركع. | zsalaf black 3 |',
    'md shihab L 2.2 | | shihab turn zsalaf; shihab blade 1; shihab ring #b04dff 5; sfx zap 1; punch .5 #b04dff | 2.2',
    'xc shihab R | shihab: سامحني... يا سيّدي. | |',
    'tw shihab zsalaf L 1.3 | | shihab go .05 -1.05 14 stab; .42: shihab blade 0; .42: zsalaf pierce 1; .42: zsalaf clip wound; .42: flash 1; .42: bam 1.2; .42: punch 1.6 #b04dff; .42: sfx crash 1; .42: zsalaf burst #b04dff 120; .42: mu - | 2.4',
    'cu zsalaf L | zsalaf: ...سيف ملك الشظايا. من أين لك هذا يا شهاب؟ | zsalaf clip wound2 |',
    'ov zsalaf shihab R | shihab: لم يكن أمامي طريقٌ آخر. | shihab clip rest; shihab ex sad |',
    'xc zsalaf R | zsalaf: بل كنتُ أنا أمامك. | mu boss |',
    'md e_zaman L | e_zaman: الآن! خذوا الجوهر قبل أن يبرد! | e_zaman clip reach; e_zaman turn zsalaf |',
    'lo zsalaf R 2.4 | zsalaf: لن يناله أحدٌ منكم. | zsalaf clip rest; zsalaf pierce 0; flash .6; bam 1; sfx roar 4 .55; zsalaf ring #ffffff 14; shihab go 5.4 -4.2 12; .5: shihab hide |',
    'fu zsalaf L 5 | zsalaf: سبعة فنون، وسبعة أختام. أُغلقها في روحي. ومن أراد المفتاح فليتبعني إلى الموت. | zsalaf clip ul_rise; zsalaf hover 1.4; .3: zsalaf seal; .8: zsalaf seal; 1.3: zsalaf seal; 1.8: zsalaf seal; 2.3: zsalaf seal; 2.8: zsalaf seal; 3.3: zsalaf seal |',
    'cu zsalaf R | zsalaf: سأعود إليكم واحدًا واحدًا. | zsalaf black 3 |',
    'xc zsalaf L | zsalaf: وأنت يا شهاب... ستكون آخرهم. | |',
    'wd 14 3.4 26 | | zsalaf pyre 7 3.2 3.2; .2: sfx boom 1.3; .2: bam 1; 1.0: flash 1; 1.1: zsalaf hide; 1.1: rise 0 0 1.7; 1.1: sfx rise; 1.1: zsalaf burst #8a2cff 160 | 3.4',
    'wd 7.5 2.2 14 | | sfx heart; bam .15 | 2.2',
    'wd 13 5 -24 | zohan: هكذا متُّ. وهكذا بدأت حكايتي. | fade 1 3 |'] },
  zo_fall: { at: 'zwood', o: [0, 0], hr: 23, mu: 'void', who: { me: ['zohan', 0, 0, 160, 'lie', { dark: .55, weak: 1 }] }, sh: [
    'wd 11 5 40 | zohan: عبرت روحي الفجوة بين الطبقات، وسقطت في العالم الأوّل. | 1.0: soul 0 0 2.0; 3.0: flash 1; 3.0: bam 1; 3.0: sfx crash 1; 3.0: me pyre 5 2 2.4; 3.0: me ring #8a2cff 12 | 4.6',
    'wd 5.2 2.6 200 | zohan: سقطت في أضعف جسدٍ وجدته. شابٌّ في الثامنة عشرة، اسمه زوهان، مات قبل أن يبدأ. | me black 2 |',
    'wd 3.4 1.7 130 | me: ...أتنفّس؟ | me dark .8; bam .2; sfx heart |',
    'lo me R 2.4 | me: يدٌ ترتجف. وقلبٌ يدقّ كقلب عصفور. أهذا كلّ ما بقي من إمبراطور؟ | me clip kneel; me dark 1 |',
    'cu me L | me: سبعة أختام، كلّها مغلقة. ولا تخرج منّي إلّا جمرة. | me clip rest; me strong 1; me ring #8a2cff 3 |',
    'xc me R | me: تكفي جمرة. | me ex joy |',
    'fu me L 4 | me: بالجمرة تبدأ الحرائق. | me card; me black 5; me aura .6; void 0 7 -5 6 3; sfx roar 3 .6; bam .5 |'] },
  zo_vio: { at: 'vio', o: [11, -7.5], hr: 9, mu: 'heart', who: { me: ['zohan', 0, 3.4, 180, 'rest'], sila: ['n_sila', -.7, 0, 0, 'rest'], layan: ['n_kin', .9, .2, 10, 'rest', { s: .95 }], harun: ['n_vm2', -2.6, -.6, 25, 'rest2'], drake: ['drake', 5.6, 4.2, 235, 'rest', { off: 1, s: 1.05 }] }, sh: [
    'tw me sila R | sila: زوهان؟! قالوا إنّك متَّ في الغابة! | sila card; sila ex wow |',
    'cu layan L | layan: قلتُ لكم إنّه سيعود! أشعلتُ فانوسه كلّ ليلة! | layan card; layan clip cheer; layan ex joy |',
    'cu harun R | harun: وعاد... سالمًا. الحمد لله. | harun card |',
    'xc me L | me: عدتُ. والباقي حديثٌ طويل. | |',
    'lo drake L 2.4 | drake: مشهدٌ مؤثّر. يعود خادمٌ من الموت في اليوم الذي تموت فيه الدار. | drake show; drake go 4.4 3.3 1.2; drake card; mu boss |',
    'md sila L | sila: الدَّين ليس صحيحًا يا دريك! أبي لم يوقّع هذه الورقة! | sila turn drake; sila ex angry; layan turn drake; harun turn drake |',
    'cu drake R | drake: أبوكِ مات يا آنسة. والأموات لا يعترضون. | |',
    'cu me L | me: أحيانًا يعترضون. | me turn drake; me black 2 |',
    'cu drake L | drake: ومن هذا؟ حامل القناديل؟ أمامكم ثلاثة أيّام. ثمّ أُطفئ قناديلكم كلّها. | |',
    'cu me R | me: احفظ وجهي يا دريك. ستحتاج إلى أن تعرفه. | |'] },
  zo_spy: { at: 'zmead', o: [0, 0], hr: 21, mu: 'void', who: { me: ['zohan', 0, 3.2, 180, 'rest'], harun: ['n_vm2', 0, 0, 180, 'rest2'] }, sh: [
    'tw me harun R | harun: من... من هناك؟! | harun turn me; harun clip stag |',
    'lo me L 2.3 | me: مساء الخير يا هارون. ثلاث إشاراتٍ بالفانوس. كنتُ أحمله قبلك، أتذكر؟ | me black 2 |',
    'cu harun R | harun: كيف... كيف عرفت؟ | harun ex sad |',
    'xc me R | me: عدتُ من الموت، وسألني الجميع كيف نجوت. إلّا واحدًا. لأنّه كان يعرف أنّني مُتّ. | |',
    'cu harun L | harun: دريك أخذ ابني! قال إنّه سيعيده إن سقطت الدار! | harun clip kneel; harun ex cry |',
    'ov harun me R | me: لن أقتلك. الموت يُريح، وأنا أحتاجك متعبًا. ستكتب لدريك كلّ ليلة... ما أُمليه أنا عليك. | |',
    'cu harun R | harun: وابني؟ | |',
    'xc me L | me: سأعيده. لا رحمةً بك. بل لأنّ من يأخذ الأطفال رهائن يزعجني. | |',
    'wd 9 3 40 | | sfx roar 2; bam .3; harun turn 90; me turn 90 | 1.8'] },
  zo_war: { at: 'zmead', o: [0, 0], hr: 18.7, mu: 'boss', who: { me: ['zohan', 0, 5.2, 180, 'rest'], drake: ['drake', 0, -3.4, 0, 'rest', { s: 1.05 }] }, sh: [
    'wd 19 6 60 | zohan: اشتعلت الفخاخ واحدًا بعد الآخر. ومن بين الدخان خرج رجلٌ واحد. | fires 9; 0.2: pyre -7 -4 5 2.4 5; .6: pyre 7 -6 6 2.6 5; 1.0: pyre -4 -9 5 2.4 5; .2: sfx boom |',
    'lo drake L 2.5 | drake: أين رجالي؟! أين العائلات الأربع؟! | drake card; drake ex angry |',
    'ov drake me R | me: يتقاتلون. أرسلتُ إلى كلٍّ منهم رسالتك إلى الآخر. بخطّك أنت، ومن غير تزوير. | |',
    'cu drake R | drake: أنت... لستَ زوهان. | |',
    'xc me L | me: زوهان قتلتموه في الغابة من أجل ختمٍ من فضّة. وأنا جئتُ أسدّد عنه. | me ring #8a2cff 6; me black 4 |',
    'wd 12 2.4 90 | | drake aura .8; me aura .8; drake ring #ff2040 9; me ring #8a2cff 9; flash .4; bam .8; sfx roar 3 | 1.8'] },
  zo_end: { at: 'zmead', o: [0, 0], hr: 6.6, mu: 'heart', who: { me: ['zohan', 0, 2.4, 180, 'rest'], sila: ['n_sila', -.6, 0, 0, 'rest'], layan: ['n_kin', .9, .3, 0, 'rest', { s: .95 }], drake: ['drake', 5.4, -2.0, 250, 'kneel', { dark: .7, s: 1.05 }] }, sh: [
    'wd 13 4 30 | zohan: انكسرت شوكة عائلة دريك، وانتهت حرب العائلات عند هذا الحدّ. | |',
    'cu sila R | sila: انتهت... انتهت حقًّا. لا أعرف كيف أشكرك. | sila ex joy |',
    'cu me L | me: لا تشكريني. ابقَي قويّة. سأحتاج إلى دارٍ لا تسقط. | |',
    'cu layan R 1.3 | layan: هل سترحل؟ | layan ex sad |',
    'ov layan me R | me: ليس اليوم. اترك الفانوس مضاءً. | me ex joy |',
    'wd 10 3 210 | | fade 1 1.2 | 1.4',
    'bk me R 3 | zohan: وحين نام الجميع، نظرتُ إلى السماء التي سقطتُ منها. | fade 0 1.2; hr 23.4; sila hide; layan hide; drake hide; me at 0 0 200; mu void |',
    'up me L | me: هذا الضوء... أعرفه. صرتَ تُضيء سماءً كاملةً يا شهاب. | stars 14; soul 40 -60 3 |',
    'xc me R | me: استمتع بها. انكسر ختمٌ واحد، وبقيت ستّة. | me seal |',
    'lo me L 2.3 | me: وحين ينكسر السابع... سأسألك سؤالًا واحدًا: لماذا؟ | me black 5; void 0 8 -6 8 4; bam .6; sfx roar 4 .55 |',
    'wd 14 3 200 | zohan: لم يكن هذا النصر إلّا أوّل حجر. | me aura .8; fade 1 3 | 3.4'] },
};
