from view9 import *
s = Base('C').use(); im = [];
for r in ('shoes', 'tops', 'bottoms'):
    p = s.p[r]; t = s.tx[r]; print(r, len(p.v), len(p.t), p.v.min(0).round(3), p.v.max(0).round(3), t.shape); t = t if t.shape[2] == 4 else np.dstack([t, np.full(t.shape[:2], 255, np.uint8)])
    y = (p.v[:, 1].min() + p.v[:, 1].max()) / 2; sp = np.ptp(p.v[:, 1]) * 1.2; a = [pv.draw([(p.v, p.n, p.uv, p.t, t)], W=600, H=600, yaw=q, cy=y, span=max(sp, .34)) for q in (0, -.8, -1.57, 3.14)]; im.append(cv2.hconcat(a))
cv2.imwrite('p.png', cv2.vconcat(im)); print(s.J)
