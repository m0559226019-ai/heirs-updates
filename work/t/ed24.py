from ed4 import ed
p='g3/flora.js';s=open(p).read()
def r(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:90]);s=s.replace(a,b)
r("vec3 leafy(vec3 t,vec3 N,vec3 V,vec2 s,float sh){vec3 b=t*ti*mix(","vec3 leafy(vec3 t,vec3 N,vec3 V,vec2 s,float sh){\n#ifdef SNOW\nfloat sn=smoothstep(.02,.55,N.y+(dot(t,vec3(.6))-.12)*1.4)*smoothstep(.1,.5,s.x);t=mix(t,vec3(.92,1.02,1.10),sn);\n#endif\nvec3 b=t*ti*mix(")
r("pine2: ['#c0d8bc', '#98b880', .30, '#6b5444'],","pine2: ['#c0d8bc', '#98b880', .30, '#6b5444'], spine: ['#c8dcd4', '#a8c0b0', .16, '#6b5a50'], spine2: ['#d0e2dc', '#b0c8b8', .16, '#6b5a50'],")
r("m = new T.ShaderMaterial({ side: T.DoubleSide, uniforms: share({ map: { value: leafT }, ti: C(a)","m = new T.ShaderMaterial({ side: T.DoubleSide, defines: k.startsWith('spine') ? { SNOW: 1 } : {}, uniforms: share({ map: { value: leafT }, ti: C(a)")
r("const lm = new T.ShaderMaterial({ side: T.DoubleSide, uniforms: { map: { value: leafT }, ti: C('#fff') }, vertexShader: 'attribute float sh;varying vec2 u;varying float s;void main(){u=uv;s=sh;","const lm = new T.ShaderMaterial({ side: T.DoubleSide, uniforms: { map: { value: leafT }, sn: { value: 0 } }, vertexShader: 'attribute float sh;varying vec2 u;varying float s,ny;void main(){u=uv;s=sh;ny=normal.y;")
r("fragmentShader: 'uniform sampler2D map;varying vec2 u;varying float s;void main(){vec4 t=texture2D(map,u);if(t.a<.42)discard;gl_FragColor","fragmentShader: 'uniform sampler2D map;uniform float sn;varying vec2 u;varying float s,ny;void main(){vec4 t=texture2D(map,u);if(t.a<.42)discard;t.rgb=mix(t.rgb,vec3(.92,1.02,1.10),sn*smoothstep(.02,.55,ny+(dot(t.rgb,vec3(.6))-.12)*1.4)*smoothstep(.1,.5,s));gl_FragColor")
r("for (const k of F.names) { const f = F.kinds[k], a = new T.Mesh(f.l[0], lm)","for (const k of F.names) { lm.uniforms.sn.value = k.startsWith('spine') ? 1 : 0; const f = F.kinds[k], a = new T.Mesh(f.l[0], lm)")
r("if (!k.startsWith('bush')) F.names.push(k); }","if (!k.startsWith('bush')) F.names.push(k); if (k.startsWith('pine')) { const f = F.kinds[k]; add('s' + k, f.l, f.w, f.h, f.r, 0, 0); F.names.push('s' + k); } }")
open(p,'w').write(s)
