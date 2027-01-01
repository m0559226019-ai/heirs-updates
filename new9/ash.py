"""The Sovereign of Ash, from the written brief: ash-silver hair, a dark coat still smouldering at the hem, one amber eye. No crown. Everything about him is burnt-out fire."""
import sys; sys.path[:0] = ['/home/claude/new9', '/home/claude/base']
import cast9; from cast9 import *
import heroes3; from heroes3 import *
CO, CO2, CH_, ASH, IRON, EMB, HOT, SMK = '#1f1d25', '#121118', '#2c2933', '#a9a4a8', '#6d6a74', '#ff7a24', '#ffc070', '#47434f'
def ember(i, f, e, k=1., s=26., lo=.0):  # cracks where the fire below still shows
    p = f['pos']; a = nz(p, s, 3) + .45 * nz(p, s * 2.3, 7); w = np.clip(k, 0, 1); i.put(ss(.11, .03, np.abs(a)) * w, '#5a1c0c', 0, .10); i.put(ss(.045, .010, np.abs(a)) * w, EMB, 0, .85); i.put(ss(.016, .002, np.abs(a)) * w, HOT, 0, 1.)
def ash():
    b = vb.Body(leg=1.32, torso=1.14, arm=1.20, sh=1.46, hip=.88, waist=.96, depth=1.04, thick=(1.18, 1.14, 1.06, 1.04), neck=1.14, bust=.1, musc=1.0, hand=1.05, foot=1.04); z = Zones(b); W, NK, CH = z.W, z.NK, z.CH
    fo = dict(skin='#d3b09a', blush='#a8685a', eye=[('#6a2404', '#e07a10', '#ffc048', '#fff0c0'), ('#17161d', '#4a4854', '#8d8a98', '#d8d6e0')], pupil='slit', browc='#8f8a90', lashc='#1a171d', smile=-1, eglow=.6)
    c = Char('emperor', b, fo)
    in_ = torso(z, W - .03, .02, 26, .030, .10); c.add(shell(b, in_, .005, 0, 1, .006), brush('#34303b', (CH, W, '#1c1a22'), [(0, .006, IRON, 1)], None, (30, .22, 2)), 'A')
    ln = legs(z, .84); c.add(shell(b, ln, lambda f, p: .008 + .008 * ss(.1, .3, f['leg']) * ss(.7, .5, f['leg']), 0, 2, .006), brush('#17161c', None, [], None, (26, .26, 3)), 'A')
    bt = boots(b, .54, .014); c.add(bt, brush('#23202a', (.6, .1, '#100f14'), [(0, .010, IRON, 1)], None, (30, .2, 3), lambda i, f, e: (i.put(ss(.022, .017, f['pos'][..., 1]), '#0c0b0f'), [i.put(band(f['leg'] - q, .0075, .002), SMK, .3) for q in (.62, .70, .78)], ember(i, f, e, ss(.90, .99, f['leg']) * .9, 34))), 'A')
    for s in (-1, 1):
        S_ = 'L' if s > 0 else 'R'
        c.add(shell(b, arms(.80, .985, s), lambda f, p: .010, 0, 1, .006), brush('#15141a', None, [(0, .008, IRON, 1)], None, (40, .2, 2)), 'A')
        for k in range(3): c.solid(plate([(-.030, .030), (0, .044), (.030, .030), (.024, -.030), (0, -.046), (-.024, -.030)], b.Q['fo' + S_] * (1 - .30 - .24 * k) + b.Q['ha' + S_] * (.30 + .24 * k) + [0, .012 + .022, .026], 'fo' + S_, (0, .75, .65), .011, (s, 0, 0)), ['#3a3742', '#4b4754', '#3a3742'][k], .85)
    # the coat: open at the throat, closed low, sleeves whole on one arm
    ct = torso(z, W - .02, .0, 60, .014, 9, opened=lambda y: 11 + 30 * ss(CH - .06, NK, y), back=0); cf = lambda f, p: .016 + .005 * ss(CH, W, p.v[:, 1])
    def coat(i, f, e): i.put(ss(.70, .72, f['arm']) * ss(.3, .6, f['isarm']), CO2); i.put(band(f['arm'] - .72, .006, .002) * ss(.3, .6, f['isarm']), IRON, 1); ember(i, f, e, ss(.40, .78, f['arm']) * ss(.3, .6, f['isarm']) * (f['pos'][..., 0] < 0) + ss(CH - .06, W, f['pos'][..., 1]) * .55, 24)
    co = shell(b, lambda f, p: np.minimum(ct(f, p), np.where(f['isarm'] > .03, (.86 - f['arm']) * .5, 9)), cf, 0, 3, .010); c.add(co, brush(CO, (CH + .1, W - .05, CO2), [(0, .007, IRON, 1), (.012, .014, SMK, .5)], None, (24, .24, 4), coat), 'A2')
    cl = shell(b, lambda f, p: np.minimum.reduce([p.v[:, 1] - (NK - .030), NK + .085 - .055 * ss(75, 25, az(p.v)) - p.v[:, 1], (az(p.v) - 30) * .002]), lambda f, p: .020 + .028 * ss(NK, NK + .08, p.v[:, 1]), 0, 1, .008); c.add(cl, brush(CO2, None, [(0, .005, IRON, 1)], None, None), (300, 150))
    rad = Rad([b.body, co]); bl = belt(b, rad, W - .020, .052, .000, .012); c.add(bl, brush('#100f14', None, [], lambda i, f, e: i.put(ss(.14, .08, np.minimum(f['V'], 1 - f['V'])), IRON, 1), None), (420, 50)); zf = float(rad(W - .02, 0)); c.solid(ring((0, W - .020, zf + .012), .030, .0065, 'hips', (0, 0, 1), 20, 6), IRON, 1.); c.solid(gem((0, W - .020, zf + .010), .021, 'hips', h=.7), EMB, 0, 1.)
    b2 = belt(b, rad, W - .070, .022, .012, .008, tilt=.045); c.add(b2, brush('#2a2630', None, [], stripes(IRON, 14, .10, 'U', .8), None), (400, 30))
    # long tails burnt away to points, the edge still glowing
    def burn(i, f, e): v = f['V']; ember(i, f, e, ss(.52, .95, v), 20); i.put(ss(.030, .004, e) * ss(.60, .92, v), EMB, 0, .9); i.put(ss(.012, .000, e) * ss(.60, .92, v), HOT, 0, 1.); i.dark(ss(.4, 1., v), .35)
    tail = lined(brush(CO, (W, .12, '#0d0c10'), [(0, .006, IRON, .8)], burn, None), '#3a1a16'); r = np.random.default_rng(5)
    for n, a0, a1, y1, t0 in (('r0', 16, 92, .20, 1), ('r1', 88, 180, .12, 2), ('r2', 176, 270, .12, 3), ('r3', 264, 338, .26, 4)):
        p, ch = panel(b, rad, n, a0, a1, W - .03, y1, (.008, .125), (1.8, .013), 22, 14, 4, tip=lambda u, t0=t0: -.10 * np.abs(((u * 3 + .31 * t0) % 1) - .5) * 2 - .05 * np.abs(((u * 7 + .2 * t0) % 1) - .5) * 2 + .06, wide=.10); c.add(twosided(p), tail, (340, 260), ch=ch)
    # one shoulder armoured in shards of black glass, the other only cloth and a torn half-mantle of ash
    A = b.Q['arL']
    for k in range(4):
        for i in range(5 - (k > 2)):
            t = i / 4; an = np.radians(-10 + 34 * k); L = .118 - .010 * k + .05 * ((i * 7 + k * 3) % 4) / 3; q0 = np.array([A[0] - .055 + .030 * k, A[1] + .080 - .012 * k, A[2] - .085 + .165 * t]); o_ = nrm(np.array([np.cos(an) * 1., .40 - .50 * k, (t - .5) * .9])); nr = nrm(np.array([-o_[1] * .4 + .15, 1., .1]) - o_ * (np.array([-o_[1] * .4 + .15, 1., .1]) @ o_)); c.solid(plate([(-.022, -.01), (-.034, L * .45), (-.008, L), (.012, L * .86), (.032, L * .40), (.022, -.01)], q0, 'clL' if k < 2 else 'arL', nr, .013, o_), ['#35323e', '#24222b', '#46424f'][(i + k) % 3], .8)
    c.solid(gem((A[0] + .010, A[1] + .070, A[2] + .098), .019, 'clL', (.3, .4, 1), 1.0), EMB, 0, 1.)
    p, ch = cape(b, 'k', NK - .010, .40, .145, .26, b.Q['chest'][2] - .145, -.36, 3, 5, 15, 15, (3.0, .018), .06); p.v[:, 0] = p.v[:, 0] * .85 - .085; ch = {k: v * [.85, 1, 1] + [-.085, 0, 0] for k, v in ch.items()}; c.add(p, lined(brush('#5c5860', (NK, .45, '#2a272e'), [], lambda i, f, e: (ember(i, f, e, ss(.60, .98, f['V']), 22), i.put(ss(.024, .003, e) * ss(.62, .92, f['V']), EMB, 0, .9), i.dark(ss(.1, .9, nz(f['pos'] * [1, .4, 1], 40, 5)), .35)), None), '#211e26'), (330, 260), ch=ch, par='chest')
    c.solid(tube([(-.135, NK - .012, b.Q['chest'][2] + .070), (-.06, NK - .070, b.Q['chest'][2] + .135), (.05, NK - .075, b.Q['chest'][2] + .135), (.120, NK - .010, b.Q['chest'][2] + .080)], .0055, 'chest', 6, 20), IRON, 1.)
    return c, None, None, [lambda f, p: ln(f, p) - .014, lambda f, p: f['leg'] - .58, lambda f, p: np.where(f['isarm'] > .02, (f['arm'] - .06) * (f['arm'] < .95) - (f['arm'] >= .95) * 0 - .001, np.minimum(p.v[:, 1] - W - .03, NK - .075 - p.v[:, 1]))]
def fissure(im, gl, q):  # the skin about the seeing eye has cracked like cooled stone
    X, Y = q['X'], q['Y'] - q['EY']; S = q['EX'] / .0385; x = -X / S; y = Y / S; fr = q['Z'] > 0; R_ = np.hypot(x - .0385, y); out = np.zeros_like(X)
    for pts in ([(.052, .010), (.060, .022), (.058, .036), (.066, .052)], [(.050, -.012), (.058, -.026), (.054, -.042), (.060, -.060)], [(.058, .000), (.070, .004), (.080, -.004)], [(.036, .022), (.034, .036), (.042, .050)], [(.040, -.020), (.038, -.034)]):
        for (x0, y0), (x1, y1) in zip(pts[:-1], pts[1:]): dx, dy = x1 - x0, y1 - y0; t = np.clip(((x - x0) * dx + (y - y0) * dy) / (dx * dx + dy * dy), 0, 1); d = np.hypot(x - x0 - dx * t, y - y0 - dy * t); out = np.maximum(out, ss(.0019, .0003, d))
    im = mixc(im, hexc('#5a4a48'), ss(.052, .020, R_) * .22 * fr * (x > 0)); im = mixc(im, hexc('#3a1a12'), np.clip(out * 1.3, 0, 1) * fr); g = ss(.55, .95, out) * fr; im = mixc(im, hexc('#ff9a3c'), g); return im, (np.maximum(gl, g * .9) if gl is not None else gl)
def cinder(s): return H_men(s, 33, spikes=.55, length=1.75, nape=1.3, puff=.010, front=True, crown=((-6, 60, -14, 62, -40, 34, .052, .030), (8, 60, 18, 60, 44, 32, .050, .030), (-20, 54, -44, 46, -70, 14, .040, .026), (22, 54, 46, 46, 72, 14, .040, .026), (0, 64, 4, 70, 150, 60, .048, .030), (12, 60, 34, 44, 52, 6, .034, .022), (-12, 62, -30, 50, -58, 10, .036, .022)))
PEOPLE['emperor'] = dict(base='C', fn=lambda: (globals().update(Char=C9, brush=brush9), ash())[1], hc=('#a19ca4', '#cfc6cc', '#eeeaf0'), face=dict(skin='#d6b49e', eh=.80, tilt=.15, lw=1.8, bw=2.7, btilt=.12, jaw=.007, jw=.08, browc='#8a858c', eglow=.8, mark=fissure), hair=cinder)
if __name__ == '__main__':
    import traceback
    n = 'emperor'
    try:
        c, P9 = make(n); a, m, l = PEOPLE[n]['hc']; d = '#%02x%02x%02x' % tuple(int(v * .5) for v in hexc(a)[::-1]); hc = (d, a, l, m); sheet9(c, P9, '/tmp/e_a.png', ((0, None, None), (-.7, None, None), (3.14, None, None)), W=430, H=900, hc=hc); head9(c, P9, '/tmp/e_b.png', (0, -.75), sp=.62, dy=-.05, hc=hc); A, B = cv2.imread('/tmp/e_a.png'), cv2.imread('/tmp/e_b.png'); w = B.shape[1] // 2; B = cv2.vconcat([B[:, :w], B[:, w:]]); B = cv2.resize(B, (int(B.shape[1] * 900 / B.shape[0]), 900), interpolation=cv2.INTER_AREA); cv2.imwrite('/tmp/ash.png', cv2.hconcat([A, B]))
    except Exception: traceback.print_exc()
