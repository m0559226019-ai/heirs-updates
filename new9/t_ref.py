from view9 import *
for k in 'ABC':
    s = Base(k); T = s.tx['skin']; B_ = s.tx['body']; print(k, 'skin', T.shape, 'body', B_.shape, 'ref patch', np.median(T[380:440, 460:560].reshape(-1, T.shape[2]), 0))
    for nm, t in (('skin', T), ('body', B_)):
        q = (t[..., :3].reshape(-1, 3) // 8); u, c = np.unique(q, axis=0, return_counts=True); o = np.argsort(-c)[:6]; print('  ', nm, [(tuple(int(z) * 8 + 4 for z in u[i]), int(c[i])) for i in o])
    a = cv2.resize(T[..., :3], (520, 520), interpolation=cv2.INTER_AREA); b = cv2.resize(B_[..., :3], (520, 520), interpolation=cv2.INTER_AREA); cv2.imwrite(f'/tmp/r{k}.png', np.hstack([a, b]))
cv2.imwrite('/home/claude/c2.png', cv2.vconcat([cv2.imread(f'/tmp/r{k}.png') for k in 'AC']))
for k in 'B':
    s = Base(k)
    for i, q in enumerate(s.hair): t = q.uv[:, 1]; print(i, len(q.v), 'y %.2f %.2f x %.2f %.2f z %.2f %.2f' % (q.v[:, 1].min(), q.v[:, 1].max(), q.v[:, 0].min(), q.v[:, 0].max(), q.v[:, 2].min(), q.v[:, 2].max()))
