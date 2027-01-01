from ed4 import ed
T='g3/toonmat.js'
ed(T,[
("// painted surfaces: r,g surface direction, b light and dark, a second colour. Twelve layers in one array\nexport const SURF = { value: null }, SURF_GL = `precision mediump sampler2DArray;uniform sampler2DArray surf;const float LS[12]=float[12](.24,.22,.115,.16,.09,.15,.30,.34,.36,.5,.30,.25);",
"// real surfaces, photographed: surf r,g direction, b hollows, a mask; hue r,g,b colour against its own mean, a roughness\n// 0 grass 1 soil 2 rock 3 sand 4 snow 5 plaster 6 stone 7 wood 8 roof 9 bark 10 flags 11 zellij 12 cliff 13 brick\nexport const SURF = { value: null }, HUE = { value: null }, SURF_GL = `precision mediump sampler2DArray;uniform sampler2DArray surf,hue;const float LS[14]=float[14](.24,.20,.16,.16,.13,.22,.30,.34,.36,.5,.30,.25,.085,.45);vec4 HU=vec4(.5,.5,.5,.8);\n#define TXL (log2(float(textureSize(surf,0).x)))"),
("ld=10.+.5*log2(mix(min(l1,l2),max(l1,l2),.42)+1e-9);w*=w;w*=w;","ld=TXL+.5*log2(mix(min(l1,l2),max(l1,l2),.38)+1e-9);w*=w;w*=w;"),
("vec4 s=vec4(0.);vec3 b=vec3(0.);","vec4 s=vec4(0.),h=vec4(0.);vec3 b=vec3(0.);"),
("if(w.x>0.){vec4 t=textureLod(surf,vec3(p.z,-p.y,l),ld);s+=t*w.x;","if(w.x>0.){vec4 t=textureLod(surf,vec3(p.z,-p.y,l),ld);h+=textureLod(hue,vec3(p.z,-p.y,l),ld)*w.x;s+=t*w.x;"),
("if(w.y>0.){vec4 t=textureLod(surf,vec3(p.xz,l),ld);s+=t*w.y;","if(w.y>0.){vec4 t=textureLod(surf,vec3(p.xz,l),ld);h+=textureLod(hue,vec3(p.xz,l),ld)*w.y;s+=t*w.y;"),
("if(w.z>0.){vec4 t=textureLod(surf,vec3(p.x,-p.y,l),ld);s+=t*w.z;","if(w.z>0.){vec4 t=textureLod(surf,vec3(p.x,-p.y,l),ld);h+=textureLod(hue,vec3(p.x,-p.y,l),ld)*w.z;s+=t*w.z;"),
(" n=normalize(n+b*k);return s;}"," n=normalize(n+b*k);HU=h;return s;}"),
("vec3 metal(vec3 base,","// daylight on a rough thing: broad light that follows every dent, and the shine its roughness allows\nvec3 matte(vec3 b,vec3 N,vec3 V,float r,float ao,float sh){float nl=dot(N,sun),l=smoothstep(-.12,.80,nl)*sh;vec3 H=normalize(sun+V);float nh=max(dot(N,H),0.),nv=max(dot(N,V),0.),a=max(.05,r*r);a*=a;float d=nh*nh*(a-1.)+1.,D=min(a/(d*d),24.),f=pow(1.-nv,5.);vec3 c=b*(amb(N,ao)+sunC*1.06*l);c+=sunC*D*(.030+.10*f)*max(nl,0.)*sh*(1.-r*.45);c+=mix(gndA*.4,skyA,smoothstep(-.3,.5,reflect(-V,N).y))*(.03+.75*f)*(1.-r)*ao;return c;}\nvec3 metal(vec3 base,"),
# props
("if(LY>4.5&&LY<5.5)base=mix(base,mix(base,vec3(.50,.22,.13),.75),s.a);if(LY>5.5&&LY<6.5)base*=mix(vec3(.90,.94,1.06),vec3(1.12,1.0,.86),s.a);if(LY>1.5&&LY<2.5)base*=mix(vec3(.90,.95,1.05),vec3(1.10,1.0,.90),s.a);base*=.22+s.b*1.56;}",
 "if(LY>4.5&&LY<5.5)base=mix(base,vec3(.42,.21,.13),s.a*.82);base*=HU.rgb*2.;cav=clamp(.16+s.b*1.68,0.,1.35);base*=min(cav,1.12);\n    // rain and dust: darker toward the ground and under ledges\n    float gr2=texture2D(nz,vP.xz*.11+vP.y*.17).g;base*=mix(.80,1.06,smoothstep(.0,.55,ao*.8+gr2*.35));vec3 T9=haze(crackK>0.?vec3(0.):vec3(0.),vP)*0.;if(kd!=3.&&kd!=5.){vec3 cw=matte(base,N,V,clamp(HU.a,.06,1.),ao*min(1.,cav+.1),shade(vP,normalize(vN))*(1.-cloudS(vP.xz)));if(pw<=0.&&crack<=0.){cw=mix(cw,flashC,flash)*bright;gl_FragColor=vec4(haze(cw,vP),1.);return;}}}"),
("float LY=lay[id],ao=vC.r;","float LY=lay[id],ao=vC.r,cav=1.;"),
("surf: SURF, ...own(o) }); return inked(new T.ShaderMaterial({ uniforms: U, vertexShader: VERT,","surf: SURF, hue: HUE, ...own(o) }); return inked(new T.ShaderMaterial({ uniforms: U, vertexShader: VERT,"),
# plain
("uniforms: share({ surf: SURF, ly:","uniforms: share({ surf: SURF, hue: HUE, ly:"),
("vec3 b=vC*mix(vec3(.94,.96,1.03),vec3(1.08,1.0,.90),s.a)*(.24+s.b*1.52);float nl=dot(N,sun),sh=shade(vP,N0)*(1.-cloudS(vP.xz)),lit=smoothstep(-.12,.30,nl)*sh;vec3 c=b*amb(N,1.)+b*sunC*(.60+.40*clamp(nl,0.,1.))*lit;float fr=1.-max(dot(N,tc/z),0.);c+=(b*.6+.15)*skyA*smoothstep(.6,.95,fr)*.18;c+=vC*gl;",
 "vec3 b=vC*HU.rgb*2.*min(1.12,.16+s.b*1.68);vec3 c=matte(b,N,tc/z,clamp(HU.a,.06,1.),min(1.,s.b*1.8+.1),shade(vP,N0)*(1.-cloudS(vP.xz)));c+=vC*gl;"),
])
s=open(T).read().replace("vec3 T9=haze(crackK>0.?vec3(0.):vec3(0.),vP)*0.;","");open(T,'w').write(s)
E_='g3/earth.js'
ed(E_,[
("import { SURF, SURF_GL, LITE }","import { SURF, HUE, SURF_GL, LITE }"),
("uniforms: share({ surf: SURF, dirt:","uniforms: share({ surf: SURF, hue: HUE, dirt:"),
("  #define LY(l,s) textureLod(surf,vec3(p*(s),l),ld+log2(s))","  #define LY(l,s) textureLod(surf,vec3(p*(s),l),ld+log2(s))\n  #define LH(l,s) textureLod(hue,vec3(p*(s),l),ld+log2(s))\n  // the same picture laid twice at an angle, chosen by a slow noise, so it never shows its repeat\n  vec4 pick2(sampler2DArray t,vec2 p,float l,float s,float ld,float k){vec4 a=textureLod(t,vec3(p*s,l),ld+log2(s));if(k<.01)return a;vec2 q=vec2(p.x*.80-p.y*.60,p.x*.60+p.y*.80)*.71+.37;return mix(a,textureLod(t,vec3(q*s,l),ld+log2(s*.71)),k);}"),
("ld=10.+.5*log2(mix(min(l1,l2),max(l1,l2),.42)+1e-9);","ld=TXL+.5*log2(mix(min(l1,l2),max(l1,l2),.34)+1e-9);"),
("vec3 b=vCo*(.86+.30*n1.r)*(.95+.12*n2.r);","vec3 VD=tc/z,b=vCo*(.80+.42*n1.r)*(.92+.18*n2.r);float ru=.88,k2=smoothstep(.42,.58,n1.b*.6+n2.b*.4);"),
("vec4 s=LY(0.,.205);b=mix(b,b*mix(vec3(.84,.96,.92),vec3(1.16,1.05,.76),s.a),g*.8);t+=vec4((s.rg-.5)*.7,s.b,0.)*g;}","vec4 s=pick2(surf,p,0.,.205,ld,k2);vec3 h=pick2(hue,p,0.,.205,ld,k2).rgb*2.;b=mix(b,b*h*mix(vec3(.80,.94,.94),vec3(1.20,1.06,.74),n2.g*.6+n1.g*.4),g);t+=vec4((s.rg-.5)*1.1,s.b,0.)*g;}"),
("vec4 s=LY(3.,.15);t+=vec4((s.rg-.5)*1.1,s.b*.9+.05,0.)*sa;}","vec4 s=pick2(surf,p,3.,.15,ld,k2),h=pick2(hue,p,3.,.15,ld,k2);b*=mix(vec3(1.),h.rgb*2.,sa);ru=mix(ru,h.a,sa);t+=vec4((s.rg-.5)*1.35,s.b*.9+.05,0.)*sa;}"),
("vec4 s=LY(4.,.085);t+=vec4((s.rg-.5)*1.2,s.b*.8+.06,0.)*sn;}","vec4 s=LY(4.,.13),h=LH(4.,.13);b*=mix(vec3(1.),h.rgb*2.,sn);ru=mix(ru,h.a,sn);t+=vec4((s.rg-.5)*1.3,s.b*.9+.06,0.)*sn;}"),
("if(e>.01){vec4 s=LY(1.,.20);vec3 dc=mix(dirt,vCo*1.35+.02,vP)*(.90+.25*n1.g);dc=mix(dc,dc*vec3(1.05,1.10,1.18),s.a*.7);","{vec4 s=pick2(surf,p,1.,.20,ld,k2),h1=pick2(hue,p,1.,.20,ld,k2);e=clamp(smoothstep(.30,.70,e+(s.b-.42)*1.1*(1.-abs(e*2.-1.))),0.,1.);vec3 dc=mix(dirt,vCo*1.35+.02,vP)*(.84+.36*n1.g)*h1.rgb*2.;float r1=h1.a;"),
("vec4 f=LY(10.,.17);","vec2 p0=p;float hh=textureLod(surf,vec3(p*.30,10.),ld-1.7).b;p-=VD.xz/max(VD.y,.35)*(.5-hh)*.10*near;vec4 f=LY(10.,.30),h2=LH(10.,.30);p=p0;"),
("vec4 k=textureLod(surf,vec3((p-ctr.xy)*.36,11.),ld-1.47);f=mix(f,k,smoothstep(ctr.z,ctr.z-.12,cr));","vec4 k=textureLod(surf,vec3((p-ctr.xy)*.36,11.),ld-1.47),kh=textureLod(hue,vec3((p-ctr.xy)*.36,11.),ld-1.47);f=mix(f,k,smoothstep(ctr.z,ctr.z-.12,cr));h2=mix(h2,kh,smoothstep(ctr.z,ctr.z-.12,cr));"),
("dc=mix(dc,mix(slab,tl,.85*smoothstep(ctr.z,ctr.z-.12,cr)),q);}else","dc=mix(dc,mix(slab,tl,.85*smoothstep(ctr.z,ctr.z-.12,cr))*h2.rgb*2.,q);r1=mix(r1,h2.a,q);}else"),
("dc=mix(dc,mix(dc*.80,mix(slab,vCo*2.+.04,vP*.6)*mix(vec3(.88,.94,1.05),vec3(1.10,1.02,.90),f.a),smoothstep(.05,.45,f.a)),q);s=mix(s,f,q);}b=mix(b,dc,e);t=mix(t,vec4(.5+(s.rg-.5)*1.25,s.b,0.),e);}}","{dc=mix(dc,mix(dc*.85,mix(slab,vCo*2.+.04,vP*.6)*h2.rgb*2.,smoothstep(.05,.35,f.a)),q);r1=mix(r1,h2.a,q);}s=mix(s,f,q);}b=mix(b,dc,e);ru=mix(ru,r1,e);t=mix(t,vec4(.5+(s.rg-.5)*1.35,s.b,0.),e);}}"),
("vec3 q=N0;vec4 s=tri(wp,q,2.,mix(1.0,.18,1.-near));vec3 rc=vR*mix(vec3(.88,.94,1.06),vec3(1.10,1.0,.90),s.a)*(.84+.34*n1.r);rc=mix(rc,vCo*1.05,smoothstep(.62,.80,N0.y+(s.b-.5)*.5)*.45);","vec3 q=N0;vec4 s=tri(wp,q,12.,mix(1.15,.55,1.-near));vec4 hq=HU;if(near>.02){vec3 q2=q;vec4 s2=tri(wp,q2,2.,.9*near);q=q2;s.b=mix(s.b,(s.b+s2.b)*.5,near);hq=mix(hq,vec4(hq.rgb*HU.rgb*2.,HU.a),near);}vec3 rc=vR*hq.rgb*2.*(.78+.46*n1.r);ru=mix(ru,hq.a,rk);rc=mix(rc,vCo*1.05,smoothstep(.66,.84,N0.y+(s.b-.5)*.6)*.55);"),
("b*=mix(1.,.22+pa*1.56,(.40-.28*rk)*(1.-near)+near);float nl=dot(N,sun)-(1.-vA)*.35,sh=shade(wp,N0)*(1.-cloudS(p)),lit=smoothstep(-.14,.34,nl)*sh;vec3 col=b*amb(N,vA)+b*sunC*(.60+.40*clamp(nl,0.,1.))*lit;","b*=mix(1.,min(1.15,.16+pa*1.68),(.55-.15*rk)*(1.-near)+near);float sh=shade(wp,N0)*(1.-cloudS(p));vec3 col=matte(b,N,VD,clamp(ru,.1,1.),vA*min(1.,.25+pa*1.5),sh*mix(.55,1.,vA));"),
])
C='g3/cast.js'
ed(C,[("SURF.value = await getTC('surf', { half: detail.half }) || await getRGBA('surf', 12); })()","const o = { half: false, top: detail.half ? null : 1 }, [s, h] = await Promise.all([getTC('surf', o), getTC('hue', o)]); SURF.value = s || await getRGBA('surf', 14); HUE.value = h || await getRGBA('hue', 14, 1, true); })()"),
("import { SURF","import { HUE, SURF")]) if "import { SURF" in open(C).read() else print(open(C).read()[:900])
G='g3/gfx.js'
ed(G,[("export const getRGBA = async (name, d = 1, k = 1) => {","export const getRGBA = async (name, d = 1, k = 1, col = false) => {"),
("t.generateMipmaps = true; t.anisotropy = 1; t.needsUpdate = true; return t; };\nexport const getNoise","t.generateMipmaps = true; t.anisotropy = 1; if (col) t.colorSpace = T.SRGBColorSpace; t.needsUpdate = true; return t; };\nexport const getNoise"),
("  const f = FMT[kind][h.b],","  // the largest size may lie in a file of its own, for phones that can hold it\n  if (o.top && l[kind].includes(name + '_2k')) { try { const r2 = await fetch(`./${kind === 'astc' ? 'a' : 'b'}/${name}_2k.tc`); if (r2.ok) { const b2 = await r2.arrayBuffer(), n2 = new DataView(b2).getUint32(4, true), h2 = JSON.parse(new TextDecoder().decode(new Uint8Array(b2, 8, n2))); if (h2.b === h.b && h2.w === h.w * 2) m.unshift({ data: new Uint8Array(b2, 8 + n2, h2.m[0]), width: h2.w, height: h2.h, depth: h2.d || 1 }); } } catch (e) { } }\n  const f = FMT[kind][h.b],")])
