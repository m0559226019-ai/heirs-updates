// Trees, plants and rocks. Branches grown by rule, leaves from photographs, and a picture of every tree for the far country.
import * as T from 'three';
import { share, clock as time, NOISE, HAZE, SHADE, getTC } from './gfx.js';
import { LITE, makePlain } from './toonmat.js';
const rng = s => () => (s = (s * 16807) % 2147483647) / 2147483647, C = c => ({ value: new T.Color(c) });
let raw = null, leafT = null, job = null;
const gunzip = async r => new Response(r.body.pipeThrough(new DecompressionStream('gzip'))).arrayBuffer();
export const loadFlora = () => job || (job = (async () => { const [b, t] = await Promise.all([fetch('./m/trees.bin').then(r => { if (!r.ok) throw new Error('trees'); return gunzip(r); }), getTC('leaf', {})]); const n = new DataView(b).getUint32(0, true); raw = { h: JSON.parse(new TextDecoder().decode(new Uint8Array(b, 4, n))), b: b.slice(4 + n) };
  if (t) leafT = t; else { const im = await createImageBitmap(await (await fetch('./m/leaf.webp')).blob(), { premultiplyAlpha: 'none' }); leafT = new T.Texture(im); leafT.flipY = false; leafT.premultiplyAlpha = false; leafT.colorSpace = T.SRGBColorSpace; leafT.minFilter = T.LinearMipmapLinearFilter; leafT.needsUpdate = true; } leafT.wrapS = leafT.wrapT = T.ClampToEdgeWrapping; leafT.anisotropy = 1; })().catch(e => { job = null; throw e; }));
const A = (q, K) => new K(raw.b, q[0], q[1]);
const points = (g, m) => { const q = A(m.p, Uint16Array), P = new Float32Array(q.length); for (let i = 0; i < q.length; i++) { const a = i % 3; P[i] = m.lo[a] + q[i] / 65535 * (m.hi[a] - m.lo[a]); } g.setAttribute('position', new T.BufferAttribute(P, 3)); const n = A(m.n, Int8Array), N = new Int8Array(n.length / 3 * 4); for (let i = 0; i < n.length / 3; i++) { N[i * 4] = n[i * 3]; N[i * 4 + 1] = n[i * 3 + 1]; N[i * 4 + 2] = n[i * 3 + 2]; } g.setAttribute('normal', new T.InterleavedBufferAttribute(new T.InterleavedBuffer(N, 4), 3, 0, true)); return P; };
const leafG = m => { const g = new T.BufferGeometry(); points(g, m); g.setAttribute('uv', new T.BufferAttribute(A(m.u, Uint16Array), 2, true)); const c = A(m.c, Uint8Array), S = new Float32Array(c.length); for (let i = 0; i < c.length; i++) S[i] = c[i] / 255; g.setAttribute('sh', new T.BufferAttribute(S, 1)); if (m.z) g.setAttribute('z', new T.BufferAttribute(A(m.z, Uint8Array), 4, true)); g.setIndex(new T.BufferAttribute(A(m.i, Uint16Array), 1)); g.computeBoundingSphere(); return g; };
const solidG = (m, idx, col) => { const g = new T.BufferGeometry(), P = points(g, m), K = new Float32Array(P.length), c = new T.Color(col), H = m.hi[1] - m.lo[1], Q = m.c && A(m.c, Uint8Array); for (let i = 0; i < P.length; i += 3) { const k = Q ? Q[i / 3] / 196 : .78 + .34 * (P[i + 1] - m.lo[1]) / H; K[i] = c.r * k; K[i + 1] = c.g * k; K[i + 2] = c.b * k; } g.setAttribute('color', new T.BufferAttribute(K, 3)); g.setIndex(new T.BufferAttribute(A(idx, Uint16Array), 1)); g.computeBoundingSphere(); return g; };
/* leaves -------------------------------------------------------------------------------------------- */
const WIND = `vec3 blow(vec3 p,vec4 o){float g=sin(time*.9+o.x*.05+o.z*.04)*.5+.5;float k=max(0.,p.y-1.)*(.012+.020*g);p.x+=(sin(time*1.3+o.x*.3+p.y*.25)+.4*sin(time*3.1+p.x*1.6+o.z))*k;p.z+=(cos(time*1.1+o.z*.3)+.4*sin(time*2.7+p.z*1.7))*k*.7;return p;}`;
// light falls on a leaf, glows through it from behind, and dims toward the heart of the crown. Worked out at the corners of
// each spray, so a wood of many thousand leaves costs one look at a picture for each point of the screen
const LIT = `uniform vec3 ti;uniform vec4 tv;
vec3 leafy(vec3 N,vec3 V,vec2 s,float sh){vec3 b=ti*(1.+tv.w*(s.y-.5)*.7)*mix(vec3(.95,.99,1.06),vec3(1.10,1.03,.84),s.y);float d=s.x,nl=dot(N,sun)*.5+.5,h=nl*.52+(N.y*.5+.5)*.24+d*.38-.10,l=smoothstep(.40,.76,h)*sh,m=smoothstep(.16,.54,h);vec3 c=amb(N,.55+.45*d)*mix(vec3(.46,.66,.84),vec3(.88,.98,.92),m);c+=sunC*vec3(1.04,1.,.82)*l*.92;float tr=pow(max(dot(-V,sun),0.),2.5);c+=tv.rgb*sunC*(tr*.95+.10*smoothstep(.55,.2,nl))*sh*(.35+.65*d);return b*c;}`;
// a clump always turns its face to the eye, with the tips of its leaves pointing away from the heart of the tree
export const PUFF = `attribute vec4 z;uniform float zk;
vec3 turnTo(vec3 w,vec3 N,float ox,float k0){vec3 R=vec3(viewMatrix[0][0],viewMatrix[1][0],viewMatrix[2][0]),U=vec3(viewMatrix[0][1],viewMatrix[1][1],viewMatrix[2][1]);float a0=z.y*6.2832;vec2 d=vec2(dot(N,R),dot(N,U))+vec2(cos(a0),sin(a0))*.28;float an=atan(-d.x,d.y)+sin(time*1.7+a0*3.+ox)*.055,ca=cos(an),sa=sin(an);vec2 k=(z.zw-.5)*z.x*4.*zk*k0;return w+R*(k.x*ca-k.y*sa)+U*(k.x*sa+k.y*ca);}`;
const V = `attribute float sh;varying vec2 u;varying float off;uniform vec4 see;varying vec3 va,vh;varying vec2 vz;${NOISE}${HAZE}${SHADE}${LITE}${LIT}${WIND}
#ifdef PUFF
${PUFF}
#endif
void main(){u=uv;mat4 M=modelMatrix;
#ifdef USE_INSTANCING
M=modelMatrix*instanceMatrix;
#endif
vec4 o=M*vec4(0.,0.,0.,1.);vec2 s=vec2(sh,fract(sin(o.x*12.9898+o.z*78.233)*43758.5453));vec3 p=blow(position,o);
#ifndef PUFF
p+=normal*sin(time*3.6+p.x*2.+p.y*3.+o.x)*.022;
#endif
vec4 q=M*vec4(p,1.);vec3 w=q.xyz,N=normalize(mat3(M)*normal),tc=cameraPosition-w;float zd=length(tc);
#ifdef PUFF
s.y=fract(s.y+(z.y-.5)*.34);
#endif
#ifdef SNOW
s.y=s.y*.5+.25;
#endif
vec3 F=haze(vec3(0.),w);float f=haze(vec3(1.),w).r-F.r;va=leafy(N,tc/zd,s,mix(1.,shadeS(w+N*.35),.80)*(1.-cloudS(w.xz)))*f;vh=F;vz=vec2(zd,s.x*.72+N.y*.26);
#ifdef PUFF
w=turnTo(w,N,o.x,length(M[0].xyz));
#endif
off=99.;if(see.w>.5){vec3 r9=see.xyz-cameraPosition,q9=w-cameraPosition;float L9=length(r9);r9/=L9;float t9=dot(q9,r9);if(t9<L9+.7)off=length(q9-r9*t9)*L9/max(t9,.6);}
gl_Position=projectionMatrix*viewMatrix*vec4(w,1.);}`;
const FR = `uniform sampler2D map,nz;varying vec2 u;varying vec3 va,vh;varying vec2 vz;varying float off;
void main(){vec4 t=texture2D(map,u);if(t.a<.42)discard;if(off<3.4&&texture2D(nz,gl_FragCoord.xy/256.).a>smoothstep(1.2,3.4,off)*.9+.06)discard;if(vz.x<8.5&&texture2D(nz,gl_FragCoord.xy/256.).a>smoothstep(2.8,8.5,vz.x))discard;
#ifdef SNOW
t.rgb=mix(t.rgb,vec3(.98,1.10,1.26),smoothstep(.30,.72,vz.y+(dot(t.rgb,vec3(.6))-.12)*2.2)*.94);
#endif
gl_FragColor=vec4(t.rgb*va+vh,1.);}`;
const KIND = { // tint, light through the leaf, how much one tree differs from the next, bark
  tree: ['#d2e6a8', '#c8d85a', .35, '#7d6a55'], tree2: ['#c4dca8', '#bcd860', .35, '#8a7a68'], tree3: ['#dcea9c', '#d2de5a', .40, '#75624e'], blossom: ['#ffe4ec', '#ffb0c4', .22, '#6e5650'], blossom2: ['#ffd6e6', '#ff9fbe', .25, '#6a524e'], red: ['#f6cfa8', '#ff9a4a', .40, '#6a5248'], red2: ['#f0a890', '#ff7a3a', .45, '#604a42'], pine: ['#b4cfae', '#90b070', .30, '#6b5444'], pine2: ['#c0d8bc', '#98b880', .30, '#6b5444'], spine: ['#c8dcd4', '#a8c0b0', .16, '#6b5a50'], spine2: ['#d0e2dc', '#b0c8b8', .16, '#6b5a50'], bush: ['#cfe49c', '#c4d85a', .40, '#6b5a48'], bush2: ['#bcd694', '#b4cc58', .40, '#6b5a48'], palm: ['#d8e8a8', '#d0dc58', .30, '#8f7458'], fern: ['#e8ffa8', '#d8f070', .35, null], weed: ['#e0f8a8', '#d8f070', .40, null] };
const TILED = ['palm', 'fern', 'weed'], leafMat = k => { const [a, b, v] = KIND[k], t = new T.Color(b), m = new T.ShaderMaterial({ side: T.DoubleSide, defines: { ...(k.startsWith('spine') ? { SNOW: 1 } : {}), ...(TILED.includes(k) ? {} : { PUFF: 1 }) }, uniforms: share({ zk: { value: 1 }, map: { value: leafT }, ti: C(a), tv: { value: new T.Vector4(t.r * 1.5, t.g * 1.5, t.b * 1.5, v) } }), vertexShader: V, fragmentShader: FR }); m.userData.leaf = leafT; return m; };
/* cards built here: palm fronds, ferns, weeds */
const mk = () => ({ P: [], N: [], U: [], S: [], I: [] }), done = q => { const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(q.P, 3)); g.setAttribute('normal', new T.Float32BufferAttribute(q.N, 3)); g.setAttribute('uv', new T.Float32BufferAttribute(q.U, 2)); g.setAttribute('sh', new T.Float32BufferAttribute(q.S, 1)); g.setIndex(q.I); g.computeBoundingSphere(); return g; };
const TILE = { palm: [.25, .5], fern: [.5, .5], weed: [.75, .5] };
// a strip that bends along its length: base, heading, lift at the root, droop, length, half width, fold
const strip = (q, tile, o, an, el, droop, L, W, seg, fold, s0) => { const [tu, tv] = TILE[tile], D = [Math.cos(an), Math.sin(an)], S = [-Math.sin(an), Math.cos(an)]; let x = 0, y = 0, e = el; const b = q.P.length / 3; for (let i = 0; i <= seg; i++) { const t = i / seg, up = [-Math.sin(e), Math.cos(e)]; for (const k of [-1, 0, 1]) { const f = k ? -Math.abs(fold) * W : 0; q.P.push(o[0] + D[0] * x + S[0] * W * k + D[0] * up[0] * f, o[1] + y + up[1] * f, o[2] + D[1] * x + S[1] * W * k + D[1] * up[0] * f); const nx = D[0] * up[0] + S[0] * k * .45, ny = up[1], nz = D[1] * up[0] + S[1] * k * .45, l = Math.hypot(nx, ny, nz); q.N.push(nx / l, ny / l, nz / l); q.U.push(tu + .25 * (.5 + k * .492), tv + .5 * (.994 - t * .988)); q.S.push(Math.min(1, s0 + t * .7)); } if (i < seg) for (const k of [0, 1]) { const a = b + i * 3 + k; q.I.push(a, a + 1, a + 3, a + 1, a + 4, a + 3); } const h = L / seg; x += Math.cos(e) * h; y += Math.sin(e) * h; e -= droop / seg; } };
const palmLeaf = (n, seg) => { const q = mk(), r = rng(7); for (let i = 0; i < n; i++) { const u = i / n, an = i * 2.39996, el = 1.25 - u * 1.55; strip(q, 'palm', [Math.cos(an) * .12 + .95, 6.55, Math.sin(an) * .12], an, el, 1.15 + u * .5 + r() * .25, 3.5 + r() * .7, .72, seg, .32, .25 + .3 * (1 - u)); } return done(q); };
const palmWood = n => { const P = [], N = [], K = [], I = [], c = new T.Color('#8f7458'), rings = n * 9; for (let j = 0; j <= rings; j++) { const t = j / rings, y = t * 6.7, x = .95 * t ** 1.7, r = (.30 - .12 * t + .10 * Math.exp(-t * 14)) * (1 + .10 * ((j * 2) % 3 === 0 ? 1 : 0)); for (let i = 0; i <= n * 4; i++) { const a = i / (n * 4) * 6.2832; P.push(x + Math.cos(a) * r, y - .2, Math.sin(a) * r); N.push(Math.cos(a), .15, Math.sin(a)); const k = .75 + .35 * (j % 2); K.push(c.r * k, c.g * k, c.b * k); if (j < rings && i < n * 4) { const b = j * (n * 4 + 1) + i, d = b + n * 4 + 1; I.push(b, d, b + 1, b + 1, d, d + 1); } } } const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(P, 3)); g.setAttribute('normal', new T.Float32BufferAttribute(N, 3)); g.setAttribute('color', new T.Float32BufferAttribute(K, 3)); g.setIndex(I); g.computeBoundingSphere(); return g; };
const tuft = (tile, n, L, W, el) => { const q = mk(), r = rng(n * 31); for (let i = 0; i < n; i++) { const an = i / n * 6.283 + r() * .5; strip(q, tile, [Math.cos(an) * .05, -.04, Math.sin(an) * .05], an, el + (r() - .5) * .3, .55, L * (.8 + r() * .4), W, 2, .12, .35); } return done(q); };
/* pictures of the trees, taken once, for everything far away ---------------------------------------------------- */
const VIEWS = 2, CELLS = 5; // five by five pictures
export const farPictures = (rn, F) => { const S = 384 * CELLS, rt = new T.WebGLRenderTarget(S, S, { generateMipmaps: true, minFilter: T.LinearMipmapLinearFilter, magFilter: T.LinearFilter, type: T.UnsignedByteType }), sc = new T.Scene(), cam = new T.OrthographicCamera(-1, 1, 1, -1, -60, 60), sv = rn.getRenderTarget(), cc = new T.Color(), ca = rn.getClearAlpha(); rn.getClearColor(cc); rt.texture.anisotropy = 1;
  const lmk = pf => new T.ShaderMaterial({ side: T.DoubleSide, defines: pf ? { PUFF: 1 } : {}, uniforms: { map: { value: leafT }, sn: { value: 0 }, zk: { value: 1 }, time: { value: 0 } }, vertexShader: `attribute float sh;varying vec2 u;varying float s,ny;uniform float time;
#ifdef PUFF
${PUFF}
#endif
void main(){u=uv;s=sh;ny=normal.y;vec3 w=(modelMatrix*vec4(position,1.)).xyz;
#ifdef PUFF
w=turnTo(w,normal,0.,1.);
#endif
gl_Position=projectionMatrix*viewMatrix*vec4(w,1.);}`, fragmentShader: 'uniform sampler2D map;uniform float sn;varying vec2 u;varying float s,ny;void main(){vec4 t=texture2D(map,u);if(t.a<.42)discard;t.rgb=mix(t.rgb,vec3(.92,1.02,1.16),sn*.66*smoothstep(.30,.72,s*.72+ny*.26+(dot(t.rgb,vec3(.6))-.12)*2.2));gl_FragColor=vec4(sqrt(t.rgb*(.42+.70*smoothstep(-.05,.8,s))),1.);}' }), lmP = lmk(1), lmT = lmk(0), wm = new T.ShaderMaterial({ vertexShader: 'attribute vec3 color;varying vec3 c;void main(){c=color;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: 'varying vec3 c;void main(){gl_FragColor=vec4(sqrt(c*.55),1.);}' });
  rn.setRenderTarget(rt); rn.setClearColor(new T.Color('#3a4a24'), 0); rt.scissorTest = true; const at = {}; let n = 0; rt.viewport.set(0, 0, S, S); rt.scissor.set(0, 0, S, S); rn.clear();
  for (const k of F.names) { const lm = TILED.includes(k) ? lmT : lmP; lm.uniforms.sn.value = k.startsWith('spine') ? 1 : 0; const f = F.kinds[k], a = new T.Mesh(f.l[0], lm), b = f.w[0] && new T.Mesh(f.w[0], wm); sc.add(a); if (b) sc.add(b); const h = f.h, r = Math.max(f.r, h * .5) * 1.06; at[k] = { n, h: r * 2 }; for (let v = 0; v < VIEWS; v++, n++) { const x = n % CELLS, y = n / CELLS | 0; rt.viewport.set(x * 384, y * 384, 384, 384); rt.scissor.copy(rt.viewport); rn.setRenderTarget(rt); cam.left = -r; cam.right = r; cam.bottom = -.02 * r; cam.top = 1.98 * r; cam.updateProjectionMatrix(); const q = v * 1.5708 + .4; cam.position.set(f.cx + Math.sin(q), 0, f.cz + Math.cos(q)); cam.lookAt(f.cx, 0, f.cz); cam.updateMatrixWorld(true); rn.render(sc, cam); } sc.remove(a); if (b) sc.remove(b); }
  rn.setRenderTarget(sv); rn.setClearColor(cc, ca); lmP.dispose(); lmT.dispose(); wm.dispose(); F.pic = { t: rt.texture, at }; return F.pic; };
/* one quad for every tree in the country; it turns to the eye, and steps aside where the real tree stands */
export const makeFar = (F, list, near) => { const n = list.length, a = new Float32Array(n * 4), b = new Float32Array(n * 4); list.forEach((q, i) => { const e = F.pic.at[q[0]]; a.set([q[1], q[2], q[3], q[4] * e.h], i * 4); b.set([e.n + ((i * 7) % VIEWS), q[5], (i * .618) % 1, F.names.indexOf(q[0])], i * 4); }); const g = new T.InstancedBufferGeometry(); g.setAttribute('position', new T.BufferAttribute(new Float32Array([-.5, 0, 0, .5, 0, 0, .5, 1, 0, -.5, 1, 0]), 3)); g.setIndex([0, 1, 2, 0, 2, 3]); g.setAttribute('a', new T.InstancedBufferAttribute(a, 4)); g.setAttribute('b', new T.InstancedBufferAttribute(b, 4)); g.instanceCount = n;
  const tis = F.names.map(k => new T.Color(KIND[k][0]).multiplyScalar(k.startsWith('spine') ? .80 : 1)), m = new T.Mesh(g, new T.ShaderMaterial({ side: T.DoubleSide, uniforms: share({ map: { value: F.pic.t }, near: { value: near }, reach: { value: 900 }, tis: { value: tis }, ti: C('#fff'), tv: { value: new T.Vector4(.9, .9, .4, .3) } }), vertexShader: `attribute vec4 a,b;uniform float reach;uniform vec3 tis[${F.names.length}];varying vec2 u;varying vec3 n,w,tc2;varying float r;varying vec2 q2;void main(){vec3 d=a.xyz-cameraPosition;float z=length(d.xz);if(b.y>.5||z>reach){gl_Position=vec4(2.,2.,2.,1.);return;}vec3 sd=normalize(vec3(-d.z,0.,d.x));float fl=b.z>.5?1.:-1.;w=a.xyz+sd*position.x*a.w+vec3(0.,position.y*a.w,0.);vec2 c=vec2(mod(b.x,${CELLS}.),floor(b.x/${CELLS}.));u=(c+vec2(position.x*fl+.5,position.y)*.992+.004)/${CELLS}.;q2=vec2(position.x*2.,position.y*2.-1.);vec3 fw=normalize(vec3(-d.x,0.,-d.z));n=normalize(sd*q2.x*.95+vec3(0.,q2.y*.8+.25,0.)+fw*.6);r=b.z;tc2=tis[int(b.w)];gl_Position=projectionMatrix*viewMatrix*vec4(w,1.);}`,
    fragmentShader: `${NOISE}${HAZE}${SHADE}${LITE}${LIT}uniform sampler2D map;varying vec2 u;varying vec3 n,w,tc2;varying float r;varying vec2 q2;void main(){vec4 t=texture2D(map,u);if(t.a<.36)discard;vec3 v=cameraPosition-w;float z=length(v);t.rgb/=max(t.a,.4);vec3 c=t.rgb*t.rgb*tc2*leafy(normalize(n),v/z,vec2(.80,r),1.-cloudS(w.xz));gl_FragColor=vec4(haze(c,w),1.);}` })); m.frustumCulled = false; return m; };
let shared = null; const RKN = ['crag0', 'crag1', 'crag2', 'crag3', 'crag4'];
export const flora = () => { if (shared) return shared; const F = { kinds: {}, names: [], rocks: {}, trunk: {} }, add = (k, l, w, h, r, cx = 0, cz = 0) => { F.kinds[k] = { l, w, m: leafMat(k), h, r, cx, cz }; F[k] = [l[0], F.kinds[k].m, l[1]]; if (w[0]) F.trunk[k] = w[0]; };
  for (const k in raw.h) { const q = raw.h[k]; if (RKN.includes(k)) { F.rocks[k] = ['g0', 'g1', 'g2'].map(j => solidG(q[j], q[j].i, '#ffffff')); continue; } add(k, [leafG(q.l0), leafG(q.l1)], [solidG(q.wood, q.wood.i, KIND[k][3]), solidG(q.wood, q.wood.i1, KIND[k][3])], q.h, q.r, 0, 0); if (!k.startsWith('bush')) F.names.push(k); if (k.startsWith('pine')) { const f = F.kinds[k]; add('s' + k, f.l, f.w, f.h, f.r, 0, 0); F.names.push('s' + k); } }
  add('palm', [palmLeaf(26, 7), palmLeaf(15, 3)], [palmWood(3), palmWood(1)], 9, 4.6, .95, 0); F.names.push('palm'); add('fern', [tuft('fern', 5, 1.15, .52, .95), tuft('fern', 3, 1.2, .6, .95)], [], 1, 1); add('weed', [tuft('weed', 6, .30, .17, .95), tuft('weed', 4, .32, .19, .95)], [], .5, .5);
  F.trunkM = makePlain(9, { wind: 1, own: 1, sc: .55 }); F.rockM = {}; F.rockMat = (rg, c) => F.rockM[rg] || (F.rockM[rg] = makePlain(2, { sc: 1, tint: c, rock: 1 })); { const g = F.kinds.tree; const gm = g.m.clone(); for (const u in g.m.uniforms) gm.uniforms[u] = g.m.uniforms[u]; gm.uniforms.zk = { value: 4.1 }; gm.userData.leaf = g.m.userData.leaf; F.giant = [g.l[0].clone().scale(4.1, 4.1, 4.1), gm, g.l[1]]; F.giantW = g.w[0].clone().scale(4.1, 4.1, 4.1); F.giant[0].computeBoundingSphere(); } return shared = F; };
