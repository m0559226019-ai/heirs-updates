s=open('g3/arch.js').read()
def r(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:90]);s=s.replace(a,b)
r("vertexShader: 'attribute vec3 color;attribute float ly;varying","vertexShader: 'attribute vec4 cl;varying")
r("vC=color;vL=ly;","vC=cl.rgb*cl.rgb;vL=floor(cl.a*255.+.5);")
i=s.index("const K = new Float32Array(o.C);");j=s.index("g.computeBoundingSphere(); return g; }",i)
s=s[:i]+"const K = new Uint8Array(n * 4); for (let i = 0; i < n; i++) { for (let k = 0; k < 3; k++) K[i * 4 + k] = Math.min(255, Math.sqrt(o.C[i * 3 + k]) * 255 + .5); K[i * 4 + 3] = o.Y[i]; } g.setAttribute('cl', new T.BufferAttribute(K, 4, true)); g.computeBoundingSphere(); lean(g); return g; }"+s[j+len("g.computeBoundingSphere(); return g; }"):]
r("import { share, NOISE, HAZE, SHADE } from './gfx.js';","import { share, NOISE, HAZE, SHADE, lean } from './gfx.js';")
open('g3/arch.js','w').write(s)
s=open('g3/gfx.js').read()
r("export const getTC = async","// once a shape or a picture is on the graphics chip, the copy in ordinary memory is let go\nconst drop = function () { this.array = null; }; export const lean = g => { for (const k in g.attributes) { const a = g.attributes[k]; (a.isInterleavedBufferAttribute ? a.data : a).onUpload(drop); } if (g.index) g.index.onUpload(drop); return g; };\nexport const getTC = async")
r("if (h.s) t.colorSpace = T.SRGBColorSpace; t.needsUpdate = true; return t; };\nconst bits","if (h.s) t.colorSpace = T.SRGBColorSpace; t.onUpdate = () => { for (const q of m) q.data = null; t.onUpdate = null; }; t.needsUpdate = true; return t; };\nconst bits")
open('g3/gfx.js','w').write(s)
s=open('g3/land.js').read()
print(s.count('gm)'), [m for m in ['P[','Nm['] ])
