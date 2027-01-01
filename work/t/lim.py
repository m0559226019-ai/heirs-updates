# what each drawn program asks of the phone: samplers, varyings, uniform vectors, before and after a waking
from h import *
import json
JS="""(()=>{const g=G.rn.getContext(),o=[];const P=G.rn.info.programs;for(const p of P){const h=p.program;const n=g.getProgramParameter(h,g.ACTIVE_UNIFORMS);let s=0,uv=0;for(let i=0;i<n;i++){const u=g.getActiveUniform(h,i);const t=u.type,z=u.size;if([g.SAMPLER_2D,g.SAMPLER_CUBE,g.SAMPLER_3D,g.SAMPLER_2D_ARRAY,g.SAMPLER_2D_SHADOW,g.SAMPLER_CUBE_SHADOW,g.SAMPLER_2D_ARRAY_SHADOW].includes(t))s+=z;else uv+=z*(t===g.FLOAT_MAT4?4:t===g.FLOAT_MAT3?3:1)}const fs=g.getShaderSource(p.fragmentShader)||'',vs=g.getShaderSource(p.vertexShader)||'';const v=new Set([...vs.matchAll(/^\\s*(?:flat\\s+)?(?:out|varying)\\s+(?:highp|mediump|lowp)?\\s*(\\w+)\\s+(\\w+)(\\[(\\d+)\\])?/gm)].map(m=>m[2]+':'+m[1]+(m[3]||'')));o.push([p.name+'/'+p.cacheKey.length,s,uv,v.size,g.getProgramParameter(h,g.ACTIVE_ATTRIBUTES),fs.length])}return JSON.stringify(o)})()"""
S=json.loads(PRO);S.update(q=60,act={},lv=17,rk=3,form=1,wk=3,eq=['pulse','snatch'],rl=None)
for lvl in (0,1,2,3):
    G=Game(780,360,lvl=lvl,save=json.dumps(S),init="localStorage.setItem('hm_arc','1')");ev=G.ev;D='G.rpg.dbg.';G.world();G.step(1,20);ev(f"{D}put(-150,60)");G.step(3,10);G.shot(f'b{lvl}')
    a={tuple(x) for x in json.loads(ev(JS))};ev(f"{D}hero().core=100;G.rpg.shift(1)");G.step(3,20);G.shot(f'f{lvl}');G.step(.2,10,True)
    b={tuple(x) for x in json.loads(ev(JS))}
    print(lvl,'programs',len(a),len(b),'max samplers',max(x[1] for x in b),'max unif',max(x[2] for x in b),'max vary',max(x[3] for x in b),'attr',max(x[4] for x in b));print(' new:',sorted(b-a,key=lambda x:-x[1])[:12])
    if lvl==3: print(' top',sorted(b,key=lambda x:-x[1])[:6],sorted(b,key=lambda x:-x[3])[:6])
    G.err and print(G.err)
    import cv2; a0=[cv2.imread(f) for f in G.names[-2:]];cv2.imwrite(f'c_l{lvl}.png',cv2.hconcat(a0));G.end()
cv2.imwrite('c1.png',cv2.vconcat([cv2.imread(f'c_l{i}.png') for i in range(4)]))
