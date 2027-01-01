"""Reads the open VRoid sample people (licence in the files: everyone may change, share and sell them, no credit needed) as plain parts."""
import json, struct, numpy as np, cv2, sys
sys.path.insert(0, '/home/claude/base')
import vb
from vb import Part, BN, BI, F
D = '/home/claude/npx9/'; FILES = {'C': D + '_v-idol_vidol-agent-sample-c/package/model.vrm', 'A': D + '_v-idol_vidol-agent-sample-a/package/model.vrm', 'B': D + '_v-idol_vidol-agent-sample-b/package/model.vrm'}
class Vrm:
    def __init__(s, k):
        b = open(FILES[k], 'rb').read(); n = struct.unpack('<I', b[12:16])[0]; s.J = json.loads(b[20:20 + n]); s.B = b[28 + n:]; s.k = k
    def acc(s, i):
        a = s.J['accessors'][i]; v = s.J['bufferViews'][a['bufferView']]; t = {5120: np.int8, 5121: np.uint8, 5122: np.int16, 5123: np.uint16, 5125: np.uint32, 5126: np.float32}[a['componentType']]; c = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4, 'MAT4': 16}[a['type']]; o = v.get('byteOffset', 0) + a.get('byteOffset', 0); st = v.get('byteStride')
        if st and st != t().itemsize * c: return np.lib.stride_tricks.as_strided(np.frombuffer(s.B, t, offset=o, count=(st * (a['count'] - 1)) // t().itemsize + c), (a['count'], c), (st, t().itemsize)).copy()
        return np.frombuffer(s.B, t, a['count'] * c, o).reshape(-1, c).copy()
    def img(s, i): v = s.J['bufferViews'][s.J['images'][i]['bufferView']]; return cv2.imdecode(np.frombuffer(s.B, np.uint8, v['byteLength'], v.get('byteOffset', 0)), -1)
    def tex(s, mat):
        for m in s.J['materials']:
            if mat in m['name']: return s.img(s.J['textures'][m['pbrMetallicRoughness']['baseColorTexture']['index']]['source'])
    def load(s):
        J = s.J; N = J['nodes']; par = {c: i for i, n in enumerate(N) for c in n.get('children', [])}; wp = {}
        def pos(i):
            if i is None: return np.zeros(3)
            if i not in wp: wp[i] = pos(par.get(i)) + np.array(N[i].get('translation', [0, 0, 0]))
            return wp[i]
        fl = np.array([-1, 1, -1]); jt = {n['name']: pos(i) * fl for i, n in enumerate(N) if n['name'].startswith('J_')}; out = {}; mnode = {n['mesh']: n.get('skin', 0) for n in N if 'mesh' in n}
        for mi, m in enumerate(J['meshes']):
            jn = J['skins'][mnode[mi]]['joints']; M = np.zeros((len(jn), len(BN))); bust = np.zeros(len(jn)); names = (m.get('extras') or {}).get('targetNames') or (m['primitives'][0].get('extras') or {}).get('targetNames') or []
            for a, q in enumerate(jn):
                b = vb._bone(N[q]['name']); [M.__setitem__((a, BI[x]), 1 / (len(b) if isinstance(b, tuple) else 1)) for x in (b if isinstance(b, tuple) else (b,))]; bust[a] = 'Bust' in N[q]['name']
            for pi, p in enumerate(m['primitives']):
                nm = J['materials'][p['material']]['name']; A = p['attributes']; ix = s.acc(p['indices']).reshape(-1, 3).astype(np.int64); u, inv = np.unique(ix, return_inverse=True); v = s.acc(A['POSITION'])[u] * fl; n = s.acc(A['NORMAL'])[u] * fl; uv = s.acc(A['TEXCOORD_0'])[u]; j = s.acc(A['JOINTS_0'])[u].astype(int); w = s.acc(A['WEIGHTS_0'])[u].astype(np.float64); w /= w.sum(1, keepdims=True)
                q = Part(v, inv.reshape(-1, 3), uv, (M[j] * w[..., None]).sum(1), n, {'bust': (bust[j] * w).sum(1).astype(F)})
                for ti, tg in enumerate(p.get('targets', [])): q.f['m:' + names[ti].split('Fcl_')[-1]] = (s.acc(tg['POSITION'])[u] * fl).astype(F)
                out.setdefault(nm, []).append(q)
        return out, jt
ROLE = (('FaceMouth', 'mouth'), ('EyeWhite', 'white'), ('FaceEyeline', 'line'), ('FaceEyelash', 'lash'), ('FaceBrow', 'brow'), ('EyeIris', 'iris'), ('EyeHighlight', 'hi'), ('EyeExtra', 'extra'), ('Face_00_SKIN', 'skin'), ('Body', 'body'), ('Tops', 'tops'), ('Bottoms', 'bottoms'), ('Shoes', 'shoes'), ('HAIR', 'hair'))
def people(k):
    m = Vrm(k); P, jt = m.load(); o = {}
    for nm, l in P.items():
        r = next(b for a, b in ROLE if a in nm)
        for q in l: o.setdefault(r, []).append((nm, q))
    return m, o, jt
if __name__ == '__main__':
    for k in 'CAB':
        m, o, jt = people(k); print(k, {r: (len(l), sum(len(q.t) for _, q in l)) for r, l in o.items()}); b = o['body'][0][1]; print(' body y', b.v[:, 1].min().round(3), b.v[:, 1].max().round(3), 'x', np.abs(b.v[:, 0]).max().round(3)); print(' ', {n: tuple(jt['J_Bip_' + n].round(3)) for n in ('C_Hips', 'C_Spine', 'C_Chest', 'C_Neck', 'C_Head', 'L_UpperArm', 'L_LowerArm', 'L_Hand', 'L_UpperLeg', 'L_LowerLeg', 'L_Foot')})
