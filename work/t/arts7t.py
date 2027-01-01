exec(open('holy.py').read().split("if __name__")[0])
ev("void G.rpg.dbg.cross(true)");wait("G.rpg.dbg.rmNow()===G.rpg.dbg.holy()&&G.rpg.dbg.holy().on");G.step(6,30)
ev("window.GOTO=(b,k=.3)=>{const o=G.rpg.dbg.holy().isles().find(o=>o.id===b),h=G.rpg.dbg.hero();h.p.set(o.x,o.y+1,o.z+o.r*k);G.rpg.dbg.look(0,.2)};0")
ev("for(const k of ['banner','gain'])document.getElementById(k).style.visibility='hidden'");ev("GOTO('s_salaf')")
for i in range(60):
    G.step(.2,20);G.g.wait_for_timeout(150)
    if ev("G.rpg.dbg.mobs.some(m=>m.cp.isl&&m.cp.isl.id==='s_salaf')"): break
G.g.wait_for_timeout(1500)
for a,t in (('violet',.9),('abyss',1.4),('covenant',2.4),('genesis',1.9),('worms',1.5),('seals',.9),('elixir',1.3)):
    ev("(()=>{const D=G.rpg.dbg,h=D.hero(),m=D.mobs.find(m=>m.k==='salaf');h.inv=9e9;h.hp=100;h.p.set(m.p.x,m.p.y,m.p.z+12);m.al=99;m.st='wind';m.t=99;m.atk='%s';m.R=0;m.ex=0;m.hp=m.mx*.6;m.st2=1;D.look(0,.24)})()"%a);G.step(t,30);G.shot(a);print(a,ev("(()=>{const m=G.rpg.dbg.mobs.find(m=>m.k==='salaf');return [m.st,m.atk,m.t,G.rpg.dbg.mobs.length,G.rpg.dbg.hz.length]})()"));G.step(1.5,30)
# kill him: eye and skill
ev("(()=>{const D=G.rpg.dbg,m=D.mobs.find(m=>m.k==='salaf');G.rpg.save().wb=G.rpg.save().wb.filter(x=>x!=='salaf');m.wd=0;m.hp=1;h=D.hero();h.p.set(m.p.x,m.p.y,m.p.z+m.r+1.2);h.dir.set(0,0,-1);h.en=100;D.cast('dawn')})()")
G.step(5,30);G.g.wait_for_timeout(2500);G.step(2,30);print('beaten',ev("[G.rpg.save().wb,G.rpg.save().lk]"));ev("G.mv.y=0");G.step(1,30);G.shot('after')
ev("void G.rpg.dbg.cross(false)");wait("G.rpg.dbg.rmNow()===G.rpg.dbg.galaxy()&&G.rpg.dbg.galaxy().on");print('back ok');print(G.err[:5]);G.sheet('/home/claude/work/t/arts7.png',2,.75);G.end()
