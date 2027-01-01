p='g3/earth.js';s=open(p).read()
i=s.index("  vec4 pick2(sampler2DArray t");j=s.index("    float rk=smoothstep(.86,.70",i)
s=s[:i]+'''  vec4 pick2(sampler2DArray t,vec2 p,float l,float s,float ld,float k){if(k<.02)return textureLod(t,vec3(p*s,l),ld+log2(s));vec2 q=vec2(p.x*.80-p.y*.60,p.x*.60+p.y*.80)*.71+.37;vec4 b=textureLod(t,vec3(q*s,l),ld+log2(s*.71));if(k>.98)return b;return mix(textureLod(t,vec3(p*s,l),ld+log2(s)),b,k);}
  void main(){vec3 N=normalize(vN),N0=N;vec2 p=wp.xz;vec2 q1=dFdx(p),q2=dFdy(p);float l1=dot(q1,q1),l2=dot(q2,q2),ld=TXL+.5*log2(mix(min(l1,l2),max(l1,l2),.34)+1e-9);vec3 tc=cameraPosition-wp;float z=length(tc);vec4 n1=texture2D(nz,p*.0123),n2=texture2D(nz,p*.094);float near=1.-smoothstep(26.,130.,z);
    vec3 VD=tc/z,b=vCo*(.80+.42*n1.r)*(.92+.18*n2.r);float ru=.88,k2=smoothstep(.46,.54,n1.b*.6+n2.b*.4);float g=1.,sa=smoothstep(.30,.62,vW.y+(n2.g-.5)*.5),sn=smoothstep(.30,.62,vW.z+(n2.g-.5)*.5);g=max(0.,1.-sa-sn);vec4 t=vec4(.5,.5,0.,0.);
    // trodden ways first: where the stone or the soil covers everything, nothing under it is worked out
    float ph=vW.x,e=0.,r1=.85;vec3 dc=vec3(0.);vec4 s1=vec4(.5,.5,.5,0.);if(ph>.04){e=smoothstep(.36,.60,ph*1.05+(n2.g-.5)*.55+(n1.g-.5)*.35);float sl=vW.w,q=sl>.05?smoothstep(.35,.60,sl+(n2.r-.5)*.5):0.;vec4 h1=vec4(.5,.5,.5,.85);if(q<.99){s1=pick2(surf,p,1.,.20,ld,k2);h1=pick2(hue,p,1.,.20,ld,k2);}dc=mix(dirt,vCo*1.35+.02,vP)*(.84+.36*n1.g)*h1.rgb*2.;r1=h1.a;
      if(q>.01){vec2 p0=p;if(near>.3){float hh=textureLod(surf,vec3(p*.30,10.),ld-1.7).b;p-=VD.xz/max(VD.y,.35)*(.5-hh)*.10*near;}vec4 f=LY(10.,.30),h2=LH(10.,.30);p=p0;
          #ifdef TILE
          float cr=length(p-ctr.xy);if(cr<ctr.z){float ck=smoothstep(ctr.z,ctr.z-.12,cr);vec4 k=textureLod(surf,vec3((p-ctr.xy)*.36,11.),ld-1.47),kh=textureLod(hue,vec3((p-ctr.xy)*.36,11.),ld-1.47);f=mix(f,k,ck);h2=mix(h2,kh,ck);vec3 tl=mix(vec3(.03,.16,.24),vec3(.72,.55,.30),smoothstep(.3,.9,k.a));dc=mix(dc,mix(slab,tl,.85*ck)*h2.rgb*2.,q);r1=mix(r1,h2.a,q);}else
          #endif
          {dc=mix(dc,mix(dc*.85,mix(slab,vCo*2.+.04,vP*.6)*h2.rgb*2.,smoothstep(.05,.35,f.a)),q);r1=mix(r1,h2.a,q);}s1=mix(s1,f,q);}
      e=clamp(smoothstep(.30,.70,e+(s1.b-.42)*1.1*(1.-abs(e*2.-1.))),0.,1.);}
    if(e<.99){if(g>.01){vec4 s=pick2(surf,p,0.,.205,ld,k2);vec3 h=pick2(hue,p,0.,.205,ld,k2).rgb*2.;b=mix(b,b*h*mix(vec3(.80,.94,.94),vec3(1.20,1.06,.74),n2.g*.6+n1.g*.4),g);t+=vec4((s.rg-.5)*1.1,s.b,0.)*g;}if(sa>.01){vec4 s=pick2(surf,p,3.,.15,ld,k2),h=pick2(hue,p,3.,.15,ld,k2);b*=mix(vec3(1.),h.rgb*2.,sa);ru=mix(ru,h.a,sa);t+=vec4((s.rg-.5)*1.35,s.b*.9+.05,0.)*sa;}if(sn>.01){vec4 s=LY(4.,.13),h=LH(4.,.13);b*=mix(vec3(1.),h.rgb*2.,sn);ru=mix(ru,h.a,sn);t+=vec4((s.rg-.5)*1.3,s.b*.9+.06,0.)*sn;}}
    if(e>.004){b=mix(b,dc,e);ru=mix(ru,r1,e);t=mix(t,vec4(.5+(s1.rg-.5)*1.35,s1.b,0.),e);}
'''+s[j:]
open(p,'w').write(s)
