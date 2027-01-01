from ed30 import E
E('g3/toonmat.js',[
("uniform float flash,glow,bright,crack,pw;uniform vec3 rimC,coreC,flashC,tint;\nvarying vec3 vN,vP,vO,vM;","""uniform float flash,glow,bright,crack,pw,hide;uniform vec3 rimC,coreC,flashC,tint;
varying vec3 vN,vP,vO,vM;"""),
("void main(){\n  int id=int(vC.g*255./8.);float kd=kind[id];vec3 base=pal[id]","""${HIDE}
void main(){
  int id=int(vC.g*255./8.);float kd=kind[id];vec3 base=pal[id]"""),
("  float nl=dot(N,sun)-(1.-ao)*.45,sh=shade(vP,normalize(vN))","  float hm=0.;if(hide>.5&&kd!=5.&&kd!=4.){float h=hideH(vO,vM,hide,id);N=bumpN(N,vP,h*(hide<1.5?.050:hide<2.5?.055:.030)*vS*.33);hm=1.;if(hide<2.5){if(id!=5){base*=mix(.42,1.30,h);base=mix(base,base*vec3(1.25,.95,.7),h*.4);}}else if(hide<3.5){float fr0=1.-abs(dot(N,V));base*=.62+.66*h;base=mix(base,base.gbr*vec3(1.1,.9,1.5)+vec3(.05,.10,.22),smoothstep(.25,.9,fr0)*.65);}else if(id!=5)base*=.50+.85*h;}\n  float nl=dot(N,sun)-(1.-ao)*.45,sh=shade(vP,normalize(vN))"),
("  if(kd==3.)col=mix(col,metal(base,N,V,sh),.62);\n","""  if(kd==3.)col=mix(col,metal(base,N,V,sh),.62);
  if(hm>0.){if(hide<1.5)col=mix(col,metal(base*1.15,N,V,sh),id==3?.25:.60);else if(hide<2.5){col=mix(col,metal(base,N,V,sh),.22);col+=sunC*vec3(1.,.55,.40)*pow(nh,34.)*.45*sh+skyA*pow(fr,3.)*.22;}else if(hide<3.5){col+=mix(vec3(.3,.5,1.),vec3(1.,.5,.9),N.y*.5+.5)*(sunC*pow(nh,20.)*.35*sh+skyA*pow(fr,2.5)*.30);vec2 q=vO.xz*1.3+vO.y*.6;float e=abs(texture2D(nz,q+time*.03).g-.5)+abs(texture2D(nz,q*1.7-time*.05).r-.5)*.6;col+=coreC*2.2*smoothstep(.045,.0,e)*step(.55,texture2D(nz,vec2(time*.21,q.x*.05)).g);}else col+=skyA*pow(fr,3.)*.25*base;}
"""),
("kind: { value: o.kind || KIND }, lay:","kind: { value: o.kind || KIND }, hide: { value: o.hide || 0 }, lay:"),
("const VERT = `","""// what a legend is covered with: 1 scales of gold, 2 a warhorse's scaled hide, 3 storm feathers, 4 a lion's coat
export const HIDE = `
float scaleH(vec2 u){float r=floor(u.y);vec2 f=vec2(fract(u.x+.5*mod(r,2.))-.5,fract(u.y));float a=length(vec2(f.x*1.7,(f.y-.62)*(f.y>.62?2.1:1.25)));return smoothstep(1.02,.35,a)*(.55+.45*f.y);}
float hideH(vec3 o,vec3 m,float k,int id){vec3 a=abs(m);vec2 u=a.x>a.y&&a.x>a.z?o.zy:a.y>a.z?o.xz:o.xy;if(k<1.5)return scaleH(u*vec2(9.,11.));if(k<2.5)return scaleH(u*vec2(7.5,9.));if(k<3.5)return .5+.5*sin((u.x+u.y*.35)*46.+texture2D(nz,u*.5).g*4.);return texture2D(nz,vec2(o.x*1.9+o.z*1.6,o.y*.28)).g*.62+texture2D(nz,vec2(o.z*3.1-o.x*2.7,o.y*.55+.3)).r*.5;}
vec3 bumpN(vec3 N,vec3 p,float h){vec3 x=dFdx(p),y=dFdy(p),r1=cross(y,N),r2=cross(N,x);float d=dot(x,r1);vec3 g=sign(d)*(dFdx(h)*r1+dFdy(h)*r2);return normalize(abs(d)*N-g);}`;
const VERT = `"""),
])
s=open('g3/cast.js').read();i=s.index("export const skin = ");j=s.index("\n",i);L=s[i:j];print(L[-400:])
