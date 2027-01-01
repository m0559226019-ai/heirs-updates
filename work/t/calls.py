from h import *
G=Game(900,410,lvl=1,save=PRO);ev=G.ev;D='G.rpg.dbg.';ev('G.lowres=1');G.world();G.step(1,30)
for n,(x,z,y) in {'village':(8,58,.4),'village2':(-20,70,2.2),'caravan':(430,175,.3),'port':(100,492,3.6),'camp':(-340,200,3.1),'abbey':(-130,-380,3.2),'fire':(300,-285,.2),'field':(-150,60,.3),'ramk':(72,295,0)}.items():
    ev(f"({D}put({x},{z}),{D}look({y},.12))");G.step(1.2,20);G.g.wait_for_timeout(200);G.step(.4,20)
    r=ev("(()=>{const o=[];for(const l of [1,2]){G.setLvl(l);for(let i=0;i<12;i++)G.once(.016,false);G.once(.016,true);G.once(.016,true);G.rn.info.autoReset=false;G.rn.info.reset();G.once(.016,true);o.push(G.rn.info.render.calls+' / '+(G.rn.info.render.triangles/1000|0)+'k');G.rn.info.autoReset=true}return o})()");print(n,r,flush=True)
print(G.err);G.end()
