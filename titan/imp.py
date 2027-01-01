"""the living shard: a sprite made of splinters round a spark, behind a little mask"""
from bipkit import *
J = dict(hips=(0, .40, 0), waist=(0, .50, 0), chest=(0, .62, .01), neck=(0, .72, .02), head=(0, .84, .04), sh=(.13, .66, .01), el=(.23, .54, .0), wr=(.28, .40, .06), ha=(.29, .32, .08), hp=(.065, .38, 0), kn=(.09, .22, .035), an=(.095, .06, -.01), to=(.10, .02, .06))
def clay(h=.006):
    k = int(np.ceil(.2 / h)); c = Clay((-k * h, .2, -.2), (.2, 1., .2), h); a = c.add; a([(0, .42, 0), (0, .50, 0), (0, .64, .01), (0, .72, .02)], [.045, .032, .062, .026], 0, n=20, name='trunk'); a([(0, .80, .03), (0, .87, .03)], [.075, .07], .02, name='head'); return c
def parts(c):
    L = []; add = put(L); cr = lambda P, w, bn, both=1, n=6, up=(0, 1, 0), nm='crys', sd=5: add(sweep([tuple(q) for q in P], w, n=n, sides=sd, up=up, mat='crystal', bone=bn, name=nm), both, hard=1)
    add(ball((0, .60, .065), .030, 12, 8, 'core', 'chest', 'heart', (1, 1.3, .7)))
    cr([(0, .74, .02), (0, .62, .0), (0, .40, -.01), (0, .30, .0)], [.03, .085, .055, 0], 'chest', 0, 9, (1, 0, 0), 'torso', 6); cr([(.05, .70, .02), (.10, .60, .03), (.07, .46, .02)], [.02, .045, 0], 'chest')
    cr([(.09, .68, .01), (.15, .67, 0), (.235, .53, 0)], [.03, .052, .010], 'arL'); cr([(.20, .60, 0), (.245, .52, .01), (.30, .30, .09), (.31, .18, .13)], [.015, .050, .030, 0], 'foL', 1, 8); cr([(.14, .68, 0), (.21, .78, -.02), (.26, .90, -.06)], [.030, .034, 0], 'clL')
    cr([(.05, .43, 0), (.085, .34, .02), (.095, .20, .035)], [.03, .046, .010], 'thL'); cr([(.09, .27, .05), (.095, .18, .02), (.10, .02, .0)], [.012, .042, 0], 'shL', 1, 7); cr([(.09, .22, .06), (.095, .27, .10), (.10, .33, .12)], [.02, .022, 0], 'shL')
    # head: a kite of crystal, mask, two long ears, a fringe of splinters
    cr([(0, 1.04, -.03), (0, .92, .02), (0, .84, .03), (0, .72, .07)], [0, .085, .100, 0], 'head', 0, 10, (0, 0, 1), 'skull', 6); 
    sym = lambda r: np.vstack([r, (np.asarray(r, float) * A(-1, 1, 1))[::-1][1:]]); v = np.abs(np.linspace(-1, 1, 11))[None]; net = loft([sym([(.028, 1.00, .075), (.012, 1.01, .085), (0, 1.02, .088)]), sym([(.105, .93, .055), (.055, .935, .115), (0, .94, .130)]), sym([(.098, .84, .060), (.050, .84, .125), (0, .84, .142)]), sym([(.012, .745, .098), (.006, .742, .102), (0, .74, .105)])], 14, 11)
    class C_: grad = lambda s, X: np.tile(A(0, 0, 1.), (len(X), 1))
    add(plate(C_(), net, .012, 0, .006, mat='bone', bone='head', name='mask', snapit=False)); e = ball((.040, .855, .140), .017, 10, 7, 'eye', 'head', 'eye', (1.35, .55, .5)); e.V = (e.V - A(.040, .855, .140)) @ rotm((0, 0, 1), .35).T + A(.040, .855, .140); add(e, 1)
    cr([(.06, .93, .0), (.15, 1.04, -.05), (.22, 1.20, -.14)], [.030, .040, 0], 'head'); cr([(.075, .87, -.01), (.18, .90, -.07), (.27, .97, -.16)], [.024, .030, 0], 'head'); cr([(0, 1.00, .02), (0, 1.13, -.03), (0, 1.27, -.12)], [.028, .032, 0], 'head', 0)
    for i in range(6): q = i / 6 * 6.283 + .3; o = A(np.cos(q) * .30, .62 + .05 * np.sin(i * 2), np.sin(q) * .30); add(sweep([o - A(0, .055, 0), o, o + A(0, .075, 0)], [0, .017, 0], n=5, sides=5, mat='crystal', bone='orb', name='bit'), 0, hard=1)
    return L
B = bbones(J, None, [('orb', 'chest', (0, .62, 0))]); start = bstart(J)
P = Pal(HD=[(0, '#0c5a6a'), (1, '#4ae0d8')], XT=[(0, '#0e6a7e'), (.35, '#22b8b4'), (.7, '#8affea'), (1, '#ffffff')], BN=('#3a4a5a', '#a8b8c4', '#eef4f8', '#ffffff'), EY=[(0, '#ffffff'), (.5, '#b0fff4'), (1, '#20d0c0')], EM='#59f0dc', gem='#c8fff6')
hide = lambda k, i, sd: OUT(i, 0, '#0a2a34' and hexc('#0e4a58'), .3, 0, .25)
if __name__ == '__main__':
    c = clay(); L = parts(c); S = [(c, 'body', 700, None)]
    if '-l' in sys.argv: look_(S, L, 'im', [(.45, .08), (1.4, .05)], (0, .62, 0), 2.7); sys.exit()
    build('imp', B, S, L, start, paintall(P, hide), dens=dict(mask=1.6, body=.5), size=1024, eyes=[(s * .040, .855, .15) for s in (1, -1)], tint=(.2, .35, .45), lod='.95,.5,.2')
