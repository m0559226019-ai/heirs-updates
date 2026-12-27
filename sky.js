// The sky: sculpted clouds relit by the sun, ranges of far mountains, sun, moon and stars. Pictures made beforehand, so it costs almost nothing.
import * as T from 'three';
import { GX, getTC, getRGBA } from './gfx.js';
const pics = {}, C = c => new T.Color(c);
export const skyPics = async () => { await Promise.all(['c0', 'c1', 'm0', 'm1'].map(async n => { if (pics[n]) return; const t = await getTC(n) || await getRGBA(n); t.wrapS = T.RepeatWrapping; t.wrapT = T.ClampToEdgeWrapping; t.anisotropy = 1; t.needsUpdate = true; pics[n] = t; })); };
export const SK = { top: { value: C('#2f74cc') }, mid: { value: C('#7dbde8') }, low: { value: C('#cbe3dc') }, night: { value: 0 }, cA: { value: null }, mA: { value: null }, rot: { value: 0 }, cloud: { value: 1 }, mN: { value: C('#4d7566') }, mF: { value: C('#a9cde8') }, disc: { value: 1 }, gloom: { value: 0 } };
export const setSky = (kind, ridge) => { SK.cA.value = pics['c' + kind]; SK.mA.value = pics['m' + ridge]; };
export const makeSky = () => { const U = { ...SK, sun: GX.sun, sunC: GX.sunC, fogC: GX.fogC, fogS: GX.fogS, nz: GX.nz, time: GX.time }, m = new T.Mesh(new T.SphereGeometry(500, 24, 16), new T.ShaderMaterial({ side: T.BackSide, depthWrite: false, uniforms: U,
  vertexShader: 'varying vec3 d;void main(){d=position;vec4 p=projectionMatrix*viewMatrix*vec4(position+cameraPosition,1.);gl_Position=p.xyww;}',
  fragmentShader: `uniform sampler2D cA,mA,nz;uniform float time,night,rot,cloud,disc,gloom;uniform vec3 top,mid,low,sun,sunC,fogC,fogS,mN,mF;varying vec3 d;
  void main(){vec3 v=normalize(d);float y=v.y,ds=dot(v,sun),q=max(ds,0.);vec3 c=mix(low,mid,smoothstep(-.03,.22,y));c=mix(c,top,smoothstep(.16,.80,y));c+=sunC*(pow(q,5.)*.10+pow(q,40.)*.20)*(1.-night*.55);
    float te=y/max(length(v.xz),.001),az=atan(v.x,v.z)*.15915494;vec3 tn=normalize(vec3(v.z,0.,-v.x));float kr=max(dot(tn,sun),0.),kl=max(-dot(tn,sun),0.),kt=max(sun.y,.15)*.9,fr=max(-ds,0.)*.9,kn=1./(kt+kl+kr+fr+.02);
    if(night>.02&&y>.02){vec2 g0=v.xz/(1.+y)*86.,g=floor(g0),gf=fract(g0)-.5;vec4 r=texture2D(nz,(g+.5)/256.);gf-=(r.ga-.5)*.6;float sb=r.a;c+=mix(vec3(1.,.86,.72),vec3(.78,.88,1.),r.g)*step(.80,r.a)*exp(-dot(gf,gf)*mix(130.,46.,sb*sb))*(.4+1.6*step(.965,r.a))*night*smoothstep(.02,.3,y)*(.8+.2*sin(time*3.+sb*90.));}
    float sd=smoothstep(.99868,.99895,ds);if(night>.5)sd*=1.-smoothstep(.99905,.99935,dot(v,normalize(sun+vec3(.020,.012,0.))));c=mix(c,sunC*1.7,sd*disc);
    if(y>0.){vec4 k=textureLod(cA,vec2(az+rot,1.-pow(min(y/.985,1.),.60606)),0.);float am=(k.r+k.g+k.b)*.3333,L=(k.r*kt+k.g*kl+k.b*kr+am*fr)*kn;vec3 s0=mix(mix(mid,top,.45),low,.12)*mix(.98,.70,gloom)+.03,s1=mix(mid,low,.62)*1.03+.05*(1.-night),s2=mix(low,sunC*.86,.55)*mix(1.14,1.,night)+.10*(1.-night);
      vec3 cc=mix(s0,s1,smoothstep(.05,.29,L));cc=mix(cc,s2,smoothstep(.29,.54,L));cc+=sunC*(1.-k.a)*k.a*3.2*pow(q,5.);cc=mix(cc,low,exp(-y*17.)*.55);c=mix(c,cc,k.a*cloud*smoothstep(.0,.03,y));}
    float mv=(.268-te)*3.5714;if(mv>0.){vec3 lowC=mix(fogC,fogS,pow(q,6.)*.7);if(mv<1.){vec4 m=textureLod(mA,vec2(az,mv),0.);float L=(m.g*kl+m.b*kr+(m.g+m.b)*.5*(kt+fr))*kn;vec3 r=mix(mN*(.30+L*.95)*(sunC*.55+mid*.42),mF,clamp(m.r*.86+.16,0.,1.));r=mix(r,lowC,smoothstep(.045,-.004,te)*.92);c=mix(c,r,m.a);}else c=lowC;}
    gl_FragColor=vec4(c,1.);}` })); m.frustumCulled = false; m.renderOrder = 50; return m; };
