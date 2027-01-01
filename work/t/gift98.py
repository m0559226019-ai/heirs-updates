exec(open('holy.py').read().split("if __name__")[0])
ev("void G.rpg.dbg.cross(true)");wait("G.rpg.dbg.rmNow()===G.rpg.dbg.holy()&&G.rpg.dbg.holy().on");G.step(6,30)
ev("window.GOTO=(b,k=.3)=>{const o=G.rpg.dbg.holy().isles().find(o=>o.id===b),h=G.rpg.dbg.hero();h.p.set(o.x,o.y+1,o.z+o.r*k);G.rpg.dbg.look(0,.2)};0")
ev("for(const k of ['banner','gain'])document.getElementById(k).style.visibility='hidden'");ev("GOTO('s_salaf')")
for i in range(60):
    G.step(.2,20);G.g.wait_for_timeout(150)
    if ev("G.rpg.dbg.mobs.some(m=>m.cp.isl&&m.cp.isl.id==='s_salaf')"): break
G.g.wait_for_timeout(1500)
# kill him: eye and skill
ev("(()=>{const D=G.rpg.dbg,m=D.mobs.find(m=>m.k==='salaf');G.rpg.save().wb=G.rpg.save().wb.filter(x=>x!=='salaf');m.wd=0;m.hp=1;h=D.hero();h.p.set(m.p.x,m.p.y,m.p.z+m.r+1.2);h.dir.set(0,0,-1);h.en=100;D.cast('dawn')})()")

for i in range(40):
    G.step(.1,30)
    if ev("G.rpg.save().wb.includes('salaf')"): print('dead at',i);break
G.g.wait_for_timeout(700);D9=0
ev("window.HD=()=>{const h=G.rpg.dbg.hero();G.rpg.dbg.look(0,.10)};HD();0")
for t in [.6,1.2,1.7,2.2,2.5,2.75,3.0]: G.step(t-D9,30);D9=t;G.shot('gift%.1f'%t)
G.step(3,30);G.g.wait_for_timeout(5000);G.step(1,30);G.shot('note');print('beaten',ev("[G.rpg.save().wb,G.rpg.save().lk]"),ev("G.mode()"))
print(G.err[:5]);G.sheet('/home/claude/work/t/gift98.png',2,.75);G.end()
