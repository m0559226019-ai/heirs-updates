// The drawing core: shared light, shadows, haze and noise for every shader, compressed pictures, steady frame timing.
import * as T from 'three';

const V3 = (x = 0, y = 0, z = 0) => new T.Vector3(x, y, z), C = c => new T.Color(c);

/* one set of values that every shader in the game reads */
export const GX = {
  time: { value: 0 }, nite: { value: 0 }, see: { value: new T.Vector4(0, 0, 0, 0) }, sun: { value: V3(.5, .8, .3).normalize() }, sunC: { value: C('#fff2dc') }, skyA: { value: C('#8fb4e6') }, gndA: { value: C('#8a7f6a') }, shT: { value: C('#ffffff') },
  fogC: { value: C('#a9cde8') }, fogS: { value: C('#ffe6c0') }, fogR: { value: new T.Vector4(26, .0030, 1.3, .96) },
  cl: { value: new T.Vector4(0, 0, .0052, .34) }, nz: { value: null }, wind: { value: new T.Vector3(1, .3, 1) },
  sS: { value: null }, sD: { value: null }, sMS: { value: new T.Matrix4() }, sMD: { value: new T.Matrix4() }, sP: { value: new T.Vector4(1 / 2048, 1 / 1024, .06, 1) }, sQ: { value: new T.Vector4(0, 0, 0, 1) },
};
export const clock = GX.time;
export const share = o => Object.assign({ time: GX.time, see: GX.see, sun: GX.sun, sunC: GX.sunC, skyA: GX.skyA, gndA: GX.gndA, fogC: GX.fogC, fogS: GX.fogS, fogR: GX.fogR, cl: GX.cl, nz: GX.nz, wind: GX.wind, sS: GX.sS, sD: GX.sD, sMS: GX.sMS, sMD: GX.sMD, sP: GX.sP, sQ: GX.sQ }, o);

export const NOISE = `uniform sampler2D nz;uniform float time;`;
export const HAZE = `uniform vec3 fogC,fogS,sun;uniform vec4 fogR;
vec3 haze(vec3 c,vec3 w){vec3 v=w-cameraPosition;float z=length(v);float f=1.-exp(-pow(max(0.,z-fogR.x)*fogR.y,fogR.z));f*=fogR.w*mix(1.,.72,smoothstep(8.,70.,w.y-cameraPosition.y+20.));float g=max(dot(v/z,sun),0.);g*=g;return mix(c,mix(fogC,fogS,g*g*.75),f);}`;
// soft shadows: a wide map for the still world, a close one for everything that moves
export const SHADE = `uniform highp sampler2DShadow sS,sD;uniform mat4 sMS,sMD;uniform vec4 sP,sQ,cl;
float cloudS(vec2 p){return smoothstep(.50,.66,texture2D(nz,p*cl.z+cl.xy).r)*cl.w;}
float shadeS(vec3 w){vec3 q=(sMS*vec4(w,1.)).xyz;vec2 e=abs(q.xy-.5);float m=max(e.x,e.y);if(m>.495||q.z>1.)return 1.;if(sP.w<.5)return texture(sS,q);float r=sP.x*1.1;float s=(texture(sS,q+vec3(-r,-r*.4,0.))+texture(sS,q+vec3(r*.4,-r,0.))+texture(sS,q+vec3(r,r*.4,0.))+texture(sS,q+vec3(-r*.4,r,0.)))*.25;return mix(s,1.,smoothstep(.42,.495,m));}
float shadeD(vec3 w){vec3 q=(sMD*vec4(w,1.)).xyz;vec2 e=abs(q.xy-.5);if(max(e.x,e.y)>.49||q.z>1.)return 1.;if(sP.w<.5)return texture(sD,q);float r=sP.y*1.15;return (texture(sD,q+vec3(-r,-r*.4,0.))+texture(sD,q+vec3(r*.4,-r,0.))+texture(sD,q+vec3(r,r*.4,0.))+texture(sD,q+vec3(-r*.4,r,0.)))*.25;}
float shade(vec3 w,vec3 n){float g=1.-max(dot(n,sun),0.);return min(shadeS(w+n*sP.z*(.7+2.4*g*g)),shadeD(w+n*(.018+.030*g)));}`;

/* shadows ---------------------------------------------------------------------------------------------- */
const DV = `#include <common>
#include <skinning_pars_vertex>
#ifdef LEAF
varying vec2 u;uniform float time;
#endif
#ifdef PUFF
attribute vec4 z;uniform float zk;
#endif
void main(){
#include <skinbase_vertex>
vec3 transformed=position;
#include <skinning_vertex>
vec4 q=vec4(transformed,1.);
#ifdef USE_INSTANCING
q=instanceMatrix*q;
#endif
#ifdef LEAF
u=uv;
#endif
#ifdef PUFF
{mat4 M=modelMatrix;
#ifdef USE_INSTANCING
M=modelMatrix*instanceMatrix;
#endif
vec3 w=(modelMatrix*q).xyz,R=vec3(viewMatrix[0][0],viewMatrix[1][0],viewMatrix[2][0]),U=vec3(viewMatrix[0][1],viewMatrix[1][1],viewMatrix[2][1]);float a0=z.y*6.2832;vec2 k=(z.zw-.5)*z.x*3.7*zk*length(M[0].xyz);w+=R*(k.x*cos(a0)-k.y*sin(a0))+U*(k.x*sin(a0)+k.y*cos(a0));gl_Position=projectionMatrix*viewMatrix*vec4(w,1.);return;}
#endif
gl_Position=projectionMatrix*modelViewMatrix*q;}`;
const depthMat = (leaf, side, zk) => new T.ShaderMaterial({ defines: leaf ? zk ? { LEAF: 1, PUFF: 1 } : { LEAF: 1 } : {}, uniforms: leaf ? { map: { value: leaf }, time: GX.time, zk: { value: zk || 1 } } : {}, vertexShader: DV, fragmentShader: leaf ? 'uniform sampler2D map;varying vec2 u;void main(){if(texture2D(map,u).a<.45)discard;gl_FragColor=vec4(1.);}' : 'void main(){gl_FragColor=vec4(1.);}', side: side ?? T.FrontSide, colorWrite: false });
const DM = { mesh: depthMat(null, T.DoubleSide), inst: depthMat(null, T.DoubleSide), skin: depthMat(null, T.DoubleSide) }, leafM = new Map();
export const leafDepth = (t, zk = 0) => { const k = t.uuid + zk; if (!leafM.has(k)) leafM.set(k, depthMat(t, T.DoubleSide, zk)); return leafM.get(k); }, zkOf = o => o.geometry.attributes.z ? o.material && o.material.uniforms && o.material.uniforms.zk ? o.material.uniforms.zk.value : 1 : 0;
const casters = { still: new T.Scene(), live: new T.Scene() }; for (const k in casters) { casters[k].matrixAutoUpdate = false; casters[k].matrixWorldAutoUpdate = false; }
// a stand-in that only draws depth. It follows the real thing without being part of its family tree
export const castShadow = (o, live, leaf) => {
  let m; if (o.isInstancedMesh) { m = new T.InstancedMesh(o.geometry, leaf ? leafDepth(leaf, zkOf(o)) : DM.inst, 0); m.instanceMatrix = o.instanceMatrix; m.count = o.count; if (o.boundingSphere) m.boundingSphere = o.boundingSphere; else { o.computeBoundingSphere(); m.boundingSphere = o.boundingSphere; } }
  else if (o.isSkinnedMesh) { m = new T.SkinnedMesh(o.geometry, DM.skin); m.bind(o.skeleton, o.bindMatrix); m.bindMode = 'detached'; m.bindMatrixInverse = o.bindMatrixInverse; m.frustumCulled = false; }
  else m = new T.Mesh(o.geometry, leaf ? leafDepth(leaf, zkOf(o)) : DM.mesh);
  m.matrixAutoUpdate = false; m.matrixWorldAutoUpdate = false; m.matrixWorld = o.matrixWorld; m.matrix = o.matrixWorld; m.userData.of = o; (live ? casters.live : casters.still).add(m); o.userData.sh = m; stillDirty = true; return m; };
export const dropShadow = o => { const m = o.userData.sh; if (m) { m.parent && m.parent.remove(m); o.userData.sh = null; stillDirty = true; } };
let stillDirty = true; export const shadowsDirty = () => { stillDirty = true; };
const shownUp = o => { for (; o; o = o.parent) if (!o.visible) return false; return true; };

export const makeShadows = rn => {
  const mk = n => { const rt = new T.WebGLRenderTarget(n, n, { format: T.RedFormat, type: T.UnsignedByteType, generateMipmaps: false, minFilter: T.NearestFilter, magFilter: T.NearestFilter }), d = new T.DepthTexture(n, n); d.type = T.UnsignedIntType; d.compareFunction = T.LessEqualCompare; d.minFilter = d.magFilter = T.LinearFilter; rt.depthTexture = d; return rt; };
  let S = null, D = null; const cs = new T.OrthographicCamera(-1, 1, 1, -1, 1, 400), cd = new T.OrthographicCamera(-1, 1, 1, -1, 1, 90), at = V3(1e9, 0, 0), dir = V3(), up = V3(0, 1, 0), R = V3(), U2 = V3(), p = V3(), bias = new T.Matrix4().set(.5, 0, 0, .5, 0, .5, 0, .5, 0, 0, .5, .5, 0, 0, 0, 1); let rs = 74, rd = 9.5, age = 99, n1 = 0, n2 = 0, fresh = true;
  // the picture moves in whole texels so edges never crawl
  const aim = (cam, c, r, n, back, M, b) => { cam.left = cam.bottom = -r; cam.right = cam.top = r; cam.updateProjectionMatrix(); dir.copy(GX.sun.value); R.crossVectors(up, dir).normalize(); U2.crossVectors(dir, R); const t = 2 * r / n, x = Math.round(c.dot(R) / t) * t, y = Math.round(c.dot(U2) / t) * t, z = c.dot(dir); p.set(0, 0, 0).addScaledVector(R, x).addScaledVector(U2, y).addScaledVector(dir, z); cam.position.copy(p).addScaledVector(dir, back); cam.up.copy(U2); cam.lookAt(p); cam.updateMatrixWorld(true); bias.elements[14] = .5 - b; M.copy(bias).multiply(cam.projectionMatrix).multiply(cam.matrixWorldInverse); };
  const o = { size(a, b, wide) { if (a !== n1) { S && (S.depthTexture.dispose(), S.dispose()); S = mk(n1 = a); GX.sS.value = S.depthTexture; } if (b !== n2) { D && (D.depthTexture.dispose(), D.dispose()); D = mk(n2 = b); GX.sD.value = D.depthTexture; } rs = wide; fresh = true; GX.sP.value.set(1 / a, 1 / b, .10 * wide / 70 * 2048 / a, a > 1100 ? 1 : 0); stillDirty = true; },
    // live: every frame. still: only when the hero has walked away from the middle of it or the sun has moved
    draw(c, sunMoved) { const sv = rn.getRenderTarget(), ac = rn.autoClear; rn.autoClear = false; let did = false;
      aim(cd, c, rd, n2, 45, GX.sMD.value, .0008); for (const m of casters.live.children) { const q = m.userData.of; m.visible = shownUp(q) && q.userData.near !== false; if (m.isSkinnedMesh || m.geometry !== q.geometry) m.geometry = q.userData.shG || q.geometry; } rn.setRenderTarget(D); rn.clear(true, true, false); rn.render(casters.live, cd);
      age++; if (fresh || stillDirty && age > 6 || sunMoved && age > 20 || Math.hypot(at.x - c.x, at.z - c.z) > rs * .16 && age > 3) { did = true; stillDirty = fresh = false; age = 0; at.copy(c); aim(cs, c, rs, n1, 180, GX.sMS.value, .0011); for (const m of casters.still.children) { const q = m.userData.of; m.visible = shownUp(q) || !!q.userData.shAlways; } rn.setRenderTarget(S); rn.clear(true, true, false); rn.render(casters.still, cs); }
      rn.setRenderTarget(sv); rn.autoClear = ac; return did; },
    far() { at.x = 1e9; stillDirty = fresh = true; age = 99; }, casters, reach(v) { rd = v; }, cams: [cs, cd] };
  return o; };

/* pictures: the phone's own compressed form when it is there, ordinary ones otherwise ------------------------- */
let packed = null, exts = {}; export const setGL = rn => { const e = rn.extensions, gl = rn.getContext(), ti = gl.texImage2D.bind(gl); // the library has no name for three-channel small floats, so give the driver the right words for them
  gl.texImage2D = (...a) => { if (a.length === 9 && a[2] === gl.R11F_G11F_B10F) { a[6] = gl.RGB; a[7] = gl.HALF_FLOAT; } return ti(...a); }; exts = { astc: e.has('WEBGL_compressed_texture_astc'), bc7: e.has('EXT_texture_compression_bptc') && location.hash === '#test' }; exts.aniso = Math.min(4, rn.capabilities.getMaxAnisotropy()); };
const list = () => packed || (packed = fetch('./a/list.json').then(r => r.ok ? r.json() : {}).catch(() => ({})));
const FMT = { astc: { 4: T.RGBA_ASTC_4x4_Format, 5: T.RGBA_ASTC_5x5_Format, 6: T.RGBA_ASTC_6x6_Format, 8: T.RGBA_ASTC_8x8_Format }, bc7: { 4: T.RGBA_BPTC_Format } };
// once a shape or a picture is on the graphics chip, the copy in ordinary memory is let go
const drop = function () { this.array = null; }; export const lean = g => { for (const k in g.attributes) { const a = g.attributes[k]; (a.isInterleavedBufferAttribute ? a.data : a).onUpload(drop); } if (g.index) g.index.onUpload(drop); return g; };
export const getTC = async (name, o = {}) => {
  const kind = exts.astc ? 'astc' : exts.bc7 ? 'bc7' : null; if (!kind) return null; const l = await list(); if (!l[kind] || !l[kind].includes(name)) return null;
  const r = await fetch(`./${kind === 'astc' ? 'a' : 'b'}/${name}.tc`); if (!r.ok) return null; const b = await r.arrayBuffer(), n = new DataView(b).getUint32(4, true), h = JSON.parse(new TextDecoder().decode(new Uint8Array(b, 8, n))); let p = 8 + n; const m = []; let w = h.w, q = h.h; const skip = o.half && h.m.length > 3 ? 1 : 0;
  h.m.forEach((s, i) => { if (i >= skip) m.push({ data: new Uint8Array(b, p, s), width: w, height: q, depth: h.d || 1 }); p += s; w = Math.max(1, w >> 1); q = Math.max(1, q >> 1); });
  // the largest size may lie in a file of its own, for phones that can hold it
  if (o.top && l[kind].includes(name + '_2k')) { try { const r2 = await fetch(`./${kind === 'astc' ? 'a' : 'b'}/${name}_2k.tc`); if (r2.ok) { const b2 = await r2.arrayBuffer(), n2 = new DataView(b2).getUint32(4, true), h2 = JSON.parse(new TextDecoder().decode(new Uint8Array(b2, 8, n2))); if (h2.b === h.b && h2.w === h.w * 2) m.unshift({ data: new Uint8Array(b2, 8 + n2, h2.m[0]), width: h2.w, height: h2.h, depth: h2.d || 1 }); } } catch (e) { } }
  const f = FMT[kind][h.b], t = h.d ? new T.CompressedArrayTexture(m, m[0].width, m[0].height, h.d, f, T.UnsignedByteType) : new T.CompressedTexture(m, m[0].width, m[0].height, f, T.UnsignedByteType);
  t.minFilter = m.length > 1 ? T.LinearMipmapLinearFilter : T.LinearFilter; t.magFilter = T.LinearFilter; t.wrapS = t.wrapT = o.wrap || T.RepeatWrapping; t.anisotropy = h.d ? 1 : exts.aniso; if (h.s) t.colorSpace = T.SRGBColorSpace; t.onUpdate = () => { for (const q of m) q.data = null; t.onUpdate = null; }; t.needsUpdate = true; return t; };
const bits = async (url, w, h) => { const im = await createImageBitmap(await (await fetch(url)).blob(), { premultiplyAlpha: 'none', colorSpaceConversion: 'none' }), c = document.createElement('canvas'); c.width = w || im.width; c.height = h || im.height; const x = c.getContext('2d', { willReadFrequently: true }); x.drawImage(im, 0, 0, c.width, c.height); im.close(); return x.getImageData(0, 0, c.width, c.height); };
// colour in one file, the fourth channel in another; layers stacked downward when d > 1
export const getRGBA = async (name, d = 1, k = 1, col = false) => { const a = await bits(`./m/${name}.webp`), b = await bits(`./m/${name}_m.webp`), o = a.data, q = b.data; for (let i = 0; i < o.length; i += 4) o[i + 3] = q[i]; const w = a.width, h = a.height / d, u = new Uint8Array(o.buffer); const t = d > 1 ? new T.DataArrayTexture(u, w, h, d) : new T.DataTexture(u, w, h); t.format = T.RGBAFormat; t.wrapS = t.wrapT = T.RepeatWrapping; t.magFilter = T.LinearFilter; t.minFilter = T.LinearMipmapLinearFilter; t.generateMipmaps = true; t.anisotropy = 1; if (col) t.colorSpace = T.SRGBColorSpace; t.needsUpdate = true; return t; };
export const getNoise = async () => { const a = await bits('./m/nz.png'), b = await bits('./m/nzb.png'), o = a.data; for (let i = 0; i < o.length; i += 4) o[i + 3] = b.data[i]; const t = new T.DataTexture(new Uint8Array(o.buffer), a.width, a.height); t.wrapS = t.wrapT = T.RepeatWrapping; t.magFilter = T.LinearFilter; t.minFilter = T.LinearMipmapLinearFilter; t.generateMipmaps = true; t.needsUpdate = true; GX.nz.value = t; return t; };

/* steady timing: draw on an even beat, and hand the game a calm time step ---------------------------------- */
export const makePace = () => { const iv = []; let last = 0, drawn = 0, vs = 16.67, dt = 1 / 60, late = 0, good = 0, held = 0, scale = 1, lid = 1, lidT = 0, warm = 0;
  return { fps: 60, cap(v) { this.fps = v; }, get vs() { return vs; }, get scale() { return scale; }, set(v) { scale = v; lid = Math.max(lid, v); }, calm() { warm = 0; late = good = 0; held = 0; },
    // returns the time step, or 0 when this beat is to be skipped
    beat(t) { const raw = t - last; last = t; if (raw > 2 && raw < 40) { iv.push(raw); if (iv.length > 40) iv.shift(); if (iv.length > 20 && iv.length % 5 === 0) { const q = [...iv].sort((a, b) => a - b); vs = q[q.length >> 2]; } } const want = 1000 / this.fps, el = t - drawn; if (el < want - vs * .55) return 0; drawn = t; const r = Math.min(.05, el / 1000), beat = Math.max(1, Math.round(want / vs - .2)) * vs / 1000; // snap to the screen's own rhythm so motion never jitters
      const snap = Math.max(1, Math.round(r / (vs / 1000))) * vs / 1000; dt = Math.abs(snap - r) < .004 ? snap : r; this.over = el > beat * 1000 * 1.45; return dt || 1 / 60; },
    // turn the picture's size up or down by small steps; costs nothing, so it can happen at any moment
    tune(lo, hi) { warm++; if (warm < 50) { late = good = 0; return scale; } if (this.over) late++; else good++; if (late + good >= 36) { const k = late / (late + good); if (k > .14) { lid = Math.max(lo, scale - .02); lidT = 0; scale = Math.max(lo, scale - (k > .5 ? .14 : .07)); held = 0; } else if (k < .03) { if (++held > 3) { held = 0; const top = Math.min(hi, lidT++ > 26 ? hi : lid); scale = Math.min(top, scale + .035); } } else held = 0; late = good = 0; } return scale = Math.min(hi, Math.max(lo, scale)); } }; };

/* get every shader and picture ready before play, a few at a time so the loading bar keeps moving -------------------- */
export const warm = async (rn, scene, cam, target, on) => { const mats = new Set(), tx = new Set(), hold = [], pics = m => { for (const k in m.uniforms || {}) { const v = m.uniforms[k].value; if (v && v.isTexture && !v.isRenderTargetTexture && !v.isDepthTexture) tx.add(v); } if (m.map) tx.add(m.map); };
  scene.traverse(o => { if (o.material) for (const m of Array.isArray(o.material) ? o.material : [o.material]) { pics(m); const key = m.uuid + (o.isSkinnedMesh ? 's' : o.isInstancedMesh ? 'i' : ''); if (!mats.has(key)) mats.add(key); } hold.push([o, o.visible, o.frustumCulled]); });
  let i = 0; for (const t of tx) { rn.initTexture(t); if (++i % 3 === 0) { on && on(i / tx.size * .3); await new Promise(r => setTimeout(r)); } }
  for (const h of hold) { h[0].visible = true; h[0].frustumCulled = false; } const sv = rn.getRenderTarget(); rn.setRenderTarget(target); try { const left = new Set(rn.compile(scene, cam)), n0 = left.size || 1, t0 = performance.now(); // a material thrown away meanwhile is simply forgotten
    while (left.size && performance.now() - t0 < 25000) { for (const m of left) { const p = rn.properties.get(m).currentProgram; if (!p || p.isReady()) left.delete(m); } if (left.size) { on && on(.3 + .5 * (1 - left.size / n0)); await new Promise(r => setTimeout(r, 12)); } } } catch (e) { } on && on(.8); rn.setRenderTarget(sv); return () => { for (const h of hold) { h[0].visible = h[1]; h[0].frustumCulled = h[2]; } }; };

/* one finished material of every kind is kept for good: letting the last one go would make the phone build its program again later */
const kept = new Map(); export const retire = (m, kind = '') => { if (!m || !m.dispose) return; if (m.isShaderMaterial) { const k = kind + '|' + JSON.stringify(m.defines || 0) + m.side + m.vertexShader + m.fragmentShader; if (!kept.has(k)) { kept.set(k, m); return; } if (kept.get(k) === m) return; } m.dispose(); };
