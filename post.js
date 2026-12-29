// The picture after the scene is drawn: smooth edges, contact shade, sun shafts, depth of field, glow, bent air, colour.
// The scene is drawn into one corner of a fixed picture, so its size can change at any moment without a hitch.
import * as T from 'three';
const VS = 'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}', geo = new T.BufferGeometry(); geo.setAttribute('position', new T.Float32BufferAttribute([-1, -1, 0, 3, -1, 0, -1, 3, 0], 3)); geo.setAttribute('uv', new T.Float32BufferAttribute([0, 0, 2, 0, 0, 2], 2));
export const makePost = (rn, scene, cam) => {
  const oc = new T.OrthographicCamera(-1, 1, 1, -1, 0, 1), quad = new T.Mesh(geo); quad.frustumCulled = false; const S2 = new T.Scene(); S2.add(quad); S2.matrixWorldAutoUpdate = false; quad.matrixAutoUpdate = false;
  const pass = (fs, un) => new T.ShaderMaterial({ uniforms: un, vertexShader: VS, fragmentShader: fs, depthTest: false, depthWrite: false }), go = (m, rt) => { quad.material = m; rn.setRenderTarget(rt); rn.render(S2, oc); };
  // small numbers with a wide range: a third of the memory traffic of full half floats
  const small = rn.extensions.has('EXT_color_buffer_float'), HF = small ? { type: T.HalfFloatType, internalFormat: 'R11F_G11F_B10F' } : { type: T.HalfFloatType }, rt = (o = {}) => new T.WebGLRenderTarget(4, 4, { ...HF, depthBuffer: false, generateMipmaps: false, ...o });
  const main = new T.WebGLRenderTarget(4, 4, { ...HF, generateMipmaps: false }); main.depthTexture = new T.DepthTexture(4, 4); main.depthTexture.type = T.UnsignedIntType;
  const P8 = { type: T.UnsignedByteType, format: T.RGBAFormat, internalFormat: null }, geoB = rt(), ray = rt(P8), bend = rt(P8), dn = [0, 1, 2, 3].map(() => rt()), up = [0, 1, 2].map(() => rt()), soft = [rt(), rt()];
  const px = () => ({ value: new T.Vector2() }), tex = () => ({ value: null }), rs = { value: 1 }, view = { nf: { value: new T.Vector2(.1, 900) }, tf: px() };
  const LIN = 'uniform vec2 nf;float lin(float d){return nf.x*nf.y/(nf.y-(nf.y-nf.x)*d);}';
  // half size: r contact shade, g open sky brightness, b distance
  const mG = pass(`uniform sampler2D tC,tD;uniform vec2 tf,px;uniform float ao,rs;varying vec2 u;${LIN}
    vec3 P(vec2 q){vec2 fp=px*.5;q=(floor(q*rs/fp)+.5)*fp;float z=lin(texture2D(tD,q).r);return vec3((q/rs*2.-1.)*tf*z,-z);}
    void main(){float d=texture2D(tD,u*rs).r;vec3 p=P(u);float z=-p.z,o=0.;
      if(ao>.5&&d<1.&&z<46.){vec3 r=P(u+vec2(px.x,0.))-p,l=p-P(u-vec2(px.x,0.)),t=P(u+vec2(0.,px.y))-p,b=p-P(u-vec2(0.,px.y));vec3 n=normalize(cross(abs(r.z)<abs(l.z)?r:l,abs(t.z)<abs(b.z)?t:b));
        float a=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))))*6.2832,R=.8+z*.018;vec2 k=.5/(tf*z);
        for(int i=0;i<6;i++){float f=(float(i)+.5)/6.,g=a+float(i)*2.4;vec3 v=P(clamp(u+vec2(cos(g),sin(g))*R*f*k,0.,.998))-p;float q=dot(v,v);o+=max(0.,dot(v,n)-.02-z*.0022)/(q+.06)*smoothstep(R*R*2.2,0.,q);}
        o=clamp(o*.36,0.,1.)*(1.-smoothstep(24.,46.,z));}
      vec3 c=clamp(texture2D(tC,u*rs).rgb,0.,8.);float s=d>=1.?1.:0.;float q=s*min(1.4,dot(c,vec3(.3,.5,.2)));if(!(q>=0.))q=0.;if(!(o>=0.))o=0.;gl_FragColor=vec4(o,q,min(z,500.),1.);}`, { tC: tex(), tD: tex(), tf: view.tf, nf: view.nf, px: px(), ao: { value: 1 }, rs });
  const mR = pass(`uniform sampler2D t;uniform vec2 sp;uniform float asp;varying vec2 u;void main(){vec2 d=(sp-u);float L=length(d*vec2(asp,1.));vec2 st=d*min(1.,.62/max(L,.001))/12.;float a=fract(52.98*fract(dot(gl_FragCoord.xy,vec2(.0671,.00584))));vec2 q=u+st*a;float s=0.,w=1.;for(int i=0;i<12;i++){vec2 e=q;if(e.x>0.&&e.x<1.&&e.y>0.&&e.y<1.){float g=texture2D(t,e).g;vec2 h=(e-sp)*vec2(asp,1.);s+=g*w*(.25+1.6*exp(-dot(h,h)*9.));}w*=.932;q+=st;}gl_FragColor=vec4(s/12.*smoothstep(1.7,.2,L)*.6);}`, { t: tex(), sp: { value: new T.Vector2(.5, .5) }, asp: { value: 2 } });
  // glow: soft-knee pick at quarter size, then a chain of small blurs going down and back up
  const mP = pass(`uniform sampler2D t;uniform vec2 px;uniform float th,rs;varying vec2 u;vec3 s(vec2 o){vec3 c=min(texture2D(t,min(u*rs+o*px,vec2(rs)-px)).rgb,vec3(14.));c=max(c,vec3(0.));return c/(1.+max(c.r,max(c.g,c.b))*.35);}void main(){vec3 c=(s(vec2(-1.,-1.))+s(vec2(1.,-1.))+s(vec2(-1.,1.))+s(vec2(1.,1.)))*.25;c/=(1.-min(.95,max(c.r,max(c.g,c.b))*.35));float m=max(c.r,max(c.g,c.b)),k=clamp(m-th+.25,0.,.5);k=k*k;c*=max(k,m-th)/max(m,1e-4);gl_FragColor=vec4(c,1.);}`, { t: tex(), px: px(), th: { value: 1.0 }, rs });
  const mD = pass('uniform sampler2D t;uniform vec2 px;uniform float rk;varying vec2 u;void main(){vec2 q=u*rk;vec3 c=texture2D(t,q).rgb*4.;c+=texture2D(t,q-px).rgb+texture2D(t,q+px).rgb+texture2D(t,q+vec2(px.x,-px.y)).rgb+texture2D(t,q-vec2(px.x,-px.y)).rgb;gl_FragColor=vec4(max(c,vec3(0.))/8.,1.);}', { t: tex(), px: px(), rk: { value: 1 } });
  const mU = pass('uniform sampler2D t,b;uniform vec2 px;uniform float k,kb;varying vec2 u;void main(){vec3 c=texture2D(t,u+vec2(-2.,0.)*px).rgb+texture2D(t,u+vec2(2.,0.)*px).rgb+texture2D(t,u+vec2(0.,2.)*px).rgb+texture2D(t,u+vec2(0.,-2.)*px).rgb+2.*(texture2D(t,u+px).rgb+texture2D(t,u-px).rgb+texture2D(t,u+vec2(px.x,-px.y)).rgb+texture2D(t,u-vec2(px.x,-px.y)).rgb);c=c/12.*k;if(kb>0.)c+=texture2D(b,u).rgb*kb;gl_FragColor=vec4(c,1.);}', { t: tex(), b: tex(), px: px(), k: { value: 1 }, kb: { value: 1 } });
  const U = { tC: tex(), tB: tex(), tG: tex(), tR: tex(), tS: tex(), tX: tex(), px: px(), hp: px(), rs, glow: { value: .70 }, aoK: { value: 1 }, rayK: { value: 0 }, rayC: { value: new T.Color('#ffe9c0') }, dof: { value: 0 }, foc: { value: 4 }, rng: { value: 3 }, sharp: { value: .42 }, blur: { value: 0 }, bc: { value: new T.Vector2(.5, .5) }, split: { value: 0 }, bendK: { value: 0 }, ink: { value: 0 }, inkC: { value: new T.Color('#ff5470') }, vig: { value: .18 }, asp: { value: 2 }, fade: { value: 0 }, fadeC: { value: new T.Color('#05020a') }, cold: { value: 0 }, dark: { value: 0 }, grain: { value: 0 }, tm: { value: 0 }, wash: { value: new T.Vector4(1, 1, 1, 0) } };
  const mF = pass(`uniform sampler2D tC,tB,tG,tR,tS,tX;uniform vec2 px,hp,bc;uniform float rs,glow,aoK,rayK,dof,foc,rng,sharp,blur,split,bendK,ink,vig,asp,fade,cold,dark,grain,tm;uniform vec3 rayC,inkC,fadeC;uniform vec4 wash;varying vec2 u;
    vec3 S(vec2 q){return texture2D(tC,clamp(q*rs,px*.5,vec2(rs)-px*.5)).rgb;}float Y(vec3 c){float m=max(c.r,max(c.g,c.b));return dot(c,vec3(.3,.59,.11))/(1.+m);}
    // edges smoothed along their own direction, then a touch of crispness that never overshoots
    vec3 aa(vec2 q){vec2 p=px/rs;vec3 m=S(q),a=S(q+vec2(-.5,-.5)*p),b=S(q+vec2(.5,-.5)*p),c=S(q+vec2(-.5,.5)*p),d=S(q+vec2(.5,.5)*p);float lm=Y(m),la=Y(a),lb=Y(b),lc=Y(c),ld=Y(d),lo=min(lm,min(min(la,lb),min(lc,ld))),hi=max(lm,max(max(la,lb),max(lc,ld)));vec3 av=(a+b+c+d)*.25;
      if(hi-lo<max(.016,hi*.10)){vec3 mn=min(m,min(min(a,b),min(c,d))),mx=max(m,max(max(a,b),max(c,d)));return clamp(m+(m-av)*sharp*1.6,mn*.95,mx*1.05);}
      vec2 dr=vec2(-((la+lb)-(lc+ld)),(la+lc)-(lb+ld));float rc=1./(min(abs(dr.x),abs(dr.y))+max((la+lb+lc+ld)*.03125,.0078));dr=clamp(dr*rc,-6.,6.)*p;vec3 A=.5*(S(q+dr*(1./3.-.5))+S(q+dr*(2./3.-.5))),B=A*.5+.25*(S(q-dr*.5)+S(q+dr*.5));float l=Y(B);return l<lo||l>hi?A:B;}
    void main(){vec2 q=u,d=u-.5;vec3 c;if(bendK>0.){vec4 x=texture2D(tX,u);q=clamp(u+(x.rg-.5)*bendK*vec2(1./asp,1.),0.,1.);}
      if(blur>.004){c=vec3(0.);float w=0.;vec2 e=u-bc;float j=fract(sin(dot(gl_FragCoord.xy,vec2(12.98,78.23)))*43758.5)*.16;for(int i=0;i<6;i++){float k=(float(i)+j*6.)/6.;float o=1.-k*.5;c+=S(q-e*k*blur)*o;w+=o;}c/=w;}else c=aa(q);
      if(split>.002){vec2 o=d*split;c.r=mix(c.r,S(q+o).r,.85);c.b=mix(c.b,S(q-o).b,.85);}
      c=clamp(c,0.,24.);
      if(aoK>0.||dof>.01){vec3 g=(texture2D(tG,q+hp*vec2(-.75,-.75)).rgb+texture2D(tG,q+hp*vec2(.75,-.75)).rgb+texture2D(tG,q+hp*vec2(-.75,.75)).rgb+texture2D(tG,q+hp*vec2(.75,.75)).rgb)*.25;float L0=dot(c,vec3(.3,.55,.15));c*=mix(vec3(1.),vec3(.56,.55,.74),clamp(g.r*1.2,0.,1.)*aoK*(1.-smoothstep(.85,1.5,L0)));
        if(dof>.01){float k=clamp((abs(g.b-foc)-rng*.35)/(rng+g.b*.25),0.,1.)*dof;c=mix(c,texture2D(tS,q).rgb,k*k*(3.-2.*k));}}
      if(dark>0.){float l=dot(c,vec3(.3,.55,.15));c=mix(c,vec3(l)*vec3(.10,.10,.20)+c*smoothstep(1.,2.2,l)*.9,dark);}
      c*=1.05;c+=texture2D(tB,q).rgb*glow;if(rayK>.001)c+=rayC*texture2D(tR,q).r*1.667*rayK;if(!(c.r+c.g+c.b>=0.))c=vec3(0.);
      // a film-like shoulder that keeps colours rich
      float m=max(c.r,max(c.g,c.b));vec3 sh=c/(1.+max(0.,m-.72)*.92);c=mix(c,mix(sh,vec3(1.)-exp(-c*1.2),.35),smoothstep(.45,1.2,m));
      float l=dot(c,vec3(.2126,.7152,.0722));c=mix(vec3(l),c,1.12-cold*.32);c+=vec3(.014,.006,-.012)*smoothstep(.35,.9,l)+vec3(.004,.008,.022)*(1.-smoothstep(.0,.35,l));c=mix(c,c*vec3(.80,.95,1.22),cold);c=mix(c,wash.rgb*(.25+l*1.1),wash.a);c=clamp(c,0.,1.);c=mix(c,c*c*(3.-2.*c),.08);
      c=mix(c,c*c*(3.-2.*c),.08);vec2 e=d*vec2(min(asp,2.)*.62,1.);c*=1.-vig*smoothstep(.30,.95,length(e));
      vec3 s=mix(c*12.92,1.055*pow(max(c,vec3(1e-5)),vec3(.41666))-.055,step(.0031308,c));float gr=fract(sin(dot(gl_FragCoord.xy+tm*61.,vec2(12.9898,78.233)))*43758.5)-.5;s+=gr*max(grain,.006);
      if(ink>0.){float q2=dot(s,vec3(.3,.59,.11)),t=smoothstep(.36,.42,q2);vec3 k=ink>1.5?mix(vec3(1.),vec3(.03,.0,.05),t):mix(vec3(.03,.0,.05),vec3(1.),t);k=mix(k,inkC,smoothstep(.70,.78,q2)*(1.-smoothstep(.86,.92,q2)));s=k;}
      gl_FragColor=vec4(mix(s,fadeC,fade),1.);}`, U);
  let w = 4, h = 4, o = { ao: 1, ray: 1 }; const sv = new T.Vector3(), sun = new T.Vector3(18, 34, 14), bendS = new T.Scene(); bendS.matrixWorldAutoUpdate = true; const black = new T.Color(0, 0, 0), mid = new T.Color(.5, .5, 0);
  const D = (src, dst, x, y, rk = 1) => { mD.uniforms.t.value = src.texture || src; mD.uniforms.px.value.set(x, y); mD.uniforms.rk.value = rk; go(mD, dst); }, B = (src, base, dst, x, y, k, kb) => { mU.uniforms.t.value = src.texture; mU.uniforms.b.value = base ? base.texture : null; mU.uniforms.px.value.set(x, y); mU.uniforms.k.value = k; mU.uniforms.kb.value = kb; go(mU, dst); };
  return { U, main, sun, bendS, get w() { return main.viewport.z; }, get h() { return main.viewport.w; },
    size(W, H) { w = W; h = H; main.setSize(w, h); const q = (r, k) => r.setSize(Math.max(2, Math.round(w / k)), Math.max(2, Math.round(h / k))); q(geoB, 2); q(ray, 8); q(bend, 4); dn.forEach((r, i) => q(r, 4 << i)); up.forEach((r, i) => q(r, 4 << i)); soft.forEach(r => q(r, 4)); this.scale(rs.value); },
    scale(k) { const a = Math.max(8, Math.round(w * k / 2) * 2), b = Math.max(8, Math.round(h * k / 2) * 2); rs.value = a / w; main.viewport.set(0, 0, a, Math.round(h * a / w)); main.scissor.copy(main.viewport); main.scissorTest = true; },
    rich(v) { o = { ...o, ...v }; },
    // run every step once, the rarely used ones too
    warm() { const d = U.dof.value, r = U.rayK.value, q = o, v = bendS.children.map(c => c.visible); U.dof.value = .5; U.rayK.value = .5; o = { ao: 1, ray: 1 }; bendS.children.forEach(c => c.visible = true); go(mR, ray); this.render(); bendS.children.forEach((c, i) => c.visible = v[i]); U.dof.value = d; U.rayK.value = r; o = q; },
    render() { const r = rs.value; rn.setRenderTarget(main); rn.clear(); rn.render(scene, cam); const ty = Math.tan(cam.fov * Math.PI / 360); view.tf.value.set(ty * cam.aspect, ty); view.nf.value.set(cam.near, cam.far); const t = main.texture, dof = U.dof.value > .01;
      sv.copy(sun).normalize().multiplyScalar(400).add(cam.position).project(cam); const vis = o.ray && U.rayK.value > .02 && sv.z < 1 && Math.abs(sv.x) < 1.6 && Math.abs(sv.y) < 1.8;
      if (o.ao || vis || dof) { mG.uniforms.tC.value = t; mG.uniforms.tD.value = main.depthTexture; mG.uniforms.px.value.set(2 / w, 2 / h); mG.uniforms.ao.value = o.ao ? 1 : 0; go(mG, geoB); } if (vis) { mR.uniforms.t.value = geoB.texture; mR.uniforms.sp.value.set(sv.x * .5 + .5, sv.y * .5 + .5); mR.uniforms.asp.value = w / h; go(mR, ray); }
      if (dof) { D(t, soft[0], 1.6 / w, 1.6 / h, r); B(soft[0], null, soft[1], 4 / w, 4 / h, 1, 0); }
      mP.uniforms.t.value = t; mP.uniforms.px.value.set(1 / w, 1 / h); go(mP, dn[0]); for (let i = 1; i < 4; i++) D(dn[i - 1], dn[i], (2 << i) / w, (2 << i) / h); let last = dn[3]; for (let i = 2; i >= 0; i--) { B(last, dn[i], up[i], (4 << i) / w, (4 << i) / h, .95, 1); last = up[i]; }
      let bent = false; for (const c of bendS.children) if (c.visible) { bent = true; break; } if (bent) { rn.setRenderTarget(bend); rn.setClearColor(mid, 1); rn.clear(true, false, false); rn.setClearColor(black, 1); const sc = scene.fog; rn.render(bendS, cam); }
      U.tC.value = t; U.tB.value = up[0].texture; U.tG.value = geoB.texture; U.tR.value = ray.texture; U.tS.value = soft[1].texture; U.tX.value = bend.texture; U.px.value.set(1 / w, 1 / h); U.hp.value.set(2 / w, 2 / h); U.aoK.value = o.ao ? 1 : 0; U.bendK.value = bent ? .16 : 0; const r0 = U.rayK.value; U.rayK.value = vis ? r0 : 0; go(mF, null); U.rayK.value = r0; } };
};
