// The great beasts: their files, their skin, and the way they stand in light.
import * as T from 'three';
import { GX, share, HAZE, SHADE, NOISE, getTC, getRGBA, castShadow, dropShadow, lean } from './gfx.js';
import { LITE, lodded } from './toonmat.js';
const VERT = `
#include <common>
#include <skinning_pars_vertex>
attribute vec4 tan4,fx4;uniform vec3 drag;uniform float time,sway,big;
varying vec3 vN,vP,vO,vT,vB;varying vec2 vU;varying vec4 vF;
void main(){vec3 objectNormal=normal;vec3 objectTangent=tan4.xyz;
  #include <skinbase_vertex>
  #include <skinnormal_vertex>
  vec3 transformed=position;
  #ifdef INK
  transformed+=normal*INKW;
  #endif
  #include <skinning_vertex>
  vec4 w=modelMatrix*vec4(transformed,1.);mat3 M=mat3(modelMatrix);vN=normalize(M*objectNormal);vT=normalize(M*objectTangent);vB=cross(vN,vT)*sign(tan4.w);
  // hair and flame: the root follows the body, the tip comes later and never rests
  {float a=fx4.x,p=fx4.y*6.283,t1=time*2.3+p;vec3 s=vec3(sin(t1-a*4.2)*.75+sin(t1*1.73-a*7.+1.)*.25,sin(t1*.81-a*3.4+2.)*.5,cos(t1*.92-a*4.8+p)*.6);w.xyz+=(s*(.055+.075*a)*sway+drag*(.35+.65*a))*a*big;}
  vP=w.xyz;vU=uv;vF=fx4;vO=position;gl_Position=projectionMatrix*viewMatrix*w;
  #ifdef INK
  gl_Position.z+=.00006*gl_Position.w;
  #endif
}`;
const FRAG = `
${NOISE}${HAZE}${SHADE}${LITE}
uniform sampler2D tc,tn;uniform float flash,glow,bright,crack,pw,rimK,heat;uniform vec3 rimC,coreC,flashC,tint,shC;uniform vec4 dyeA,dyeB;uniform vec2 nearK;
varying vec3 vN,vP,vO,vT,vB;varying vec2 vU;varying vec4 vF;
vec3 envL(vec3 R,float r){float s=mix(.05,.80,r);vec3 e=mix(gndA*.50,skyA*1.25,smoothstep(-s,s+.12,R.y));e+=sunC*.42*smoothstep(-.02,.16,R.y)*smoothstep(.62,.18,R.y)*(1.-r);return e;}
void main(){
  vec3 toC=cameraPosition-vP;float z=length(toC);if(z<nearK.y&&texture2D(nz,gl_FragCoord.xy/256.).a>smoothstep(nearK.x,nearK.y,z))discard;vec3 V=toC/z;
  vec4 K=texture2D(tc,vU),S=texture2D(tn,vU);vec3 al=K.rgb*tint;float em=K.a,r=clamp(S.r,.06,1.),mt=S.a;{float h9=step(.4,vF.w)*step(vF.w,.6);vec4 D=mix(dyeA,dyeB,h9);if(D.a>0.){float l=dot(al,vec3(.36,.50,.14));vec3 q=D.rgb*(pow(l,.62)*1.45+.01);q=mix(q,vec3(l*1.5),smoothstep(.45,1.1,l)*.6);al=mix(al,q,D.a*(1.-mt*.8)*(1.-em*.5));}}
  vec3 N0=normalize(vN);if(!gl_FrontFacing)N0=-N0;vec2 m=vec2(S.b,S.g)*2.-1.;vec3 N=normalize(vT*m.x+vB*m.y+N0*sqrt(max(.05,1.-dot(m,m))));
  {vec3 dn=dFdx(N),dm=dFdy(N);r=sqrt(sqrt(min(1.,r*r*r*r+min(.18,.35*(dot(dn,dn)+dot(dm,dm))))));}
  float ao=vF.z,nl0=dot(N,sun),nv=max(dot(N,V),.02),sh=shade(vP,N0)*(1.-cloudS(vP.xz)),hair=step(.4,vF.w)*step(vF.w,.6);
  // a clear line between light and shade, softened where the form turns slowly
  float hl=nl0*.5+.5,lit=smoothstep(.47,.56,hl)*(.70+.30*smoothstep(.55,1.,hl)),soft=smoothstep(.30,.80,hl);lit=mix(lit,soft,mix(.18,.50,hair))*sh;
  vec3 warm=mix(vec3(1.),vec3(1.22,.92,.80),smoothstep(.0,.4,lit)*(1.-smoothstep(.45,.95,lit)));
  vec3 F0=mix(vec3(.05),al*1.15,mt),df=al*(1.-mt*.86);vec3 A=amb(N,ao);vec3 dk=mix(df,df*df/(dot(df,vec3(.33))+.04),.45);
  vec3 col=mix(dk,df,hair*.7)*A*shC*mix(mix(.34,.62,hair),1.,ao)*mix(1.06,1.30,hair)+df*sunC*1.16*lit*warm;
  float a2=r*r*r*r;vec3 H=normalize(sun+V);float nh=max(dot(N,H),0.),vh=max(dot(V,H),0.),nl=max(nl0,0.),d=nh*nh*(a2-1.)+1.,k=r*r*.5;vec3 F=F0+(1.-F0)*pow(1.-vh,5.);float Vi=.25/((nv*(1.-k)+k)*(nl*(1.-k)+k));vec3 sp=min(a2/(d*d),50.)*Vi*F;
  col+=sp*sunC*nl*sh*mix(1.,.35,hair)*1.15;
  vec3 R=reflect(-V,N);vec3 br=F0*(1.-.35*r)+(max(vec3(1.-r),F0)-F0)*pow(1.-nv,5.);col+=envL(R,r)*br*mix(.35,1.,ao)*(1.-.25*r)*mix(1.,.3,hair);
  {float b=pow(clamp(dot(V,-normalize(sun+N0*.35)),0.,1.),3.)*hair;col+=al*vec3(1.2,.8,.5)*sunC*b*.8*sh;}
  {float hn=texture2D(nz,vec2(vP.x*.17+vP.z*.17,vP.y*.13-time*.22)).g;col+=hair*al*al*coreC*(.16+.55*smoothstep(.45,.75,hn)+heat*.5)*ao;}
  float fr=1.-nv;{float rm=smoothstep(.62,.86,fr)*mix(.4,1.,ao);col+=(al*.6+.06)*(skyA*.7+sunC*.5*smoothstep(-.4,.4,nl0))*rm*.75+coreC*(al*.7+.05)*rm*rimK;}
  // the light it carries: breath by breath, with heat running through it
  {float n=texture2D(nz,vec2(vP.x*.21+vP.z*.21,vP.y*.17-time*.16)).g,b=.80+.20*sin(time*1.9+vO.y*1.6);vec3 h=mix(coreC,al*1.6,.62)*em*(.55+.9*n)*b*glow;col+=h*(1.+heat*1.2);col+=coreC*heat*(em*.8+pow(fr,3.)*.35*n);}
  if(crack>0.){vec3 q=vO*1.2;float a=texture2D(nz,q.xy*.9+q.z*.3).g,b=texture2D(nz,q.zy*1.1+.37).g,n=abs(a-.5)+abs(b-.5)*.7,c=smoothstep(.060*crack,.0,n)*smoothstep(.2,.6,texture2D(nz,q.xy*.25+.3).r+crack*.25);col=mix(col,coreC*2.4,c*(1.-hair));}
  if(pw>0.){float e=texture2D(nz,vec2(vP.x*.35+vP.z*.35,vP.y*.28-time*.55)).g;col+=coreC*pw*(pow(fr,2.2)*1.3+smoothstep(.62,.80,e)*.45*(.3+fr));}
  col=mix(col,flashC,flash)*bright;gl_FragColor=vec4(haze(col,vP),1.);
}`;
const INKF = `${HAZE}
uniform sampler2D tc;uniform vec3 sunC,skyA;uniform float flash;varying vec3 vP;varying vec2 vU;varying vec4 vF;
void main(){vec3 c=texture2D(tc,vU).rgb;c=c*c*.55*(skyA*.5+sunC*.35)+vec3(.004,.001,.003);gl_FragColor=vec4(haze(mix(c,vec3(1.),flash*.5),vP),1.);}`;
export const TS = { ink: .0042 };
const store = new Map();
/* one file holds the shape; two pictures hold colour with glow, and roughness with relief and metal */
export const loadTitan = (name, sz = 1) => { if (store.has(name)) return store.get(name); const p = (async () => {
  const rq = await fetch(`./m/${name}.bin`); if (!rq.ok) throw new Error(name); const b = await new Response(rq.body.pipeThrough(new DecompressionStream('gzip'))).arrayBuffer(), hl = new DataView(b).getUint32(0, true), h = JSON.parse(new TextDecoder().decode(new Uint8Array(b, 4, hl))), A = (k, C) => new C(b, 4 + hl + h.at[k][0], h.at[k][1]), g = new T.BufferGeometry(); h.sz = sz; if (sz !== 1) { for (const k of ['lo', 'hi']) h[k] = h[k].map(x => x * sz); for (const b of h.bones) for (const i of [2, 3, 4]) b[i] *= sz; if (h.eyes) h.eyes = h.eyes.map(e => e.map(x => x * sz)); if (h.feet) for (const f of h.feet) f[0] = f[0].map(x => x * sz); }
  const q = A('p', Uint16Array), P = new Float32Array(q.length); for (let i = 0; i < q.length; i++) { const a = i % 3; P[i] = h.lo[a] + q[i] / 65535 * (h.hi[a] - h.lo[a]); } g.setAttribute('position', new T.BufferAttribute(P, 3)); g.setAttribute('normal', new T.InterleavedBufferAttribute(new T.InterleavedBuffer(A('n', Int8Array), 4), 3, 0, true)); g.setAttribute('tan4', new T.BufferAttribute(A('t', Int8Array), 4, true)); g.setAttribute('uv', new T.BufferAttribute(A('u', Uint16Array), 2, true)); g.setAttribute('fx4', new T.BufferAttribute(A('f', Uint8Array), 4, true)); g.setAttribute('skinIndex', new T.BufferAttribute(A('j', Uint8Array), 4)); g.setAttribute('skinWeight', new T.BufferAttribute(A('w', Uint8Array), 4, true));
  const l = ['i', 'i1', 'i2'].filter(k => h.at[k]).map(k => A(k, Uint32Array)), n = l.reduce((s, a) => s + a.length, 0), all = h.v > 65535 ? new Uint32Array(n) : new Uint16Array(n), L = []; let o = 0; for (const a of l) { all.set(a, o); L.push([o, a.length]); o += a.length; } g.setIndex(new T.BufferAttribute(all, 1)); g.userData.L = L; g.setDrawRange(...L[0]); const c = [0, 1, 2].map(i => (h.lo[i] + h.hi[i]) / 2); g.boundingSphere = new T.Sphere(new T.Vector3(...c), Math.hypot(h.hi[0] - c[0], h.hi[1] - c[1], h.hi[2] - c[2]) * 1.4);
  const px = async (k, col) => await getTC(name + '_' + k) || await getRGBA(name + '_' + k, 1, 1, col); const [tc, tn] = await Promise.all([px('c', true), px('n', false)]); tc.anisotropy = tn.anisotropy = 4; for (const t of [tc, tn]) if (!t.isCompressedTexture) t.onUpdate = () => { t.image.data = null; t.onUpdate = null; }; h.src = name; return { h, g: lean(g), tc, tn }; })().catch(e => { store.delete(name); throw e; }); store.set(name, p); return p; };
export const titanMat = (m, o = {}) => { const U = share({ tc: { value: m.tc }, tn: { value: m.tn }, flash: { value: 0 }, glow: { value: o.glow ?? 1.5 }, bright: { value: 1 }, crack: { value: 0 }, pw: { value: 0 }, heat: { value: 0 }, rimK: { value: o.rimK ?? .28 }, rimC: { value: new T.Color('#fff4e4') }, coreC: { value: new T.Color(o.core || '#ff7a2c') }, flashC: { value: new T.Color('#fff') }, tint: { value: Array.isArray(o.tint) ? new T.Color().setRGB(...o.tint) : new T.Color(o.tint || '#fff') }, shC: { value: new T.Color(o.shade || '#d8c4e4') }, drag: { value: new T.Vector3() }, nearK: { value: new T.Vector2(...(o.near || [1.2, 2.7])) }, sway: { value: o.sway ?? 1 }, big: { value: 1 }, dyeA: { value: new T.Vector4(...(o.dyeA ? [...new T.Color(o.dyeA).toArray(), o.dyeK ?? .92] : [1, 1, 1, 0])) }, dyeB: { value: new T.Vector4(...(o.dyeB ? [...new T.Color(o.dyeB).toArray(), o.dyeK ?? .92] : [1, 1, 1, 0])) }, hg: { value: new T.Vector4() }, eyeK: { value: 0 } });
  const mat = new T.ShaderMaterial({ uniforms: U, vertexShader: VERT, fragmentShader: FRAG }), ink = new T.ShaderMaterial({ defines: { INK: 1, INKW: (o.ink ?? TS.ink).toFixed(5) }, uniforms: U, vertexShader: VERT, fragmentShader: INKF, side: T.BackSide }); mat.userData.ink = ink; return mat; };
export const titanRig = (m, mat) => { const { h, g } = m, bones = h.bones.map(b => { const o = new T.Bone(); o.name = b[0]; return o; }), root = new T.Group(), by = {}, bind = {}; h.bones.forEach((b, i) => { by[b[0]] = bones[i]; bind[b[0]] = new T.Vector3(b[2], b[3], b[4]); const p = b[1] < 0 ? null : h.bones[b[1]]; bones[i].position.set(b[2] - (p ? p[2] : 0), b[3] - (p ? p[3] : 0), b[4] - (p ? p[4] : 0)); (p ? bones[b[1]] : root).add(bones[i]); }); root.updateMatrixWorld(true);
  const sk = new T.Skeleton(bones), mk = x => { const s = lodded(new T.SkinnedMesh(g, x)); s.frustumCulled = false; s.boundingSphere = g.boundingSphere; s.bind(sk, new T.Matrix4()); root.add(s); return s; }, body = mk(mat), ink = mk(mat.userData.ink), shd = lodded(castShadow(body, true)); shd.lv = 1; shd.boundingSphere = g.boundingSphere;
  return { h, root, by, bind, body, ink, shd, mat, sk, chains: [], mn: [], parent: Object.fromEntries(h.bones.map(b => [b[0], b[1] < 0 ? null : h.bones[b[1]][0]])), free() { dropShadow(body); sk.dispose(); }, level(k, inky) { body.lv = ink.lv = k; ink.visible = !!inky; } }; };

/* a beast as the world keeps it: the same handles as the older kind */
export const RIGS = {}, KIT = {};
export const titanOf = n => KIT[n];
export const bringTitan = async (n, l = {}) => (KIT[n] = await loadTitan(l.as || n, l.sz || 1));
export const dropTitan = n => { const k = KIT[n]; if (!k) return; delete KIT[n]; if (Object.values(KIT).includes(k)) return; for (const t of [k.tc, k.tn]) t.dispose(); k.g.dispose(); for (const [q, v] of store) if (q === (k.h.src || n)) store.delete(q); };
export const makeTitan = (n, o = {}) => { const K = KIT[n], mat = titanMat(K, o), rig = titanRig(K, mat), M = (RIGS[n] || RIGS[K.h.src])(rig, o), U = mat.uniforms, root = rig.root, hb = rig.bind.head, EY = (K.h.eyes || []).map(e => [e[0] - hb.x, e[1] - hb.y, e[2] - hb.z]), T0 = { cry: 0 }; let last = 0;
  const A = { rig, root, mat, by: rig.by, name: n, cloth() { }, settle: () => 0, dispose() { mat.dispose(); mat.userData.ink.dispose(); rig.free(); } };
  return { root, A, model: n, EY, hot: 1, titan: 1, fly: { gl: 0, bank: 0, tempo: 1 }, look: null, atk: '', gy: null, flash(v) { U.flash.value = Math.min(.85, v); }, cry() { T0.cry = 1e-3; }, rage() { this.wild9 = 1; T0.cry = 1e-3; this.hot = 1.8; }, dispose() { A.dispose(); },
    anim(t, mv, st, k, dt) { dt = Math.min(dt || 0, .1); U.big.value = root.scale.y; if (T0.cry) { T0.cry += dt; if (T0.cry > 1.7 || st) T0.cry = 0; } M.R.gy = this.gy; const q = this.wild9 ? 1 : st === 'wind' ? .55 * k : st === 'strike' ? .8 : 0; U.heat.value += (q - U.heat.value) * Math.min(1, dt * 5); M.step({ st, k, dt, mv, atk: this.atk, look: this.look, root, U, cry: T0.cry, fly: this.fly, t }); }, cloth() { }, settle: () => 0 }; };

/* armour and jewels that somebody wears: their own mesh, moved by the bones of the one who wears them */
const g1 = new T.Vector3(), g2 = new T.Vector3();
export const wearGear = (rig, name, o = {}) => { const K = KIT[name]; if (!K) return null; const C = rig.mat.uniforms, mat = titanMat(K, { ink: .0015, near: [.28, .62], rimK: .18, glow: 1.15, core: '#' + C.coreC.value.getHexString(), shade: '#d8cce8', ...o }), U = mat.uniforms; for (const k of ['flash', 'bright', 'pw', 'crack', 'flashC']) if (C[k]) U[k] = C[k]; if (!o.core) U.coreC = C.coreC;
  const B = K.h.bones, sk = new T.Skeleton(B.map(b => rig.by[b[0]] || rig.by.hips), B.map(b => new T.Matrix4().makeTranslation(-b[2], -b[3], -b[4]))), st = { p: new T.Vector3(), v: new T.Vector3(), on: 0, t: -1 };
  const drag = () => { const t = U.time.value; if (t === st.t) return; const dt = Math.min(.05, Math.max(0, t - st.t)); st.t = t; const s = rig.root.matrixWorld.getMaxScaleOnAxis(); U.big.value = s; g1.setFromMatrixPosition(rig.by.hips.matrixWorld); if (!st.on || st.p.distanceToSquared(g1) > 9 * s * s) { st.p.copy(g1); st.v.set(0, 0, 0); st.on = 1; } g2.copy(g1).sub(st.p).multiplyScalar(70).addScaledVector(st.v, -9); st.v.addScaledVector(g2, dt); st.p.addScaledVector(st.v, dt); g2.copy(st.p).sub(g1); const m = .55 * s; if (g2.length() > m) { g2.setLength(m); st.p.copy(g1).add(g2); } U.drag.value.copy(g2).multiplyScalar(1.1 / s); U.drag.value.y += .015; };
  const mk = (x, ink) => { const m = new T.SkinnedMesh(K.g, x); lodded(m); const pick = m.onBeforeRender; m.onBeforeRender = function (...a) { if (!ink) drag(); pick.apply(this, a); }; m.frustumCulled = false; m.boundingSphere = K.g.boundingSphere; m.bind(sk, new T.Matrix4()); Object.defineProperty(m, 'lv', { get: () => rig.body.lv || 0 }); if (ink) Object.defineProperty(m, 'visible', { get: () => rig.ink ? rig.ink.visible : false, set() { } }); rig.root.add(m); return m; };
  const body = mk(mat), ink = mk(mat.userData.ink, 1), shd = lodded(castShadow(body, true)); shd.lv = 1; shd.boundingSphere = K.g.boundingSphere; return { body, ink, mat, sk, free() { dropShadow(body); body.removeFromParent(); ink.removeFromParent(); mat.dispose(); mat.userData.ink.dispose(); sk.dispose(); } }; };
