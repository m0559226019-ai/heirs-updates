// The look: painted light with tinted shade, soft skin, silky hair, real-looking metal, glow and coloured ink lines.
import * as T from 'three';
import { GX, share, clock, NOISE, HAZE, SHADE, castShadow, dropShadow } from './gfx.js';
export { clock };
export const MAT = { SKIN: 0, HAIR: 1, C1: 2, C2: 3, C3: 4, TRIM: 5, LEA: 6, CORE: 7, METAL: 8, C4: 9, FACE: 10, C5: 11 };
const KIND = [1, 2, 0, 0, 0, 3, 4, 5, 3, 0, 1, 0]; // cloth 0, skin 1, hair 2, metal 3, leather 4, glow 5
// real surfaces, photographed: surf r,g direction, b hollows, a mask; hue r,g,b colour against its own mean, a roughness
// 0 grass 1 soil 2 rock 3 sand 4 snow 5 plaster 6 stone 7 wood 8 roof 9 bark 10 flags 11 zellij 12 cliff 13 brick
export const SURF = { value: null }, HUE = { value: null }, SURF_GL = `precision mediump sampler2DArray;uniform sampler2DArray surf,hue;const float LS[14]=float[14](.24,.20,.16,.16,.13,.22,.30,.34,.36,.5,.30,.25,.085,.45);vec4 HU=vec4(.5,.5,.5,.8);
#define TXL (log2(float(textureSize(surf,0).x)))
vec4 tri(vec3 p,inout vec3 n,float l,float k){p*=LS[int(l+.5)];vec3 dx=dFdx(p),dy=dFdy(p),w=n*n;float l1=dot(dx,dx),l2=dot(dy,dy),ld=TXL+.5*log2(mix(min(l1,l2),max(l1,l2),.38)+1e-9);w*=w;w*=w;w/=w.x+w.y+w.z;w=max(w-.12,0.);w/=w.x+w.y+w.z;vec4 s=vec4(0.),h=vec4(0.);vec3 b=vec3(0.);
 if(w.x>0.){vec4 t=textureLod(surf,vec3(p.z,-p.y,l),ld);h+=textureLod(hue,vec3(p.z,-p.y,l),ld)*w.x;s+=t*w.x;vec2 q=t.rg*2.-1.;b+=vec3(0.,-q.y,q.x)*w.x;}
 if(w.y>0.){vec4 t=textureLod(surf,vec3(p.xz,l),ld);h+=textureLod(hue,vec3(p.xz,l),ld)*w.y;s+=t*w.y;vec2 q=t.rg*2.-1.;b+=vec3(q.x,0.,q.y)*w.y;}
 if(w.z>0.){vec4 t=textureLod(surf,vec3(p.x,-p.y,l),ld);h+=textureLod(hue,vec3(p.x,-p.y,l),ld)*w.z;s+=t*w.z;vec2 q=t.rg*2.-1.;b+=vec3(q.x,-q.y,0.)*w.z;}
 n=normalize(n+b*k);HU=h;return s;}
`;
// light from the sun, the sky and the ground, shared by all solid things
export const LITE = `uniform vec3 sunC,skyA,gndA;
vec3 amb(vec3 n,float ao){return mix(gndA,skyA,n.y*.5+.5)*(.42+.58*ao);}
// daylight on a rough thing: broad light that follows every dent, and the shine its roughness allows
vec3 matte(vec3 b,vec3 N,vec3 V,float r,float ao,float sh){float nl=dot(N,sun),l=smoothstep(-.12,.80,nl)*sh;vec3 H=normalize(sun+V);float nh=max(dot(N,H),0.),nv=max(dot(N,V),0.),a=max(.05,r*r);a*=a;float d=nh*nh*(a-1.)+1.,D=min(a/(d*d),24.),f=pow(1.-nv,5.);vec3 c=b*(amb(N,ao)+sunC*1.06*l);c+=sunC*D*(.030+.10*f)*max(nl,0.)*sh*(1.-r*.45);c+=mix(gndA*.4,skyA,smoothstep(-.3,.5,reflect(-V,N).y))*(.03+.75*f)*(1.-r)*ao;return c;}
vec3 metal(vec3 base,vec3 N,vec3 V,float s){vec3 R=reflect(-V,N);float y=R.y;vec3 e=mix(gndA*.35,skyA*1.15,smoothstep(-.25,.55,y));e+=sunC*.55*smoothstep(.10,.20,y)*smoothstep(.62,.22,y);float d=max(dot(R,sun),0.);e+=sunC*(smoothstep(.90,.97,d)*2.6+pow(d,8.)*.5)*s;return base*e*1.25;}`;
const VERT = `
#include <common>
#include <skinning_pars_vertex>
attribute vec4 aC;attribute float aK;
varying vec3 vN,vP,vO,vM;varying vec2 vU,vR;varying vec4 vC;varying float vK,vS;
#ifdef INK
uniform float inkW;
#endif
void main(){
  vec3 objectNormal=normal;vM=normal;
  #include <skinbase_vertex>
  #include <skinnormal_vertex>
  vec3 transformed=position;
  #include <skinning_vertex>
  mat4 MM=modelMatrix;
  #ifdef USE_INSTANCING
  MM=modelMatrix*instanceMatrix;
  #endif
  vec4 worldPosition=MM*vec4(transformed,1.);vS=length(MM[0].xyz);vR=vec2(MM[0].x,MM[0].z)/vS;
  vN=normalize(mat3(MM)*objectNormal);vP=worldPosition.xyz;vU=uv;vC=aC;vK=aK;vO=position;
  vec4 mv=viewMatrix*worldPosition;
  #ifdef INK
  vec3 n=normalize(mat3(viewMatrix)*vN);float d=-mv.z;mv.xyz+=n*inkW*aC.a*1.35*clamp(d*.00115+.0011,.0014,.02);mv.z-=.002;
  #endif
  gl_Position=projectionMatrix*mv;
}`;
const INKF = `uniform vec3 pal[12];uniform float kind[12];uniform vec3 coreC,sunC,skyA;varying vec3 vN,vP,vO,vM;varying vec2 vU,vR;varying vec4 vC;varying float vK,vS;${HAZE}
void main(){int id=int(vC.g*255./8.);vec3 c=pal[id];c=c*c*.42*(sunC*.45+skyA);if(kind[id]==5.)c=coreC*.35;gl_FragColor=vec4(haze(c,vP),1.);}`;
const FRAG = `
${NOISE}${SURF_GL}${HAZE}${SHADE}${LITE}
uniform vec3 pal[12];uniform float kind[12],lay[12];uniform sampler2D map;uniform vec4 uvR;uniform float flash,glow,bright,crack,pw;uniform vec3 rimC,coreC,flashC,tint;
varying vec3 vN,vP,vO,vM;varying vec2 vU,vR;varying vec4 vC;varying float vK,vS;
void main(){
  int id=int(vC.g*255./8.);float kd=kind[id];vec3 base=pal[id]*mix(1.,vK*2.,.75);if(id==10){vec4 t=texture2D(map,uvR.xy+vU*uvR.zw);base=t.rgb;}
  vec3 N=normalize(vN);if(!gl_FrontFacing)N=-N;vec3 toC=cameraPosition-vP;float z=length(toC);if(z<2.7&&texture2D(nz,gl_FragCoord.xy/256.).a>smoothstep(1.2,2.7,z))discard;vec3 V=toC/z;float LY=lay[id],ao=vC.r,cav=1.;
  if(LY>-.5){vec3 q=normalize(vM),q0=q;vec4 s=tri(vO*vS,q,LY,mix(.9,.35,smoothstep(20.,90.,z)));vec3 e=q-q0;N=normalize(N+vec3(vR.x*e.x-vR.y*e.z,e.y,vR.y*e.x+vR.x*e.z));if(LY>4.5&&LY<5.5)base=mix(base,vec3(.42,.21,.13),s.a*.82);base*=HU.rgb*2.;cav=clamp(.16+s.b*1.68,0.,1.35);base*=min(cav,1.12);
    // rain and dust: darker toward the ground and under ledges
    float gr2=texture2D(nz,vP.xz*.11+vP.y*.17).g;base*=mix(.80,1.06,smoothstep(.0,.55,ao*.8+gr2*.35));if(kd!=3.&&kd!=5.){vec3 cw=matte(base,N,V,clamp(HU.a,.06,1.),ao*min(1.,cav+.1),shade(vP,normalize(vN))*(1.-cloudS(vP.xz)));if(pw<=0.&&crack<=0.){cw=mix(cw,flashC,flash)*bright;gl_FragColor=vec4(haze(cw,vP),1.);return;}}}
  float nl=dot(N,sun)-(1.-ao)*.45,sh=shade(vP,normalize(vN))*(1.-cloudS(vP.xz)),w=LY>-.5?.22:kd==1.?.09:.05,lit=smoothstep(.02-w,.10+w,nl)*sh;
  vec3 A=amb(N,ao);vec3 col=base*A*mix(vec3(1.),tint,.5);vec3 lc=sunC*(.62+.38*clamp(nl,0.,1.));col+=base*lc*lit;
  float te=smoothstep(.0,.10+w*.5,nl)*(1.-smoothstep(.10+w*.5,.30+w,nl));col+=base*base*sunC*vec3(.55,.16,.05)*te*sh*.55;
  vec3 H=normalize(sun+V);float nh=max(dot(N,H),0.),fr=1.-max(dot(N,V),0.);
  if(kd==3.)col=mix(col,metal(base,N,V,sh),.62);
  if(kd==4.)col+=sunC*(base*.6+.04)*smoothstep(.80,.95,nh)*.6*lit;
  if(kd==2.){float b=N.y*.8+vU.y*.5-.38+(texture2D(nz,vec2(vU.x*.9+vO.x*4.,vO.z*2.)).g-.5)*.2;col+=(base*.6+.2)*sunC*smoothstep(.0,.06,b)*smoothstep(.2,.12,b)*(.25+.75*lit)*.7;}
  if(kd!=5.){float rim=smoothstep(.58,.86,fr)*(.35+.65*smoothstep(-.4,.7,nl+.35))*smoothstep(.2,.7,ao);col+=(base*.6+.25)*rimC*(skyA*.7+sunC*.35)*rim*(LY>-.5?.16:.62);}
  else{float p=.90+.10*sin(time*2.+vO.y*3.);col=mix(coreC*.45,mix(coreC,vec3(1.),.45),smoothstep(-.3,.8,nl)*.7+.3*pow(1.-fr,2.))*(1.05+.7*pow(1.-fr,3.))*p*min(glow,3.)*.72;}
  if(crack>0.&&kd!=5.){vec3 q=vO*1.6;float a=texture2D(nz,q.xy*.9+q.z*.3).g,b=texture2D(nz,q.zy*1.1+.37).g;float n=abs(a-.5)+abs(b-.5)*.7;float c=smoothstep(.075*crack,.0,n)*smoothstep(.2,.6,texture2D(nz,q.xy*.25+.3).r+crack*.25);col=mix(col,coreC*2.4,c);}
  if(pw>0.){float e=texture2D(nz,vec2(vP.x*.35+vP.z*.35,vP.y*.28-time*.55)).g;col+=coreC*pw*(pow(fr,2.2)*1.7+smoothstep(.62,.80,e)*.55*(.3+fr));}
  col=mix(col,flashC,flash)*bright;gl_FragColor=vec4(haze(col,vP),1.);
}`;
/* people: painted atlas + light map (metal, soft shade, glow), smooth face light, facial expressions */
const VERT2 = `
#include <common>
#include <skinning_pars_vertex>
attribute vec4 aC;attribute float mi;uniform vec3 headC;uniform highp sampler2D mT;uniform float mw[7];uniform vec2 mS;
varying vec3 vN,vP,vO;varying vec2 vU;varying vec4 vC;
#ifdef INK
uniform float inkW;
#endif
void main(){
  vec3 objectNormal=normal;float kd=floor(aC.g*255./8.);
  if(kd==3.){vec3 h=position-headC;objectNormal=normalize(mix(normal,normalize(vec3(h.x*1.05,h.y*.28-.01,h.z+.035)),.86));}
  #include <skinbase_vertex>
  #include <skinnormal_vertex>
  vec3 transformed=position;
  // only the points of the face that can move look their movement up
  if(mi>.5){float n=mi-1.,x=mod(n,mS.x),y=floor(n/mS.x);for(int i=0;i<7;i++)if(mw[i]>.004)transformed+=texelFetch(mT,ivec2(int(x),int(y+float(i)*mS.y)),0).xyz*mw[i];}
  #include <skinning_vertex>
  vec4 worldPosition=modelMatrix*vec4(transformed,1.);
  vN=normalize(mat3(modelMatrix)*objectNormal);vP=worldPosition.xyz;vU=uv;vC=aC;vO=position;
  vec4 mv=viewMatrix*worldPosition;
  #ifdef INK
  vec3 n=normalize(mat3(viewMatrix)*vN);float d=-mv.z;mv.xyz+=n*inkW*aC.a*clamp(d*.00092+.0007,.0010,.016);mv.z-=.0015;
  #endif
  gl_Position=projectionMatrix*mv;
}`;
const INKF2 = `uniform sampler2D map;uniform vec3 pal[12],sunC,skyA;varying vec3 vN,vP,vO;varying vec2 vU;varying vec4 vC;${HAZE}
void main(){if(vC.a<.05)discard;float kd=floor(vC.g*255./8.);vec3 b=texture2D(map,vU).rgb;if(kd==2.)b=pal[1]*.5;vec3 c=b*mix(vec3(.26,.17,.24),vec3(.46,.24,.22),kd==1.||kd==3.?1.:0.)*(sunC*.45+skyA);gl_FragColor=vec4(haze(c,vP),1.);}`;
const FRAG2 = `
${NOISE}${HAZE}${SHADE}${LITE}
uniform vec3 pal[12];uniform sampler2D map,lmap;uniform float flash,glow,bright,crack,pw,eyeK;uniform vec4 hg,gal,dye;uniform vec3 rimC,coreC,flashC,tint,hairS;
varying vec3 vN,vP,vO;varying vec2 vU;varying vec4 vC;
void main(){
  float kd=floor(vC.g*255./8.);vec4 tx=texture2D(map,vU);if(kd==5.&&tx.a<.5)discard;
  vec3 lm=texture2D(lmap,vU).rgb,base=tx.rgb;bool hair=kd==2.,face=kd==3.,skin=kd==1.||face,eye=kd>=4.;
  if(hair){float g=tx.g*tx.g;base=mix(pal[1]*pal[1]*.55+pal[1]*.20,min(pal[1]*1.12,vec3(1.)),smoothstep(.10,.92,g))*vC.b*1.275;}
  // a player's own colour on the coloured cloth
  if(dye.a>0.&&kd==0.&&lm.r<.1){float mx=max(base.r,max(base.g,base.b)),mn=min(base.r,min(base.g,base.b));base=mix(base,dye.rgb*(mx*1.25+.03),smoothstep(.30,.55,(mx-mn)/(mx+.002))*dye.a);}
  vec3 night=vec3(0.);float gk=0.;
  if(gal.a>0.&&(hair||kd==0.&&lm.r<.1&&tx.r>tx.b*1.5&&tx.r>tx.g*2.)){vec3 q=vO*vec3(1.,.7,1.);float n=texture2D(nz,q.xy*1.05+q.z*.4+time*.006).r,m2=texture2D(nz,q.zy*1.7+.4-time*.004).g;night=mix(vec3(.010,.012,.055),gal.rgb*.50,smoothstep(.36,.72,n));night=mix(night,coreC*.62,smoothstep(.52,.80,m2)*.62);vec3 c3=vO*(hair?78.:52.),id=floor(c3);float h=fract(sin(dot(id,vec3(12.98,78.23,37.71)))*43758.55);night+=vec3(1.,.96,.88)*smoothstep(.34,.02,length(fract(c3)-.5))*step(.950,h)*(.55+.45*sin(time*3.+h*220.))*2.6;gk=gal.a;}
  vec3 N=normalize(vN);if(!gl_FrontFacing)N=-N;vec3 V=normalize(cameraPosition-vP),L=sun;float sh=shade(vP,N)*(1.-cloudS(vP.xz));
  if(face){L=normalize(vec3(sun.x,sun.y*.35,sun.z));sh=mix(1.,sh,.45);}
  float ao=vC.r,nl=dot(N,L)*.5+.5;nl-=(1.-ao)*.30+(1.-lm.g)*.50;float w=skin?.050:.036,lit=smoothstep(.47-w,.47+w,nl)*sh,soft=smoothstep(.12,.46,nl);
  vec3 st=skin?vec3(.98,.70,.66):hair?vec3(.74,.72,.92):vec3(.72,.68,.90);float gy=dot(base,vec3(.3,.59,.11));vec3 sat=mix(vec3(gy),base,1.18);
  vec3 A=amb(N,ao*.6+.4)*(skin?1.12:1.0);vec3 dk=sat*st*tint*(A*1.10+sunC*.10)*mix(.78,1.04,soft),lt=base*(sunC*.96+A*.62);vec3 col=mix(dk,lt,lit);col*=mix(1.,lm.g,.35);
  if(skin)col+=base*vec3(.42,.09,.04)*sunC*(smoothstep(.36,.47,nl)-smoothstep(.47,.62,nl))*sh*.55;
  vec3 H=normalize(sun+V);float nh=max(dot(N,H),0.),fr=1.-max(dot(N,V),0.);vec3 Nv=normalize((viewMatrix*vec4(N,0.)).xyz);
  if(hair){float j=(texture2D(nz,vec2(vU.x*3.6,vU.y*.055)).g-.5)*.34+(texture2D(nz,vec2(vU.x*1.1,.2)).r-.5)*.16;float b=Nv.y*.95-.47+j,r=smoothstep(.0,.05,b)*smoothstep(.20,.11,b),r2=smoothstep(.0,.05,b+.24)*smoothstep(.15,.08,b+.24);float st2=.55+.45*smoothstep(.35,.65,texture2D(nz,vec2(vU.x*9.,vU.y*.11)).g);col+=hairS*(sunC*.60+skyA*.40)*(r*(.25+.75*lit)*.42*st2+r2*.10*st2);col+=(hairS*.5+.03)*skyA*pow(fr,2.5)*.45;}
  if(gk>0.)col=mix(col,night*(.80+.35*lit)+col*.10,gk);
  if(lm.r>.02)col=mix(col,metal(base,N,V,sh)+base*A*.25,min(1.,lm.r*1.05));
  else if(kd==0.){float wv=texture2D(nz,vec2(vO.x+vO.z,vO.y*.7)*6.5).g*.6+texture2D(nz,vec2(vO.x-vO.z,vO.y)*17.).r*.4;col*=.86+.28*wv;col+=base*sunC*smoothstep(.84,.98,nh)*.12*lit;col+=(base*.45+.020)*sunC*pow(nh,14.)*.55*lit*(.5+wv);col+=(base*.6+.040)*skyA*pow(fr,2.6)*.62;}
  if(eye){col=base*(sunC*.55+skyA*.62)*(kd==5.?.95:1.08);if(kd==4.){col+=base*lm.b*glow*.4;float l=dot(base,vec3(.35,.5,.15));col=mix(col,mix(coreC*(.18+l*2.1),vec3(1.4),smoothstep(.62,.95,l)),eyeK);}}
  if(!eye){float sd=smoothstep(-.35,.65,dot(N,sun)+.30),rim=smoothstep(.56,.72,fr*(.52+.48*sd))*smoothstep(.25,.7,ao);col+=(base*.55+.22)*rimC*(sunC*.55+skyA*.75)*rim*(skin?.34:hair?.62:.56);}
  col+=mix(coreC,tx.rgb,.35)*lm.b*(face||eye?.45:1.)*(.84+.16*sin(time*3.+vO.y*18.))*glow*1.05;
  if(hair&&hg.a>0.){float y=clamp((vU.y-.502)*4.05,0.,1.),t=smoothstep(.38,1.,y);col+=hg.rgb*hg.a*t*t*(.74+.26*sin(time*4.5-y*8.+vO.x*24.))+hg.rgb*hg.a*pow(fr,3.)*.35;}
  if(crack>0.&&!eye){vec3 q=vO*1.9;float a=texture2D(nz,q.xy*.95+q.z*.3).g,b=texture2D(nz,q.zy*1.15+.37).g,n=abs(a-.5)+abs(b-.5)*.7,c=smoothstep(.060*crack,.0,n)*smoothstep(.35,.7,texture2D(nz,q.xy*.25+.3).r+crack*.18)*(face?.0:hair?.15:1.);col=mix(col,coreC*2.4,c);}
  if(pw>0.&&!eye){float e=texture2D(nz,vec2(vP.x*.5+vP.z*.5,vP.y*.45-time*.8)).g;col+=coreC*pw*(pow(fr,2.4)*(face?.5:1.5)+smoothstep(.62,.82,e)*(face?.05:.42)*(.25+fr));}
  col=mix(col,flashC,flash)*bright;gl_FragColor=vec4(haze(col,vP),1.);
}`;
const own = o => ({ inkW: { value: 1 }, flash: { value: 0 }, glow: { value: 1.6 }, bright: { value: 1 }, crack: { value: 0 }, pw: { value: 0 }, eyeK: { value: 0 }, hg: { value: new T.Vector4(1, 1, 1, 0) }, gal: { value: new T.Vector4(.3, .2, 1, 0) }, dye: { value: new T.Vector4(1, 1, 1, 0) }, rimC: { value: new T.Color('#fff4e4') }, coreC: { value: new T.Color(o.core || '#4fead6') }, flashC: { value: new T.Color('#fff') }, tint: { value: new T.Color('#fff') } }), pals = l => ({ value: Array.from({ length: 12 }, (_, i) => new T.Color(l[i] || '#888')) });
const inked = (m, U, vs, fs) => { m.userData.ink = new T.ShaderMaterial({ defines: { INK: 1 }, uniforms: U, vertexShader: vs, fragmentShader: fs, side: T.BackSide }); return m; };
export const makeToon2 = (l, map, lmap, o = {}) => { const U = share({ pal: pals(l.pal), headC: { value: new T.Vector3(...(o.head || [0, 1.55, 0])) }, mT: { value: o.mT || null }, mS: { value: o.mS || new T.Vector2(1, 1) }, mw: { value: new Float32Array(7) }, hairS: { value: new T.Color(o.sheen || l.sheen || '#ffffff').multiplyScalar(.62) }, map: { value: map }, lmap: { value: lmap }, ...own({ core: o.core || l.core }) }); const m = inked(new T.ShaderMaterial({ uniforms: U, vertexShader: VERT2, fragmentShader: FRAG2 }), U, VERT2, INKF2); m.userData.v2 = true; return m; };
const NOLAY = Array(12).fill(-1);
export const makeToon = (pal, map, o = {}) => { const U = share({ pal: pals(pal), kind: { value: o.kind || KIND }, lay: { value: o.lay || NOLAY }, uvR: { value: new T.Vector4(0, .5, .5, .5) }, map: { value: map || null }, surf: SURF, hue: HUE, ...own(o) }); return inked(new T.ShaderMaterial({ uniforms: U, vertexShader: VERT, fragmentShader: FRAG }), U, VERT, INKF); };

/* packed model files -> geometry, bones, chains. One list of triangles holds three levels of detail */
export const lodded = m => { m.onBeforeRender = pickLod; return m; };
function pickLod(r, s, c, g) { const l = g.userData.L; if (l) { const q = l[Math.min(l.length - 1, this.lv | 0)]; g.drawRange.start = q[0]; g.drawRange.count = q[1]; } }
const levels = (g, m, A) => { const C = m.big ? Uint32Array : Uint16Array, l = ['i', 'i1', 'i2'].filter(k => m.at[k]).map(k => A(k, C)), n = l.reduce((s, a) => s + a.length, 0), all = new C(n), L = []; let p = 0; for (const a of l) { all.set(a, p); L.push([p, a.length]); p += a.length; } g.setIndex(new T.BufferAttribute(all, 1)); g.userData.L = L; g.setDrawRange(L[0][0], L[0][1]); g.boundingSphere = new T.Sphere(new T.Vector3((m.lo[0] + m.hi[0]) / 2, (m.lo[1] + m.hi[1]) / 2, (m.lo[2] + m.hi[2]) / 2), Math.hypot(m.hi[0] - m.lo[0], m.hi[1] - m.lo[1], m.hi[2] - m.lo[2]) / 2 + (m.bones.length > 1 ? .9 : .05)); return g; };
const normals = (g, n8, v) => { const N = new Int8Array(v * 4); for (let i = 0; i < v; i++) { N[i * 4] = n8[i * 3]; N[i * 4 + 1] = n8[i * 3 + 1]; N[i * 4 + 2] = n8[i * 3 + 2]; } g.setAttribute('normal', new T.InterleavedBufferAttribute(new T.InterleavedBuffer(N, 4), 3, 0, true)); };
const points = (m, q) => { const P = new Float32Array(q.length); for (let i = 0; i < q.length; i++) { const a = i % 3; P[i] = m.lo[a] + q[i] / 65535 * (m.hi[a] - m.lo[a]); } return P; };
export const unpack2 = (m, buf) => {
  const A = (k, C) => new C(buf, m.at[k][0], m.at[k][1]), g = new T.BufferGeometry(); g.setAttribute('position', new T.BufferAttribute(points(m, A('p', Uint16Array)), 3)); normals(g, A('n', Int8Array), m.v); g.setAttribute('uv', new T.BufferAttribute(A('u', Uint16Array), 2, true)); g.setAttribute('aC', new T.BufferAttribute(A('c', Uint8Array), 4, true)); g.setAttribute('skinIndex', new T.BufferAttribute(A('j', Uint8Array), 4)); g.setAttribute('skinWeight', new T.BufferAttribute(A('w', Uint8Array), 4, true));
  m.mn = Object.keys(m.morph); const D = m.mn.map(k => A('m_' + k, Int8Array)), mi = new Uint16Array(m.v); let n = 0; for (let i = 0; i < m.v; i++) if (D.some(d => d[i * 3] || d[i * 3 + 1] || d[i * 3 + 2])) mi[i] = ++n; g.setAttribute('mi', new T.BufferAttribute(mi, 1));
  { const w = 512, h = Math.max(1, Math.ceil(n / w)), u = new Uint16Array(w * h * 7 * 4), hf = T.DataUtils.toHalfFloat; D.forEach((d, k) => { const f = m.morph[m.mn[k]] / 127; for (let i = 0; i < m.v; i++) if (mi[i]) { const o = (mi[i] - 1 + k * h * w) * 4; u[o] = hf(d[i * 3] * f); u[o + 1] = hf(d[i * 3 + 1] * f); u[o + 2] = hf(d[i * 3 + 2] * f); } }); const t = new T.DataTexture(u, w, h * 7, T.RGBAFormat, T.HalfFloatType); t.minFilter = t.magFilter = T.NearestFilter; t.needsUpdate = true; m.mT = t; m.mS = new T.Vector2(w, h); } return levels(g, m, A);
};
export const unpack = (m, buf) => {
  const A = (k, C) => new C(buf, m.at[k][0], m.at[k][1]), g = new T.BufferGeometry(); g.setAttribute('position', new T.BufferAttribute(points(m, A('p', Uint16Array)), 3)); const n8 = A('n', Int8Array); normals(g, n8, n8.length / 3);
  g.setAttribute('uv', new T.BufferAttribute(A('u', Uint16Array), 2, true)); g.setAttribute('aC', new T.BufferAttribute(A('c', Uint8Array), 4, true)); const k = A('k', Uint8Array), K = new Float32Array(k.length); for (let i = 0; i < k.length; i++) K[i] = k[i] / 255; g.setAttribute('aK', new T.BufferAttribute(K, 1)); if (m.bones.length > 1) { g.setAttribute('skinIndex', new T.BufferAttribute(A('j', Uint8Array), 4)); g.setAttribute('skinWeight', new T.BufferAttribute(A('w', Uint8Array), 4, true)); } return levels(g, m, A);
};
export const makeRig = (m, geo, mat) => {
  const bones = m.bones.map(b => { const o = new T.Bone(); o.name = b[0]; return o; }), root = new T.Group(), by = {}; m.bones.forEach((b, i) => { by[b[0]] = bones[i]; const p = b[1] < 0 ? null : m.bones[b[1]]; bones[i].position.set(b[2] - (p ? p[2] : 0), b[3] - (p ? p[3] : 0), b[4] - (p ? p[4] : 0)); (p ? bones[b[1]] : root).add(bones[i]); }); root.updateMatrixWorld(true);
  const sk = new T.Skeleton(bones), mk = x => { const s = lodded(new T.SkinnedMesh(geo, x)); s.frustumCulled = false; s.bind(sk, new T.Matrix4()); root.add(s); return s; }, body = mk(mat), ink = mk(mat.userData.ink), shd = lodded(castShadow(body, true)); shd.lv = 2;
  const chains = Object.entries(m.chains).map(([n, c]) => { const l = []; for (let i = 0; i < c; i++) { const b = by[n + i], q = m.bones.findIndex(x => x[0] === n + i), nx = i + 1 < c ? m.bones.find(x => x[0] === n + (i + 1)).slice(2) : m.ends[n]; l.push({ b, tip: new T.Vector3(nx[0] - m.bones[q][2], nx[1] - m.bones[q][3], nx[2] - m.bones[q][4]), w: new T.Vector3(), pw: new T.Vector3(), first: true }); } return { n, l }; });
  return { root, by, body, ink, shd, mat, chains, sk, mn: m.mn || [], free() { dropShadow(body); sk.dispose(); }, level(k, inky) { body.lv = ink.lv = k; ink.visible = inky; } };
};

/* plain painted things built from coloured parts: landmarks, trunks, posts */
export const makePlain = (layer = 6, o = {}) => new T.ShaderMaterial({ defines: { ...(o.wind ? { WIND: 1 } : {}), ...(o.own ? { OWN: 1 } : {}), ...(o.cap ? { CAP: 1 } : {}) }, uniforms: share({ surf: SURF, hue: HUE, ly: { value: layer }, sc: { value: o.sc || .9 }, ti: { value: new T.Color(o.tint || '#fff') }, cap: { value: new T.Vector4(...(o.cap ? [...new T.Color(o.cap).toArray(), o.capK ?? .8] : [0, 0, 0, 0])) }, gl: { value: o.glow || 0 } }),
  vertexShader: `attribute vec3 color;varying vec3 vN,vP,vC,vO,vM;uniform float time;void main(){vec3 p=position;vec3 n=normal;
  #ifdef USE_INSTANCING
  mat4 M=modelMatrix*instanceMatrix;
  #else
  mat4 M=modelMatrix;
  #endif
  vC=color;
  #ifdef OWN
  vO=p*vec3(1.2,.8,1.2);vM=n;
  #endif
  #ifdef WIND
  float sk=max(0.,p.y-1.)*.028;p.x+=sin(time*1.3+M[3].x*.3+p.y*.4)*sk;p.z+=cos(time*1.1+M[3].z*.3)*sk*.7;
  #endif
  vec4 q=M*vec4(p,1.);vP=q.xyz;vN=normalize(mat3(M)*n);
  #ifndef OWN
  vO=q.xyz;vM=vN;
  #endif
  gl_Position=projectionMatrix*viewMatrix*q;}`,
  fragmentShader: `${NOISE}${SURF_GL}${HAZE}${SHADE}${LITE}uniform vec3 ti;uniform vec4 cap;uniform float ly,sc,gl;varying vec3 vN,vP,vC,vO,vM;void main(){vec3 N0=normalize(vN),N=N0;vec3 tc=cameraPosition-vP;float z=length(tc);vec3 q=normalize(vM),q0=q;vec4 s=tri(vO*sc,q,ly,mix(1.,.4,smoothstep(20.,110.,z)));N=normalize(N0+q-q0);vec3 b=vC*ti*HU.rgb*2.;
  #ifdef CAP
  float cp=smoothstep(.50,.82,N0.y+(s.b-.5)*.9+(texture2D(nz,vP.xz*.21).g-.5)*.5)*cap.a;b=mix(b,cap.rgb*(.75+.5*texture2D(nz,vP.xz*.6).r),cp);
  #endif
  b*=min(1.12,.16+s.b*1.68);vec3 c=matte(b,N,tc/z,clamp(HU.a,.06,1.),min(1.,s.b*1.8+.1),shade(vP,N0)*(1.-cloudS(vP.xz)));c+=vC*gl;gl_FragColor=vec4(haze(c,vP),1.);}` });
