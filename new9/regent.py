"""The Celestial Emperor, third form, from the written brief: thorned dark crown, loose silver hair, crimson-lined coat, wings on the shoulders, a radiant star on the breast."""
import sys; sys.path[:0] = ['/home/claude/new9', '/home/claude/base']
import cast9; from cast9 import *
import heroes3; from heroes3 import *
from emperor import royal
BK, BK2, CR, CR2, BZ, BZ2, GO, HOT, RUBY = '#231a1c', '#120d10', '#8a1a22', '#4a0c14', '#b07a34', '#5e3c18', '#dba645', '#ffcf6a', '#e0182c'
def fan(i, x, y, cx, cy, sx, a0, a1, r0, r1, w=1., col=BZ, n=11):  # a spread wing: feathers in three rows about a root
    X, Y = (x - cx) * sx, y - cy; r = np.hypot(X, Y); a = np.arctan2(Y, X); t = (a - a0) / (a1 - a0); L = r1 * (.62 + .38 * np.sin(np.clip(t, 0, 1) * np.pi * .8 + .5)); on = ss(0, .02, t) * ss(1, .98, t) * ss(r0, r0 + .006, r)
    for k, q in enumerate((1., .70, .42)):
        f = (t * (n - 2 * k)) % 1; tip = L * q * (1 - .13 * (2 * f - 1)**2); m = on * ss(tip + .001, tip - .001, r) * w; i.put(m, [BZ2, BZ, GO][k] if col == BZ else col, .9); i.put(m * (np.abs(f - .5) < .045), BZ2 if k else BZ, .8); i.put(m * ss(.10, .03, np.minimum(f, 1 - f)), BK2)
def regent():
    b = vb.Body(leg=1.30, torso=1.20, arm=1.20, sh=1.64, hip=.94, waist=1.06, depth=1.14, thick=(1.32, 1.28, 1.14, 1.10), neck=1.30, bust=.1, musc=1.1, hand=1.10, foot=1.06); z = Zones(b); W, NK, CH = z.W, z.NK, z.CH
    fo = dict(skin='#dcb79c', blush='#b06a58', eye=[('#7a4204', '#f0a010', '#ffe05a', '#fffbe0'), ('#1c120e', '#4a3222', '#8a6a4a', '#d8c8b0')], pupil='slit', browc='#6c6872', lashc='#1a1416', smile=-1, eglow=.8)
    c = Char('emperor', b, fo)
    in_ = torso(z, W - .03, .05, 34, .035, .10); c.add(shell(b, in_, .005, 0, 1, .006), brush('#2c1a1c', (CH, W, BK2), [(0, .007, GO, 1)], None, (28, .22, 2)), 'A')
    ln = legs(z, .84); c.add(shell(b, ln, lambda f, p: .008 + .010 * ss(.1, .3, f['leg']) * ss(.7, .5, f['leg']), 0, 2, .006), brush('#191216', None, [], None, (26, .26, 3)), 'A')
    bt = boots(b, .58, .016); c.add(bt, brush(BK, (.6, .1, BK2), [(0, .014, GO, 1), (.019, .024, BZ2, 1)], lambda i, f, e: (i.put(ss(.022, .017, f['pos'][..., 1]), BZ2, 1), i.put(ss(b.Q['ftL'][2] + .10, b.Q['ftL'][2] + .12, f['pos'][..., 2]) * ss(.078, .062, f['pos'][..., 1]), BZ, 1)), (30, .2, 3)), 'A')
    for s in (-1, 1):
        S_ = 'L' if s > 0 else 'R'; K = b.Q['sh' + S_]; A = b.Q['ar' + S_]; bn = 'cl' + S_
        c.solid(plate([(-.05, .05), (0, .10), (.05, .05), (.036, -.05), (0, -.085), (-.036, -.05)], (K[0], K[1] + .006, K[2] + .072), 'sh' + S_, (s * .12, .1, 1), .016), BZ, 1.); c.solid(gem((K[0], K[1] + .012, K[2] + .088), .016, 'sh' + S_, (s * .1, .1, 1), 1.2), RUBY, 0, .8)
        c.add(shell(b, arms(.10, .72, s), lambda f, p: .012 + .014 * ss(.35, .66, f['arm']), 0, 2, .008), brush(BK, None, [(0, .010, GO, 1)], None, (40, .24, 2)), 'A')
        c.add(shell(b, arms(.62, .975, s), lambda f, p: .022 + .018 * ss(.76, .62, f['arm']) - .004 * ss(.9, .97, f['arm']), 0, 2, .010), brush(BZ, None, [(0, .010, GO, 1), (.015, .019, BK2)], lambda i, f, e: i.put(band(np.sin(f['arm'] * 60 + 3 * np.sin(f['pos'][..., 1] * 60)), .12, .06) * ss(.02, .03, e) * .9, BZ2, 1), None, None, 1.), (240, 200))
        # great shoulder pieces: dark plate below, a rising wing of bronze above
        for k in range(3):
            y0 = .050 - .050 * k; c.solid(plate([(-.150, -.010), (-.110, .070), (0, .098), (.110, .070), (.150, -.010), (.080, -.050), (0, -.066), (-.080, -.050)], (A[0] + s * (.040 + .030 * k), A[1] + y0 + .030, A[2]), bn if k < 2 else 'ar' + S_, nrm(np.array([s * (.62 + .28 * k), .78 - .30 * k, 0])), .018, (s * (.78 - .30 * k), -(.62 + .28 * k), 0)), [BK, '#3a2222', BK][k], .75)
            c.solid(plate([(-.150, -.006), (-.082, -.046), (0, -.064), (.082, -.046), (.150, -.006), (.082, -.058), (0, -.078), (-.082, -.058)], (A[0] + s * (.044 + .030 * k), A[1] + y0 + .034, A[2]), bn if k < 2 else 'ar' + S_, nrm(np.array([s * (.62 + .28 * k), .78 - .30 * k, 0])), .020, (s * (.78 - .30 * k), -(.62 + .28 * k), 0)), GO, 1.)
        for i in range(8):
            t = i / 7; an = np.radians(30 + 62 * t); L = .105 + .135 * np.sin(t * np.pi * .75 + .55); q0 = np.array([A[0] + s * (-.010 + .010 * t), A[1] + .088, A[2] + .080 - .165 * t]); o_ = nrm(np.array([s * np.cos(an) * .95, np.sin(an) * .95, -.18 - .42 * t])); nr = nrm(np.cross(o_, [0, .3, 1.]) if s > 0 else np.cross([0, .3, 1.], o_)); c.solid(plate([(-.016, 0), (-.031, L * .5), (-.008, L), (.018, L * .84), (.026, L * .4), (.014, 0)], q0, bn, nr, .010, o_), [BZ, GO][i % 2], 1.)
        c.solid(gem((A[0] + s * .020, A[1] + .074, A[2] + .108), .022, bn, (s * .3, .4, 1), 1.1), RUBY, 0, .8); c.solid(ring((A[0] + s * .020, A[1] + .074, A[2] + .104), .029, .006, bn, (s * .3, .4, 1), 20, 6), GO, 1.)
    # breastplate: a star that shines from a golden heart
    tp = shell(b, torso(z, W + .005, .03, 40, -.040, .0), lambda f, p: .020, 0, 3, .010)
    def chest(i, f, e):
        x, y = f['pos'][..., 0], f['pos'][..., 1] - CH - .004; fr = f['pos'][..., 2] > 0; r = np.hypot(x, y); a = np.arctan2(y, x)
        i.put(((np.abs(x) / .135 + np.abs(y + .01) / .185) < 1) * fr, BZ2, 1); i.put(band(np.abs(x) / .135 + np.abs(y + .01) / .185 - 1, .035, .01) * fr, GO, 1); i.put(band(r - .078, .0035, .001) * fr, BZ, 1); i.put((np.abs(np.sin(a * 12)) > .90) * ss(.052, .056, r) * ss(.078, .074, r) * fr, BZ, 1); i.put(ss(.0010, -.0010, starN(x, y, .118, 4, .22)) * fr, GO, 1); i.put(ss(.0010, -.0010, starN(*(lambda c_, s_: (x * c_ - y * s_, x * s_ + y * c_))(.7071, .7071), .080, 4, .24)) * fr, BZ, 1)
    c.add(tp, brush(BK, (CH + .1, W, BK2), [(0, .012, GO, 1), (.017, .020, BZ2, 1)], chest, (24, .2, 4)), 'A2')
    fz = lambda y: max(p[2] for p in tp.v[(np.abs(tp.v[:, 0]) < .03) & (np.abs(tp.v[:, 1] - y) < .04)]); c.solid(gem((0, CH + .004, fz(CH) + .006), .026, 'chest', h=.9), HOT, 0, 1.); c.solid(ring((0, CH + .004, fz(CH) + .006), .032, .006, 'chest', (0, 0, 1), 24, 6), GO, 1.)
    rad = Rad([b.body, tp]); bl = belt(b, rad, W - .016, .082, .004, .016); c.add(bl, brush(BK2, None, [], lambda i, f, e: (i.put(ss(.15, .09, np.minimum(f['V'], 1 - f['V'])), GO, 1), i.put(band(np.sin(f['S'] * 90) * .22 + f['V'] - .5, .05, .02), BZ, 1)), None), (420, 60)); zf = float(rad(W - .02, 0)); c.solid(plate(poly_star(8, .070, .62), (0, W - .016, zf + .014), 'hips', d=.016), GO, 1.); c.solid(gem((0, W - .016, zf + .032), .026, 'hips', h=.9), RUBY, 0, .8)
    # long dark coat over crimson
    def hem(i, f, e): i.put(band(e - .040, .006, .002), BZ, 1); i.put(band(np.sin((f['U']) * 60) * .010 + e - .064, .0035, .002) * ss(.30, .5, f['V']), BZ, 1)
    rob = lined(brush(BK, (W, .20, BK2), [(0, .014, GO, 1), (.020, .024, BZ2, 1)], hem, None), CR)
    for n, a0, a1, y1 in (('r0', 22, 98, .14), ('r1', 94, 182, .07), ('r2', 178, 266, .07), ('r3', 262, 338, .14)): p, ch = panel(b, rad, n, a0, a1, W - .03, y1, (.012, .19), (2.1, .016), 14, 11, 4, tip=lambda u: -.07 * np.sin(u * np.pi), wide=.13); c.add(twosided(p), rob, (340, 260), ch=ch)
    ap = lined(brush(CR, (W, .4, CR2), [(0, .012, GO, 1), (.017, .021, BZ2, 1)], lambda i, f, e: i.put(ss(.004, -.004, starN((f['U'] - .5) * .30, (f['V'] - .52) * .62, .085, 8, .55)), GO, 1), None), CR2)
    p, ch = panel(b, rad, 'f0', -19, 19, W - .06, z.KN - .26, (.016, .055), (1., .006), 7, 10, 3, tip=lambda u: -.11 * np.sin(u * np.pi), wide=.03); c.add(twosided(p), ap, (240, 260), ch=ch)
    def wings(i, f, e):
        x, y = f['U'], f['V']
        for d in (-1, 1): fan(i, x * .9, -y * 1.35, .45 + d * .03, -.42, d, -.75, 1.05, .02, .44)
        i.put(ss(.004, -.004, starN(x * .9 - .45, -y * 1.35 + .42, .075, 8, .5)), GO, 1); i.put(ss(.55, 1.05, y + .12 * nz(f['pos'], 9, 2)) * .75, '#c0281c')
    p, ch = cape(b, 'k', NK - .010, .030, .230, .66, b.Q['chest'][2] - .165, -.66, 4, 6, 19, 17, (4.2, .024), .06); c.add(p, lined(brush(CR, (NK, .22, CR2), [(0, .018, GO, 1), (.024, .029, BZ2, 1)], wings, None), BK), (420, 300), ch=ch, par='chest')
    cl = shell(b, lambda f, p: np.minimum.reduce([p.v[:, 1] - (NK - .025), NK + .105 - .085 * ss(95, 25, az(p.v)) - p.v[:, 1], (az(p.v) - 26) * .002]), lambda f, p: .020 + .045 * ss(NK, NK + .10, p.v[:, 1]), 0, 1, .008); c.add(cl, brush(CR, None, [(0, .009, GO, 1)], None, None), (300, 150))
    # crown of dark thorns on a band of gold, each thorn bent like a flame
    S = b.M['head'][0, 0]; hp = lambda q: (np.asarray(q) - vb.J0['head']) * S + b.Q['head']
    c.solid(tube([hp(on_(a, 38 - abs(a) * .10, .040)) for a in range(-180, 181, 15)], .0100, 'head', 6, 44), GO, 1.); c.solid(tube([hp(on_(a, 45 - abs(a) * .10, .038)) for a in range(-180, 181, 15)], .0060, 'head', 5, 44), BK, .8)
    for k, a in enumerate((0, 26, -26, 54, -54, 84, -84, 118, -118, 152, -152)):
        L = (.120, .098, .098, .150, .150, .096, .096, .074, .074, .060, .060)[k]; q0 = on_(a, 42 - abs(a) * .10, .040); o_ = nrm((q0 - np.array([0, 1.52, -.05])) * [1, 0, 1]); sd_ = np.array([o_[2], 0, -o_[0]]) * (1 if a >= 0 else -1); bd = (1 if a >= 0 else -1) * (0 if k == 0 else 1); w = .010 + .075 * L; L *= 1.12; up_ = nrm(o_ * (.34 if k else .12) + [0, 1., 0]); nr_ = nrm(o_ - up_ * (o_ @ up_)); poly = [(-w, -.008), (-w * 1.15 + bd * L * .07, L * .28), (-w * .55 + bd * L * .10, L * .62), (bd * -L * .12, L), (w * .50 + bd * L * .13, L * .58), (w * 1.15 + bd * L * .09, L * .26), (w, -.008)]
        c.solid(plate([(x * S, y * S) for x, y in poly], hp(q0), 'head', nr_, .013, up_), BK if k else GO, .9)
        if k and abs(a) < 130: c.solid(plate([(x * S * .42 + bd * L * .035 * S, y * S * .60) for x, y in poly], hp(q0 + o_ * .007), 'head', nr_, .010, up_), GO if k % 4 < 3 else BZ, 1.)
    c.solid(plate([(0, .030), (.019, .004), (0, -.030), (-.019, .004)], hp(on_(0, 44, .058)), 'head', (0, .25, 1), .012), GO, 1.); c.solid(gem(hp(on_(0, 44, .068)), .0165, 'head', (0, .25, 1), 1.3), RUBY, 0, .9)
    return c, None, None, [lambda f, p: ln(f, p) - .014, lambda f, p: f['leg'] - .62, lambda f, p: np.where(f['isarm'] > .02, (f['arm'] - .14) * (f['arm'] < .95) - (f['arm'] >= .95), np.minimum(p.v[:, 1] - W - .03, NK - .09 - p.v[:, 1]))]
def lines(im, gl, q):  # years of command: a crease by the mouth, hollow cheeks, light branching from the seeing eye
    X, Y = q['X'], q['Y'] - q['EY']; S = q['EX'] / .0385; x = X / S; y = Y / S; fr = q['Z'] > 0; ax = np.abs(x)
    im = mixc(im, hexc('#8a5a48'), ss(.0022, .0006, np.abs(ax - .0265 - (-.030 - y) * .28)) * ss(-.066, -.058, y) * ss(-.030, -.038, y) * .55 * fr); im = mixc(im, hexc('#a87660'), ss(.024, .008, np.hypot((ax - .060) * .8, (y + .040) * .55)) * .34 * fr); im = mixc(im, hexc('#8a5a48'), ss(.0018, .0005, np.abs(ax - .0060)) * ss(.016, .022, y) * ss(.040, .034, y) * .5 * fr)
    return im, gl
PEOPLE['emperor'] = dict(base='C', fn=lambda: (globals().update(Char=C9, brush=brush9), regent())[1], hc=('#85828e', '#b9b6c0', '#f0eef4'), face=dict(skin='#dcb79c', eh=.78, tilt=.17, lw=2.0, bw=3.2, btilt=.14, jaw=.009, jw=.10, browc='#6c6872', eglow=.9, mark=both_(scalp('#6e6b76', .066), lines)), hair=royal)
if __name__ == '__main__':
    import traceback
    n = 'emperor'
    try:
        c, P9 = make(n); a, m, l = PEOPLE[n]['hc']; d = '#%02x%02x%02x' % tuple(int(v * .5) for v in hexc(a)[::-1]); hc = (d, a, l, m); sheet9(c, P9, '/tmp/e_a.png', ((0, None, None), (-.7, None, None), (3.14, None, None)), W=430, H=900, hc=hc); head9(c, P9, '/tmp/e_b.png', (0, -.75), sp=.74, dy=.0, hc=hc); A, B = cv2.imread('/tmp/e_a.png'), cv2.imread('/tmp/e_b.png'); w = B.shape[1] // 2; B = cv2.vconcat([B[:, :w], B[:, w:]]); B = cv2.resize(B, (int(B.shape[1] * 900 / B.shape[0]), 900), interpolation=cv2.INTER_AREA); cv2.imwrite('/tmp/regent.png', cv2.hconcat([A, B]))
    except Exception: traceback.print_exc()
