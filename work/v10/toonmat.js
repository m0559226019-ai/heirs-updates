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
vec3 amb(vec3 n,float ao){return mix(gndA,skyA,n.y*.5+.5)*(.56+.44*ao);}
// daylight on a rough thing: broad light that follows every dent, and the shine its roughness allows
vec3 matte(vec3 b,vec3 N,vec3 V,float r,float ao,float sh){float nl=dot(N,sun),l=smoothstep(-.14,.62,nl)*sh;vec3 H=normalize(sun+V);float nh=max(dot(N,H),0.),nv=max(dot(N,V),0.),a=max(.05,r*r);a*=a;float d=nh*nh*(a-1.)+1.,D=min(a/(d*d),24.),f=pow(1.-nv,5.);vec3 c=b*(amb(N,ao)+sunC*1.06*l);c+=sunC*D*(.016+.07*f)*max(nl,0.)*sh*(1.-r*.45);c+=mix(gndA*.4,skyA,smoothstep(-.3,.5,reflect(-V,N).y))*(.02+.55*f)*(1.-r)*ao;return c;}
vec3 metal(vec3 base,vec3 N,vec3 V,float s){vec3 R=reflect(-V,N);float y=R.y;vec3 e=mix(gndA*.35,skyA*1.15,smoothstep(-.25,.55,y));e+=sunC*.55*smoothstep(.10,.20,y)*smoothstep(.62,.22,y);float d=max(dot(R,sun),0.);e+=sunC*(smoothstep(.90,.97,d)*2.6+pow(d,8.)*.5)*s;return base*e*1.25;}`;
// what a legend is covered with: 1 scales of gold, 2 a warhorse's scaled hide, 3 storm feathers, 4 a lion's coat
export const HIDE = `
float scaleH(vec2 u){float r=floor(u.y);vec2 f=vec2(fract(u.x+.5*mod(r,2.))-.5,fract(u.y));float a=length(vec2(f.x*1.7,(f.y-.62)*(f.y>.62?2.1:1.25)));return smoothstep(1.02,.35,a)*(.55+.45*f.y);}
float hideH(vec3 o,vec3 m,float k,int id){vec3 a=abs(m);vec2 u=a.x>a.y&&a.x>a.z?o.zy:a.y>a.z?o.xz:o.xy;if(k<1.5)return scaleH(u*vec2(9.,11.));if(k<2.5)return scaleH(u*vec2(7.5,9.));if(k<3.5)return .5+.5*sin((u.x+u.y*.35)*46.+texture2D(nz,u*.5).g*4.);return texture2D(nz,vec2(o.x*1.9+o.z*1.6,o.y*.28)).g*.62+texture2D(nz,vec2(o.z*3.1-o.x*2.7,o.y*.55+.3)).r*.5;}
vec3 bumpN(vec3 N,vec3 p,float h){vec3 x=dFdx(p),y=dFdy(p),r1=cross(y,N),r2=cross(N,x);float d=dot(x,r1);vec3 g=sign(d)*(dFdx(h)*r1+dFdy(h)*r2);return normalize(abs(d)*N-g);}`;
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
uniform vec3 pal[12];uniform float kind[12],lay[12];uniform sampler2D map;uniform vec4 uvR;uniform float flash,glow,bright,crack,pw,hide;uniform vec3 rimC,coreC,flashC,tint;
varying vec3 vN,vP,vO,vM;varying vec2 vU,vR;varying vec4 vC;varying float vK,vS;
${HIDE}
void main(){
  int id=int(vC.g*255./8.);float kd=kind[id];vec3 base=pal[id]*mix(1.,vK*2.,.75);if(id==10){vec4 t=texture2D(map,uvR.xy+vU*uvR.zw);base=t.rgb;}
  vec3 N=normalize(vN);if(!gl_FrontFacing)N=-N;vec3 toC=cameraPosition-vP;float z=length(toC);if(z<2.7&&texture2D(nz,gl_FragCoord.xy/256.).a>smoothstep(1.2,2.7,z))discard;vec3 V=toC/z;float LY=lay[id],ao=vC.r,cav=1.;
  if(LY>-.5){vec3 q=normalize(vM),q0=q;vec4 s=tri(vO*vS,q,LY,mix(.62,.20,smoothstep(14.,70.,z)));vec3 e=q-q0;N=normalize(N+vec3(vR.x*e.x-vR.y*e.z,e.y,vR.y*e.x+vR.x*e.z));if(LY>4.5&&LY<5.5)base=mix(base,vec3(.42,.21,.13),s.a*.82);base*=HU.rgb*2.;cav=clamp(.44+s.b*1.12,0.,1.30);base*=min(cav,1.10);
    // rain and dust: darker toward the ground and under ledges
    float gr2=texture2D(nz,vP.xz*.11+vP.y*.17).g;base*=mix(.80,1.06,smoothstep(.0,.55,ao*.8+gr2*.35));if(kd!=3.&&kd!=5.){vec3 cw=matte(base,N,V,clamp(HU.a,.06,1.),ao*min(1.,cav+.1),shade(vP,normalize(vN))*(1.-cloudS(vP.xz)));if(pw<=0.&&crack<=0.){cw=mix(cw,flashC,flash)*bright;gl_FragColor=vec4(haze(cw,vP),1.);return;}}}
  float hm=0.;if(hide>.5&&kd!=5.&&kd!=4.){float h=hideH(vO,vM,hide,id);N=bumpN(N,vP,h*(hide<1.5?.050:hide<2.5?.055:.030)*vS*.33);hm=1.;if(hide<2.5){if(id!=5){base*=mix(.42,1.30,h);base=mix(base,base*vec3(1.25,.95,.7),h*.4);}}else if(hide<3.5){float fr0=1.-abs(dot(N,V));base*=.62+.66*h;base=mix(base,base.gbr*vec3(1.1,.9,1.5)+vec3(.05,.10,.22),smoothstep(.25,.9,fr0)*.65);}else if(id!=5)base*=.50+.85*h;}
  float nl=dot(N,sun)-(1.-ao)*.45,sh=shade(vP,normalize(vN))*(1.-cloudS(vP.xz)),w=LY>-.5?.22:kd==1.?.09:.05,lit=smoothstep(.02-w,.10+w,nl)*sh;
  vec3 A=amb(N,ao);vec3 col=base*A*mix(vec3(1.),tint,.5);vec3 lc=sunC*(.62+.38*clamp(nl,0.,1.));col+=base*lc*lit;
  float te=smoothstep(.0,.10+w*.5,nl)*(1.-smoothstep(.10+w*.5,.30+w,nl));col+=base*base*sunC*vec3(.55,.16,.05)*te*sh*.55;
  vec3 H=normalize(sun+V);float nh=max(dot(N,H),0.),fr=1.-max(dot(N,V),0.);
  if(kd==3.)col=mix(col,metal(base,N,V,sh),.62);
  if(hm>0.){if(hide<1.5)col=mix(col,metal(base*1.15,N,V,sh),id==3?.25:.60);else if(hide<2.5){col=mix(col,metal(base,N,V,sh),.22);col+=sunC*vec3(1.,.55,.40)*pow(nh,34.)*.45*sh+skyA*pow(fr,3.)*.22;}else if(hide<3.5){col+=mix(vec3(.3,.5,1.),vec3(1.,.5,.9),N.y*.5+.5)*(sunC*pow(nh,20.)*.35*sh+skyA*pow(fr,2.5)*.30);vec2 q=vO.xz*1.3+vO.y*.6;float e=abs(texture2D(nz,q+time*.03).g-.5)+abs(texture2D(nz,q*1.7-time*.05).r-.5)*.6;col+=coreC*2.2*smoothstep(.045,.0,e)*step(.55,texture2D(nz,vec2(time*.21,q.x*.05)).g);}else col+=skyA*pow(fr,3.)*.25*base;}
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
varying vec3 vN,vP,vO,vFw,vRt;varying vec2 vU;varying vec4 vC;
#ifdef INK
uniform float inkW;
#endif
void main(){
  vec3 objectNormal=normal;float kd=floor(aC.g*255./8.);vFw=vec3(0.,0.,1.);vRt=vec3(1.,0.,0.);
  if(kd==3.){vec3 h=position-headC;objectNormal=normalize(mix(normal,normalize(vec3(h.x*1.05,h.y*.28-.01,h.z+.035)),.86));}
  #include <skinbase_vertex>
  #include <skinnormal_vertex>
  #ifdef USE_SKINNING
  vFw=(skinMatrix*vec4(vFw,0.)).xyz;vRt=(skinMatrix*vec4(vRt,0.)).xyz;
  #endif
  vFw=mat3(modelMatrix)*vFw;vRt=mat3(modelMatrix)*vRt;
  vec3 transformed=position;
  // only the points of the face that can move look their movement up
  if(mi>.5){float n=mi-1.,x=mod(n,mS.x),y=floor(n/mS.x);for(int i=0;i<7;i++)if(mw[i]>.004)transformed+=texelFetch(mT,ivec2(int(x),int(y+float(i)*mS.y)),0).xyz*mw[i];}
  #include <skinning_vertex>
  vec4 worldPosition=modelMatrix*vec4(transformed,1.);
  vN=normalize(mat3(modelMatrix)*objectNormal);vP=worldPosition.xyz;vU=uv;vC=aC;vO=position;
  vec4 mv=viewMatrix*worldPosition;
  #ifdef INK
  vec3 n=normalize(mat3(viewMatrix)*vN);float d=-mv.z;mv.xyz+=n*inkW*aC.a*clamp(d*.00070+.00045,.0007,.012);mv.z-=.0015;
  #endif
  gl_Position=projectionMatrix*mv;
}`;
const INKF2 = `uniform sampler2D map;uniform vec3 pal[12],sunC,skyA;varying vec3 vN,vP,vO;varying vec2 vU;varying vec4 vC;${HAZE}
void main(){if(vC.a<.05)discard;float kd=floor(vC.g*255./8.);vec3 b=texture2D(map,vU).rgb;if(kd==2.)b=pal[1]*.5;vec3 c=b*mix(vec3(.26,.17,.24),vec3(.46,.24,.22),kd==1.||kd==3.?1.:0.)*(sunC*.45+skyA);gl_FragColor=vec4(haze(c,vP),1.);}`;
const FRAG2 = `
${NOISE}${HAZE}${SHADE}${LITE}
uniform vec3 pal[12];uniform sampler2D map,lmap;uniform float flash,glow,bright,crack,pw,eyeK;uniform vec4 hg,gal,dye,gild,kir;uniform vec3 rimC,coreC,flashC,tint,hairS,kA,kB,tipC;uniform float v9;
varying vec3 vN,vP,vO,vFw,vRt;varying vec2 vU;varying vec4 vC;
${HIDE}
void main(){
  float kd=floor(vC.g*255./8.);vec4 tx=texture2D(map,vU);if(kd==5.&&tx.a<.5)discard;
  vec3 lm=texture2D(lmap,vU).rgb,base=tx.rgb;bool hair=kd==2.,face=kd==3.,skin=kd==1.||face,eye=kd>=4.;
  if(hair&&v9>.5){vec3 hc=pal[1];float t=tx.r;base=hc*mix(vec3(.50,.46,.62),vec3(1.18),smoothstep(.18,.92,t));base=mix(base,tipC*(.55+.75*t),tx.b*.55);base*=mix(1.,vC.b*1.275,.6);}
  else if(hair){float g=tx.g*tx.g;base=mix(pal[1]*pal[1]*.55+pal[1]*.20,min(pal[1]*1.12,vec3(1.)),smoothstep(.10,.92,g))*vC.b*1.275;}
  // a player's own colour on the coloured cloth
  if(dye.a>0.&&kd==0.&&lm.r<.1){float mx=max(base.r,max(base.g,base.b)),mn=min(base.r,min(base.g,base.b));base=mix(base,dye.rgb*(mx*1.25+.03),smoothstep(.30,.55,(mx-mn)/(mx+.002))*dye.a);}
  vec3 night=vec3(0.);float gk=0.;
  if(gal.a>0.&&(hair||kd==0.&&lm.r<.1&&tx.r>tx.b*1.5&&tx.r>tx.g*2.)){vec3 q=vO*vec3(1.,.7,1.);float n=texture2D(nz,q.xy*1.05+q.z*.4+time*.006).r,m2=texture2D(nz,q.zy*1.7+.4-time*.004).g;night=mix(vec3(.010,.012,.055),gal.rgb*.50,smoothstep(.36,.72,n));night=mix(night,coreC*.62,smoothstep(.52,.80,m2)*.62);vec3 c3=vO*(hair?78.:52.),id=floor(c3);float h=fract(sin(dot(id,vec3(12.98,78.23,37.71)))*43758.55);night+=vec3(1.,.96,.88)*smoothstep(.34,.02,length(fract(c3)-.5))*step(.950,h)*(.55+.45*sin(time*3.+h*220.))*2.6;gk=gal.a;}
  vec3 N=normalize(vN);if(!gl_FrontFacing)N=-N;vec3 V=normalize(cameraPosition-vP),L=sun;float sh=shade(vP,N)*(1.-cloudS(vP.xz));
  float fs=-1.;if(face){L=normalize(vec3(sun.x,sun.y*.35,sun.z));sh=mix(1.,sh,.45);if(v9>.5){vec2 q=normalize(vec2(dot(sun.xz,normalize(vRt.xz)),dot(sun.xz,normalize(vFw.xz)))+1e-5);float a=acos(clamp(q.y,-1.,1.))/3.1416,th=texture2D(lmap,vec2(q.x>0.?vU.x:.25-vU.x,vU.y)).g;fs=1.-smoothstep(th-.030,th+.030,a);fs=mix(fs,1.,smoothstep(.10,.0,a));}}
  // near the eye every garment shows its threads, its embroidery stands out, and skin has its grain
  float zd=length(cameraPosition-vP),nr=smoothstep(8.,2.6,zd),wv0=0.;
  if(nr>.01&&!eye&&!hair&&!face){float hb=0.;if(kd==0.){float lu=dot(tx.rgb,vec3(.3,.6,.1));vec2 q=vec2(vO.x+vO.z,vO.y+vO.x*.35)*430.;vec2 fq=fwidth(q);float ff=1.-smoothstep(.7,2.2,max(fq.x,fq.y));wv0=(sin(q.x)*sin(q.y)*.5+.5)*ff*(1.-lm.r)*(1.-v9*.75);hb=lu*.0016+lm.r*.0024+wv0*.00042+(texture2D(nz,vec2(vO.x+vO.z,vO.y)*7.).r-.5)*.0030*(lm.r>.1?.35:1.)*(1.-v9*.7);}else hb=(texture2D(nz,vO.xy*26.+vO.z*9.).r-.5)*.00045;N=bumpN(N,vP,hb*nr);}
  float ao=vC.r,nl=dot(N,L)*.5+.5;nl-=(1.-ao)*.34+(face&&v9>.5?0.:(1.-lm.g)*.50);float w=skin?.085:.060,lit=mix(smoothstep(.47-w,.47+w,nl),smoothstep(.30,.80,nl),skin?.45:.60)*sh,soft=smoothstep(.08,.50,nl);if(fs>=0.){lit=fs*sh;soft=max(soft,.55);nl=mix(.40,.80,fs);}
  vec3 st=skin?vec3(.98,.70,.66):hair?vec3(.74,.72,.92):vec3(.72,.68,.90);float gy=dot(base,vec3(.3,.59,.11));vec3 sat=mix(vec3(gy),base,1.18);
  vec3 A=amb(N,ao*.6+.4)*(skin?1.12:1.0);vec3 dk=sat*st*tint*(A*1.10+sunC*.10)*mix(.78,1.04,soft),lt=base*(sunC*.96+A*.62);vec3 col=mix(dk,lt,lit);if(!(face&&v9>.5))col*=mix(1.,lm.g,.35);
  if(skin)col+=base*vec3(.46,.10,.045)*sunC*(smoothstep(.30,.46,nl)-smoothstep(.47,.70,nl))*sh*.62;
  vec3 H=normalize(sun+V);float nh=max(dot(N,H),0.),fr=1.-max(dot(N,V),0.);vec3 Nv=normalize((viewMatrix*vec4(N,0.)).xyz);
  if(hair&&v9>.5){float fz=clamp(dot(N,V),0.,1.),h=tx.g*smoothstep(.10,.55,fz);col+=(hairS*1.15+pal[1]*.9)*(sunC*.50+skyA*.45)*h*(.34+.66*lit)*.62;col+=(hairS*.5+.03)*skyA*pow(fr,2.5)*.45;}
  else if(hair){float j=(texture2D(nz,vec2(vU.x*3.6,vU.y*.055)).g-.5)*.34+(texture2D(nz,vec2(vU.x*1.1,.2)).r-.5)*.16;float b=Nv.y*.95-.47+j,r=smoothstep(.0,.05,b)*smoothstep(.20,.11,b),r2=smoothstep(.0,.05,b+.24)*smoothstep(.15,.08,b+.24);float st2=.55+.45*smoothstep(.35,.65,texture2D(nz,vec2(vU.x*9.,vU.y*.11)).g);col+=hairS*(sunC*.60+skyA*.40)*(r*(.25+.75*lit)*.42*st2+r2*.10*st2);col+=(hairS*.5+.03)*skyA*pow(fr,2.5)*.45;}
  if(skin){col+=sunC*(pow(nh,30.)*.085+pow(nh,9.)*.050)*lit+skyA*pow(fr,3.2)*.16;}
  if(gk>0.)col=mix(col,night*(.80+.35*lit)+col*.10,gk);
  // the dragon's shard: the whole body turns to gold, scale upon scale
  if(gild.a>0.&&!eye&&!hair){float sc=hideH(vO*vec3(3.9,3.5,3.9),N,1.,0);vec3 Ng=bumpN(N,vP,sc*.0065);float fa=face?.34*smoothstep(.030,.075,abs(vO.x))+.10:.94;vec3 gb=mix(gild.rgb*vec3(.55,.36,.14),gild.rgb*1.15,sc)*(.62+.5*gy);vec3 gc=metal(gb,Ng,V,sh)*1.05+gb*A*.30;gc+=gild.rgb*pow(max(dot(Ng,H),0.),26.)*1.3*sh+coreC*pow(1.-max(dot(N,V),0.),2.6)*.55;col=mix(col,gc,gild.a*fa);}
  // the kirin's arm: crimson hide with fire in its seams, from the elbow to the hand
  if(kir.a>0.&&!eye&&!hair){vec3 ab=kB-kA;float s=dot(vO-kA,ab)/dot(ab,ab),pr=length(vO-kA-ab*clamp(s,0.,1.4)),k=smoothstep(.30,.42,s)*smoothstep(.150,.125,pr)*kir.a;if(k>.01){float sc=hideH(vO*vec3(4.6,4.1,4.6),N,2.,0);vec3 Ng=bumpN(N,vP,sc*.0075);float l2=smoothstep(-.1,.5,dot(Ng,sun))*sh,a2=texture2D(nz,vO.xy*2.3+vO.z).g,b2=texture2D(nz,vO.zy*2.9+.4).r,cr=smoothstep(.055,.0,abs(a2-.5)+abs(b2-.5)*.6);vec3 kc=mix(kir.rgb*vec3(.10,.05,.06),kir.rgb*.95,sc)*(A*1.1+sunC*1.1*l2)+vec3(1.,.6,.4)*pow(max(dot(Ng,H),0.),30.)*.8*sh;kc+=vec3(1.,.36,.08)*(cr*2.2*(.75+.25*sin(time*3.+vO.y*9.))+pow(1.-max(dot(N,V),0.),3.)*.7);col=mix(col,kc,k);}}
  if(lm.r>.02)col=mix(col,metal(base,N,V,sh)+base*A*.25,min(1.,lm.r*1.05));
  else if(kd==0.){float wv=texture2D(nz,vec2(vO.x+vO.z,vO.y*.7)*6.5).g*.6+texture2D(nz,vec2(vO.x-vO.z,vO.y)*17.).r*.4;col*=mix(.80+.40*wv,.96+.08*wv,v9)*mix(1.,.80+.40*wv0,nr*.8*(1.-v9*.8));col+=base*sunC*smoothstep(.84,.98,nh)*.12*lit;col+=(base*.45+.020)*sunC*pow(nh,14.)*.55*lit*(.5+wv);col+=(base*.6+.040)*skyA*pow(fr,2.6)*.62;}
  if(eye){col=base*(sunC*.55+skyA*.62)*(kd==5.?.95:1.08);if(kd==4.){col+=base*lm.b*glow*.4;float l=dot(base,vec3(.35,.5,.15));col=mix(col,mix(coreC*(.18+l*2.1),vec3(1.4),smoothstep(.62,.95,l)),eyeK);}}
  if(!eye){float sd=smoothstep(-.35,.65,dot(N,sun)+.30),rim=smoothstep(.56,.72,fr*(.52+.48*sd))*smoothstep(.25,.7,ao);col+=(base*.55+.22)*rimC*(sunC*.55+skyA*.75)*rim*(skin?.34:hair?.62:.56);}
  col+=mix(coreC,tx.rgb,.35)*lm.b*(face||eye?.45:1.)*(.84+.16*sin(time*3.+vO.y*18.))*glow*1.05;
  if(hair&&hg.a>0.){float y=clamp((vU.y-.502)*4.05,0.,1.),t=smoothstep(.38,1.,y);col+=hg.rgb*hg.a*t*t*(.74+.26*sin(time*4.5-y*8.+vO.x*24.))+hg.rgb*hg.a*pow(fr,3.)*.35;}
  if(crack>0.&&!eye){vec3 q=vO*1.9;float a=texture2D(nz,q.xy*.95+q.z*.3).g,b=texture2D(nz,q.zy*1.15+.37).g,n=abs(a-.5)+abs(b-.5)*.7,c=smoothstep(.060*crack,.0,n)*smoothstep(.35,.7,texture2D(nz,q.xy*.25+.3).r+crack*.18)*(face?.0:hair?.15:1.);col=mix(col,coreC*2.4,c);}
  if(pw>0.&&!eye){float e=texture2D(nz,vec2(vP.x*.5+vP.z*.5,vP.y*.45-time*.8)).g;col+=coreC*pw*(pow(fr,2.4)*(face?.5:1.5)+smoothstep(.62,.82,e)*(face?.05:.42)*(.25+fr));}
  col=mix(col,flashC,flash)*bright;gl_FragColor=vec4(haze(col,vP),1.);
}`;
/* beasts: real skin. The pictures hold every scale and hair; the light is worked out from how rough, wet or metal each spot is */
const VERT3 = `
#include <common>
#include <skinning_pars_vertex>
attribute vec4 aC;
varying vec3 vN,vP,vO;varying vec2 vU;varying vec4 vC;
void main(){vec3 objectNormal=normal;
  #include <skinbase_vertex>
  #include <skinnormal_vertex>
  vec3 transformed=position;
  #include <skinning_vertex>
  vec4 w=modelMatrix*vec4(transformed,1.);vN=normalize(mat3(modelMatrix)*objectNormal);vP=w.xyz;vU=uv;vC=aC;vO=position;gl_Position=projectionMatrix*viewMatrix*w;}`;
const FRAG3 = `
${NOISE}${HAZE}${SHADE}${LITE}
uniform vec3 pal[12];uniform sampler2D tk,th;uniform float flash,glow,bright,crack,pw,rich,rimK;uniform vec3 rimC,coreC,flashC,tint;
varying vec3 vN,vP,vO;varying vec2 vU;varying vec4 vC;
vec3 envL(vec3 R,float r){float s=mix(.05,.80,r);vec3 e=mix(gndA*.55,skyA*1.20,smoothstep(-s,s+.12,R.y));e+=sunC*.34*smoothstep(-.02,.16,R.y)*smoothstep(.62,.18,R.y)*(1.-r);return e;}
void main(){
  vec3 toC=cameraPosition-vP;float z=length(toC);if(z<2.7&&texture2D(nz,gl_FragCoord.xy/256.).a>smoothstep(1.2,2.7,z))discard;vec3 V=toC/z;
  int id=int(vC.g*255./8.);bool lum=id==7;vec4 K=texture2D(tk,vU),S=texture2D(th,vU);float mt=clamp(vC.a*2.2,0.,1.)*step(vC.a,.5),tr=vC.a>.5?(vC.a-.5)*2.:0.;
  vec3 al=pal[id];{float l=dot(al,vec3(.3,.59,.11));al=mix(vec3(l),al,rich);}al*=S.rgb*2.*(.5+vC.b);
  vec3 N0=normalize(vN);if(!gl_FrontFacing)N0=-N0;vec3 N=N0;
  {vec3 q0=dFdx(vP),q1=dFdy(vP);vec2 s0=dFdx(vU),s1=dFdy(vU);vec3 a=cross(q1,N0),b=cross(N0,q0);vec3 X=a*s0.x+b*s1.x,Y=a*s0.y+b*s1.y;vec2 m=K.xy*2.-1.;float lz=sqrt(max(.04,1.-dot(m,m)));N=normalize(N0*lz+X*inversesqrt(dot(X,X)+1e-30)*m.x+Y*inversesqrt(dot(Y,Y)+1e-30)*m.y);}
  float cav=K.b,ao=mix(vC.r,1.,.10),r=clamp(S.a,.06,1.);
  {vec3 dn=dFdx(N),dm=dFdy(N);r=sqrt(sqrt(min(1.,r*r*r*r+min(.18,.35*(dot(dn,dn)+dot(dm,dm))))));} // tiny bumps far away read as roughness, not as sparks
  float nl0=dot(N,sun),nv=max(dot(N,V),.02),sh=shade(vP,N0)*(1.-cloudS(vP.xz)),nl=max(nl0,0.)*clamp(nl0*1.2+cav*1.5-.1,0.,1.);nl=mix(nl,smoothstep(.03,.30,nl)*(.55+.45*nl),.62);
  vec3 F0=mix(vec3(.045),al*1.1,mt),df=al*(1.-mt*.88);float a2=r*r*r*r;vec3 H=normalize(sun+V);float nh=max(dot(N,H),0.),vh=max(dot(V,H),0.),d=nh*nh*(a2-1.)+1.,k=r*r*.5;
  vec3 F=F0+(1.-F0)*pow(1.-vh,5.);float Vi=.25/((nv*(1.-k)+k)*(nl*(1.-k)+k));vec3 sp=min(a2/(d*d),60.)*Vi*F;
  float wr=clamp((nl0+.28)/1.28,0.,1.);vec3 dl=mix(vec3(nl),vec3(mix(nl,wr,.55),mix(nl,wr,.22),mix(nl,wr,.14)),lum?0.:min(1.,.45+tr));
  vec3 A=amb(N,ao*mix(.55,1.,cav));vec3 dk=df*mix(vec3(1.),normalize(df+.02)*1.45,.55);vec3 col=dk*A*tint*mix(.30,1.,ao*cav)*vec3(.94,.92,1.08)+df*sunC*1.22*dl*sh+sp*sunC*nl*sh*1.12;
  if(tr>0.)col+=al*vec3(1.15,.85,.6)*sunC*tr*(pow(clamp(dot(V,-normalize(sun+N0*.35)),0.,1.),3.)*.9+max(-nl0,0.)*.42)*sh;
  vec3 R=reflect(-V,N);vec3 br=F0*(1.-.35*r)+(max(vec3(1.-r),F0)-F0)*pow(1.-nv,5.);col+=envL(R,r)*br*ao*mix(.3,1.,cav)*(1.-.25*r);
  {float fr=1.-nv,rm=smoothstep(.52,.90,fr)*ao*cav;col+=(al*.55+.05)*(skyA*.75+sunC*.35*smoothstep(-.5,.4,nl0))*rm*.75+coreC*(al*.6+.06)*rm*rimK;
   // the night-born: violet along the far edge and their own light in the near one
   col*=mix(vec3(1.),vec3(.80,.74,1.02),.55*(1.-nl));col+=vec3(.30,.10,.85)*smoothstep(.58,.82,fr)*ao*.34+coreC*smoothstep(.72,.86,fr)*ao*.55;}
  if(lum){float e=dot(S.rgb,vec3(.6667)),p=.88+.12*sin(time*2.2+vO.y*2.);vec3 h=coreC*e*e;h=mix(h,vec3(1.,.97,.90)*e*1.1,smoothstep(1.05,1.75,e)*.55);col=col*.25+h*p*min(glow,3.)*.92;}
  if(crack>0.&&!lum){vec3 q=vO*1.6;float a=texture2D(nz,q.xy*.9+q.z*.3).g,b=texture2D(nz,q.zy*1.1+.37).g,n=abs(a-.5)+abs(b-.5)*.7,c=smoothstep(.075*crack,.0,n)*smoothstep(.2,.6,texture2D(nz,q.xy*.25+.3).r+crack*.25);col=mix(col,coreC*2.4,c);}
  if(pw>0.){float e=texture2D(nz,vec2(vP.x*.35+vP.z*.35,vP.y*.28-time*.55)).g,fr=1.-nv;col+=coreC*pw*(pow(fr,2.2)*1.3+smoothstep(.62,.80,e)*.45*(.3+fr));}
  col=mix(col,flashC,flash)*bright;gl_FragColor=vec4(haze(col,vP),1.);
}`;
const own = o => ({ inkW: { value: 1 }, flash: { value: 0 }, glow: { value: 1.6 }, bright: { value: 1 }, crack: { value: 0 }, pw: { value: 0 }, eyeK: { value: 0 }, hg: { value: new T.Vector4(1, 1, 1, 0) }, gal: { value: new T.Vector4(.3, .2, 1, 0) }, dye: { value: new T.Vector4(1, 1, 1, 0) }, gild: { value: new T.Vector4(1, .7, .1, 0) }, kir: { value: new T.Vector4(.62, .05, .07, 0) }, kA: { value: new T.Vector3() }, kB: { value: new T.Vector3(0, 1, 0) }, rimC: { value: new T.Color('#fff4e4') }, coreC: { value: new T.Color(o.core || '#4fead6') }, flashC: { value: new T.Color('#fff') }, tint: { value: new T.Color('#fff') } }), pals = l => ({ value: Array.from({ length: 12 }, (_, i) => new T.Color(l[i] || '#888')) });
const inked = (m, U, vs, fs) => { m.userData.ink = new T.ShaderMaterial({ defines: { INK: 1 }, uniforms: U, vertexShader: vs, fragmentShader: fs, side: T.BackSide }); return m; };
export const makeToon2 = (l, map, lmap, o = {}) => { const U = share({ pal: pals(l.pal), headC: { value: new T.Vector3(...(o.head || [0, 1.55, 0])) }, mT: { value: o.mT || null }, mS: { value: o.mS || new T.Vector2(1, 1) }, mw: { value: new Float32Array(7) }, v9: { value: l.v9 ? 1 : 0 }, tipC: { value: new T.Color(l.tip || l.pal[1]) }, hairS: { value: new T.Color(o.sheen || l.sheen || '#ffffff').multiplyScalar(.62) }, map: { value: map }, lmap: { value: lmap }, ...own({ core: o.core || l.core }) }); const m = inked(new T.ShaderMaterial({ uniforms: U, vertexShader: VERT2, fragmentShader: FRAG2 }), U, VERT2, INKF2); m.userData.v2 = true; return m; };
const flat4 = (...c) => { const t = new T.DataTexture(new Uint8Array(c), 1, 1); t.needsUpdate = true; return t; }; let N1, N2;
export const makeBeast = (pal, k, h, o = {}) => { N1 = N1 || flat4(128, 128, 230, 255); N2 = N2 || flat4(188, 188, 188, 170); return new T.ShaderMaterial({ uniforms: share({ pal: pals(pal), tk: { value: k || N1 }, th: { value: h || N2 }, rich: { value: o.rich ?? 1. }, rimK: { value: o.rimK ?? .7 }, ...own(o) }), vertexShader: VERT3, fragmentShader: FRAG3 }); };
const NOLAY = Array(12).fill(-1);
export const makeToon = (pal, map, o = {}) => { const U = share({ pal: pals(pal), kind: { value: o.kind || KIND }, hide: { value: o.hide || 0 }, lay: { value: o.lay || NOLAY }, uvR: { value: new T.Vector4(0, .5, .5, .5) }, map: { value: map || null }, surf: SURF, hue: HUE, ...own(o) }); return inked(new T.ShaderMaterial({ uniforms: U, vertexShader: VERT, fragmentShader: FRAG }), U, VERT, INKF); };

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
  const sk = new T.Skeleton(bones), mk = x => { const s = lodded(new T.SkinnedMesh(geo, x)); s.frustumCulled = false; s.bind(sk, new T.Matrix4()); root.add(s); return s; }, body = mk(mat), ink = mat.userData.ink ? mk(mat.userData.ink) : { lv: 0, visible: false }, shd = lodded(castShadow(body, true)); shd.lv = 2;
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
  fragmentShader: `${NOISE}${SURF_GL}${HAZE}${SHADE}${LITE}uniform vec3 ti;uniform vec4 cap,see;uniform float ly,sc,gl;varying vec3 vN,vP,vC,vO,vM;void main(){
  #ifdef WIND
  if(see.w>.5){vec3 r9=see.xyz-cameraPosition,q9=vP-cameraPosition;float L9=length(r9);r9/=L9;float t9=dot(q9,r9);if(t9<L9-.6){float o9=length(q9-r9*t9)*L9/max(t9,.6);if(o9<2.2&&texture2D(nz,gl_FragCoord.xy/256.).a>smoothstep(.8,2.2,o9)*.88+.10)discard;}}
  #endif
  vec3 N0=normalize(vN),N=N0;vec3 tc=cameraPosition-vP;float z=length(tc);vec3 q=normalize(vM),q0=q;vec4 s=tri(vO*sc,q,ly,mix(1.,.4,smoothstep(20.,110.,z)));N=normalize(N0+q-q0);vec3 b=vC*ti*HU.rgb*2.;
  #ifdef CAP
  float cp=smoothstep(.50,.82,N0.y+(s.b-.5)*.9+(texture2D(nz,vP.xz*.21).g-.5)*.5)*cap.a;b=mix(b,cap.rgb*(.75+.5*texture2D(nz,vP.xz*.6).r),cp);
  #endif
  b*=min(1.10,.44+s.b*1.12);vec3 c=matte(b,N,tc/z,clamp(HU.a,.06,1.),min(1.,s.b*1.1+.45),shade(vP,N0)*(1.-cloudS(vP.xz)));c+=vC*gl;gl_FragColor=vec4(haze(c,vP),1.);}` });
