"""The people of the second part of Zohan's tale: the court of the old kingdom, the invaders, the silver empire and the clans. Drawn for this game only."""
import sys; sys.path[:0] = ['/home/claude/new9', '/home/claude/base']
import zohan as Z0; from zohan import *
def knight(n, cloth, coat, steel, dark, glow, cl, ln, eyes_, skin='#dcb498', hem='zig', slit='round'):  # a commander: plate over cloth and a long cloak
    c = npc9.base(n, 'male', F1(skin=skin, eye=[eyes_], pupil=slit, smile=-1), leg=1.20, torso=1.06, sh=1.38, waist=.96, arm=1.06); z = Zones(c.b); q = c.b.Q; tr = (dark, steel, glow)
    o = npc9._tunic(c, cloth, tr, dark, (dark, steel), .92, z.KN + .06, .02, up=.03, btop=.56, bulk=.004, front=.016, hemw=.030, cuffw=.022)
    npc9._coat(c, o, coat, dark, (dark, steel, steel), .22, 34, .10, .60, .026, .022, hpat=emb(hem, .042, .0070, steel, glow)); g = cuirass(c, steel, dark, glow, dark, .10, .030); bb(c, z.W - .016, .050, dark, steel, Rad([o['t'], g, o['ct']]), .004); plates(c, steel, dark, 4, .046); bracer(c, .58, .97, steel, dark, .018, .85)
    def ray(i, f, e): u, v = f['U'], f['V']; i.dark(ss(.2, .9, np.sin(u * 16)), .24); i.put(ss(.0040, .0016, np.abs(((u * 5 + v * 1.4) % 1) - .5) * .10) * ss(.30, .9, v) * .7, glow)
    p, ch = cape(c.b, 'k', z.NK - .012, .24, .18, .34, q['chest'][2] - .150, -.40, 3, 6, 15, 15, (3.0, .018), .05); c.add(p, lined(brush(cl, (z.NK, .24, dark), [(0, .010, steel, .9)], ray, None), ln), (380, 320), ch=ch, par='chest')
    c.solid(gem((0, q['neck'][1] - .060, q['chest'][2] + .105), .018, 'chest', (0, .3, 1), 1.1), glow, 0, .8); return c, None, None, o['hd']
def lord(n, robe, robe2, coat, coat2, tr, sashc, eyes_, skin, pat='dia', age=1., cap=None, chain_=True, sm=0, old=False):  # one who gives orders and is not seen to fight
    c = npc9.base(n, 'male', F1(skin=skin, eye=[eyes_], smile=sm), leg=1.14, torso=1.03, sh=1.14); z = Zones(c.b); o = npc9._robe(c, robe, robe2, tr, .05, .93, .05, .13, .034, hemw=.040, cuffw=.030, neckw=.018, front=.016, hpat=emb(pat, .044, .0056, tr[1], tr[2]))
    npc9._coat(c, o, coat, coat2, tr, .13, 28, .12, .34, .026, .024, hpat=emb(pat, .040, .0056, tr[1], tr[2])); sash9(c, o, *sashc, .044, (8, 22), parts=(o['ct'],))
    if cap: capelet(c, cap, (coat2, tr[1], tr[1]), .090, 20, .020, .036, .016, arm=.14, up=.036)
    if chain_: m, _ = loop(c, [c.P[-1], o['ct']], .070, .150, .0030, tr[1], 15); c.solid(plate(poly_star(6, .026, .70, 0), m + [0, -.018, .008], 'chest', (0, .1, 1), .007), tr[1], 1.); c.solid(gem(m + [0, -.018, .016], .010, 'chest', (0, .1, 1), 1.), tr[2], .1, .6)
    return c, None, None, o['hd']
def crown9(c, col, g, r=.108, y=.075):  # a ring of five plain points, seated on the hair
    q = c.b.Q; h = q['head']
    for k in range(20):
        a0, a1 = [t * 2 * np.pi / 20 for t in (k, k + 1.1)]; P = lambda a, dy: h + np.array([np.sin(a) * r, y + dy, np.cos(a) * r * 1.06]); c.solid(tube([P(a0, 0), P(a1, 0)], .0085, 'head', 6, 3), col, 1.)
        if k % 4 == 0: c.solid(tube([P(a0, 0), P(a0, .034), P(a0, .062)], .0100, 'head', 6, 6, taper=.2), col, 1.); c.solid(gem(P(a0, .016) + np.array([np.sin(a0), 0, np.cos(a0)]) * .010, .0075, 'head', (np.sin(a0), 0, np.cos(a0)), 1.), g, .1, .7)
def kin():  # the younger brother of the house of Vio: his first mail, not yet scratched, and the lantern keeper's red scarf
    c = npc9.base('kin', 'male', F1(skin='#e4bc9c', eye=[eye('green')], smile=1), leg=1.04, torso=.98, sh=1.04, waist=.92); z = Zones(c.b); tr = ('#123c40', '#e8c878', '#f4efe0')
    o = npc9._tunic(c, '#efe8d8', tr, '#2c3a40', ('#4a3024', '#c9a24b'), .62, z.TH - .10, .06, btop=.68, bulk=.008, cuffw=.022, hemw=.026, neckw=.016, front=.014); npc9._coat(c, o, '#1f5a5c', '#103438', tr, .62, 30, .07, 0., .022, .022, hpat=emb('tree', .032, .0046, '#e8c878', '#8fd0c0')); sash9(c, o, '#6e2f3c', '#a8606a', .042, (8, 22)); plates(c, '#b8c4c4', '#1f5a5c', 2, .034); bracer(c, .66, .96, '#7a4a2a', '#c9a24b', .012)
    capelet(c, '#8a2f3c', ('#5a1c28', '#e8c878', '#e8c878'), .046, 0, .016, .026, .008, arm=.05, up=.036); return c, None, None, o['hd']
def reg(n, fn, hc, face, hair): PEOPLE[n] = dict(base='C', fn=lambda: (globals().update(Char=C9, brush=brush9), Z0.__dict__.update(Char=C9, brush=brush9), (lambda r: (r[0], None, r[3], '#1c1922') if n.startswith('n_') else r)(fn()))[2], hc=hc, face=face, hair=hair)
B9 = lambda hfn, full, L: (lambda s: (lambda h: (beard(h, s, full, L), h)[1])(hfn(s)))
short = lambda seed, sp=.3, ln=1.: (lambda s: H_men(s, seed, spikes=sp, length=ln, nape=1.))
back = lambda seed, ln=1.2: (lambda s: H_men(s, seed, spikes=.12, swept=1.0, length=ln, nape=1.3))
reg('jamr', lambda: knight('jamr', '#241512', '#7a2412', '#c98a4a', '#1c100e', '#ff7a1c', '#3a1410', '#c2441a', ('#4a1404', '#d85a10', '#ffb84a', '#fff0c0'), '#a8704c'), ('#7a1c10', '#ff8a30', '#ffd890'), dict(skin='#b88058', eh=.80, tilt=.15, lw=2.0, bw=3.0, btilt=.17, jaw=.010, jw=.11, browc='#4a140c', eglow=.8, mark=both_(scar, stubble('#4a140c', .5))), lambda s: H_men(s, 41, spikes=1.1, length=1.2, nape=1.1, crown=((-10, 64, -16, 60, -20, 30, .050, .032), (12, 64, 18, 60, 20, 30, .050, .032), (0, 68, 0, 64, 2, 34, .056, .032))))
reg('nasl', lambda: knight('nasl', '#dfe6f0', '#3a4c78', '#d4dcea', '#1c2540', '#7ab8ff', '#e6ecf6', '#3a4c78', ('#102a5a', '#3a7ad8', '#a0d0ff', '#f0f8ff'), '#ecc8b0', 'dia'), ('#c8c4d8', '#f4f4ff', '#ffffff'), dict(skin='#f2d2ba', eh=.82, tilt=.12, lw=1.9, bw=2.3, btilt=.08, jaw=.006, jw=.07, browc='#8a8aa0', eglow=.6), back(43, 1.5))
reg('torin', lambda: knight('torin', '#2c3a24', '#4a5a2c', '#c8a860', '#1c2416', '#c8e04a', '#26301c', '#8a7a2c', ('#2c3a08', '#8aa020', '#e0e878', '#ffffe0'), '#c89a74', 'zig'), ('#a8a49a', '#e8e4d8', '#ffffff'), dict(skin='#d4a884', eh=.76, tilt=.10, lw=1.8, bw=3.2, btilt=.18, jaw=.010, jw=.11, browc='#8a867c', eglow=.5, mark=aged(1.)), B9(back(47, 1.3), 1., .110))
reg('n_kin', kin, ('#4a2418', '#c86a3c', '#ffd0a0'), dict(skin='#eec6a8', eh=1.0, tilt=.08, lw=1.8, bw=2.5, btilt=.12, browc='#4a2418'), short(51, .8, 1.0))
reg('n_kasbar', lambda: lord('kasbar', '#e8ecf4', '#b8c4dc', '#28345c', '#141c38', ('#141c38', '#d4dcea', '#7ab8ff'), ('#8a9ac0', '#e8f0ff'), ('#2a3a4a', '#7a98b0', '#c8e0f0', '#ffffff'), '#e8c4ac', 'dia', cap='#dfe6f0', sm=1), ('#2c3448', '#7a8cb8', '#d8e4ff'), dict(skin='#f0ceb8', eh=.74, tilt=.14, lw=1.9, bw=2.0, btilt=.06, jaw=.003, jw=.02, browc='#2c3448', eglow=.45), back(53, 1.7))
reg('n_daryos', lambda: lord('daryos', '#3a2030', '#24121e', '#5a2440', '#2c101f', ('#1c0a14', '#d8a848', '#e04a7a'), ('#d8a848', '#fff0c8'), ('#2a1808', '#7a5020', '#c89850', '#ffe8c0'), '#d4a486', 'zig', cap='#2c101f', sm=1), ('#2a2024', '#6a5a5c', '#c8b8b0'), dict(skin='#dcb092', eh=.72, tilt=.18, lw=1.8, bw=2.4, btilt=.16, jaw=.004, jw=.03, browc='#2a2024', mark=aged(.6)), B9(back(57, 1.0), .5, .060))
def falor(): c = lord('falor', '#f4ecd8', '#d8c49a', '#8a1c28', '#4a0c14', ('#4a0c14', '#e8c050', '#ff5a5a'), ('#e8c050', '#fff4c8'), ('#28384a', '#5a7a98', '#a8c8e0', '#ffffff'), '#dcb498', 'tree', cap='#f4efe4'); crown9(c[0], '#e8c050', '#ff4a5a'); return c
reg('n_falor', falor, ('#c8c0b0', '#f4f0e4', '#ffffff'), dict(skin='#e2baa0', eh=.78, tilt=.04, lw=1.7, bw=2.8, btilt=.04, jaw=.006, jw=.05, browc='#a8a090', mark=aged(1.)), B9(back(59, 1.3), 1., .095))
reg('n_orion', lambda: lord('orion', '#d8dcc8', '#a8b498', '#1c4a4a', '#0c2a2e', ('#0c2a2e', '#c8d8a0', '#8affd0'), ('#6a8a5a', '#d8f0b0'), ('#0c3a34', '#2a9a80', '#90f0c8', '#f0fff8'), '#c08a64', 'tree', cap='#3a5a4a'), ('#1c2422', '#4a7a6c', '#b8f0d8'), dict(skin='#c89672', eh=.84, tilt=.10, lw=1.9, bw=2.7, btilt=.10, jaw=.006, jw=.06, browc='#1c2422', mark=aged(.4)), back(61, 1.9))
if __name__ == '__main__':
    import traceback
    for n in sys.argv[1:]:
        try:
            c, P9 = make(n); a, m, l = PEOPLE[n]['hc']; d = '#%02x%02x%02x' % tuple(int(v * .5) for v in hexc(a)[::-1]); hc = (d, a, l, m); sheet9(c, P9, '/tmp/ea_%s.png' % n, ((0, None, None), (-.7, None, None)), W=430, H=900, hc=hc); head9(c, P9, '/tmp/eb_%s.png' % n, (0, -.75), sp=.62, dy=-.05, hc=hc); A, B = cv2.imread('/tmp/ea_%s.png' % n), cv2.imread('/tmp/eb_%s.png' % n); w = B.shape[1] // 2; B = cv2.vconcat([B[:, :w], B[:, w:]]); B = cv2.resize(B, (int(B.shape[1] * 900 / B.shape[0]), 900), interpolation=cv2.INTER_AREA); cv2.imwrite(f'/tmp/{n}.png', cv2.hconcat([A, B])); print('ok', n, flush=True)
        except Exception: traceback.print_exc()
