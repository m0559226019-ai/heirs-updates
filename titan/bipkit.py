"""two-legged giants from their joints; dressed later"""
from kit import *
def barkskin(i, C, seed=0, sc=1., em='#ff4a5a', veins=0., moss=None):
    P = i.P / sc; w = noise(P * A(1, .5, 1), 3, 3, seed); r1 = noise(P * A(14, 1.6, 14) + (w[:, None] - .5) * 3, 1, 4, seed + 1); rd = np.abs(r1 - .5) * 2; f = noise(P, 40, 3, seed + 2); n1 = noise(P, 2.4, 3, seed + 4); t = np.clip(.12 + rd * .85 + (f - .5) * .3 + (n1 - .5) * .5, 0, 1); c = ramp(t, C); h = sc * (.030 * rd ** .7 + .004 * f); ck = ss(.12, .0, rd); c *= (1 - .5 * ck)[:, None]; e = np.zeros(len(t))
    if veins: v = ck * ss(1 - veins, 1 - veins + .15, n1); c = mixc(c, hexc(em), v * .9); e = v * .95
    if moss: k = ss(.35, .8, i.N[:, 1] + (n1 - .5)); c = mixc(c, ramp(np.clip(f * 1.4 - .2, 0, 1), [(0, moss[0]), (.5, moss[1]), (1, moss[2])]), k * .9)
    return h, c, .78 + .2 * (f - .5), np.zeros(len(t)), e
def bclay(J, R, h=.012, extra=None, soft=1., top=.5):
    """J: joints hips, waist, chest, neck, head, sh(oulder) el wr hand, hp kn an toe. R: radii of the same"""
    hi = max(abs(J[k][0]) for k in J) + .45; ys = max(J[k][1] for k in J) + top; k = int(np.ceil(hi / h)); c = Clay((-k * h, -.05, -.95), (hi, ys, 1.05), h); a = c.add; r = R
    a([J['hips'], J['waist'], J['chest'], J['neck']], [r['hips'], r['waist'], r['chest'], r['neck'] * 1.1], 0, r.get('tf', [(1.15, .85), (1.05, .82), (1.25, .86), (1, 1)]), n=50, name='trunk'); a([J['neck'], tuple(A(*J['neck']) * .4 + A(*J['head']) * .6)], [r['neck'], r['neck'] * .92], .05 * soft, n=12, name='neck')
    s, e, w, hd = (A(*J[q]) for q in ('sh', 'el', 'wr', 'ha')); ch = A(*J['chest'])
    a([tuple(ch * A(.3, 1, 1) + A(0, r['chest'] * .55, .0)), tuple(s * .75 + ch * .25 + A(0, .03, 0)), tuple(s)], [r['sh'] * .7, r['sh'] * .95, r['sh']], .10 * soft, n=18, name='trunk'); a([(r['chest'] * .45, ch[1] + r['chest'] * .05, ch[2] + r['chest'] * .55), tuple(s * .8 + ch * .2 + A(0, 0, .06))], [r['chest'] * .48, r['sh'] * .6], .08 * soft, name='trunk')
    a([tuple(s), tuple(s * .5 + e * .5 + A(.02, 0, .01)), tuple(e)], [r['sh'] * .95, r['ar'], r['el']], .08 * soft, n=18, name='ar'); a([tuple(e), tuple(e * .62 + w * .38), tuple(w)], [r['el'], r['fo'], r['wr']], .05 * soft, n=18, name='fo'); a([tuple(w), tuple(hd)], [r['wr'] * .95, r['ha']], .05 * soft, (1.1, .8), name='ha')
    p, kn, an, to = (A(*J[q]) for q in ('hp', 'kn', 'an', 'to')); a([tuple(p + A(-.02, .05, 0)), tuple(p * .6 + kn * .4 + A(.02, 0, .02)), tuple(kn)], [r['th'], r['th'] * .95, r['kn']], .08 * soft, n=20, name='th'); a([tuple(p + A(0, 0, -.08)), tuple(p * .6 + kn * .4 + A(0, 0, -.06))], [r['th'] * .9, r['th'] * .6], .08 * soft, name='th'); a([tuple(kn), tuple(kn * .62 + an * .38 + A(0, 0, -.03)), tuple(an)], [r['kn'], r['sh2'], r['an']], .05 * soft, n=18, name='sh'); a([tuple(an + A(0, -.02, -.04)), tuple(an * .4 + to * .6), tuple(to)], [r['an'] * 1.05, r['an'] * 1.1, r['an'] * .75], .05 * soft, (1.25, .8), n=10, name='ft')
    if extra: extra(c)
    return c.smooth(1)
def bbones(J, jaw=None, extra=()):
    m = lambda a, b, k: tuple(A(*J[a]) * (1 - k) + A(*J[b]) * k); B = [('hips', None, J['hips']), ('spine', 'hips', J['waist']), ('chest', 'spine', m('waist', 'chest', .75)), ('neck', 'chest', J['neck']), ('head', 'neck', m('neck', 'head', .55))]
    if jaw: B.append(('jaw', 'head', jaw))
    sc = tuple(A(*J['sh']) * .45 + A(*J['chest']) * .55)
    for s, q in (('L', 1), ('R', -1)): B += [(n + s, p + s if p not in ('chest', 'hips', 'head') else p, tuple(A(*v) * A(q, 1, 1))) for n, p, v in [('cl', 'chest', sc), ('ar', 'cl', J['sh']), ('fo', 'ar', J['el']), ('ha', 'fo', J['wr']), ('th', 'hips', J['hp']), ('sh', 'th', J['kn']), ('ft', 'sh', J['an'])]]
    return B + list(extra)
def bstart(J):
    def f(n, V):
        x, y = V[:, 0], V[:, 1]
        if n == 'trunk': a = tri([J['hips'][1], (J['waist'][1] + J['chest'][1]) / 2 * .5 + J['waist'][1] * .5, J['chest'][1]], y); k = ss(J['sh'][0] * .45, J['sh'][0] * .95, x) * ss(J['chest'][1] - .12, J['sh'][1], y); return dict(hips=a[0] * (1 - k), spine=a[1] * (1 - k), chest=a[2] * (1 - k), clL=k)
        if n in ('neck', 'head', 'jaw', 'chest', 'hips'): return {n: 1.}
        return {n + 'L': 1.}
    return f
def hand(add, J, l, w, mat='claw', n=4, bone='haL', curl=.5, name='finger', thumb=1):
    """thick fingers, half closed"""
    wr, ha = A(*J['wr']), A(*J['ha']); d = norm(ha - wr); out = norm(A(1, .1, 0) - d * (A(1, .1, 0) @ d)); fw = np.cross(out, d) * -1; fw = fw * np.sign(fw[2] or 1)
    for i in range(n): o = (i - (n - 1) / 2) * w * 1.75; b = ha + fw * o; inw = -out; add(sweep([b - d * w * .3, b + d * l * .42 + inw * l * .06 * curl, b + d * l * .74 + inw * l * .34 * curl, b + d * l * .86 + inw * l * .70 * curl], [w * .92, w * .88, w * .70, w * .25], n=9, sides=7, mat=mat, bone=bone, name=name), 1)
    if thumb: b = wr * .4 + ha * .6 + fw * w * 2.; add(sweep([b, b + fw * l * .30 + d * l * .25, b + fw * l * .30 + d * l * .58 - out * l * .2], [w * .9, w * .8, w * .25], n=7, sides=7, mat=mat, bone=bone, name=name), 1)
def limb(c, *p, up=(1, 0, 0), reach=.4): return Sleeve(c, list(p), up=up, reach=reach, soft=1.)
def rnd_rock(P, Vv, seed, f, amp): e, i_, t = vorc(P, f, seed); return amp * ((i_ - .5) * 1.2 + t * .5 - .55 * ss(.09, 0, e))
