"""The seven emperors of the Holy Land. The first of them follows the player's own drawing: pale violet mane, red eyes, black robe with silver lapels, fur and gold on the shoulder, a sealed book in the hand."""
import sys; sys.path[:0] = ['/home/claude/new9', '/home/claude/base']
import cast9; from cast9 import *
from cast9 import B_BACK
import heroes3; from heroes3 import *
from hero_hair import path
RED = [('#5a0408', '#d8141c', '#ff5a4a', '#ffd8c8')] * 2
def E(a, b, c, d): return [(a, b, c, d)] * 2
SEV = {
 'e_salaf': dict(d='#15121d', d2='#0b0912', ln='#34305a', ln2='#221e40', lap='#c9c6dc', lap2='#7a769c', m='#c9a24c', m2='#6a4a1c', g='#e8c878', j='#a45cff', eye=RED, skin='#e4d0d2', brow='#3a3450', hc=('#8f8cc0', '#c9c4f0', '#f4f0ff'), hair='mane', sh='fur', crown=None, book=1, chest='open', disc=1, emb='#5a4a9c'),
 'e_zalam': dict(d='#0c0c10', d2='#050507', ln='#7a1020', ln2='#3a060e', lap='#2a2a34', lap2='#14141a', m='#8a8c98', m2='#3a3c46', g='#d8dce8', j='#e8182c', eye=E('#1a1a20', '#5a5c68', '#d8dce8', '#ffffff'), skin='#cfc4c8', brow='#0c0c10', hc=('#101014', '#5a1420', '#a8a8b8'), hair='wild', sh='spike', crown='horn', emb='#a01828'),
 'e_lahab': dict(d='#5a1410', d2='#2a0806', ln='#e8641c', ln2='#8a2a0c', lap='#f0b04a', lap2='#a8601c', m='#e8a83a', m2='#7a4210', g='#ffd87a', j='#ff5a1c', eye=E('#6a1c04', '#ff7a14', '#ffd05a', '#fffbe0'), skin='#b87a54', brow='#7a1c0c', hc=('#a82414', '#ff8a2c', '#ffe08a'), hair='flame', sh='wing', crown='sun', emb='#ffb84a'),
 'e_jalid': dict(d='#dfeaf6', d2='#8fb0d8', ln='#3a62a8', ln2='#1e3a70', lap='#ffffff', lap2='#a8c8ec', m='#b8c8dc', m2='#6a84a8', g='#eef6ff', j='#5ad0ff', eye=E('#1c4a8a', '#4aa8f0', '#b8f0ff', '#ffffff'), skin='#f4e2e0', brow='#a8b8d0', hc=('#dce8f8', '#8fc8f4', '#ffffff'), hair='long', sh='plate', crown='ice', emb='#7ab8f0', fem=1),
 'e_jabal': dict(d='#4a3a26', d2='#241a10', ln='#8a6a34', ln2='#4a3818', lap='#b89a5c', lap2='#6a5430', m='#a88a50', m2='#4e3c1e', g='#dcc07a', j='#5adc7a', eye=E('#2a3a12', '#7ab03a', '#d8f08a', '#fbffe0'), skin='#8f6244', brow='#2a1e14', hc=('#3a2c20', '#8a7450', '#d8c8a0'), hair='beard', sh='plate', crown='band', emb='#dcc07a', wide=1.14),
 'e_riyah': dict(d='#1e4a48', d2='#0e2826', ln='#d8f0e4', ln2='#8fc8b8', lap='#e8fff4', lap2='#8fd0bc', m='#c8d4b0', m2='#64785a', g='#f0ffd8', j='#4affc0', eye=E('#0a4a40', '#1cc89a', '#a8ffe0', '#ffffff'), skin='#e0b492', brow='#1c5a50', hc=('#2a8a78', '#7af0d0', '#eafff8'), hair='tail', sh='wing', crown=None, emb='#a8ffe0'),
 'e_zaman': dict(d='#1c2458', d2='#0c1030', ln='#c8a04a', ln2='#6a4e1c', lap='#f0e6cc', lap2='#b8a474', m='#d8b050', m2='#6e5220', g='#fff0b8', j='#7ab0ff', eye=E('#5a4410', '#e8c04a', '#fff0a8', '#ffffff'), skin='#d8b89c', brow='#c8c4bc', hc=('#d8d4cc', '#fff0c8', '#ffffff'), hair='royal', sh='plate', crown='ring', emb='#e8c86a'),
}
def feathers(c, A, s, bn, cols, seed):  # a thick ruff of fur over the shoulder
    r = np.random.default_rng(seed)
    for k in range(3):
        for i in range(13):
            t = i / 12; z = .085 - .19 * t; x = -.055 + .045 * k; q0 = np.array([A[0] + s * x, A[1] + .078 - .022 * k - .020 * abs(t - .5), A[2] + z + r.uniform(-.006, .006)]); o = nrm(np.array([s * (.85 + .2 * k), .42 - .52 * k + r.uniform(-.15, .15), (.5 - t) * 1.1])); L = r.uniform(.085, .125) + .012 * k; nr = nrm(np.cross(o, [0, .2, 1.]) if s > 0 else np.cross([0, .2, 1.], o)); w = .019
            c.solid(plate([(-w * .6, -.01), (-w, L * .35), (-w * .55, L * .7), (r.uniform(-.006, .006), L), (w * .6, L * .66), (w, L * .3), (w * .6, -.01)], q0, bn, nr, .012, o), cols[(i + k) % len(cols)], 0)
def figure(n):
    K = SEV[n]; D, D2, LN, LN2, LP, LP2, M, M2, G, J = (K[k] for k in ('d', 'd2', 'ln', 'ln2', 'lap', 'lap2', 'm', 'm2', 'g', 'j')); fem = K.get('fem'); wd_ = K.get('wide', 1.)
    b = vb.Body(leg=1.24, torso=1.08, arm=1.10, sh=1.06, hip=.96, waist=.92, thick=(.94, .92, .98, .96)) if fem else vb.Body(leg=1.30, torso=1.18, arm=1.18, sh=1.56 * wd_, hip=.94 * wd_, waist=1.02 * wd_, depth=1.12 * wd_, thick=(1.28 * wd_, 1.22 * wd_, 1.12, 1.10), neck=1.24 * wd_, bust=.1, musc=1.1, hand=1.08, foot=1.05)
    z = Zones(b); W, NK, CH = z.W, z.NK, z.CH; fo = dict(skin=K['skin'], blush='#b06a70', eye=K['eye'], pupil='slit', browc=K['brow'], lashc='#16121a', smile=-1, eglow=1., **(dict(under=K['skin']) if K.get('chest') else {}))
    c = Char(n, b, fo); op = K.get('chest') == 'open'
    # under robe, crossed; open on the breast for the first of them
    in_ = torso(z, W - .03, .05, 40, .035, .10, opened=(lambda y: 1 + 17 * ss(CH - .07, NK, y)) if op else None); c.add(shell(b, in_, .005, 0, 1, .006), brush(D2, (CH, W, D), [(0, .006, G, 1)], None, (28, .22, 2)), 'A')
    ln = legs(z, .90); c.add(shell(b, ln, lambda f, p: .007 + .010 * ss(.1, .3, f['leg']) * ss(.7, .5, f['leg']), 0, 2, .006), brush(D2, None, [], None, (26, .24, 3)), 'A')
    bt = boots(b, .50, .012); c.add(bt, brush(D, (.6, .1, D2), [(0, .012, G, 1), (.018, .022, M2, 1)], None, (30, .2, 3)), 'A')
    for s in (-1, 1):  # wide sleeves over a bound wrist
        c.add(shell(b, arms(.70, .985, s), .006, 0, 2, .006), brush(D2, None, [(0, .008, M, 1), (.022, .026, M, 1)], lambda i, f, e: i.put(band((f['arm'] * 46) % 1 - .5, .10, .04), M2, .6), (30, .2, 2)), 'A')
        c.add(shell(b, arms(.04, .90, s), lambda f, p: .012 + .085 * ss(.44, .90, f['arm'])**1.5, 0, 2, .010), brush(D, None, [(0, .014, LP), (.014, .019, G, 1), (.030, .033, M2, 1)], lambda i, f, e: (i.grad(ss(.45, .90, f['arm']) * .8, LN), i.put(band(np.sin(f['arm'] * 34 + 2.5 * np.sin(f['pos'][..., 1] * 44)), .05, .03) * ss(.05, .07, e) * ss(.55, .75, f['arm']) * .55, K['emb'])), (24, .22, 3)), (420, 300))
    # the outer robe on the body, with broad lapels that cross low
    op_ = lambda y: 7 + (34 if op else 26) * ss(W + .02, NK, y); co = shell(b, torso(z, W - .02, .02, 50, -.006, .06, opened=op_), .017, 0, 3, .010)
    def star(i, f, e):
        x, y = f['pos'][..., 0], f['pos'][..., 1]; back = f['pos'][..., 2] < 0; r = np.hypot(x, y - CH); i.put(back * band(r - .105, .0035, .001), M, 1); i.put(back * band(r - .088, .0016, .001), M, 1); i.put(back * ss(.001, -.001, starN(x, y - CH, .080, 8, .5)), K['emb'], .2, .5)
    c.add(co, brush(D, (NK, W, D2), [(0, .034, LP), (.034, .040, G, 1), (.052, .055, M2, 1)], star, (24, .2, 4)), 'A2')
    cl = shell(b, lambda f, p: np.minimum.reduce([p.v[:, 1] - (NK - .025), NK + (.125 if op else .085) - .085 * ss(95, 25, az(p.v)) - p.v[:, 1], (az(p.v) - 26) * .002]), lambda f, p: .018 + .050 * ss(NK, NK + .11, p.v[:, 1]), 0, 1, .008); c.add(cl, brush(LP, (NK + .1, NK, LP2), [(0, .008, G, 1)], None, None), (300, 150))
    rad = Rad([b.body, co]); bl = belt(b, rad, W - .014, .084, .004, .016); c.add(bl, brush(D2, None, [], lambda i, f, e: (i.put(ss(.15, .09, np.minimum(f['V'], 1 - f['V'])), G, 1), i.put(band(np.sin(f['S'] * 80) * .22 + f['V'] - .5, .05, .02), M, 1)), None), (420, 60)); zf = float(rad(W - .02, 0))
    c.solid(ring((0, W - .012, zf + .020), .052, .0085, 'hips', (0, 0, 1), 32, 8), G, 1.)
    if K.get('disc'):  # the two drops that chase each other
        a = np.linspace(0, 2 * np.pi, 28, endpoint=False); c.solid(plate([(.046 * np.cos(q), .046 * np.sin(q)) for q in a], (0, W - .012, zf + .014), 'hips', d=.010), '#efeaf6', .1, .15); t1 = np.linspace(np.pi / 2, 3 * np.pi / 2, 14); t2 = np.linspace(-np.pi / 2, np.pi / 2, 9); t3 = np.linspace(np.pi / 2, -np.pi / 2, 9)
        P = [(.046 * np.cos(q), .046 * np.sin(q)) for q in t1] + [(.023 * np.cos(q + np.pi) , -.023 + .023 * np.sin(q + np.pi) * -1) for q in t2][::1] + [(.023 * np.cos(q), .023 - .023 * np.sin(q) * 1) for q in t3][::-1]
        c.solid(plate(P, (0, W - .012, zf + .022), 'hips', d=.005), '#120e1c', .1); [c.solid(gem((0, W - .012 + d * .023, zf + .029), .0065, 'hips', h=.6), q, 0, .2) for d, q in ((1, '#efeaf6'), (-1, '#120e1c'))]
        for s in (-1, 1): [c.solid(plate([(0, -.010), (.050 - .008 * k, .004), (0, .012)], (s * .058, W - .012 + (.022 - .022 * k), zf + .010), 'hips', (s * .3, 0, 1), .008, (0, 1, 0)) if s > 0 else plate([(0, -.010), (0, .012), (-.050 + .008 * k, .004)], (s * .058, W - .012 + (.022 - .022 * k), zf + .010), 'hips', (s * .3, 0, 1), .008, (0, 1, 0)), M, 1.) for k in range(3)]
    else: c.solid(plate(poly_star(8, .050, .62), (0, W - .012, zf + .014), 'hips', d=.014), M, 1.); c.solid(gem((0, W - .012, zf + .030), .024, 'hips', h=.9), J, 0, .9)
    # the long skirts of the coat and two silver falls in front
    def hem(i, f, e): i.put(band(e - .040, .005, .002), M, 1); i.put(band(np.sin(f['U'] * 60) * .010 + e - .064, .0030, .002) * ss(.30, .5, f['V']), M, 1); i.grad(ss(.45, 1.05, f['V']) * .75, LN)
    rob = lined(brush(D, (W, .20, D2), [(0, .014, LP), (.014, .019, G, 1)], hem, None), LN)
    for q, a0, a1, y1 in (('r0', 20, 98, .12), ('r1', 94, 182, .05), ('r2', 178, 266, .05), ('r3', 262, 340, .12)): p, ch = panel(b, rad, q, a0, a1, W - .03, y1, (.012, .20), (2.3, .018), 14, 11, 4, tip=lambda u: -.08 * np.sin(u * np.pi), wide=.14); c.add(twosided(p), rob, (340, 260), ch=ch)
    fal = lined(brush(LP, (W, .3, LP2), [(0, .009, G, 1)], lambda i, f, e: i.put(band(np.abs(f['U'] - .5) - .22, .014, .006), M2, .8), None), LN2)
    for q, a0, a1 in (('f0', -20, -3), ('f1', 3, 20)): p, ch = panel(b, rad, q, a0, a1, W - .05, z.KN - .22, (.018, .062), (1., .006), 6, 10, 3, tip=lambda u: -.09 * np.sin(u * np.pi), wide=.03); c.add(twosided(p), fal, (140, 260), ch=ch)
    def back(i, f, e):
        x, y = f['U'] - .5, f['V']; r = np.hypot(x, (y - .46) * 1.5); i.put(band(r - .30, .010, .003), G, 1); i.put(band(r - .25, .004, .002), M, 1); i.put(ss(.003, -.003, starN(x, (y - .46) * 1.5, .235, 8, .52)), K['emb'], .2, .45); i.grad(ss(.60, 1.05, y + .10 * nz(f['pos'], 9, 2)) * .85, J)
    p, ch = cape(b, 'k', NK - .010, .030, .220 * (.8 if fem else wd_), .62, b.Q['chest'][2] - .160, -.62, 4, 6, 19, 17, (4.2, .024), .06); c.add(p, lined(brush(D, (NK, .22, LN2), [(0, .018, G, 1), (.024, .029, M2, 1)], back, None), LN), (420, 300), ch=ch, par='chest')
    # shoulders
    for s in (-1, 1):
        S_ = 'L' if s > 0 else 'R'; A = b.Q['ar' + S_]; bn = 'cl' + S_; k_ = .74 if fem else 1.
        if K['sh'] == 'fur':
            feathers(c, A, s, bn, ['#1a1624', '#0e0b16', '#2a2438'], 7 + s)
            for k in range(3): L = .19 - .035 * k; o_ = nrm(np.array([s * (.75 - .2 * k), .10 - .42 * k, .55])); q0 = np.array([A[0] + s * (-.02 + .012 * k), A[1] + .070 - .045 * k, A[2] + .098]); nr = nrm(np.cross(o_, [0, 1, .1]) * (-s) + np.array([0, 0, 1.6])); c.solid(plate([(-.014, -.02), (-.030, L * .3), (-.012, L * .72), (.010, L), (.016, L * .62), (.022, L * .25), (.014, -.02)], q0, bn, nr, .013, o_), [M, G, M][k], 1.)
            c.solid(gem((A[0] - s * .010, A[1] + .052, A[2] + .112), .017, bn, (0, .2, 1), 1.), J, 0, .9)
        elif K['sh'] == 'plate':
            for k in range(3): c.solid(plate([(x * k_, y * k_) for x, y in [(-.150, -.010), (-.110, .070), (0, .098), (.110, .070), (.150, -.010), (.080, -.050), (0, -.066), (-.080, -.050)]], (A[0] + s * (.036 + .030 * k) * k_, A[1] + (.080 - .050 * k) * k_, A[2]), bn if k < 2 else 'ar' + S_, nrm(np.array([s * (.62 + .28 * k), .78 - .30 * k, 0])), .020, (s * (.78 - .30 * k), -(.62 + .28 * k), 0)), [M, D, M][k], [1., .5, 1.][k]); c.solid(plate([(x * k_, y * k_) for x, y in [(-.150, -.006), (-.082, -.046), (0, -.064), (.082, -.046), (.150, -.006), (.082, -.058), (0, -.078), (-.082, -.058)]], (A[0] + s * (.040 + .030 * k) * k_, A[1] + (.084 - .050 * k) * k_, A[2]), bn if k < 2 else 'ar' + S_, nrm(np.array([s * (.62 + .28 * k), .78 - .30 * k, 0])), .022, (s * (.78 - .30 * k), -(.62 + .28 * k), 0)), G, 1.)
            c.solid(gem((A[0] + s * .050 * k_, A[1] + .085 * k_, A[2] + .070 * k_), .024 * k_, bn, (s * .4, .5, 1), 1.1), J, 0, .9)
        elif K['sh'] == 'wing':
            for i in range(9):
                t = i / 8; an = np.radians(20 + 66 * t); L = .13 + .15 * np.sin(t * np.pi * .75 + .55); q0 = np.array([A[0] + s * (-.010 + .010 * t), A[1] + .080, A[2] + .080 - .165 * t]); o_ = nrm(np.array([s * np.cos(an) * .95, np.sin(an) * .95, -.18 - .42 * t])); nr = nrm(np.cross(o_, [0, .3, 1.]) if s > 0 else np.cross([0, .3, 1.], o_)); c.solid(plate([(-.016, 0), (-.031, L * .5), (-.008, L), (.018, L * .84), (.026, L * .4), (.014, 0)], q0, bn, nr, .010, o_), [M, LP, G][i % 3], .9)
            c.solid(gem((A[0] + s * .020, A[1] + .074, A[2] + .100), .022, bn, (s * .3, .4, 1), 1.1), J, 0, .9)
        else:
            for k in range(3): c.solid(plate([(-.120, -.01), (-.09, .06), (0, .085), (.09, .06), (.120, -.01), (0, -.055)], (A[0] + s * (.036 + .032 * k), A[1] + .074 - .050 * k, A[2]), bn if k < 2 else 'ar' + S_, nrm(np.array([s * (.62 + .28 * k), .78 - .30 * k, 0])), .020, (s * (.78 - .30 * k), -(.62 + .28 * k), 0)), [D, M2, D][k], .8)
            for i in range(5): t = i / 4; L = .19 - .10 * abs(t - .4); o_ = nrm(np.array([s * (.55 + .2 * t), .80, .35 - .9 * t])); nr = nrm(np.cross(o_, [0, .1, 1.]) if s > 0 else np.cross([0, .1, 1.], o_)); c.solid(plate([(-.020, 0), (-.016, L * .5), (0, L), (.014, L * .45), (.020, 0)], (A[0] + s * .030, A[1] + .088, A[2] + .075 - .15 * t), bn, nr, .016, o_), [M, M2][i % 2], 1.)
            c.solid(gem((A[0] + s * .040, A[1] + .080, A[2] + .080), .020, bn, (s * .3, .5, 1), 1.1), J, 0, 1.)
    # what they wear on the head
    S = b.M['head'][0, 0]; hp = lambda q: (np.asarray(q) - vb.J0['head']) * S + b.Q['head']; cr = K['crown']
    def spike(a, el, L, w, col, bend=0., rise=1., out=.34, met=1., glow=0., r_=.042): q0 = on_(a, el, r_); o_ = nrm((q0 - np.array([0, 1.52, -.05])) * [1, 0, 1]); u = nrm(o_ * out + [0, rise, 0]); nr = nrm(o_ - u * (o_ @ u)); c.solid(plate([(x * S, y * S) for x, y in [(-w, -.008), (-w * 1.1 + bend * .3, L * .3), (-w * .5 + bend * .7, L * .65), (bend, L), (w * .5 + bend * .6, L * .6), (w * 1.1 + bend * .25, L * .28), (w, -.008)]], hp(q0), 'head', nr, .013, u), col, met, glow)
    if cr in ('sun', 'band', 'ice', 'ring'): c.solid(tube([hp(on_(a, 38 - abs(a) * .10, .042)) for a in range(-180, 181, 15)], .0100, 'head', 6, 44), G, 1.)
    if cr == 'sun':
        for k, a in enumerate(range(-90, 91, 15)): spike(a, 42 - abs(a) * .1, .085 + .055 * np.cos(np.radians(a)) + (.02 if k % 2 == 0 else 0), .014, [G, M][k % 2])
    if cr == 'ice':
        for k, a in enumerate(range(-80, 81, 20)): spike(a, 42 - abs(a) * .1, .075 + .075 * np.cos(np.radians(a)) * (1 if k % 2 == 0 else .6), .013, ['#a8e4ff', '#eaf8ff'][k % 2], met=.2, glow=.5)
    if cr == 'band': c.solid(tube([hp(on_(a, 45 - abs(a) * .10, .042)) for a in range(-180, 181, 15)], .0120, 'head', 6, 44), M2, 1.); [spike(a, 42, .055, .020, M, met=1.) for a in (-60, -30, 0, 30, 60)]
    if cr == 'horn':
        for s in (-1, 1): P = [hp(on_(s * 48, 44, .028)), hp(on_(s * 58, 50, .075) + [0, .02, -.01]), hp(on_(s * 66, 52, .120) + [0, .060, -.02]), hp(on_(s * 62, 60, .125) + [0, .125, .00]), hp(on_(s * 50, 66, .105) + [0, .185, .03])]; c.solid(tube(P, .024 * S, 'head', 8, 20, taper=.96), M2, .7)
    if cr == 'ring': c.solid(ring(hp(np.array([0, 1.66, -.13])), .155 * S, .008 * S, 'head', (0, .05, 1), 48, 6), G, 1.); [c.solid(plate([(x * S, y * S) for x, y in [(-.010, 0), (0, .060 if i % 3 == 0 else .034), (.010, 0), (0, -.012)]], hp(np.array([.160 * np.sin(i * np.pi / 6), 1.66 + .160 * np.cos(i * np.pi / 6), -.13])), 'head', (0, .05, 1), .008, (np.sin(i * np.pi / 6), np.cos(i * np.pi / 6), 0)), [G, M][i % 3 > 0], 1.) for i in range(12)]
    if cr in ('sun', 'ice', 'band', 'ring'): c.solid(gem(hp(on_(0, 40, .062)), .0165, 'head', (0, .25, 1), 1.3), J, 0, 1.)
    if K.get('book'):  # sealed with gold corners; the two drops burn on its cover
        H_ = b.Q['haL']; F_ = b.Q['fiL']; o = nrm(F_ - H_); nr = nrm(np.array([0, 0, 1.]) - o * o[2]); sd = np.cross(o, nr); ct = H_ + o * .13 + nr * .038; Rf = lambda hw, hl: [(-hw, -hl), (-hw, hl), (hw, hl), (hw, -hl)]
        c.solid(plate(Rf(.088, .118), ct + nr * .020, 'haL', nr, .008, o), '#1a1330', .2); c.solid(plate(Rf(.088, .118), ct - nr * .020, 'haL', nr, .008, o), '#1a1330', .2); c.solid(plate(Rf(.082, .112), ct, 'haL', nr, .034, o), '#e8dcc0'); c.solid(plate(Rf(.010, .118), ct - sd * .086, 'haL', nr, .048, o), '#0e0a1c', .2)
        for x in (-1, 1):
            for y in (-1, 1): c.solid(plate([(0, 0), (-x * .034, 0), (-x * .012, -y * .012), (0, -y * .034)][::(1 if x * y > 0 else -1)], ct + nr * .026 + sd * x * .088 + o * y * .118, 'haL', nr, .008, o), G, 1.)
        c.solid(ring(ct + nr * .027, .036, .0035, 'haL', nr, 28, 6), '#c8a0ff', 0, 1.); a = np.linspace(.3, 3.4, 12); [c.solid(tube([ct + nr * .028 + (sd * np.cos(q + d) + o * np.sin(q + d)) * (.007 + .0065 * q) for q in a], .0045, 'haL', 5, 14, taper=.8), '#e8d4ff', 0, 1.) for d in (0, np.pi)]
    hid = [lambda f, p: ln(f, p) - .014, lambda f, p: f['leg'] - .56, lambda f, p: np.where(f['isarm'] > .02, (f['arm'] - .14) * (f['arm'] < .95) - (f['arm'] >= .95), np.where((az(p.v) < 44) & (p.v[:, 1] > CH - .10), -1, np.minimum(p.v[:, 1] - W - .03, NK - .09 - p.v[:, 1])))]
    return c, None, None, hid
import hair2; on_ = hair2.on
def H_mane(s, seed=41, length=1.35, spread=1.16, spikes=1.8, puff=1.0):  # a wild spiked crown over a long fall behind
    k_ = spikes / 1.8; h = H_men(s, seed, spikes=spikes, puff=.016, length=1.45, nape=.8, crown=((-10, 60, -16, 54, -20, 40, .075 * k_, .034), (12, 60, 18, 54, 24, 42, .082 * k_, .034), (0, 64, 0, 60, 2, 48, .095 * k_, .032), (-28, 54, -40, 42, -50, 26, .066 * k_, .030), (30, 54, 42, 42, 52, 28, .070 * k_, .030))); r = h.r; C = s.C; k0 = len(h.L)
    def f(v, t, l): d = v - C; k = ss(.18, 1., t); y = np.where(d[:, 1] < 0, d[:, 1] * (1 + (length - 1) * k), d[:, 1]); return C + np.stack([d[:, 0] * (1 + (spread - 1) * k), y, d[:, 2] * (1 + puff * k)], 1)
    h.strands(pick('B', B_BACK), f); lg = h.L[k0:]; chain_by_x(h, s, lg); tint_cols(h, r)
    for d in (-1, 1):
        for a, y, w in ((58, .22, .018), (72, .30, .020), (84, .34, .020)): h.lock([h.on(d * a * .8, 54, .020), h.on(d * a, 26, .034), h.on(d * a * 1.03, 0, .030), h.on(d * a, -24, .026), h.on(d * a * .96, -26, .030) + [d * .012, -.05 - y * .5, .020], h.on(d * a * .92, -26, .034) + [d * .030, -.06 - y, .034]], w, .30, 18, peak=.40, root=.45, col=int(r.integers(0, 4)))
    return h
from emperor import royal
HAIR = {'mane': lambda s: H_mane(s), 'wild': lambda s: H_men(s, 33, spikes=1.4, length=1.7, nape=1.3, puff=.014, crown=((-10, 60, -16, 50, -20, 30, .058, .032), (10, 60, 16, 50, 22, 30, .060, .032), (0, 62, 0, 54, 2, 36, .068, .030))), 'flame': lambda s: H_mane(s, 43, .50, 1.10, 2.4, .5), 'long': lambda s: H_long(s, 23, length=1.25, bangs='A', tails=True), 'beard': lambda s: beard(H_knot(s, [(0, .118, -.050)], 4, front='A', n=34, az0=14, buns=.034, w=.021), s, L=.130, n=19, w=.019), 'tail': lambda s: H_knot(s, [(0, .090, -.098)], 6, front='C', tail=('pn', TAIL, 26, .056, .028), side=((-66, .10, .018), (66, .10, .018))), 'royal': lambda s: beard(royal(s), s, L=.090, n=17)}
for n_, K_ in SEV.items():
    fem = K_.get('fem'); face_ = dict(skin=K_['skin'], tilt=.09, lw=1.8, browc=K_['brow'], eglow=1.) if fem else dict(skin=K_['skin'], eh=.82, tilt=.17, lw=2.0, bw=3.0, btilt=.15, jaw=.007, jw=.07, browc=K_['brow'], eglow=1.)
    if K_['hair'] in ('beard', 'royal'): face_['mark'] = both_(scalp(K_['hc'][0], .066), aged(.5))
    PEOPLE[n_] = dict(base='A' if fem else 'C', fn=(lambda n=n_: (globals().update(Char=C9, brush=brush9), figure(n))[1]), hc=K_['hc'], face=face_, hair=HAIR[K_['hair']])
if __name__ == '__main__':
    import traceback, time
    for n in sys.argv[1:]:
        try:
            t0 = time.time(); c, P9 = make(n); a, m, l = PEOPLE[n]['hc']; d = '#%02x%02x%02x' % tuple(int(v * .5) for v in hexc(a)[::-1]); hc = (d, a, l, m); sheet9(c, P9, '/tmp/e_a.png', ((0, None, None), (-.7, None, None), (3.14, None, None)), W=430, H=900, hc=hc); head9(c, P9, '/tmp/e_b.png', (0, -.75), sp=.74, dy=.0, hc=hc); A, B = cv2.imread('/tmp/e_a.png'), cv2.imread('/tmp/e_b.png'); w = B.shape[1] // 2; B = cv2.vconcat([B[:, :w], B[:, w:]]); B = cv2.resize(B, (int(B.shape[1] * 900 / B.shape[0]), 900), interpolation=cv2.INTER_AREA); cv2.imwrite(f'/tmp/{n}.png', cv2.hconcat([A, B])); print(n, 'ok', round(time.time() - t0), 's', flush=True)
        except Exception: print('FAIL', n); traceback.print_exc()
