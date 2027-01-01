exec(open('holy.py').read().split("if __name__")[0])
import sys
ev("void G.rpg.dbg.cross(true)");wait("G.rpg.dbg.rmNow()===G.rpg.dbg.holy()&&G.rpg.dbg.holy().on");G.step(6,30)
ev("window.GOTO=(b,k=.3)=>{const o=G.rpg.dbg.holy().isles().find(o=>o.id===b),h=G.rpg.dbg.hero();h.p.set(o.x,o.y+1,o.z+o.r*k);G.rpg.dbg.look(0,.12)};0");ev("document.querySelectorAll('body>*').forEach(e=>{if(!e.querySelector('canvas')&&e.tagName!=='CANVAS')e.style.visibility='hidden'});document.getElementById('wh').style.visibility='hidden'")
for b in ['s_salaf','s_lahab','s_jalid','s_jabal','s_riyah','s_zalam','s_zaman']:
    ev(f"GOTO('{b}')")
    for i in range(40):
        G.step(.2,20);G.g.wait_for_timeout(150)
        if ev("G.rpg.dbg.mobs.some(m=>m.cp.isl&&m.cp.isl.id==='%s')"%b): break
    ev("G.rpg.dbg.hero().inv=9e9");G.step(.6,30)
    ev("(()=>{const m=G.rpg.dbg.mobs.find(m=>m.cp.isl&&m.cp.isl.id==='%s'),h=G.rpg.dbg.hero(),d=m.dir,s=[d.z,-d.x];h.m.root.visible=false;window.FC=[m.p.x+d.x*7.4+s[0]*2.4,m.p.y+4.2,m.p.z+d.z*7.4+s[1]*2.4,m.p.x,m.p.y+3.6,m.p.z,50]})()"%b)
    G.shot(b);ev("window.FC=null;G.rpg.dbg.clearMobs()")
print(G.err[:4]);G.sheet('/home/claude/work/t/holy2.png',3,.62);G.end()
