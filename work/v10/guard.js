// The guard: a shell of light that ripples where it is struck.
import * as T from 'three';
import { clock } from './gfx.js';
const G = new T.SphereGeometry(1.22, 30, 20);
export const makeBubble = scene => { const U = { c: { value: new T.Color('#8fe8ff') }, k: { value: 0 }, t: clock, h: { value: new T.Vector3(0, 0, 1) }, ht: { value: 9 } };
  const m = new T.Mesh(G, new T.ShaderMaterial({ uniforms: U, transparent: true, depthWrite: false, blending: T.AdditiveBlending, side: T.DoubleSide,
    vertexShader: 'varying vec3 n,v,l;void main(){l=position;vec4 p=modelViewMatrix*vec4(position,1.);n=normalize(normalMatrix*normal);v=normalize(-p.xyz);gl_Position=projectionMatrix*p;}',
    fragmentShader: `uniform vec3 c,h;uniform float k,t,ht;varying vec3 n,v,l;
float hex(vec2 p){p*=vec2(1.,.577);vec2 a=mod(p,vec2(1.,1.154))-vec2(.5,.577),b=mod(p-vec2(.5,.577),vec2(1.,1.154))-vec2(.5,.577);vec2 g=dot(a,a)<dot(b,b)?a:b;g=abs(g);return max(g.x,dot(g,vec2(.5,.866)));}
void main(){vec3 q=normalize(l);float f=pow(1.-abs(dot(normalize(n),v)),2.4),e=smoothstep(.40,.5,hex(vec2(atan(q.x,q.z)*2.6,q.y*4.6)));float d=acos(clamp(dot(q,normalize(h)),-1.,1.)),r=smoothstep(.34,.0,abs(d-ht*4.6))*exp(-ht*3.2),near=smoothstep(1.5,.0,d)*exp(-ht*4.);float a=f*.95+e*(.10+.9*near)+r*1.5+near*.55;a*=.72+.28*sin(l.y*9.-t*5.);gl_FragColor=vec4(mix(c,vec3(1.),clamp(f*.35+r*.6+near*.5,0.,1.))*a*k*1.35,1.);}` })); m.visible = false; m.renderOrder = 4; m.frustumCulled = false; scene.add(m); let up = 0;
  return { m, hit(x, y, z) { U.h.value.set(x, y, z); U.ht.value = 0; }, step(on, p, c, dt, big = 1) { up += ((on ? 1 : 0) - up) * Math.min(1, dt * (on ? 22 : 12)); U.ht.value += dt; const k = Math.max(up, Math.exp(-U.ht.value * 5) * (U.ht.value < 1 ? .8 : 0)); m.visible = k > .02; if (!m.visible) return; U.k.value = k; U.c.value.set(c); m.position.copy(p); m.position.y += 1.02 * big; m.scale.setScalar(big * (.86 + .14 * up)); }, free() { scene.remove(m); m.material.dispose(); } }; };
