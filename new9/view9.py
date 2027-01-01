"""Look at a finished (or half finished) character quickly, coloured the way the game's new shader will."""
from kit9 import *
import pv
TIP = .30
def tinted(c, hc=('#0b0c16', '#23253a', '#8fa3d8', '#1f7f8c')):  # the atlas with the hair page coloured in
    im = c.col.copy(); k = c.lm[..., 1:2] * .5 + .5; k[:1024, :1024] = 1; im[..., :3] *= k; x, y, w, h = PAGES['hair']; t = im[y:y + h, x:x + w, :3].copy() / 255; tip, hi, tone = t[..., 0:1], t[..., 1:2], t[..., 2:3]; d, m, l, tp = (hexc(q) for q in hc); col = d + (m - d) * np.clip((tone - .25) / .6, 0, 1); col = col + (tp - col) * tip * TIP; col = col + (l - col) * hi * .85; im[y:y + h, x:x + w, :3] = col; return im
def sheet9(c, parts, f, views=((0, None, None), (-.65, None, None), (1.0, None, None), (3.14, None, None)), hc=None, W=620, H=1240, ss_=2, bg=(196, 186, 178)):
    im = tinted(c, *([hc] if hc else [])); L = [(p.v, p.n, p.uv, p.t, im) for p in parts]; a = []; Ht = max(p.v[:, 1].max() for p in parts)
    for v in views:
        y, cy, sp = v[:3]; cy = Ht * .5 if cy is None else cy; sp = Ht * 1.08 if sp is None else sp; q = pv.draw(L, W=W * ss_, H=H * ss_, yaw=y, cy=cy, span=sp, bg=bg); a.append(cv2.resize(q, (W, H), interpolation=cv2.INTER_AREA))
    cv2.imwrite(f, cv2.hconcat(a))
def head9(c, parts, f, yaws=(0, -.6, -1.4, 2.4, 3.14), sp=.46, dy=.0, **k): y = c.b.Q['head'][1] + .09 + dy; sheet9(c, parts, f, [(q, y, sp) for q in yaws], W=520, H=620, **k)
