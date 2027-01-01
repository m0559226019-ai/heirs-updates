from ed4 import ed
import re
p='g3/earth.js';s=open(p).read();i=s.index('export const makeWater');j=s.index('m.renderOrder = 1; return m; };',i)
s=s[:i]+'''export const makeWater = o => { const g = new T.PlaneGeometry(o.size || 2400, o.size || 2400); g.rotateX(-Math.PI / 2); const m = new T.Mesh(g, new T.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: share({ hT: { value: o.hT }, cT: { value: o.cT }, map: { value: new T.Vector4(...o.map) }, top: SK.top, mid: SK.mid, low: SK.low, night: SK.night, wv: WAVE, mT: MIRROR.tex, mM: MIRROR.m, mK: MIRROR.k, shal: C(o.shal || '#4fcdb8'), deep: C(o.deep || '#0a3f63') }),
  vertexShader: 'varying vec3 w;void main(){vec4 p=modelMatrix*vec4(position,1.);w=p.xyz;gl_Position=projectionMatrix*viewMatrix*p;}',
  fragmentShader: `${NOISE}${HAZE}${SHADE}uniform sampler2D wv,mT;uniform mat4 mM;uniform float mK,night;uniform vec3 top,mid,low,shal,deep,sunC,skyA;varying vec3 w;${UVF}
  void main(){vec2 u=gu(w.xz);float d=u.x<0.||u.y<0.||u.x>1.||u.y>1.?9.:w.y-texture2D(hT,u).r;if(d<-.4)discard;vec3 tc=cameraPosition-w;float z=length(tc);vec3 V=tc/z;vec2 n0=texture2D(nz,w.xz*.013+time*.004).rg;
    // three sheets of waves crossing each other: long swell, wind waves, small ripples
    vec2 q=w.xz,g=(texture2D(wv,q*.0165+vec2(time*.0085,time*.0060)).rg-.5)*1.05+(texture2D(wv,mat2(.80,.60,-.60,.80)*q*.047-vec2(time*.017,time*-.011)).rg-.5)*.95*exp(-z*.012)+(texture2D(wv,mat2(.28,-.96,.96,.28)*q*.145+vec2(time*.036,time*.027)).rg-.5)*.75*exp(-z*.045);
    float calm=smoothstep(0.,2.2,d);g*=(.30+.70*calm)*(.55+.9*n0.x)*exp(-z*.0045);vec3 N=normalize(vec3(-g.x*.62,1.,-g.y*.62));float nv=clamp(dot(V,N),0.,1.),fr=.02+.98*pow(1.-nv,5.),sh=shadeS(w)*(1.-cloudS(w.xz));vec3 lit=skyA*.60+sunC*.62*sh;
    // the bottom is seen bent through the surface; light dances on it
    vec2 b=q-V.xz/max(V.y,.22)*min(d,3.)*.62+g*.55;float ca=min(texture2D(wv,b*.082+vec2(time*.013,-time*.009)).b,texture2D(wv,mat2(.6,.8,-.8,.6)*b*.071-vec2(time*.012,time*.010)).b+.22)*1.5;
    float ab=1.-exp(-max(d,0.)*.42);vec3 col=mix(shal*vec3(.95,1.05,1.),deep,ab)*lit;col+=(sunC*sh+skyA*.35)*ca*exp(-max(d,0.)*.62)*smoothstep(.05,.5,d)*.85;
    // light coming through the thin crests
    float cr=max(0.,-dot(normalize(V.xz+1e-4),g));col+=shal*vec3(.55,1.05,.85)*cr*.55*(.3+.7*sh)*(sunC*.5+skyA*.3)*calm;
    vec3 R=reflect(-V,N);R.y=abs(R.y);vec3 sk=mix(low,mid,smoothstep(-.02,.24,R.y));sk=mix(sk,top,smoothstep(.18,.8,R.y));if(mK>0.){vec4 mp=mM*vec4(w,1.);vec2 mu=mp.xy/mp.w+g*vec2(.055,.085);sk=mix(sk,min(texture2D(mT,clamp(mu,.003,.997)).rgb,vec3(6.)),mK*smoothstep(-.05,.02,min(mu.x,1.-mu.x)+.04));}
    col=mix(col,sk,clamp(fr*1.08+.05*mK,0.,.94));float rs=max(dot(R,sun),0.);col+=sunC*(pow(rs,900.)*9.+pow(rs,120.)*.45+pow(rs,24.)*.07)*sh;
    // foam: lace that comes and goes with each wave on the shore, and thin streaks on open water
    float t1=time*.55+n0.y*7.,sw=sin(t1)*.5+.5,la=texture2D(wv,q*.15+g*.1+vec2(time*.010,0.)).a,l2=texture2D(wv,q*.052-vec2(0.,time*.006)).a;float e1=smoothstep(.62+.35*sw,.0,d)*smoothstep(1.,.18,1.-la+d*.55),e2=smoothstep(.13,.02,abs(d-(.22+.62*sw)))*(1.-sw*.7)*smoothstep(.12,.62,la),e3=smoothstep(.13,.0,d);float fo=clamp(e1*.85+e2+e3*.8,0.,1.);fo=max(fo,smoothstep(.62,.85,l2*.55+n0.x*.75)*.16*calm*exp(-z*.012));col=mix(col,vec3(1.02,1.03,1.05)*(skyA*.55+sunC*.55*sh),fo*.92);
    float al=max(mix(.10,.985,smoothstep(0.,2.6,d)),fo*.9);al=max(al,clamp(fr*1.3,0.,.95)*smoothstep(-.02,.25,d));gl_FragColor=vec4(haze(col,w),al*smoothstep(-.30,.02,d));}` })); '''+s[j:]
s=s.replace("import * as T from 'three';","import * as T from 'three';\nimport { WAVE, MIRROR } from './mirror.js';",1)
open(p,'w').write(s)
s=open('g3/game.js').read()
s=s.replace("loadFlora(), loadFx(), skyPics()]","loadFlora(), loadFx(), skyPics(), loadWave()]",1)
s=s.replace("comp.sun.copy(GX.sun.value); comp.render(); };","comp.sun.copy(GX.sun.value); mirror(rn, scene, cam, comp.w, comp.h); comp.render(); };",1)
s=s.replace("const setLvl = l => { lvl = l = clamp(l, 0, 3);","const setLvl = l => { lvl = l = clamp(l, 0, 3); POOL.lvl = l;",1)
k=s.index("import * as T from 'three'");s=s[:k]+"import { loadWave, mirror, POOL } from './mirror.js';\n"+s[k:]
open('g3/game.js','w').write(s)
ed('g3/land.js',[("import { makeGrove } from './grove.js';","import { makeGrove } from './grove.js';\nimport { POOL } from './mirror.js';"),
("G.add(meadow.G, sea, sky);","G.add(meadow.G, sea, sky); const pd = new T.Vector3(); POOL.sea = sea; POOL.hide = [meadow.G]; POOL.sees = c => { c.getWorldDirection(pd); const l = Math.hypot(pd.x, pd.z) || 1, a = Math.atan2(pd.z / l, pd.x / l), w = Math.atan(Math.tan(c.fov * Math.PI / 360) * c.aspect) + .1; for (const r of [4, 10, 20, 34, 55, 90, 140, 210]) for (let i = -2; i <= 2; i++) if (landY(c.position.x + Math.cos(a + i * w / 2) * r, c.position.z + Math.sin(a + i * w / 2) * r) < -.15) return true; return false; };")])
p='g3/post.js';s=open(p).read()
a="vec3 P(vec2 q){float z=lin(texture2D(tD,q*rs).r);return vec3((q*2.-1.)*tf*z,-z);}"
assert a in s
s=s.replace(a,"vec3 P(vec2 q){vec2 fp=px*.5;q=(floor(q*rs/fp)+.5)*fp;float z=lin(texture2D(tD,q).r);return vec3((q/rs*2.-1.)*tf*z,-z);}")
open(p,'w').write(s)
