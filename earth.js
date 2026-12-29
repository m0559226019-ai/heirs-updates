// Ground, grass, flowers and water: one family of shaders for the open world and the arenas.
import * as T from 'three';
import { WAVE, MIRROR } from './mirror.js';
import { GX, share, NOISE, HAZE, SHADE } from './gfx.js';
import { SURF, HUE, SURF_GL, LITE } from './toonmat.js';
import { SK } from './sky.js';
// how finely the ground is worked out: 1 for strong phones, 0 for the others
export const FINE = { value: 1 };
const C = c => ({ value: new T.Color(c) });
/* attributes: color (what grows or lies here), w1 (path, sand, snow, paving), ao */
export const groundMat = (o = {}) => new T.ShaderMaterial({ defines: o.tile ? { TILE: 1 } : {}, uniforms: share({ surf: SURF, hue: HUE, gq: FINE, dirt: C(o.dirt || '#c79c6c'), rockC: C(o.rock || '#8c7a68'), slab: C(o.slab || '#cbb896'), ctr: { value: o.ctr || new T.Vector3(0, 0, -1) } }),
  vertexShader: `attribute vec3 color;attribute vec4 rk,w1;attribute float ao;varying vec3 wp,vN,vCo,vR;varying vec4 vW;varying float vA,vP;void main(){vec4 q=modelMatrix*vec4(position,1.);wp=q.xyz;vN=normal;vCo=pow(color,vec3(2.2));vR=pow(rk.rgb,vec3(2.2));vP=rk.a;vW=w1;vA=ao;gl_Position=projectionMatrix*viewMatrix*q;}`,
  fragmentShader: `${NOISE}${SURF_GL}${HAZE}${SHADE}${LITE}uniform float gq;uniform vec3 dirt,slab,ctr;varying vec3 wp,vN,vCo,vR;varying vec4 vW;varying float vA,vP;
  #define LY(l,s) textureLod(surf,vec3(p*(s),l),ld+log2(s))
  #define LH(l,s) textureLod(hue,vec3(p*(s),l),ld+log2(s))
  // the same picture laid twice at an angle, chosen by a slow noise, so it never shows its repeat
  vec4 pick2(sampler2DArray t,vec2 p,float l,float s,float ld,float k){if(k<.02)return textureLod(t,vec3(p*s,l),ld+log2(s));vec2 q=vec2(p.x*.80-p.y*.60,p.x*.60+p.y*.80)*.71+.37;vec4 b=textureLod(t,vec3(q*s,l),ld+log2(s*.71));if(k>.98)return b;return mix(textureLod(t,vec3(p*s,l),ld+log2(s)),b,k);}
  void main(){vec3 N=normalize(vN),N0=N;vec2 p=wp.xz;vec2 q1=dFdx(p),q2=dFdy(p);float l1=dot(q1,q1),l2=dot(q2,q2),ld=TXL+.5*log2(mix(min(l1,l2),max(l1,l2),.34)+1e-9);vec3 tc=cameraPosition-wp;float z=length(tc);vec4 n1=texture2D(nz,p*.0123),n2=texture2D(nz,p*.094);float near=1.-smoothstep(26.,130.,z);
    vec3 VD=tc/z,b=vCo*(.80+.42*n1.r)*(.92+.18*n2.r);float ru=.88,k2=n1.b*.6+n2.b*.4;k2=gq>.5?smoothstep(.46,.54,k2):step(.5,k2);float g=1.,sa=smoothstep(.30,.62,vW.y+(n2.g-.5)*.5),sn=smoothstep(.30,.62,vW.z+(n2.g-.5)*.5);g=max(0.,1.-sa-sn);vec4 t=vec4(.5,.5,0.,0.);
    // trodden ways first: where the stone or the soil covers everything, nothing under it is worked out
    float ph=vW.x,e=0.,r1=.85;vec3 dc=vec3(0.);vec4 s1=vec4(.5,.5,.5,0.);if(ph>.04){e=smoothstep(.36,.60,ph*1.05+(n2.g-.5)*.55+(n1.g-.5)*.35);float sl=vW.w,q=sl>.05?smoothstep(.35,.60,sl+(n2.r-.5)*.5):0.;vec4 h1=vec4(.5,.5,.5,.85);if(q<.99){s1=pick2(surf,p,1.,.20,ld,k2);h1=pick2(hue,p,1.,.20,ld,k2);}dc=mix(dirt,vCo*1.35+.02,vP)*(.86+.28*n1.g)*mix(vec3(1.),h1.rgb*2.,.62);r1=h1.a;s1=mix(vec4(.5,.5,.56,s1.a),s1,.62);
      if(q>.01){vec2 p0=p;if(near*gq>.3){float hh=textureLod(surf,vec3(p*.30,10.),ld-1.7).b;p-=VD.xz/max(VD.y,.35)*(.5-hh)*.10*near;}vec4 f=LY(10.,.30),h2=LH(10.,.30);p=p0;
          #ifdef TILE
          float cr=length(p-ctr.xy);if(cr<ctr.z){float ck=smoothstep(ctr.z,ctr.z-.12,cr);vec4 k=textureLod(surf,vec3((p-ctr.xy)*.36,11.),ld-1.47),kh=textureLod(hue,vec3((p-ctr.xy)*.36,11.),ld-1.47);f=mix(f,k,ck);h2=mix(h2,kh,ck);vec3 tl=mix(vec3(.03,.16,.24),vec3(.72,.55,.30),smoothstep(.3,.9,k.a));dc=mix(dc,mix(slab,tl,.85*ck)*h2.rgb*2.,q);r1=mix(r1,h2.a,q);}else
          #endif
          {dc=mix(dc,mix(dc*.85,mix(slab,vCo*2.+.04,vP*.6)*h2.rgb*2.,smoothstep(.05,.35,f.a)),q);r1=mix(r1,h2.a,q);}s1=mix(s1,f,q);}
      e=clamp(smoothstep(.30,.70,e+(s1.b-.42)*1.1*(1.-abs(e*2.-1.))),0.,1.);}
    if(e<.99){if(g>.01){vec4 s=pick2(surf,p,0.,.205,ld,k2);vec3 h=pick2(hue,p,0.,.205,ld,k2).rgb*2.;b=mix(b,b*h*mix(vec3(.80,.94,.94),vec3(1.20,1.06,.74),n2.g*.6+n1.g*.4),g);t+=vec4((s.rg-.5)*1.1,s.b,0.)*g;}if(sa>.01){vec4 s=pick2(surf,p,3.,.15,ld,k2),h=pick2(hue,p,3.,.15,ld,k2);b*=mix(vec3(1.),h.rgb*2.,sa);ru=mix(ru,h.a,sa);t+=vec4((s.rg-.5)*1.35,s.b*.9+.05,0.)*sa;}if(sn>.01){vec4 s=LY(4.,.13),h=LH(4.,.13);b*=mix(vec3(1.),h.rgb*2.,sn);ru=mix(ru,h.a,sn);t+=vec4((s.rg-.5)*1.3,s.b*.9+.06,0.)*sn;}}
    if(e>.004){b=mix(b,dc,e);ru=mix(ru,r1,e);t=mix(t,vec4(.5+(s1.rg-.5)*1.35,s1.b,0.),e);}
    float far=1.-near;if(far>.02){vec4 n3=texture2D(nz,p*.031+n1.g*.2);vec2 d3=(vec2(n3.g,n3.b)-.5)*1.5+(vec2(n1.g,n1.b)-.5)*1.1;N0=normalize(N0+vec3(d3.x,0.,d3.y)*far*(.30+.35*(1.-N0.y))*(1.-.5*sn));b*=1.+far*((n3.r-.5)*.85+(n1.b-.5)*.45);}float rk=smoothstep(.86,.70,N0.y+(n2.r-.5)*.16);N=normalize(N0+vec3(t.x-.5,0.,t.y-.5)*2.*(.35+.65*near));float pa=t.z;if(rk>.01){vec3 q=N0;vec4 s=tri(wp,q,12.,mix(1.15,.55,1.-near));vec4 hq=HU;if(near*gq>.02){vec3 q2=q;vec4 s2=tri(wp,q2,2.,.9*near);q=q2;s.b=mix(s.b,(s.b+s2.b)*.5,near);hq=mix(hq,vec4(hq.rgb*HU.rgb*2.,HU.a),near);}vec3 rc=vR*hq.rgb*2.*(.78+.46*n1.r);rc*=1.+(near*.5-1.)*.42*(1.-.75*sn)*smoothstep(-.1,.8,sin(wp.y*.85+n1.r*9.+n2.g*2.2));ru=mix(ru,hq.a,rk);rc=mix(rc,vCo*1.05,smoothstep(.66,.84,N0.y+(s.b-.5)*.6)*.55);b=mix(b,rc,rk);N=normalize(mix(N,q,rk));pa=mix(pa,s.b,rk);}
    b*=mix(1.,min(1.12,.50+pa*1.0),(.55-.15*rk)*(1.-near)+near*.9);float sh=shade(wp,N0)*(1.-cloudS(p));vec3 col=matte(b,N,VD,clamp(ru,.1,1.),vA*min(1.,.55+pa*.9),sh*mix(.70,1.,vA));
    if(sn>.2){float sp=smoothstep(.90,1.,texture2D(nz,p*.9).a)*near;col+=sunC*sp*sh*sn*.7*pow(max(dot(reflect(-tc/z,N),sun),0.),3.);}
    gl_FragColor=vec4(haze(col,wp),1.);}` });

const UVF = `uniform sampler2D hT,cT;uniform vec4 map;vec2 gu(vec2 p){return (p+map.x)*map.y+map.z;}`;
/* tufts of blades that follow the camera. hT: height, how much grows; cT: ground colour */
export const makeMeadow = o => { const G = new T.Group(), rnd = (s => () => (s = (s * 16807) % 2147483647) / 2147483647)(77), U = share({ hT: { value: o.hT }, cT: { value: o.cT }, map: { value: new T.Vector4(...o.map) }, pl: { value: new T.Vector3() }, ct: { value: new T.Vector2() }, tipC: C(o.tip || '#d8e87a'), A: { value: 0 }, fl0: C('#ffffff'), fl1: C('#ffd35c'), fl2: C('#ff8fae') });
  const field = (n, A, per, geo, vs, fs) => { const g = new T.InstancedBufferGeometry(); for (const k in geo) if (k !== 'i') g.setAttribute(k, new T.BufferAttribute(new Float32Array(geo[k][1]), geo[k][0])); g.setIndex(geo.i); const io = new Float32Array(n * 4), jo = new Float32Array(n * 2); for (let i = 0; i < n;) { const cx = rnd() * A, cz = rnd() * A, s = rnd(), m = Math.min(n - i, per > 1 ? per - 2 + (rnd() * 5 | 0) : 1); for (let j = 0; j < m; j++, i++) { const an = (j + rnd() * .7) / m * 6.283, r = per > 1 ? .03 + rnd() * .16 : 0; io[i * 4] = cx + Math.cos(an) * r; io[i * 4 + 1] = cz + Math.sin(an) * r; io[i * 4 + 2] = per > 1 ? an + (rnd() - .5) * .9 : rnd() * 6.283; io[i * 4 + 3] = .55 + .45 * rnd() * (.6 + .4 * s); jo[i * 2] = s; jo[i * 2 + 1] = rnd(); } }
    // shuffled, so drawing fewer of them thins the field evenly
    for (let i = n - 1; i > 0; i--) { const j = rnd() * (i + 1) | 0; for (let k = 0; k < 4; k++) { const t = io[i * 4 + k]; io[i * 4 + k] = io[j * 4 + k]; io[j * 4 + k] = t; } for (let k = 0; k < 2; k++) { const t = jo[i * 2 + k]; jo[i * 2 + k] = jo[j * 2 + k]; jo[j * 2 + k] = t; } }
    g.setAttribute('o', new T.InstancedBufferAttribute(io, 4)); g.setAttribute('j', new T.InstancedBufferAttribute(jo, 2)); g.instanceCount = n; const m = new T.Mesh(g, new T.ShaderMaterial({ side: T.DoubleSide, uniforms: { ...U, A: { value: A } }, vertexShader: vs, fragmentShader: fs })); m.frustumCulled = false; m.userData.n = n; G.add(m); return m; };
  const HEAD = `attribute vec4 o;attribute vec2 j;uniform vec3 pl,tipC,skyA,gndA,sunC,wind;uniform vec2 ct;uniform float A;varying vec3 c;varying vec3 wp;${NOISE}uniform vec3 sun;${SHADE}${UVF}
    float sun1(vec3 w){vec3 q=(sMS*vec4(w,1.)).xyz;vec2 e=abs(q.xy-.5);float s=max(e.x,e.y)>.49?1.:texture(sS,q);return s*shadeD(w)*(1.-cloudS(w.xz));}`, FS = `varying vec3 c;varying vec3 wp;${HAZE}void main(){gl_FragColor=vec4(haze(c,wp),1.);}`;
  const blade = far => `${HEAD}
    void main(){vec2 w=mod(o.xy-ct+A*.5,A)-A*.5+ct;vec4 h=textureLod(hT,gu(w),0.);float ds=distance(w,ct),am=h.g,cd=distance(w,cameraPosition.xz);vec4 n1=textureLod(nz,w*.0123,0.),n2=textureLod(nz,w*.061,0.);
      float k=smoothstep(A*.5,A*.5-${far ? '10' : '5'}.,ds)*step(j.y*.80+.05,am)*smoothstep(.5,1.6,cd)${far ? '*smoothstep(11.,15.,ds)' : ''};if(k<.02){gl_Position=vec4(2.,2.,2.,1.);return;}
      float sz=(.17+.34*o.w)*k*(.62+.50*am)*(.55+.95*n2.r);vec3 p=position;float y=p.y,gust=textureLod(nz,w*.021-time*wind.xz*.035,0.).r,sw=(gust-.42)*1.5+sin(time*3.1+w.x*1.3+o.z)*.07;
      float a=o.z;vec2 out2=vec2(cos(a),sin(a));p.x*=${far ? '2.4' : '1.'};vec3 q=vec3(-out2.y*p.x,y*sz,out2.x*p.x);q.xz+=out2*y*y*sz*(.34+.30*j.x);q.xz+=wind.xz*y*y*sz*sw*.85;
      vec2 aw=w-pl.xz;float dp=length(aw),pu=smoothstep(1.15,.15,dp)*step(abs(h.r-pl.y),1.6);q.xz+=aw/(dp+.001)*pu*y*.42;q.y*=1.-pu*.55;wp=vec3(w.x+q.x,h.r-.03+q.y,w.y+q.z);
      vec3 g=textureLod(cT,gu(w),0.).rgb*(.88+.30*n1.r),tip=mix(g*vec3(1.55,1.42,1.05),tipC*(.34+.62*dot(g,vec3(.4,.5,.1))*2.),.22+.34*n2.g);vec3 b=mix(g*1.02,tip,y*(.25+.75*y));b*=.94+.14*o.w;b*=1.+.22*smoothstep(.52,.80,gust)*y;
      float s=sun1(vec3(w.x,h.r+.25,w.y));vec3 am2=mix(gndA,skyA,.86)*(.80+.20*y);c=b*am2+b*sunC*s*(.86+.10*y+.22*max(0.,sw)*y);c+=b*sunC*s*pow(max(dot(normalize(wp-cameraPosition),sun),0.),4.)*y*.8;gl_Position=projectionMatrix*viewMatrix*vec4(wp,1.);}`;
  const near = field(o.near || 70000, 30, 7, { position: [3, [-.016, 0, 0, .016, 0, 0, -.014, .45, 0, .014, .45, 0, 0, 1, 0]], i: [0, 1, 2, 2, 1, 3, 2, 3, 4] }, blade(0), FS), far = field(o.far || 40000, 74, 5, { position: [3, [-.016, 0, 0, .016, 0, 0, 0, 1, 0]], i: [0, 1, 2] }, blade(1), FS);
  // flowers: a stem and five petals, growing in drifts
  const P = [], K = [], I = []; { const v = (x, y, z, k) => { P.push(x, y, z); K.push(k); return P.length / 3 - 1; }; const a = v(-.006, 0, 0, 0), b = v(.006, 0, 0, 0), c = v(0, .96, 0, .1); I.push(a, b, c); const m = v(0, 1, 0, .5); for (let i = 0; i < 5; i++) { const t = i * 1.2566, s = .50, x = (q, r, h) => v(Math.cos(q) * r, h, Math.sin(q) * r, 1); const l = x(t - s, .040, 1.022), r = x(t + s, .040, 1.022), e = x(t, .064, 1.016); I.push(m, l, r, l, e, r); } }
  const flowers = field(o.flowers || 1100, 46, 1, { position: [3, P], k: [1, K], i: I }, `attribute float k;uniform vec3 fl0,fl1,fl2;${HEAD}
    void main(){vec2 w=mod(o.xy-ct+A*.5,A)-A*.5+ct;vec4 h=textureLod(hT,gu(w),0.),n=textureLod(nz,w*.034+.31,0.);float ds=distance(w,ct),f=smoothstep(A*.5,A*.5-8.,ds)*step(.45,h.g)*smoothstep(.50,.62,n.r)*smoothstep(.6,1.8,distance(w,cameraPosition.xz));if(f<.05){gl_Position=vec4(2.,2.,2.,1.);return;}
      vec3 p=position;float H=(.24+.26*j.y)*f;p.xz*=.85+.5*j.x;p.y=p.y>.9?H+(p.y-1.):p.y*H;float ca=cos(o.z),sa=sin(o.z);p.xz=vec2(p.x*ca-p.z*sa,p.x*sa+p.z*ca);float gust=textureLod(nz,w*.021-time*wind.xz*.035,0.).r;p.xz+=wind.xz*(gust-.4)*.22*p.y/H*H;wp=vec3(w.x+p.x,h.r+p.y,w.y+p.z);vec3 g=textureLod(cT,gu(w),0.).rgb;float q=fract(n.g*7.+j.x*.6);vec3 pe=q<.4?fl0:q<.72?fl1:fl2;vec3 b=k<.3?g*.9:k<.7?vec3(.95,.62,.12):pe*(.80+.25*j.y);float s=sun1(vec3(w.x,h.r+.3,w.y));c=b*mix(gndA,skyA,.8)+b*sunC*s*.92;gl_Position=projectionMatrix*viewMatrix*vec4(wp,1.);}`, FS);
  return { G, U, near, far, flowers, set(k) { near.geometry.instanceCount = near.userData.n * k | 0; far.geometry.instanceCount = far.userData.n * k | 0; flowers.geometry.instanceCount = flowers.userData.n * Math.min(1, k * 1.2) | 0; far.visible = k > .3; }, update(p, cam) { U.pl.value.copy(p); cam.getWorldDirection(V1); V1.y = 0; V1.normalize(); U.ct.value.set(p.x + V1.x * 9, p.z + V1.z * 9); for (const m of [near, far, flowers]) { m.material.uniforms.pl = U.pl; m.material.uniforms.ct.value = U.ct.value; } } }; };
const V1 = new T.Vector3();

/* sea and lakes: moving ripples from the shared noise, colour by depth, soft foam at the shore */
export const makeWater = o => { const g = new T.PlaneGeometry(o.size || 2400, o.size || 2400); g.rotateX(-Math.PI / 2); const m = new T.Mesh(g, new T.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: share({ hT: { value: o.hT }, cT: { value: o.cT }, map: { value: new T.Vector4(...o.map) }, top: SK.top, mid: SK.mid, low: SK.low, night: SK.night, wv: WAVE, mT: MIRROR.tex, mM: MIRROR.m, mK: MIRROR.k, shal: C(o.shal || '#5fdcc8'), deep: C(o.deep || '#12588a') }),
  vertexShader: 'varying vec3 w;void main(){vec4 p=modelMatrix*vec4(position,1.);w=p.xyz;gl_Position=projectionMatrix*viewMatrix*p;}',
  fragmentShader: `${NOISE}${HAZE}${SHADE}uniform sampler2D wv,mT;uniform mat4 mM;uniform float mK,night;uniform vec3 top,mid,low,shal,deep,sunC,skyA;varying vec3 w;${UVF}
  void main(){vec2 u=gu(w.xz);float d=u.x<0.||u.y<0.||u.x>1.||u.y>1.?9.:w.y-texture2D(hT,u).r;if(d<-.4)discard;vec3 tc=cameraPosition-w;float z=length(tc);vec3 V=tc/z;vec2 n0=texture2D(nz,w.xz*.013+time*.004).rg;
    // three sheets of waves crossing each other: long swell, wind waves, small ripples
    vec2 q=w.xz,g=(texture2D(wv,q*.0165+vec2(time*.0085,time*.0060)).rg-.5)*1.05+(texture2D(wv,mat2(.80,.60,-.60,.80)*q*.047-vec2(time*.017,time*-.011)).rg-.5)*.95*exp(-z*.012)+(texture2D(wv,mat2(.28,-.96,.96,.28)*q*.145+vec2(time*.036,time*.027)).rg-.5)*.75*exp(-z*.045);
    float calm=smoothstep(0.,2.2,d);g*=(.30+.70*calm)*(.55+.9*n0.x)*exp(-z*.0045);float zf=.62*mix(1.,.42,smoothstep(10.,120.,z));vec3 N=normalize(vec3(-g.x*zf,1.,-g.y*zf));float nv=clamp(dot(V,N),0.,1.),fr=.02+.98*pow(1.-nv,5.),sh=shadeS(w)*(1.-cloudS(w.xz));vec3 lit=skyA*.60+sunC*.62*sh;
    // the bottom is seen bent through the surface; light dances on it
    vec2 b=q-V.xz/max(V.y,.22)*min(d,3.)*.62+g*.55;float ca=min(texture2D(wv,b*.082+vec2(time*.013,-time*.009)).b,texture2D(wv,mat2(.6,.8,-.8,.6)*b*.071-vec2(time*.012,time*.010)).b+.22)*1.5;
    float ab=1.-exp(-max(d,0.)*.42);vec3 col=mix(shal*vec3(.95,1.05,1.),deep,ab)*lit;col+=(sunC*sh+skyA*.35)*ca*exp(-max(d,0.)*.62)*smoothstep(.05,.5,d)*.85;
    // light coming through the thin crests
    float cr=max(0.,-dot(normalize(V.xz+1e-4),g));col+=shal*vec3(.55,1.05,.85)*cr*.55*(.3+.7*sh)*(sunC*.5+skyA*.3)*calm;
    vec3 R=reflect(-V,N);R.y=abs(R.y);vec3 sk=mix(low,mid,smoothstep(-.02,.24,R.y));sk=mix(sk,top,smoothstep(.18,.8,R.y));if(mK>0.){vec4 mp=mM*vec4(w,1.);vec2 mu=mp.xy/mp.w+g*vec2(.055,.085);sk=mix(sk,min(texture2D(mT,clamp(mu,.003,.997)).rgb,vec3(6.)),mK*smoothstep(-.05,.02,min(mu.x,1.-mu.x)+.04));}
    col=mix(col,sk,clamp(fr*1.08+.05*mK,0.,.94));float rs=max(dot(R,sun),0.);col+=sunC*(pow(rs,900.)*9.+pow(rs,120.)*.45+pow(rs,24.)*.07)*sh;
    // foam: lace that comes and goes with each wave on the shore, and thin streaks on open water
    float t1=time*.55+n0.y*7.,sw=sin(t1)*.5+.5,la=texture2D(wv,q*.15+g*.1+vec2(time*.010,0.)).a,l2=texture2D(wv,q*.052-vec2(0.,time*.006)).a;float e1=smoothstep(.62+.35*sw,.0,d)*smoothstep(1.,.18,1.-la+d*.55),e2=smoothstep(.13,.02,abs(d-(.22+.62*sw)))*(1.-sw*.7)*smoothstep(.12,.62,la),e3=smoothstep(.13,.0,d);float fo=clamp(e1*.85+e2+e3*.8,0.,1.);fo=max(fo,smoothstep(.62,.85,l2*.55+n0.x*.75)*.16*calm*exp(-z*.012));col=mix(col,vec3(1.02,1.03,1.05)*(skyA*.55+sunC*.55*sh),fo*.92);
    float al=max(mix(.10,.985,smoothstep(0.,2.6,d)),fo*.9);al=max(al,clamp(fr*1.3,0.,.95)*smoothstep(-.02,.25,d));gl_FragColor=vec4(haze(col,w),al*smoothstep(-.30,.02,d));}` })); m.renderOrder = 1; return m; };
