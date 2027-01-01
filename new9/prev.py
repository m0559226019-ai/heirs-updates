import sys; sys.path.insert(0, '/home/claude/base')
import os; os.chdir('/home/claude/base')
import numpy as np, cv2, pv, src
from vb import nrm, F
def bgr(im): return im if im.ndim == 3 else cv2.cvtColor(im, cv2.COLOR_GRAY2BGR)
def show(k, roles, f, W=420, H=840, yaws=(0, -.7, -1.57, 3.14), face=None, tint=None):
    m, o, jt = src.people(k); L = []; dk = []
    for r in roles:
        for nm, q in o.get(r, []):
            t = bgr(m.tex(nm)).copy()
            L.append((q.v, q.n, q.uv, q.t, t))
    a = [pv.draw(L, W=W, H=H, yaw=y, cy=.92, span=1.95) for y in yaws]
    if face: a += [pv.draw(L, W=560, H=H, yaw=y, cy=face, span=.42) for y in (0, -.6, -1.57)]
    cv2.imwrite(f, cv2.hconcat(a))
if __name__ == '__main__':
    show('C', ['body'], '/home/claude/new9/p1.png', face=1.60); show('C', ['skin', 'mouth', 'white', 'iris', 'hi', 'lash', 'line', 'brow', 'body'], '/home/claude/new9/p2.png', face=1.62)
