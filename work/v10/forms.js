// What a fighter wears when the star wakes in him: halos, wings of light, circling pieces, living hair; and the mark each one leaves when he strikes.
import { makePyre } from './heaven.js';
import * as T from 'three';
import { GX, share, clock, retire } from './gfx.js';
import { FXT, TILE } from './vfx.js';
const D = Math.PI / 180, R = Math.random, rnd = (a, b) => a + R() * (b - a), V = (x = 0, y = 0, z = 0) => new T.Vector3(x, y, z);

/* every piece is a few points in one mesh: a single draw and a single program for all heroes.
   kinds: 0 halo behind the back, 1 fan standing out from the back, 2 circling the body, 3 wing blade */
const VS = `attribute vec4 A,B;attribute vec3 N;uniform float time,o,fl;varying vec2 u,q;varying vec3 n3,vP;varying float md,tl,ph,mx;
mat3 spin(float a,float b){float c=cos(a),s=sin(a),d=cos(b),e=sin(b);return mat3(c,0.,-s,0.,1.,0.,s,0.,c)*mat3(1.,0.,0.,0.,d,e,0.,-e,d);}
void main(){float m=B.x,t=time;vec3 p,nn=N;md=m;tl=B.y;ph=A.w;mx=0.;vec2 bb=vec2(0.);u=position.xy;q=u;
 float op=clamp(o*1.7-fract(A.w)*.7,0.,1.),s=1.-pow(1.-op,3.);s*=1.+.55*sin(op*3.14159)*(1.-op);
 if(m<.5){float a=t*A.y,c=cos(a),e=sin(a);vec2 k=mat2(c,e,-e,c)*position.xy*A.x*s;p=vec3(k.x,B.z+k.y,A.z);mx=B.w;nn=vec3(0.,0.,1.);}
 else if(m<1.5){float a=A.x+sin(t*.9+A.w*6.)*.05;vec2 d=vec2(cos(a),sin(a)),e=vec2(d.y,-d.x);float r=A.y*(.3+.7*s)+sin(t*2.1+A.w*20.)*.022;vec3 l=position*A.z*s;p=vec3(d*r+e*l.x+d*l.y,B.z+l.z+sin(t*1.7+A.w*9.)*.02);p.y+=.10;nn=vec3(e*N.x+d*N.y,N.z);mx=B.w;}
 else if(m<2.5){float a=A.x+t*B.w;p=vec3(cos(a)*A.y*(.2+.8*s),B.z+sin(t*1.3+A.w*20.)*.12,sin(a)*A.y*(.2+.8*s));if(B.y<-.5){mat3 r=spin(t*1.7+A.w*30.,t*1.1+A.w*17.);p+=r*position*A.z*s;nn=r*N;}else{float b=t*1.5*(fract(A.w*7.)-.5)*2.+A.w*30.,c=cos(b),e=sin(b);bb=mat2(c,e,-e,c)*(position.xy*vec2(.35+.65*abs(cos(t*2.+A.w*11.)),1.))*A.z*s;}mx=.75;}
 else{float y=position.y,x=position.x,i=A.y,f=sin(t*2.3+i*.8)*.05+fl*(1.-i*.5),a=mix(B.y>.0||B.z!=0.?B.y:1.42,B.y>.0||B.z!=0.?B.z:-.62,i)+f;vec2 d=vec2(cos(a),sin(a)),e=vec2(-d.y,d.x);float L=A.z*s,w=A.w*(.25+.75*s);vec2 c=d*L*y;c.y-=.16*L*y*y*(1.-i*.4);c+=e*x*w*pow(sin(3.1416*min(1.,.06+y*.94)),.8)*(1.-.35*y);p=vec3(A.x*(.09+c.x),.17+c.y,-.17-.05*i-L*y*(.10+.26*y)*(1.+B.w));u=vec2(x,y);nn=vec3(0.,0.,1.);}
 vec4 mv=modelViewMatrix*vec4(p,1.);mv.xy+=bb;vP=(modelMatrix*vec4(p,1.)).xyz;n3=mat3(modelMatrix)*nn;gl_Position=projectionMatrix*mv;}`;
const FS = `precision mediump sampler2DArray;uniform sampler2DArray fxT;uniform sampler2D nz;uniform vec3 c,c2,sun;uniform float time,o,hot;varying vec2 u,q;varying vec3 n3,vP;varying float md,tl,ph,mx;
void main(){float op=clamp(o*2.2,0.,1.);
 if(md>2.5){float y=u.y,e=1.-abs(u.x),n=texture2D(nz,vec2(u.x*.22+ph*3.7,y*.55-time*.75)).r*.65+texture2D(nz,vec2(u.x*.5-ph,y*1.3-time*1.5)).g*.35;float body=smoothstep(.0,.55,e),tip=1.-smoothstep(.35,1.,y+(n-.5)*.7);float vein=smoothstep(.80,1.,e),a=body*tip*(.40+.75*smoothstep(.42,.62,n))*smoothstep(0.,.07,y);vec3 k=mix(mix(c,c2,.5),c,smoothstep(0.,.45,y+(n-.5)*.3))*a*.85+(vec3(.6)+c2*.6)*vein*tip*(1.-y*.6)*.75;k*=smoothstep(.0,.22,y);gl_FragColor=vec4(k*op*hot,a*.22*op);return;}
 if(tl<-.5){vec3 N=normalize(n3),V2=normalize(cameraPosition-vP);float d=dot(N,sun)*.5+.5,fr=pow(1.-abs(dot(N,V2)),2.);vec3 k=mix(c*.28,c*1.15,smoothstep(.25,.85,d))+c2*(fr*1.2+smoothstep(.93,1.,d)*1.6);gl_FragColor=vec4(k*hot,1.)*op;return;}
 vec2 w=vec2(q.x*.5+.5,.5-q.y*.5);vec4 t=texture(fxT,vec3((vec2(mod(tl,8.),floor(tl*.125))+clamp(w,.006,.994))*.125,0.));float al=t.a*mx*op;vec3 k=(c*t.r*.95+mix(c,c2,.75)*t.g*.85)*hot*(md<.5?.72:1.);gl_FragColor=vec4(k*mix(1.,t.a,step(.01,mx))*op,al);}`;
const PUT = { transparent: true, depthWrite: false, side: T.DoubleSide, blending: T.CustomBlending, blendEquation: T.AddEquation, blendSrc: T.OneFactor, blendDst: T.OneMinusSrcAlphaFactor, blendSrcAlpha: T.OneFactor, blendDstAlpha: T.OneMinusSrcAlphaFactor };
const OC = (() => { const g = new T.OctahedronGeometry(1).toNonIndexed(), p = g.attributes.position.array, n = g.attributes.normal.array; g.computeVertexNormals(); return { p: Float32Array.from(p), n: Float32Array.from(g.attributes.normal.array) }; })(), QD = [-1, -1, 0, 1, -1, 0, 1, 1, 0, -1, -1, 0, 1, 1, 0, -1, 1, 0];
const shape = list0 => { const list = list0.filter(q => q.k !== 'halo'); const P = [], N = [], A = [], B = [], add = (src, nor, a, b, sx = 1, sy = 1, sz = 1) => { for (let i = 0; i < src.length; i += 3) { P.push(src[i] * sx, src[i + 1] * sy, src[i + 2] * sz); N.push(...(nor ? [nor[i] / sx, nor[i + 1] / sy, nor[i + 2] / sz] : [0, 0, 1])); A.push(...a); B.push(...b); } };
  for (const q of list) { const n = q.n || 1, ph = i => (i + .37) / (n + .5); if (q.k === 'halo') add(QD, null, [q.r, q.spin ?? .15, q.z ?? -.34, 0], [0, TILE[q.t], q.y ?? .16, q.al || 0]);
    else if (q.k === 'fan') for (let i = 0; i < n; i++) { const a = (q.a0 + (n > 1 ? (q.a1 - q.a0) * i / (n - 1) : 0)) * D, m = 1 - (q.fall || 0) * Math.abs(2 * i / Math.max(1, n - 1) - 1); q.t ? add(QD, null, [a, q.r, q.s * m, ph(i)], [1, TILE[q.t], q.z ?? -.30, q.al ?? .8]) : add(OC.p, OC.n, [a, q.r, q.s * m, ph(i)], [1, -1, q.z ?? -.30, 0], q.w || .34, 1, .22); }
    else if (q.k === 'orb') for (let i = 0; i < n; i++) { const a = i / n * 6.283 + (q.off || 0), h = q.h || [0, 0], y = h[0] + (h[1] - h[0]) * ((i * .618) % 1), z = q.s * (.7 + .6 * ((i * .37) % 1)); q.t ? add(QD, null, [a, q.r * (.85 + .3 * ((i * .73) % 1)), z, ph(i)], [2, TILE[q.t], y, q.spin ?? .6]) : add(OC.p, OC.n, [a, q.r, z, ph(i)], [2, -1, y, q.spin ?? .6], q.w || .8, q.w2 || 1, q.w || .8); }
    else if (q.k === 'wing') for (const sd of [-1, 1]) for (let i = 0; i < n; i++) { const S = 7, L = q.L * (1 - (q.fall ?? .5) * i / n), W = q.W, a = [sd, n > 1 ? i / (n - 1) : 0, L, W], b = [3, q.hi ?? 0, q.lo ?? 0, q.back ?? 0]; a[3] = W; for (let j = 0; j < S; j++) { const y0 = j / S, y1 = (j + 1) / S; add([-1, y0, 0, 1, y0, 0, 1, y1, 0, -1, y0, 0, 1, y1, 0, -1, y1, 0], null, a, b); } } }
  const g = new T.BufferGeometry(), at = (k, l, s) => g.setAttribute(k, new T.BufferAttribute(new Float32Array(l), s)); at('position', P, 3); at('N', N, 3); at('A', A, 4); at('B', B, 4); return g; };
const mat = () => new T.ShaderMaterial({ ...PUT, uniforms: share({ fxT: FXT, nz: GX.nz, o: { value: 0 }, fl: { value: 0 }, hot: { value: 1 }, c: { value: new T.Color() }, c2: { value: new T.Color() } }), vertexShader: VS, fragmentShader: FS });

/* flame that stands behind a fighter: always turned to the eye, so it keeps a clean, drawn shape */
const AV = `uniform float hi,k;varying vec2 u;void main(){u=vec2(position.x,position.y);vec4 m=modelViewMatrix*vec4(0.,0.,0.,1.);float s=length(modelMatrix[1].xyz);vec3 up=normalize((viewMatrix*vec4(modelMatrix[1].xyz,0.)).xyz);vec2 y=length(up.xy)>.3?normalize(up.xy):vec2(0.,1.),x=vec2(y.y,-y.x);m.xy+=(x*position.x*1.55+y*(position.y*3.5*hi-.30))*s;m.z-=.50*s;gl_Position=projectionMatrix*m;}`;
const AF = `uniform float time,k,sd;uniform vec3 c,c2;uniform sampler2D nz;varying vec2 u;
void main(){if(k<.004)discard;float x=u.x,y=u.y,t=time;float n=texture2D(nz,vec2(x*.42+sd,y*.42-t*.70)).r*.58+texture2D(nz,vec2(x*1.0-sd,y*1.05-t*1.45)).g*.42;x+=(texture2D(nz,vec2(y*.6-t*.6,sd)).g-.5)*.30*y;
 float w=.66*pow(max(0.,1.-y),.60)*sqrt(smoothstep(-.02,.24,y)),d=abs(x)/max(w,.02),e=1.-d*d+(n-.52)*(.75+y*2.3);
 float a=smoothstep(.0,.07,e),in1=smoothstep(.10,.55,e),b=smoothstep(.16,.24,e)*(1.-smoothstep(.28,.62,e)),h=smoothstep(.0,.05,e)*(1.-smoothstep(.05,.13,e));float f=smoothstep(1.,.78,y)*smoothstep(.0,.10,y);
 float lick=smoothstep(.56,.72,n)*in1*(.35+y);
 vec3 q=c*(a*(1.-in1*.86))*.62+mix(c,c2,.6)*b*.42+(c2*.5+.45)*h*.70+c*lick*.30;gl_FragColor=vec4(q*f*min(k,1.2),0.);}`;
const AG = (() => { const g = new T.BufferGeometry(); g.setAttribute('position', new T.BufferAttribute(new Float32Array([-1, 0, 0, 1, 0, 0, 1, 1, 0, -1, 0, 0, 1, 1, 0, -1, 1, 0]), 3)); return g; })();
export const auraMesh = () => { const m = new T.Mesh(AG, new T.ShaderMaterial({ ...PUT, uniforms: share({ nz: GX.nz, c: { value: new T.Color('#fff') }, c2: { value: new T.Color('#fff') }, k: { value: 0 }, sd: { value: R() * 9 }, hi: { value: 1 } }), vertexShader: AV, fragmentShader: AF })); m.frustumCulled = false; m.renderOrder = 3; return m; };

/* the forms. hg: light in the hair [colour, strength], gal: night sky inside hair and lining [colour, strength], pw: running light over the body, eye: how much the eyes take the colour */
export const DRESS = {
  zohan: [0, { hg: ['#8a2cff', .6], eye: 1, pw: .15, crack: .5, list: [{ k: 'orb', t: 'shard', n: 9, r: 1.0, s: .10, h: [-.8, .8], spin: .8, w: .6 }] }, { hg: ['#c9b0ff', .7], eye: 1, pw: .18, crack: .8, list: [{ k: 'fan', n: 9, r: 1.0, s: .28, a0: -20, a1: 200, w: .22, fall: .5 }, { k: 'orb', t: 'shard', n: 14, r: 1.1, s: .10, h: [-.9, .9], spin: -.9, w: .6 }] }],
  jamr: [0, { hg: ['#ff7a1c', .7], eye: 1, pw: .15, crack: .6, list: [{ k: 'fan', n: 13, r: 1.0, s: .30, a0: -30, a1: 210, w: .12, fall: .2 }] }],
  nasl: [0, { hg: ['#7ab8ff', .7], eye: 1, pw: .15, crack: .6, list: [{ k: 'fan', n: 13, r: 1.0, s: .30, a0: -30, a1: 210, w: .12, fall: .2 }] }],
  torin: [0, { hg: ['#c8e04a', .7], eye: 1, pw: .15, crack: .6, list: [{ k: 'fan', n: 13, r: 1.0, s: .30, a0: -30, a1: 210, w: .12, fall: .2 }] }],
  drake: [0, { hg: ['#ff1a3c', .7], eye: 1, pw: .15, crack: .6, list: [{ k: 'fan', n: 13, r: 1.0, s: .30, a0: -30, a1: 210, w: .12, fall: .2 }] }],
  zsalaf: [0, { hg: ['#8a4cff', .7], eye: 1, pw: .17, crack: .6, list: [{ k: 'fan', n: 11, r: 1.1, s: .30, a0: -10, a1: 190, w: .2, fall: .5 }] }],
  shihab: [0,
    // a crest of flame on the shoulders
    { hg: ['#ff9a1c', .34], eye: .9, pw: .14, crack: .42, list: [{ k: 'wing', n: 3, L: 1.05, W: .15, fall: .42, hi: 1.38, lo: .74 }, { k: 'wing', n: 2, L: .75, W: .10, fall: .3, hi: -.55, lo: -1.05, back: .6 }, { k: 'orb', n: 7, r: .95, s: .055, h: [-.7, .7], spin: 1.6, w: .5 }] },
    // forks of lightning thrown back, sharp and thin
    { hg: ['#4aa8ff', .44], eye: 1, pw: .16, crack: .5, list: [{ k: 'wing', n: 4, L: 1.9, W: .075, fall: .30, hi: 1.05, lo: -.50, back: 1.2 }, { k: 'wing', n: 3, L: 1.2, W: .05, fall: .2, hi: 1.45, lo: .85, back: .4 }, { k: 'orb', n: 9, r: 1.12, s: .075, h: [-.9, .8], spin: 2.2, w: .28, w2: 1.7 }] },
    // a mantle of night: long tails that trail behind him, and stars about them
    { hg: ['#d06aff', .30], gal: ['#8a2cff', 1], eye: 1, pw: .14, crack: .34, list: [{ k: 'wing', n: 6, L: 2.7, W: .20, fall: .28, hi: -.30, lo: -1.28, back: 1.4 }, { k: 'wing', n: 3, L: 1.5, W: .15, fall: .35, hi: 1.30, lo: .62, back: .5 }, { k: 'orb', t: 'star4', n: 16, r: 1.15, s: .095, h: [-1, .9], spin: .7 }] },
    // the heir himself: four wings and a storm of splinters
    { hg: ['#ff4a5a', .40], gal: ['#ff2a4a', .5], eye: 1, pw: .18, crack: .7, list: [{ k: 'wing', n: 7, L: 2.9, W: .19, fall: .46, hi: 1.30, lo: .10, back: .5 }, { k: 'wing', n: 5, L: 2.3, W: .16, fall: .36, hi: -.20, lo: -1.20, back: 1.1 }, { k: 'orb', n: 12, r: 1.35, s: .105, h: [-1, 1], spin: .9, w: .42, w2: 1.5 }, { k: 'orb', t: 'star4', n: 12, r: 1.05, s: .10, h: [-.9, .9], spin: -.6 }] }],
  mirror: [0, { hg: ['#ffffff', .3], eye: 1, pw: .14, crack: .55, list: [{ k: 'halo', t: 'chart1', r: 1.16, spin: -.10, z: -.40 }, { k: 'fan', n: 11, r: .98, s: .27, a0: -24, a1: 204, w: .30, fall: .25 }, { k: 'orb', n: 9, r: .98, s: .085, h: [-.8, .7], spin: -.5, w: .5 }] }],
  saqr: [0, { hg: ['#ff5a1a', .85], eye: .8, pw: .14, crack: .3, list: [{ k: 'wing', n: 9, L: 2.15, W: .17, fall: .62 }, { k: 'orb', t: 'feather', n: 9, r: 1.0, s: .12, h: [-.9, .9], spin: .5 }] }],
  nowara: [0, { hg: ['#ffb03a', .5], eye: .6, pw: .12, crack: .2, list: [{ k: 'halo', t: 'chart2', r: .92, spin: .4 }, { k: 'fan', t: 'petal', n: 12, r: .84, s: .24, a0: 0, a1: 330, z: -.33 }, { k: 'fan', t: 'petal', n: 8, r: .52, s: .20, a0: 15, a1: 330, z: -.31 }, { k: 'orb', t: 'petal', n: 16, r: 1.0, s: .085, h: [-1, .9], spin: .9 }] }],
  sakhr: [0, { hg: ['#ff4a12', .8], eye: .9, pw: .13, crack: 1.1, list: [{ k: 'orb', n: 9, r: 1.12, s: .15, h: [-.7, .7], spin: .55, w: .9 }, { k: 'fan', n: 5, r: .78, s: .30, a0: 30, a1: 150, w: .42, fall: .4 }] }],
  kusuf: [0, { hg: ['#ff2550', .6], eye: 1, pw: .16, crack: .5, list: [{ k: 'halo', t: 'eclipse', r: 1.35, spin: .05, z: -.44, al: 1 }, { k: 'fan', n: 14, r: 1.18, s: .22, a0: 0, a1: 334, w: .16, z: -.42 }, { k: 'orb', n: 8, r: .95, s: .06, h: [-.9, .8], spin: -.8, w: .5 }] }],
  dab3: [0, { hg: ['#ffa23a', .55], eye: .8, pw: .13, crack: .9, list: [{ k: 'fan', n: 8, r: .92, s: .30, a0: 0, a1: 180, w: .24, fall: .35 }, { k: 'orb', n: 14, r: 1.06, s: .07, h: [-.9, .6], spin: 1.3, w: .8 }] }],
  rasool: [0, { hg: ['#ff6ab0', .5], eye: 1, pw: .15, crack: .35, list: [{ k: 'halo', t: 'chart2', r: 1.1, spin: -.15, z: -.38 }, { k: 'fan', t: 'letter', n: 12, r: .98, s: .16, a0: 0, a1: 330 }, { k: 'orb', t: 'letter', n: 14, r: 1.0, s: .10, h: [-1, .9], spin: .5 }] }],
  sohail: [0, { hg: ['#ffb060', .5], eye: 1, pw: .14, crack: .35, list: [{ k: 'halo', t: 'chart1', r: 1.12, spin: .06, z: -.40 }, { k: 'fan', n: 9, r: 1.04, s: .30, a0: 0, a1: 180, w: .13, fall: .42 }, { k: 'orb', t: 'star8', n: 8, r: 1.05, s: .13, h: [-.8, .8], spin: .35 }] }],
  abur: [0, { hg: ['#ffe28a', .55], eye: .9, pw: .15, crack: .2, list: [{ k: 'wing', n: 4, L: 1.7, W: .13, fall: .40 }, { k: 'halo', t: 'ring', r: .80, spin: 1.1, z: -.34 }, { k: 'orb', t: 'streak', n: 14, r: 1.0, s: .16, h: [-1.0, .9], spin: 2.6 }] }],
  ghumaisa: [0, { hg: ['#ffffff', .45], eye: 1, pw: .14, crack: .4, list: [{ k: 'halo', t: 'chart1', r: 1.42, spin: .05, z: -.46 }, { k: 'halo', t: 'chart2', r: .92, spin: -.09, z: -.42 }, { k: 'fan', t: 'star4', n: 15, r: 1.30, s: .15, a0: 0, a1: 336, z: -.45 }, { k: 'orb', n: 6, r: 1.15, s: .10, h: [-.3, .7], spin: .25, w: .5, w2: 1.5 }] }],
  ramad: [0, { hg: ['#dff6ff', .4], eye: .7, pw: .13, crack: .25, list: [{ k: 'halo', t: 'ice', r: 1.05, spin: .08, z: -.38 }, { k: 'fan', n: 11, r: .94, s: .30, a0: -10, a1: 190, w: .20, fall: .35 }, { k: 'orb', t: 'snow', n: 14, r: 1.05, s: .075, h: [-1, 1], spin: .6 }] }],
};
export const regal = (chest, key, i, c, c2) => { const k = DRESS[key] && DRESS[key][i]; if (!k || !k.list) return null; const m = new T.Mesh(shape(k.list), mat()), U = m.material.uniforms; U.c.value.set(c); U.c2.value.set(c2 || '#ffffff'); m.frustumCulled = false; m.renderOrder = 4; m.visible = false; m.position.set(0, .06, -.02); chest.add(m); return { m, U, t: 0, at: 0 }; };

export const orbiters = list => { const m = new T.Mesh(shape(list), mat()); m.frustumCulled = false; m.renderOrder = 5; return { m, U: m.material.uniforms, free() { m.geometry.dispose(); retire(m.material, 'dress'); } }; };

/* small things that happen all the time around a woken fighter */
const w = V(), q = V(), z0 = V();
const around = (p, r, y0, y1) => { const a = R() * 6.283; return q.set(p.x + Math.cos(a) * r, p.y + rnd(y0, y1), p.z + Math.sin(a) * r); };
const EMB = (fx, p, c, c2, k) => { if (R() < .55 * k) fx.put(around(p, rnd(.2, .8), 0, 1.4), w.set(rnd(-.5, .5), rnd(1.2, 3.2), rnd(-.5, .5)), rnd(.5, 1.1), rnd(.03, .07), .01, fx.TI.glow, c, c2, 1, -1, .6, .12, 0, 0, 0, 1.6); if (R() < .22 * k) fx.flame(around(p, .55, -.1, .3), rnd(.22, .42), c, c2, rnd(.35, .6), 1.6, 1); };
const HP = V(), HV = V(); export const EVER = {
  zohan: (fx, f, dt) => { const B = f.m.by; if (!B || !B.haL || !B.head) return; const e = B.haL.matrixWorld.elements, h = B.head.matrixWorld, F = f.fire || (f.fire = [makePyre(.31, .10), makePyre(.77, .10)]); if (F[0].parent !== f.m.root) f.m.root.add(...F);
    const busy = f.st && !['idle', 'fly'].includes(f.st), K = f.weak ? .45 : busy ? 1.35 : 1; HP.set(e[12] + e[4] * -.03, e[13] - .03, e[14] + e[6] * -.03); F.forEach((m, i) => { m.visible = true; f.m.root.worldToLocal(m.position.copy(HP)); m.position.x += i ? .02 : -.02; m.u.sz.value.set((i ? .080 : .110) * K, (i ? .27 : .37) * K); }); if (R() < dt * 16) fx.put(HP, HV.set(rnd(-.2, .2), rnd(.4, 1.1), rnd(-.2, .2)), rnd(.4, .8), .035, .008, fx.TI.glow, '#c79aff', '#7a1cff', 1, 0, 0, 0, 0, 0, 0, 1.4);
    if (!f.weak && R() < dt * 14) { const s = R() < .5 ? 1 : -1; HP.set(.036 * s, .050, .108).applyMatrix4(h); HV.set(-h.elements[8] * .5 + rnd(-.1, .1), rnd(.08, .22), -h.elements[10] * .5 + rnd(-.1, .1)); fx.put(HP, HV, rnd(.25, .5), .020, .004, fx.TI.streak, '#ff2a34', '#ff9a8a', 1, 0, 0, 0, 0, 0, 0, 1.2); } } };
export const AMBI = {
  zohan: (fx, f, p, c, c2, k) => { if (R() < .55 * k) fx.flame(around(p, .5, -.1, 1.1), rnd(.24, .5), '#6a16ff', '#050009', rnd(.35, .6), 1.4, 2); if (R() < .06 * k) fx.zap(q.copy(p).setY(p.y + rnd(.4, 1.5)), .8, c, 1, .24); },
  zsalaf: (fx, f, p, c, c2, k) => { if (R() < .7 * k) fx.flame(around(p, .55, -.1, 1.2), rnd(.28, .6), '#6a16ff', '#050009', rnd(.35, .65), 1.5, 2); },
  jamr: (fx, f, p, c, c2, k) => { if (R() < .3 * k) fx.flock(around(p, .9, .1, 1.8), 'shard', c, 1, .6, .13, 1.2, .5, c2); },
  nasl: (fx, f, p, c, c2, k) => { if (R() < .3 * k) fx.flock(around(p, .9, .1, 1.8), 'shard', c, 1, .6, .13, 1.2, .5, c2); },
  torin: (fx, f, p, c, c2, k) => { if (R() < .3 * k) fx.flock(around(p, .9, .1, 1.8), 'shard', c, 1, .6, .13, 1.2, .5, c2); },
  drake: (fx, f, p, c, c2, k) => { if (R() < .3 * k) fx.flock(around(p, .9, .1, 1.8), 'shard', c, 1, .6, .13, 1.2, .5, c2); },
  shihab: (fx, f, p, c, c2, k) => { if (f.form === 1) EMB(fx, p, c, c2, k); else if (f.form === 2) { if (R() < .30 * k) fx.zap(q.copy(p).setY(p.y + rnd(.4, 1.6)), rnd(.7, 1.3), R() < .4 ? c2 : c, 1, .26); if (R() < .3 * k) fx.put(around(p, .9, 0, .3), w.set(0, rnd(3, 6), 0), .35, .08, .02, fx.TI.streak, c, c2, 1, 0, 0, .2); } else { if (R() < .5 * k) fx.put(around(p, rnd(.4, 1.2), 0, 2), w.set(0, rnd(.2, .8), 0), rnd(.6, 1.3), rnd(.05, .12), .02, R() < .5 ? fx.TI.star4 : fx.TI.glow, R() < .5 ? c : c2, '#ffffff', 1, 0, 0, 0, 0, 0, 0, 1.3); } },
  mirror: (fx, f, p, c, c2, k) => { if (R() < .22 * k) fx.flock(around(p, .8, .2, 1.8), 'shard', c, 1, .6, .12, 1.2, .4, c2); },
  saqr: (fx, f, p, c, c2, k) => { EMB(fx, p, c, c2, k); if (R() < .12 * k) fx.flock(around(p, 1, 1, 2), 'feather', c, 1, .8, .15, 1.5, 1.2, c2); },
  nowara: (fx, f, p, c, c2, k) => { if (R() < .32 * k) fx.flock(around(p, .9, .4, 2), 'petal', R() < .5 ? c : c2, 1, .8, .11, 1.6, .7, '#ffffff'); },
  sakhr: (fx, f, p, c, c2, k) => { EMB(fx, p, c, c2, k * .8); if (R() < .10 * k) fx.rock(around(p, 1, 0, .1), 0, rnd(2, 4), 0, rnd(.05, .12), .8, 1); },
  kusuf: (fx, f, p, c, c2, k) => { if (R() < .4 * k) fx.put(around(p, rnd(.3, .9), 0, 1.8), w.set(0, rnd(.6, 1.6), 0), rnd(.5, .9), rnd(.2, .4), .05, fx.TI.soft, '#12061c', c, 0, 0, 0, 0, 0, 0, 0, 1); if (R() < .10 * k) fx.zap(q.copy(p).setY(p.y + 1.1), 1.1, c, 1, .22); },
  dab3: (fx, f, p, c, c2, k) => { if (R() < .35 * k) fx.puff(around(p, .9, 0, .3), rnd(-1, 1), rnd(.5, 1.4), rnd(-1, 1), '#e0a860', .7, rnd(.3, .6)); },
  rasool: (fx, f, p, c, c2, k) => { if (R() < .3 * k) fx.flock(around(p, .9, .2, 1.9), 'letter', c, 1, .5, .11, 1.4, -.6, c2); },
  sohail: (fx, f, p, c, c2, k) => { if (R() < .35 * k) fx.put(around(p, rnd(.6, 1.6), 0, .5), w.set(0, rnd(.4, 1.2), 0), rnd(.8, 1.5), rnd(.06, .13), .02, fx.TI.star8, R() < .5 ? c : c2, '#ffffff', 1, 0, 0, 0, 0, 0, 0, 1.4); if (R() < .16 * k) fx.flame(around(p, .5, 0, .2), rnd(.25, .4), c, c2, .5, 1.4, 1); },
  abur: (fx, f, p, c, c2, k) => { if (R() < .5 * k) fx.put(around(p, rnd(.5, 1.1), .1, 1.8), w.set(-f.dir.x * rnd(2, 6), rnd(-.2, .6), -f.dir.z * rnd(2, 6)), rnd(.25, .5), .09, .02, fx.TI.streak, R() < .5 ? c : c2, '#ffffff', 1, 0, 0, .16); },
  ghumaisa: (fx, f, p, c, c2, k) => { if (R() < .28 * k) fx.put(around(p, rnd(.5, 1.3), 1.0, 2.4), w.set(0, rnd(-1.4, -.5), 0), rnd(.9, 1.5), rnd(.06, .12), .02, fx.TI.star4, '#ffffff', c, 1, 0, 0, 0, 0, 0, 0, 1.4); },
  ramad: (fx, f, p, c, c2, k) => { if (R() < .45 * k) fx.flock(around(p, 1.1, .4, 2.2), 'snow', '#ffffff', 1, .7, .06, 1.6, .5, c); },
};

/* the mark a blow leaves: p where, d which way, h heavy, k size */
const T1 = (fx, p, c, n, s) => { for (let i = 0; i < n; i++) fx.put(p, w.set(R() - .5, R() - .4, R() - .5).normalize().multiplyScalar(s * (.4 + R())), rnd(.25, .5), rnd(.10, .2), .03, fx.TI.star4, c, '#ffffff', 1, 4, 2.2, 0, 0, R() * 6, rnd(-6, 6), 1.4); };
export const MARK = {
  zohan: (fx, p, d, h, c, c2) => { for (let i = 0; i < (h ? 9 : 3); i++) fx.flame(q.copy(p).add(w.set(rnd(-.4, .4), rnd(-.5, .3), rnd(-.4, .4))), rnd(.5, 1.0) * (h ? 1.7 : 1), '#6a16ff', '#050009', rnd(.3, .6), rnd(1, 3), 2); T1(fx, p, c, h ? 10 : 4, h ? 10 : 6); },
  zsalaf: (fx, p, d, h, c, c2, f) => MARK.zohan(fx, p, d, h, c, c2, f), zzalam: (fx, p, d, h, c) => { fx.zap(p, h ? 3 : 1.4, c, h ? 7 : 3, .35); T1(fx, p, c, h ? 10 : 4, 9); }, zlahab: (fx, p, d, h, c, c2) => { for (let i = 0; i < (h ? 6 : 2); i++) fx.flame(p, h ? 2.2 : 1, c, c2, .4, 1.5); T1(fx, p, c, h ? 10 : 4, 8); },
  jamr: (fx, p, d, h, c, c2) => { fx.flock(p, 'shard', c, h ? 18 : 5, h ? 10 : 5, h ? .28 : .17, .8, 4, '#ffffff'); if (h) fx.zap(p, 2, c, 4, .3); },
  nasl: (fx, p, d, h, c, c2) => { fx.flock(p, 'shard', c, h ? 18 : 5, h ? 10 : 5, h ? .28 : .17, .8, 4, '#ffffff'); if (h) fx.zap(p, 2, c, 4, .3); },
  torin: (fx, p, d, h, c, c2) => { fx.flock(p, 'shard', c, h ? 18 : 5, h ? 10 : 5, h ? .28 : .17, .8, 4, '#ffffff'); if (h) fx.zap(p, 2, c, 4, .3); },
  drake: (fx, p, d, h, c, c2) => { fx.flock(p, 'shard', c, h ? 18 : 5, h ? 10 : 5, h ? .28 : .17, .8, 4, '#ffffff'); if (h) fx.zap(p, 2, c, 4, .3); },
  shihab: (fx, p, d, h, c, c2, f) => { T1(fx, p, c, h ? 14 : 5, h ? 11 : 6); if (f.form === 1) fx.flame(p, h ? 2.2 : 1, c, c2, .4, 1.5); if (f.form === 2) fx.zap(p, h ? 3 : 1.4, c, h ? 7 : 2, .4); if (h) { fx.chart(p, f.form > 2 ? 2.1 : 1.6, c, .38, d, .3); if (f.form === 3) fx.flash(p, c2, 3, .2); } },
  mirror: (fx, p, d, h, c, c2) => { fx.flock(p, 'shard', c, h ? 22 : 6, h ? 9 : 5, h ? .26 : .16, .9, 6, '#ffffff'); if (h) fx.face(p, d, 2.8, .4, fx.TI.web, c); },
  saqr: (fx, p, d, h, c, c2) => { fx.flame(p, h ? 2.4 : 1.1, c, c2, .4, 1.5); fx.flock(p, 'feather', c, h ? 12 : 3, h ? 7 : 4, h ? .26 : .18, 1.1, 1.6, c2); if (h) fx.blast(p, 1.5, c, '#3a2020', { ground: false, n: 3 }); },
  nowara: (fx, p, d, h, c, c2) => { fx.flock(p, 'petal', c, h ? 26 : 7, h ? 8 : 4.5, h ? .18 : .13, 1.2, 1.4, '#ffffff'); if (h) fx.chart(p, 2.2, c, .6, d, .4, 1); },
  sakhr: (fx, p, d, h, c, c2, f) => { for (let i = 0; i < (h ? 12 : 3); i++) fx.rock(p, d.x * 5 + rnd(-6, 6), rnd(2, 9), d.z * 5 + rnd(-6, 6), rnd(.06, h ? .26 : .14), 1); fx.puff(p, 0, 1, 0, '#cbb391', .6, h ? 1.7 : .8); if (h || f.form) fx.blast(p, h ? 1.7 : .7, f.form ? '#ff5a1c' : '#ffb35c', '#4a3a30', { ground: false, n: h ? 4 : 2 }); },
  kusuf: (fx, p, d, h, c, c2) => { fx.put(p, z0, .3, h ? 2.6 : 1.2, h ? 3.4 : 1.5, fx.TI.cres, c, '#ffffff', 1, 0, 0, 0, 0, R() * 6.28, 0, 1.5); for (let i = 0; i < (h ? 10 : 3); i++) fx.put(p, w.set(rnd(-1, 1), rnd(-1, 1), rnd(-1, 1)).multiplyScalar(h ? 6 : 3), .6, .5, .1, fx.TI.soft, '#0c0414', c, 0, 0, 2, 0, 0, 0, 0, 1); if (h) fx.face(p, null, 2.4, .4, fx.TI.eclipse, c); },
  dab3: (fx, p, d, h, c, c2) => { for (let i = 0; i < (h ? 7 : 2); i++) fx.puff(p, d.x * 4 + rnd(-3, 3), rnd(0, 3), d.z * 4 + rnd(-3, 3), '#e6b26a', .7, h ? 1.4 : .7); fx.put(p, z0, .22, h ? 2.4 : 1.2, h ? 3 : 1.4, fx.TI.swoosh1, c, '#ffffff', 1, 0, 0, 0, 0, R() * 6.28, 0, 1.4); T1(fx, p, c, h ? 8 : 3, 7); },
  rasool: (fx, p, d, h, c, c2) => { fx.flock(p, 'letter', c, h ? 20 : 5, h ? 8 : 4, h ? .24 : .15, 1.1, 0, '#ffffff'); if (h) fx.chart(p, 2.6, c, .6, d, .3, 1); },
  sohail: (fx, p, d, h, c, c2) => { T1(fx, p, c, h ? 9 : 3, h ? 9 : 5); fx.put(p, z0, .26, h ? 2.6 : 1.1, h ? 3.4 : 1.5, fx.TI.star8, c, '#ffffff', 1, 0, 0, 0, 0, .4, 0, 1.5); if (h) { fx.chart(p, 2.5, c2, .55, d, .12); fx.flame(p, 1.8, c, c2, .4, 1.2); } },
  abur: (fx, p, d, h, c, c2) => { for (let i = 0; i < (h ? 16 : 5); i++) fx.put(p, w.set(d.x * 9 + rnd(-6, 6), rnd(-3, 5), d.z * 9 + rnd(-6, 6)), rnd(.2, .4), .12, .02, fx.TI.streak, i % 2 ? c : c2, '#ffffff', 1, 0, 1.6, .14); fx.put(p, z0, .22, h ? 2.3 : 1.1, h ? 3 : 1.5, fx.TI.swoosh1, c, '#ffffff', 1, 0, 0, 0, 0, R() * 6.28, 0, 1.4); if (h) fx.ring(p, c2, 3, d, .3); },
  ghumaisa: (fx, p, d, h, c, c2) => { fx.put(p, z0, .34, h ? 2.4 : 1.0, h ? 3.4 : 1.5, fx.TI.ring, c, '#ffffff', 1, 0, 0, 0, 0, 0, 0, 1.4); T1(fx, p, '#ffffff', h ? 10 : 4, h ? 6 : 3.5); if (h) fx.chart(p, 2.8, c, .7, d, .1, 1); },
  ramad: (fx, p, d, h, c, c2) => { fx.flock(p, 'ice', '#dff4ff', h ? 16 : 4, h ? 8 : 5, h ? .3 : .18, .9, 6, '#ffffff'); fx.flock(p, 'snow', '#ffffff', h ? 16 : 5, 5, .09, 1.1, 1.5, c); if (h) fx.face(p, d, 2.4, .5, fx.TI.ice, c); },
};
// four ribbons for each fighter: they light up when a hand or a foot moves fast
const LB = ['haL', 'haR', 'ftL', 'ftR'], pos = V();
export const limbs = (fx, f, dt, base, on, c) => { const l = f.lb || (f.lb = LB.map(() => ({ p: V(), v: 0 }))); if (dt < .001) return; LB.forEach((n, i) => { const b = f.m.by[n]; if (!b) return; const e = b.matrixWorld.elements; pos.set(e[12] + e[4] * -.05, e[13] + e[5] * -.05, e[14] + e[6] * -.05); const s = l[i], sp = s.p.distanceTo(pos) / dt; s.p.copy(pos); s.v += (sp - s.v) * .5; if (on && s.v > 5.5 && s.v < 160) fx.trail(base + i, pos, c, i < 2 ? .10 : .13); }); };
