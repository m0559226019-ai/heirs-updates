src=open('holy.py').read().split("if __name__")[0].replace("S=json.loads(PRO);","S=json.loads(PRO);S['gt']={'s_salaf':4200000,'s_lahab':9e8};",1)
exec(src)
ev("void G.rpg.dbg.cross(true)");wait("G.rpg.dbg.rmNow()===G.rpg.dbg.holy()&&G.rpg.dbg.holy().on");G.step(1,30)
ev("window.GOTO=(b,k=.6)=>{const o=G.rpg.dbg.holy().isles().find(o=>o.id===b),h=G.rpg.dbg.hero();h.p.set(o.x,o.y+1,o.z+o.r*k);h.inv=9e9;G.rpg.dbg.look(0,.12)};0")
def has(n=40):
    for i in range(n):
        G.step(.2,20);G.g.wait_for_timeout(150)
        if ev("G.rpg.dbg.mobs.some(m=>m.big&&m.st!=='die')"): return True
    return False
ev("GOTO('s_lahab')");print('old save, session clock 9e8 -> there?',has())
ev("(()=>{const m=G.rpg.dbg.mobs.find(m=>m.big);m.hp=1;G.rpg.dbg.hero().en=100;G.rpg.dbg.hero().inv=9e9})()")
for i in range(30):
    ev("(()=>{const D=G.rpg.dbg,m=D.mobs.find(m=>m.big&&m.st!=='die');if(!m)return;const h=D.hero();h.p.set(m.p.x,m.p.y,m.p.z+3);h.dir.set(0,0,-1);m.hp=1;m.inv=0;h.en=100;for(const k in D.cds)D.cds[k]=0;if(h.st==='idle')D.cast('dawn')})()");G.step(.4,30)
    if ev("G.rpg.save().wb.includes('lahab')"): break
G.step(4,30);print('fell',ev("[G.rpg.save().wb.includes('lahab'),G.rpg.save().gt.s_lahab-Date.now()]"));print('empty?',not has(8));print('says',ev("document.getElementById('toast').textContent"))
ev("window.D0=Date.now;Date.now=()=>D0()+181000;0");print('after 3 min ->',has(20),ev("document.getElementById('banner').innerText"));G.step(.5,30);G.shot('back')
print(G.err[:5]);G.sheet('/home/claude/work/t/back.png',1,.8);G.end()
