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
  vertexShader: `attribute vec3 color;attribute vec4 rk,w1;attribute float ao;varying vec3 wp,vN,vCo,vR;varying vec4 vW;varying float vA,vP,vG;void main(){vG=1.-max(w1.x,max(w1.y,w1.z));vec4 q=modelMatrix*vec4(position,1.);wp=q.xyz;vN=normal;vCo=pow(color,vec3(2.2));vR=pow(rk.rgb,vec3(2.2));vP=rk.a;vW=w1;vA=ao;gl_Position=projectionMatrix*viewMatrix*q;}`,
  fragmentShader: `${NOISE}${SURF_GL}${HAZE}${SHADE}${LITE}uniform float gq;uniform vec3 dirt,slab,ctr;varying vec3 wp,vN,vCo,vR;varying vec4 vW;varying float vA,vP,vG;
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
    if(e<.99){if(g>.01){vec4 s=pick2(surf,p,0.,.205,ld,k2);vec3 h=pick2(hue,p,0.,.205,ld,k2).rgb*2.;b=mix(b,b*h*mix(vec3(.80,.94,.94),vec3(1.20,1.06,.74),n2.g*.6+n1.g*.4),g);{float gg=g*smoothstep(.02,.10,vCo.g-max(vCo.r*.72,vCo.b));b*=mix(vec3(1.),mix(vec3(.40,.54,.46),vec3(1.16,1.20,.90),smoothstep(12.,85.,z)),gg*vG);}t+=vec4((s.rg-.5)*1.1,s.b,0.)*g;}if(sa>.01){vec4 s=pick2(surf,p,3.,.15,ld,k2),h=pick2(hue,p,3.,.15,ld,k2);b*=mix(vec3(1.),h.rgb*2.,sa);ru=mix(ru,h.a,sa);t+=vec4((s.rg-.5)*1.35,s.b*.9+.05,0.)*sa;}if(sn>.01){vec4 s=LY(4.,.13),h=LH(4.,.13);b*=mix(vec3(1.),h.rgb*2.,sn);ru=mix(ru,h.a,sn);t+=vec4((s.rg-.5)*1.3,s.b*.9+.06,0.)*sn;}}
    if(e>.004){b=mix(b,dc,e);ru=mix(ru,r1,e);t=mix(t,vec4(.5+(s1.rg-.5)*1.35,s1.b,0.),e);}
    float far=1.-near;if(far>.02){vec4 n3=texture2D(nz,p*.031+n1.g*.2);vec2 d3=(vec2(n3.g,n3.b)-.5)*1.5+(vec2(n1.g,n1.b)-.5)*1.1;N0=normalize(N0+vec3(d3.x,0.,d3.y)*far*(.30+.35*(1.-N0.y))*(1.-.5*sn));b*=1.+far*((n3.r-.5)*.85+(n1.b-.5)*.45);}float rk=smoothstep(.86,.70,N0.y+(n2.r-.5)*.16);N=normalize(N0+vec3(t.x-.5,0.,t.y-.5)*2.*(.35+.65*near));float pa=t.z;if(rk>.01){vec3 q=N0;vec4 s=tri(wp,q,12.,mix(1.15,.55,1.-near));vec4 hq=HU;if(near*gq>.02){vec3 q2=q;vec4 s2=tri(wp,q2,2.,.9*near);q=q2;s.b=mix(s.b,(s.b+s2.b)*.5,near);hq=mix(hq,vec4(hq.rgb*HU.rgb*2.,HU.a),near);}vec3 rc=vR*hq.rgb*2.*(.78+.46*n1.r);{vec4 n4=texture2D(nz,vec2(wp.x+wp.z,wp.y*2.6)*.0045+n1.g*.05);rc*=mix(vec3(.66,.70,.82),vec3(1.24,1.16,1.02),smoothstep(.30,.70,n4.r*.65+n1.b*.35));rc*=1.-.20*(1.-near*.5)*(1.-.75*sn)*smoothstep(.1,.9,sin(wp.y*(.16+.10*n1.r)+n4.g*11.+n1.r*7.));}ru=mix(ru,hq.a,rk);rc=mix(rc,vCo*1.05,smoothstep(.66,.84,N0.y+(s.b-.5)*.6)*.55);b=mix(b,rc,rk);N=normalize(mix(N,q,rk));pa=mix(pa,s.b,rk);}
    b*=mix(1.,min(1.12,.50+pa*1.0),(.55-.15*rk)*(1.-near)+near*.9);float sh=shade(wp,N0)*(1.-cloudS(p));vec3 col=matte(b,N,VD,clamp(ru,.1,1.),vA*min(1.,.55+pa*.9),sh*mix(.70,1.,vA));
    if(sn>.2){float sp=smoothstep(.90,1.,texture2D(nz,p*.9).a)*near;col+=sunC*sp*sh*sn*.7*pow(max(dot(reflect(-tc/z,N),sun),0.),3.);}
    gl_FragColor=vec4(haze(col,wp),1.);}` });

const UVF = `uniform sampler2D hT,cT;uniform vec4 map;vec2 gu(vec2 p){return (p+map.x)*map.y+map.z;}`;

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
