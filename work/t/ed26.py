p='g3/flora.js';s=open(p).read()
i=s.index("const V = `attribute float sh;");j=s.index("const KIND = {",i);old=s[i:j]
a=old.index("// light falls on a leaf");b=old.index("const FR = ");LIT=old[a:b]
new='''// light falls on a leaf, glows through it from behind, and dims toward the heart of the crown. Worked out at the corners of
// each spray, so a wood of many thousand leaves costs one look at a picture for each point of the screen
const LIT = `uniform vec3 ti;uniform vec4 tv;
vec3 leafy(vec3 N,vec3 V,vec2 s,float sh){vec3 b=ti*mix(vec3(.90,.96,1.05),vec3(1.16,1.06,.80),s.y)*(1.+tv.w*(s.y-.5));float d=s.x,nl=dot(N,sun),l=smoothstep(-.35,.85,nl)*mix(.45,1.,smoothstep(.05,.7,d))*sh,ao=smoothstep(-.05,.75,d);vec3 c=amb(N,ao)*(.55+.55*ao)+sunC*l*1.05;float tr=pow(max(dot(-V,sun),0.),2.5);c+=tv.rgb*sunC*(tr*1.15+.16*smoothstep(.2,-.6,nl))*sh*(.35+.65*d);vec3 H=normalize(sun+V);c+=sunC*pow(max(dot(N,H),0.),18.)*.35*sh*d;return b*c;}`;
const V = `attribute float sh;varying vec2 u;varying vec3 va,vh;varying vec2 vz;${NOISE}${HAZE}${SHADE}${LITE}${LIT}${WIND}
void main(){u=uv;mat4 M=modelMatrix;
#ifdef USE_INSTANCING
M=modelMatrix*instanceMatrix;
#endif
vec4 o=M*vec4(0.,0.,0.,1.);vec2 s=vec2(sh,fract(sin(o.x*12.9898+o.z*78.233)*43758.5453));vec3 p=blow(position,o);p+=normal*sin(time*3.6+p.x*2.+p.y*3.+o.x)*.022;vec4 q=M*vec4(p,1.);vec3 w=q.xyz,N=normalize(mat3(M)*normal),tc=cameraPosition-w;float z=length(tc);
#ifdef SNOW
s.y=s.y*.5+.25;
#endif
vec3 F=haze(vec3(0.),w);float f=haze(vec3(1.),w).r-F.r;va=leafy(N,tc/z,s,mix(1.,shadeS(w+N*.35),.80)*(1.-cloudS(w.xz)))*f;vh=F;vz=vec2(z,s.x*.72+N.y*.26);gl_Position=projectionMatrix*viewMatrix*q;}`;
const FR = `uniform sampler2D map,nz;varying vec2 u;varying vec3 va,vh;varying vec2 vz;
void main(){vec4 t=texture2D(map,u);if(t.a<.42)discard;if(vz.x<5.5&&texture2D(nz,gl_FragCoord.xy/256.).a>smoothstep(1.6,5.5,vz.x))discard;
#ifdef SNOW
t.rgb=mix(t.rgb,vec3(.98,1.10,1.26),smoothstep(.30,.72,vz.y+(dot(t.rgb,vec3(.6))-.12)*2.2)*.94);
#endif
gl_FragColor=vec4(t.rgb*va+vh,1.);}`;
'''
s=s[:i]+new+s[j:]
def r(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:90]);s=s.replace(a,b)
r("vec3 c=leafy(t.rgb*t.rgb*tc2,normalize(n),v/z,vec2(.80,r),mix(1.,shadeS(w),.6)*(1.-cloudS(w.xz)));","vec3 c=t.rgb*t.rgb*tc2*leafy(normalize(n),v/z,vec2(.80,r),1.-cloudS(w.xz));")
open(p,'w').write(s)
