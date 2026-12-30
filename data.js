// Fighters and arenas. Everything here is original to this game.
// c is the colour of a fighter's power, c2 the light inside it; ult is the name of his final move
export const CH = {
  shihab: { n: 'شهاب', tag: 'حامل النواة المكسورة', sp: 'beam', spn: 'شعاع النيزك', ult: 'انهيار المجرّة', w: 1,
    forms: [{ n: 'شهاب', c: '#4fead6', c2: '#ffe9b8', m: 1 }, { n: 'الشرارة', c: '#ff8a14', c2: '#fff0a8', m: 1.25, hair: '#2a120a' }, { n: 'العاصفة', c: '#1e8cff', c2: '#e6faff', m: 1.5, hair: '#dcecff' }, { n: 'المجرّة', c: '#b03aff', c2: '#ffb8f6', m: 1.8, hair: '#1a0a34' }, { n: 'وارث الشهب', c: '#ff2a48', c2: '#ffe4d4', m: 2.2, hair: '#f6eef2' }] },
  saqr: { n: 'صقر', tag: 'وريث البرج الأحمر', sp: 'beam', spn: 'صرخة البرج', ult: 'سماءٌ من جمر', w: 1,
    forms: [{ n: 'صقر', c: '#ff5a3c', c2: '#ffd08a', m: 1.08 }, { n: 'جناح الجمر', c: '#ff6a14', c2: '#ffe07a', m: 1.45, hair: '#4a1410' }] },
  nowara: { n: 'نوّارة', tag: 'صيّادة النيازك', sp: 'rain', spn: 'مطر الحلقات', ult: 'ألف وردة وطوق', w: .84,
    forms: [{ n: 'نوّارة', c: '#ff7aa2', c2: '#ffe3a8', m: 1 }, { n: 'زهرة النار', c: '#ff5a7c', c2: '#ffc64a', m: 1.4, hair: '#ff9a86' }] },
  sakhr: { n: 'صخر', tag: 'حارس الوادي', sp: 'ball', spn: 'قلب الجبل', ult: 'قبضة الجبل', w: 1.24,
    forms: [{ n: 'صخر', c: '#e8a04a', c2: '#ffe2ac', m: 1.05 }, { n: 'البركان', c: '#ff4a1c', c2: '#ffc04a', m: 1.4, hair: '#4a160c' }] },
  kusuf: { n: 'كسوف', tag: 'آكل النجوم', sp: 'beam', spn: 'نهاية الضوء', ult: 'الليل الأخير', w: 1.1,
    forms: [{ n: 'كسوف', c: '#a64bff', c2: '#ff9ae8', m: 1.12 }, { n: 'الظلّ الكامل', c: '#ff2550', c2: '#ffb0c8', m: 1.55 }] },
  dab3: { n: 'ضبع', tag: 'زعيم صيّادي المكافآت', base: 'sakhr', sp: 'ball', spn: 'فكّ الرمال', ult: 'وليمة الرمال', w: 1.12,
    forms: [{ n: 'ضبع', c: '#ffb04a', c2: '#fff0c0', m: 1.05 }, { n: 'نهم الصحراء', c: '#ff7a1c', c2: '#ffe08a', m: 1.4 }] },
  mirror: { n: 'ظلّ شهاب', tag: 'الباب الموصد', base: 'shihab', sp: 'beam', spn: 'شعاع الصمت', ult: 'صمت المرايا', w: 1,
    forms: [{ n: 'ظلّ شهاب', c: '#9fb4d8', c2: '#ffffff', m: 1.1 }, { n: 'الموصد', c: '#c4dcff', c2: '#ffffff', m: 1.45, hair: '#f4f8ff' }] },
  rasool: { n: 'رسول الكسوف', tag: 'رسالةٌ بلا اسم', base: 'kusuf', sp: 'rain', spn: 'ألف رسالة', ult: 'ختم الأسماء', w: .96,
    forms: [{ n: 'رسول الكسوف', c: '#c0a0ff', c2: '#ffd6f0', m: 1.1 }, { n: 'الرسالة الأخيرة', c: '#ff5aa8', c2: '#ffd6f0', m: 1.45 }] },
  ramad: { n: 'رماد', tag: 'حارسة القمّة', base: 'nowara', sp: 'rain', spn: 'ثلجٌ بلا صوت', ult: 'شتاءٌ بلا نهاية', w: .88,
    forms: [{ n: 'رماد', c: '#8fd8ff', c2: '#ffffff', m: 1.12 }, { n: 'العاصفة البيضاء', c: '#b8ecff', c2: '#ffffff', m: 1.5, hair: '#ffffff' }] },
  sohail: { n: 'سُهيل', tag: 'النجم المنفيّ', base: 'saqr', sp: 'beam', spn: 'رمح الجنوب', ult: 'آخر الأفق', w: 1.02,
    forms: [{ n: 'سُهيل', c: '#5fe0d8', c2: '#ffd8a0', m: 1.12 }, { n: 'نار الجنوب', c: '#ff9a4a', c2: '#fff0c0', m: 1.52, hair: '#ffd9a0' }] },
  abur: { n: 'العَبور', tag: 'التي عبرت النهر', base: 'nowara', sp: 'rain', spn: 'خمس خطوات', ult: 'جسر المجرّة', w: .85,
    forms: [{ n: 'العَبور', c: '#ffc24a', c2: '#d8f4ff', m: 1.06 }, { n: 'الراكضة على الضوء', c: '#6fd0ff', c2: '#fff6d0', m: 1.48, hair: '#ffd870' }] },
  ghumaisa: { n: 'الغُميصاء', tag: 'قاضية السماء', base: 'ramad', sp: 'ball', spn: 'دمعة النهر', ult: 'حكم السماء', w: .92,
    forms: [{ n: 'الغُميصاء', c: '#cfc4ff', c2: '#ffffff', m: 1.14 }, { n: 'الميزان', c: '#ffe9a8', c2: '#ffffff', m: 1.6, hair: '#ffffff' }] },
};

const ring = (n, f) => Array.from({ length: n }, (_, i) => f(i, i / n * 6.283)).flat();
export const AR = {
  valley: { n: 'وادي الندى', top: '#2f6fc0', mid: '#86c6ea', low: '#d6ead8', ground: '#6fa548', grass: '#b8dc5c', rock: '#8a7a66', gem: '#ff9ab8', light: '#fff2d6', amb: '#7f9a6a', sun: '#fff6dc', flowers: 1500, trees: [['tree', 12, 26, 62], ['blossom', 9, 22, 58], ['bush', 16, 14, 60]], path: 1, slab: '#d8c8a4', dirt: .4,
    mark: T => { const B = (x, y, z) => new T.BoxGeometry(x, y, z), t = []; for (const s of [-1, 1]) t.push([B(5, 24, 5), '#d9c39a', [s * 11, 11, 0], [0, 0, 0], 1, '#fbf0d8'], [B(6, 1.4, 6), '#2f8f9d', [s * 11, 19, 0]], [new T.SphereGeometry(3.1, 14, 9, 0, 6.3, 0, 1.6), '#d9694a', [s * 11, 23, 0], [0, 0, 0], [1, 1.35, 1], '#f2b07a'], [new T.OctahedronGeometry(.8), '#ffe9a0', [s * 11, 28.4, 0]]); t.push([B(27, 5, 4.4), '#e6d3ac', [0, 20.5, 0], [0, 0, 0], 1, '#fff6e2'], [B(27.4, .9, 4.8), '#2f8f9d', [0, 18.2, 0]], [new T.TorusGeometry(7.4, 1.5, 8, 22, 3.1416), '#c9a24b', [0, 11.5, 0], [0, 0, 0], 1, '#f2d487']); return t; }, markAt: [-34, -72, 1.25, .44], markL: 5 },
  desert: { surf: 3, n: 'وادي النيازك', top: '#3a1a5e', mid: '#d8584e', low: '#ffc46b', ground: '#b0603f', rock: '#7d3540', gem: '#4fd0c6', light: '#ffdcae', amb: '#a06a8c', sun: '#fff0c4', sunD: [.55, .30, .62], pow: 1.12, cloud: 0, ridge: '#6a2f44', float: 7, trees: [['palm', 9, 24, 56]],
    mark: T => [[new T.OctahedronGeometry(9), '#1d8f93', [0, 9, 0], [.3, .2, .5], [1, 2.3, 1], '#c2fff2'], ...ring(7, (i, a) => [[new T.ConeGeometry(2.2, 15 - i % 3 * 3, 5), '#1d8f93', [Math.cos(a) * 9, 3, Math.sin(a) * 9], [Math.sin(a) * .6, 0, -Math.cos(a) * .6], 1, '#a6f6ea']]), ...ring(12, (i, a) => [[new T.DodecahedronGeometry(3 + i % 3), '#7d3540', [Math.cos(a) * 15, 0, Math.sin(a) * 15], [i, i, 0], 1, '#b8604a']])], markAt: [-30, -76, 1.5, .5], markL: 2 },
  coast: { n: 'ساحل الزجاج', top: '#2454a4', mid: '#5cc4dc', low: '#ffe6cc', ground: '#dcd29a', grass: '#c8d878', rock: '#7f98a4', gem: '#6fe8ff', light: '#fff4e0', amb: '#8fb0b8', sun: '#fff2d0', sea: 1, trees: [['palm', 14, 24, 58], ['bush', 9, 16, 50]], flowers: 500, dirt: .9, dirtC: '#ecdcae',
    mark: T => { const C = (a, b, h) => new T.CylinderGeometry(a, b, h, 14); return [[C(2.8, 4.8, 38), '#d8f0f2', [0, 18, 0], [0, 0, 0], 1, '#ffffff'], ...[0, 1, 2, 3].map(i => [C(4.5 - i * .45, 4.6 - i * .45, 2), '#e27a92', [0, 5 + i * 9, 0]]), [C(4.2, 3.4, 1), '#3d84b8', [0, 37.4, 0]], [new T.OctahedronGeometry(2.7), '#ffe9a0', [0, 41.4, 0], [0, 0, 0], [1, 1.4, 1], '#ffffff'], [new T.ConeGeometry(3.8, 3.8, 14), '#3d84b8', [0, 46.6, 0]]]; }, markAt: [-58, -46, 1.1, .6], markL: 5 },
  tower: { n: 'أطلال البرج الأحمر', top: '#1b1f45', mid: '#8a2f52', low: '#ff7a4d', ground: '#7a4a42', grass: '#d98a4a', rock: '#8f3a3f', gem: '#f2b53c', light: '#ffbf98', amb: '#7a5a90', sun: '#ffb08a', sunD: [.62, .24, .58], pow: 1.14, cloud: 1, ridge: '#4a2038', trees: [['red', 14, 24, 60]], path: 1, slab: '#b8705a', flowers: 300,
    mark: T => { const t = []; for (let i = 0; i < 8; i++) t.push([new T.CylinderGeometry(9.6 - i * .9, 10.6 - i * .9, 11, 14), i % 2 ? '#8e2f33' : '#a83f3a', [Math.sin(i) * .4, 4 + i * 10.6, 0], [0, i * .2, i > 5 ? .06 * (i - 5) : 0], 1, i % 2 ? '#c2503f' : '#dc7a52'], [new T.CylinderGeometry(10.1 - i * .9, 10.1 - i * .9, 1, 14), '#c9a24b', [Math.sin(i) * .4, 9 + i * 10.6, 0]]); for (let i = 0; i < 7; i++) t.push([new T.BoxGeometry(2.4, 4 + i % 3 * 3, 1.4), '#a83f3a', [Math.cos(i * .9) * 2.8, 86 + i % 3, Math.sin(i * .9) * 2.8], [.15, -i * .9, .2]]); return t; }, markAt: [-34, -88, 1.05, .3] },
  frost: { surf: 4, n: 'هضبة الجليد', top: '#0f3a74', mid: '#5aaede', low: '#d2ecf4', ground: '#a8c4d6', rock: '#8494a6', gem: '#ff8fb0', light: '#e2f0ff', amb: '#6685ad', sun: '#ffffff', sunD: [.40, .36, .74], pow: 1.0, cloud: 1, ridge: '#6f94b4', haze: .0075, trees: [['spine', 22, 22, 66]],
    mark: T => [...[-1, 1].flatMap(s => [[new T.BoxGeometry(5, 26, 5), '#7f93ad', [s * 11, 11, 0], [0, 0, s * -.05], 1, '#dfeaf4'], [new T.ConeGeometry(4.2, 9, 4), '#41597f', [s * 10.3, 28, 0], [0, .785, 0], 1, '#7f9cc4']]), [new T.BoxGeometry(24, 3.4, 4), '#9db0c4', [0, 21, 0], [0, 0, 0], 1, '#e6f0f8'], [new T.TorusGeometry(4.4, .6, 8, 30), '#d8c48a', [0, 30, 0]], [new T.OctahedronGeometry(2.0), '#a8e4ff', [0, 30, 0], [0, 0, 0], [1, 1.5, 1], '#ffffff']], markAt: [-28, -74, 1.3, .4] },
  void: { surf: 1, n: 'قلب الكسوف', top: '#0b0618', mid: '#3a1160', low: '#c43a80', ground: '#3f2a52', grass: '#8a5ac0', rock: '#4c2c66', gem: '#ff4a78', light: '#e2c4ff', amb: '#6b4a90', sun: '#ff9ad0', spire: 1, sunD: [.45, .34, .70], cloud: 1, gloom: .55, ridge: '#1d1030', far: 1, float: 14, pathK: 1, flowers: 260,
    mark: T => [[new T.TorusGeometry(17, 1.6, 10, 60), '#1d1130', [0, 24, 0], [0, 0, 0], 1, '#6a3aa0'], [new T.TorusGeometry(12.4, .5, 8, 50), '#c9a24b', [0, 24, 0]], ...ring(12, (i, a) => [[new T.ConeGeometry(1.5, 9, 4), '#1d1130', [Math.cos(a) * 21, 24 + Math.sin(a) * 21, 0], [0, 0, a - 1.571], 1, '#7b4bb8']])], markAt: [-32, -76, 1.35, .42], markL: 2 },
};
