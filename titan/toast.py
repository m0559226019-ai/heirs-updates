"""model pictures -> the phone's compressed form and the plain ones; copies everything into the game"""
import sys, cv2, os, shutil, json, time; sys.path.insert(0, '/home/claude/tc'); sys.path.insert(0, '/home/claude/titan'); import tc
from lab import webp, O
G = '/home/claude/work/v10'
for n in sys.argv[1:]:
    t = time.time(); webp(n); shutil.copy(f'{O}/{n}.bin', f'{G}/m/{n}.bin'); os.makedirs('/tmp/ast/a', exist_ok=True)
    for k, b, q in (('c', 6, True), ('n', 5, False)):
        im = cv2.imread(f'{O}/{n}_{k}.png', cv2.IMREAD_UNCHANGED); tc.pack(f'{n}_{k}', cv2.cvtColor(im, cv2.COLOR_BGRA2RGBA), b, srgb=q, q=60., out='/tmp/ast/a'); shutil.copy(f'/tmp/ast/a/{n}_{k}.tc', f'{G}/a/')
        for e in ('', '_m'): shutil.copy(f'{O}/{n}_{k}{e}.webp', f'{G}/m/')
    j = f'{G}/a/list.json'; l = json.load(open(j)); l['astc'] = sorted(set([x for x in l['astc'] if x not in (n + '_k', n + '_h')] + [f'{n}_c', f'{n}_n'])); json.dump(l, open(j, 'w'))
    for x in (f'a/{n}_k.tc', f'a/{n}_h.tc', f'm/{n}_k.webp', f'm/{n}_h.webp', f'm/{n}_k_m.webp', f'm/{n}_h_m.webp'):
        if os.path.exists(f'{G}/{x}'): os.remove(f'{G}/{x}')
    print(n, [round(os.path.getsize(f'{G}/{x}') / 1e6, 1) for x in (f'm/{n}.bin', f'a/{n}_c.tc', f'a/{n}_n.tc', f'm/{n}_c.webp', f'm/{n}_n.webp')], 'MB', round(time.time() - t, 1), 's')
