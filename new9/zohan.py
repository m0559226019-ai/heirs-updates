"""Zohan: a lantern-bearer of eighteen who died in the woods, and the emperor who woke in him. Worn clothes, a torn scarf, a dead lantern at the hip; one eye his own, the other violet; seven seals inked on the bound arm. Drawn for this game only."""
import sys; sys.path[:0] = ['/home/claude/new9', '/home/claude/base']
import cast9; from cast9 import *
import npc9; from npc9 import *
VI, VD = '#9a5cff', '#3a1a78'
def patch(cx, cy, w, h, col, th):  # a square of other cloth, sewn on by hand
    def f(i, q, e):
        p = q['pos']; x = np.abs(p[..., 0] - cx); y = np.abs(p[..., 1] - cy + (p[..., 0] - cx) * .12); k = p[..., 2] > 0; d = np.maximum(x - w, y - h); i.put(ss(.0014, -.0002, d) * k, col); i.put(ss(.0012, .0004, np.abs(d + .005)) * k * (((p[..., 0] + p[..., 1]) / .011) % 1 < .55), th)
    return f
def seals(i, f, e):  # seven rings, one for each art; six are shut, the first has begun to open
    a = f['arm']
    for k in range(7): i.put(band(a - (.575 + .052 * k), .0046, .0016), VI if k == 6 else '#4a3a78', 0, 1. if k == 6 else .28); 
    i.put(ss(.0018, .0002, np.abs(((f['an'] if 'an' in f else f['pos'][..., 1] * 40) * 1.4 + a * 30) % 1 - .5) * .02 - .0012) * ss(.55, .57, a) * ss(.92, .90, a) * .7, '#5a4690', 0, .2)
def zohan():
    c = npc9.base('zohan', 'male', F1(skin='#ecc8ac', eye=[('#2a0c5a', '#8a3cff', '#d0a0ff', '#ffffff'), ('#241a18', '#5a463c', '#a08a78', '#e8dcd0')], pupil='slit', smile=-1), leg=1.12, torso=1.02, sh=1.17, waist=.93, arm=1.03); z = Zones(c.b); q = c.b.Q; tr = ('#2b2a38', '#8d8798', '#5a4a86')
    o = npc9._tunic(c, '#4a5170', tr, '#2c2a34', ('#3a2f30', '#7a6a62'), .50, z.TH - .16, .09, btop=.70, bulk=.006, cuffw=.016, hemw=.018, neckw=.012, front=None, pat=both(patch(.055, z.CH - .115, .030, .026, '#7a6048', '#d8c8a0'), patch(-.075, z.W - .10, .034, .030, '#3f4a5e', '#c8b890')))
    # an undershirt at the throat, a vest over the left side only
    s = sash9(c, o, '#6e2f3c', '#a8606a', .052, (12, 30), ln=z.KN - .02)
    # the arm of seals and the bound wrist of the other
    c.add(shell(c.b, arms(.56, .965, 1), lambda f, p: .0062 + .0016 * np.sin(f['arm'] * 190), 0, 2, .006), brush('#cfc6ba', None, [], both(lambda i, f, e: i.dark(ss(.5, .95, np.sin(f['arm'] * 190 + 2 * f['pos'][..., 1] * 30)), .22), seals), None), (240, 200))
    c.add(shell(c.b, arms(.76, .955, -1), lambda f, p: .0062 + .0016 * np.sin(f['arm'] * 170), 0, 1, .006), brush('#8d8478', None, [], lambda i, f, e: i.dark(ss(.5, .95, np.sin(f['arm'] * 170 + f['pos'][..., 1] * 40)), .26), None), (150, 90))
    # a torn scarf, wound once and thrown back in two long rags
    def rag(i, f, e): i.dark(ss(.1, .9, nz(f['pos'] * [1, .5, 1], 36, 4)), .30); i.put(ss(.5, .95, nz(f['pos'], 17, 9)) * .4, '#2a1a3c')
    capelet(c, '#3b3350', ('#2a2240', '#6a5a94', '#6a5a94'), .062, 0, .020, .034, .0, arm=.06, up=.046, pat=rag)
    for k in range(2):
        y = z.NK + .004 + .022 * k; c.solid(tube([(np.sin(t) * (.088 + .010 * k), y + .010 * np.cos(t + .6) - .016 * (np.cos(t) > 0) * np.cos(t), np.cos(t) * (.080 + .006 * k) + .004) for t in np.linspace(-np.pi, np.pi, 19)], .0170, 'neck' if k else 'chest', 8, 44), ['#473d62', '#3b3350'][k])
    def tear(i, f, e): v = f['V']; rag(i, f, e); i.grad(ss(.35, 1., v) * .8, '#1d1630'); i.put(ss(.022, .004, e) * ss(.60, .95, v), VI, 0, .55)
    for a, n, wd, ln, y1 in ((-.060, 'va', .040, .74, -.34), (.045, 'vb', .034, .92, -.30)):
        g, ch = cape(c.b, n, z.NK - .005, ln, wd, wd * 1.55, q['chest'][2] - .118, y1, 1, 6, 7, 14, (1.3, .016), .03); g.v = g.v + np.array([a, 0, 0], g.v.dtype); ch = {k: v + [a, 0, 0] for k, v in ch.items()}; c.add(g, lined(brush('#3b3350', (z.NK, ln, '#241c3a'), [], tear, None), '#1d1630'), (90, 280), ch=ch, par='chest')
    # the dead lantern: it gave him his name in the village, and one violet coal is left in it
    p, n = at_(o, [o['t'], o['sk'], s], z.W - .060, 74, .014); k_ = np.array([0, -.052, 0]); c.solid(tube([p + [0, .052, -.010], p + [0, .022, .004], p + [0, 0, 0]], .0038, 'hips', 5, 8), '#8d8798', .8)
    c.solid(tube([p + k_ + [0, .040, 0], p + k_ + [0, .030, 0]], .024, 'hips', 8, 3, .3), '#4a4652', .8); c.solid(tube([p + k_ + [0, -.036, 0], p + k_ + [0, -.046, 0]], .026, 'hips', 8, 3), '#4a4652', .8); c.solid(blob(c.b, p + k_, (.018, .032, .018), 'hips', 10, 8), '#2a2436', .3, .10); c.solid(blob(c.b, p + k_ - [0, .010, 0], (.0085, .013, .0085), 'hips', 8, 6), VI, 0, 1.)
    for a in range(4): an = a * np.pi / 2 + .4; d = np.array([np.sin(an), 0, np.cos(an)]) * .0225; c.solid(tube([p + k_ + d + [0, .034, 0], p + k_ + d * 1.12, p + k_ + d - [0, .040, 0]], .0030, 'hips', 5, 6), '#5a5664', .8)
    m, _ = loop(c, [o['t'], c.P[-1]], .046, .135, .0016, '#6a5a4a', 13, metal=0.); c.solid(plate(poly_star(3, .017, .62, 30), m + [0, -.010, .006], 'chest', (0, .2, 1), .006), '#b8b2a6', .3)
    return c, None, None, o['hd']
def shadow(im, gl, q):  # what is left of a death: a faint line of dried ink running down from the violet eye, and tired lids
    X, Y = q['X'], q['Y'] - q['EY']; s = q['EX'] / .0385; fr = q['fr']; x = X / s - .0385
    im = mixc(im, hexc('#7a5a86'), ss(.026, .012, np.hypot(np.abs(X) / s - .0385, Y / s + .016)) * .20 * fr)
    for x0, y0, y1, w in ((.004, -.020, -.052, .0011), (.012, -.018, -.036, .0008)): im = mixc(im, hexc('#4a1f8a'), ss(w * 1.6, w * .5, np.abs(x - x0 - .002 * np.sin(Y * 160))) * ss(y1, y1 + .008, Y) * ss(y0 + .002, y0 - .002, Y) * fr * .75)
    return im, gl
def ink(s): return H_men(s, 27, spikes=.75, length=1.42, nape=1.15, puff=.012, crown=((-10, 64, -22, 46, -40, 10, .044, .030), (10, 64, 20, 48, 36, 12, .042, .028), (0, 66, 6, 58, 12, 24, .048, .028), (-24, 58, -46, 34, -60, 0, .036, .026), (26, 58, 48, 34, 62, 0, .036, .026), (-4, 72, -12, 78, 170, 62, .040, .026)))
PEOPLE['zohan'] = dict(base='C', fn=lambda: (globals().update(Char=C9, brush=brush9), zohan())[1], hc=('#15131f', '#8f7ae0', '#d8ccff'), face=dict(skin='#f0cdb2', eh=.94, tilt=.12, lw=2.0, bw=2.8, btilt=.12, jaw=.005, jw=.06, browc='#15131f', eglow=.75, mark=shadow), hair=ink)
def layan():  # his sister, eleven: his old coat cut down to her size, and a lantern of her own, lit
    c = npc9.base('layan', 'kid', F1(skin='#ecc8ac', eye=[eye('grey')])); z = Zones(c.b); tr = ('#5a3a2a', '#e8b860', '#f4e2c0'); o = npc9._robe(c, '#c9b48e', '#8a6a4a', tr, .04, .60, .30, .11, hemw=.026, cuffw=.020, neckw=.014, pants='#5a4a44', folds=(9, .016), boot=('#5a3a2a', '#c9a070'))
    npc9._coat(c, o, '#4a5170', '#343a54', ('#2b2a38', '#8d8798', '#8d8798'), .56, 34, .07, 0., .020, .014, pat=patch(.055, z.CH - .10, .024, .022, '#7a6048', '#d8c8a0')); sash9(c, o, '#6e2f3c', '#a8606a', .036, (8, 24)); capelet(c, '#6e2f3c', ('#4a1c28', '#e8b860', '#e8b860'), .050, 0, .014, .024, .010, arm=.05, up=.036)
    p, n = at_(o, [o['t'], o['sk'], o['co']], z.W - .050, 66, .016); k_ = np.array([0, -.044, 0]); c.solid(tube([p + [0, .040, -.006], p + [0, 0, 0]], .0034, 'hips', 5, 6), '#c9a24b', .9); [c.solid(tube([p + k_ + [0, a, 0], p + k_ + [0, b, 0]], .021, 'hips', 8, 3), '#c9a24b', .9) for a, b in ((.034, .026), (-.030, -.038))]; c.solid(blob(c.b, p + k_, (.016, .028, .016), 'hips', 10, 8), '#ffd890', 0, 1.)
    return c, H_none(), o['hd'], '#1c1922'
PEOPLE['n_layan'] = dict(base='A', fn=lambda: layan(), hc=('#1a1826', '#5a4a7a', '#c8bce8'), face=dict(skin='#f2d0b6', eh=1.10, ew=1.05, bl=.20), head=1.12, hair=lambda s: H_bob(s, 9, length=.90, flick=.06))
def drake():  # the head of the house of Drake: black and crimson, a silver breastplate, a cloak of thorns
    c = npc9.base('drake', 'male', F1(skin='#dcb498', eye=[('#3a0508', '#c01828', '#ff7a5a', '#ffe0d0')], pupil='slit', smile=1), leg=1.20, torso=1.08, sh=1.42, waist=.98, arm=1.08); z = Zones(c.b); q = c.b.Q; tr = ('#2a0a10', '#c9ccd8', '#8a1826')
    o = npc9._tunic(c, '#1c1a22', tr, '#17151c', ('#121016', '#c9ccd8'), .92, z.KN + .10, .02, up=.03, btop=.54, bulk=.004, front=.016, hemw=.026, cuffw=.020)
    npc9._coat(c, o, '#4a0e18', '#22070c', ('#1a0a0e', '#c9ccd8', '#c9ccd8'), .30, 30, .08, .62, .026, .020, hpat=emb('zig', .040, .0070, '#c9ccd8', '#8a1826')); g = cuirass(c, '#a8adbc', '#2c2a36', '#c01828', '#1a1218', .12, .030); bb(c, z.W - .016, .050, '#17151c', '#c9ccd8', Rad([o['t'], g, o['ct']]), .004); plates(c, '#a8adbc', '#2c2a36', 3, .050); bracer(c, .60, .97, '#a8adbc', '#2c2a36', .018, .85)
    def thorn(i, f, e): u, v = f['U'], f['V']; d = np.abs(((u * 7 + .5 * np.floor(v * 9)) % 1) - .5) * .06 + np.abs(((v * 9) % 1) - .5) * .05; i.put(ss(.0170, .0140, d) * ss(.35, .8, v) * .8, '#8a1826'); i.dark(ss(.2, .9, np.sin(u * 14)), .24)
    p, ch = cape(c.b, 'k', z.NK - .012, .20, .17, .36, q['chest'][2] - .150, -.44, 3, 6, 15, 15, (3.2, .020), .05); c.add(p, lined(brush('#17131a', (z.NK, .22, '#2c0a12'), [(0, .008, '#c9ccd8', .9)], thorn, None), '#5a0f1c'), (380, 320), ch=ch, par='chest')
    for s in (-1, 1): c.solid(gem((s * .115, q['neck'][1] - .040, q['chest'][2] + .095), .016, 'chest', (s * .3, .3, 1), 1.1), '#e02038', 0, .8)
    return c, None, None, o['hd']
def swept(s): return H_men(s, 31, spikes=.20, swept=1.05, length=1.35, nape=1.4, puff=.010, crown=((-12, 58, -26, 74, 176, 62, .046, .034), (12, 58, 26, 74, 184, 62, .046, .034), (0, 60, 0, 80, 180, 56, .050, .036), (-34, 46, -70, 48, -120, 30, .036, .030), (34, 46, 70, 48, 120, 30, .036, .030)))
PEOPLE['drake'] = dict(base='C', fn=lambda: (globals().update(Char=C9, brush=brush9), drake())[1], hc=('#8d8f9e', '#d8dae6', '#ffffff'), face=dict(skin='#e2baa0', eh=.80, tilt=.16, lw=1.9, bw=2.9, btilt=.15, jaw=.008, jw=.09, browc='#5a5c6a', eglow=.6, mark=both_(aged(.35), stubble('#6a6c78', .35))), hair=swept)
def sila():  # she signs for the house of Vio since her father died: ink on her fingers, his key at her neck
    c = npc9.base('sila', 'female', F1(skin='#e4bc9c', eye=[eye('green')]), leg=1.14, torso=1.03); z = Zones(c.b); tr = ('#123c40', '#e8c878', '#f4efe0'); o = npc9._robe(c, '#efe8d8', '#bcd4cc', tr, .05, .93, .05, .13, .034, hemw=.036, cuffw=.026, neckw=.016, front=.014, hpat=emb('dia', .040, .0052, '#2f8078', '#e8c878'))
    npc9._coat(c, o, '#1f5a5c', '#103438', ('#0c2a2e', '#e8c878', '#f4efe0'), .16, 26, .11, .30, .024, .020, hpat=emb('tree', .034, .0048, '#e8c878', '#8fd0c0')); sash9(c, o, '#c9a24b', '#fff0c8', .036, (8, 20), parts=(o['ct'],)); capelet(c, '#f4efe0', ('#1f5a5c', '#e8c878', '#e8c878'), .060, 26, .014, .034, .012, arm=.05, up=.030)
    m, _ = loop(c, [c.P[-1], o['ct']], .058, .150, .0022, '#e8c878', 13); c.solid(ring(m + [0, -.012, .006], .011, .0032, 'chest', (0, .1, 1), 14, 5), '#e8c878', 1.); c.solid(tube([m + [0, -.024, .006], m + [0, -.056, .006]], .0032, 'chest', 5, 4), '#e8c878', 1.); [c.solid(tube([m + [0, y, .006], m + [.013, y, .006]], .0026, 'chest', 5, 3), '#e8c878', 1.) for y in (-.046, -.055)]
    return c, H_none(), o['hd'], '#2a1a16'
PEOPLE['n_sila'] = dict(base='A', fn=lambda: sila(), hc=('#4a2418', '#c86a3c', '#ffd0a0'), face=dict(skin='#eec6a8', eh=.98, tilt=.08, lw=1.7, browc='#4a2418'), hair=lambda s: H_long(s, 12, length=.90, bangs='A', sides=True))
if __name__ == '__main__':
    import traceback
    for n in sys.argv[1:] or ['zohan']:
        try:
            c, P9 = make(n); a, m, l = PEOPLE[n]['hc']; d = '#%02x%02x%02x' % tuple(int(v * .5) for v in hexc(a)[::-1]); hc = (d, a, l, m); sheet9(c, P9, '/tmp/e_a.png', ((0, None, None), (-.7, None, None), (3.14, None, None)), W=430, H=900, hc=hc); head9(c, P9, '/tmp/e_b.png', (0, -.75), sp=.62, dy=-.05, hc=hc); A, B = cv2.imread('/tmp/e_a.png'), cv2.imread('/tmp/e_b.png'); w = B.shape[1] // 2; B = cv2.vconcat([B[:, :w], B[:, w:]]); B = cv2.resize(B, (int(B.shape[1] * 900 / B.shape[0]), 900), interpolation=cv2.INTER_AREA); cv2.imwrite(f'/tmp/{n}.png', cv2.hconcat([A, B])); print('ok', n)
        except Exception: traceback.print_exc()
