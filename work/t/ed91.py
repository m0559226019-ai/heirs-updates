# the new people's light: a drawn face shadow, painted hair light, clean cloth
from ed30 import E
E('g9/toonmat.js',[
("varying vec3 vN,vP,vO;varying vec2 vU;varying vec4 vC;\n#ifdef INK\nuniform float inkW;\n#endif\nvoid main(){\n  vec3 objectNormal=normal;float kd=floor(aC.g*255./8.);",
 "varying vec3 vN,vP,vO,vFw,vRt;varying vec2 vU;varying vec4 vC;\n#ifdef INK\nuniform float inkW;\n#endif\nvoid main(){\n  vec3 objectNormal=normal;float kd=floor(aC.g*255./8.);vFw=vec3(0.,0.,1.);vRt=vec3(1.,0.,0.);"),
("  #include <skinnormal_vertex>\n  vec3 transformed=position;\n  // only the points of the face","  #include <skinnormal_vertex>\n  #ifdef USE_SKINNING\n  vFw=(skinMatrix*vec4(vFw,0.)).xyz;vRt=(skinMatrix*vec4(vRt,0.)).xyz;\n  #endif\n  vFw=mat3(modelMatrix)*vFw;vRt=mat3(modelMatrix)*vRt;\n  vec3 transformed=position;\n  // only the points of the face"),
("uniform vec3 rimC,coreC,flashC,tint,hairS,kA,kB;\nvarying vec3 vN,vP,vO;varying vec2 vU;varying vec4 vC;\n${HIDE}\nvoid main(){\n  float kd=floor","uniform vec3 rimC,coreC,flashC,tint,hairS,kA,kB,tipC;uniform float v9;\nvarying vec3 vN,vP,vO,vFw,vRt;varying vec2 vU;varying vec4 vC;\n${HIDE}\nvoid main(){\n  float kd=floor"),
("if(hair){float g=tx.g*tx.g;base=","if(hair&&v9>.5){vec3 hc=pal[1];float t=tx.r;base=hc*mix(vec3(.50,.46,.62),vec3(1.18),smoothstep(.18,.92,t));base=mix(base,tipC*(.55+.75*t),tx.b*.80);base*=mix(1.,vC.b*1.275,.6);}\n  else if(hair){float g=tx.g*tx.g;base="),
("if(face){L=normalize(vec3(sun.x,sun.y*.35,sun.z));sh=mix(1.,sh,.45);}","float fs=-1.;if(face){L=normalize(vec3(sun.x,sun.y*.35,sun.z));sh=mix(1.,sh,.45);if(v9>.5){vec2 q=normalize(vec2(dot(sun.xz,normalize(vRt.xz)),dot(sun.xz,normalize(vFw.xz)))+1e-5);float a=acos(clamp(q.y,-1.,1.))/3.1416,th=texture2D(lmap,vec2(q.x>0.?vU.x:.25-vU.x,vU.y)).g;fs=1.-smoothstep(th-.030,th+.030,a);fs=mix(fs,1.,smoothstep(.10,.0,a));}}"),
("wv0=(sin(q.x)*sin(q.y)*.5+.5)*ff*(1.-lm.r);hb=lu*.0016+lm.r*.0024+wv0*.00042+(texture2D(nz,vec2(vO.x+vO.z,vO.y)*7.).r-.5)*.0030*(lm.r>.1?.35:1.);}","wv0=(sin(q.x)*sin(q.y)*.5+.5)*ff*(1.-lm.r)*(1.-v9*.75);hb=lu*.0016+lm.r*.0024+wv0*.00042+(texture2D(nz,vec2(vO.x+vO.z,vO.y)*7.).r-.5)*.0030*(lm.r>.1?.35:1.)*(1.-v9*.7);}"),
("nl-=(1.-ao)*.34+(1.-lm.g)*.50;","nl-=(1.-ao)*.34+(face&&v9>.5?0.:(1.-lm.g)*.50);"),
("soft=smoothstep(.08,.50,nl);","soft=smoothstep(.08,.50,nl);if(fs>=0.){lit=fs*sh;soft=max(soft,.55);nl=mix(.40,.80,fs);}"),
("col*=mix(1.,lm.g,.35);","if(!(face&&v9>.5))col*=mix(1.,lm.g,.35);"),
("  if(hair){float j=","  if(hair&&v9>.5){float fz=clamp(dot(N,V),0.,1.),h=tx.g*smoothstep(.10,.55,fz);col+=(hairS*1.15+pal[1]*.9)*(sunC*.50+skyA*.45)*h*(.34+.66*lit)*.62;col+=(hairS*.5+.03)*skyA*pow(fr,2.5)*.45;}\n  else if(hair){float j="),
("col*=(.80+.40*wv)*mix(1.,.80+.40*wv0,nr*.8);","col*=mix(.80+.40*wv,.96+.08*wv,v9)*mix(1.,.80+.40*wv0,nr*.8*(1.-v9*.8));"),
("hairS: { value: new T.Color(o.sheen","v9: { value: l.v9 ? 1 : 0 }, tipC: { value: new T.Color(l.tip || l.pal[1]) }, hairS: { value: new T.Color(o.sheen"),
])
