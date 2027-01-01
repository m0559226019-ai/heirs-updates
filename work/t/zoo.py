"""python3 zoo.py OUT lord,lord,... [mob:imp,...] : every beast where it lives in the game, one picture each"""
import os,sys,json; os.environ['GDIR']='/home/claude/work/v10'; os.environ['FCAM']='1'
from h import *
from fgt import S0
S=S0(62);S['eat']=5;S['hr']=9.0;G=Game(480,400,lvl=0,save=json.dumps(S));G.g.set_default_timeout(0);G.world();G.ev('G.lowres=0')
G.ev("(()=>{const s=document.createElement('style');s.textContent='body *:not(canvas):not(style){visibility:hidden!important}canvas#c{visibility:visible!important}';document.head.append(s);const D=G.rpg.dbg;for(const q of D.camps)q.t=1e15;D.clearMobs();D.put(%s);})()"%os.environ.get('AT','150,-96')); G.step(.5)
for k in sys.argv[2].split(','):
    mob=k.startswith('.'); k=k.strip('.')
    G.ev("""(async()=>{window.rdy=0;const c=await import('./cast.js'),mm=await import('./mobs.js');const D=G.rpg.dbg,k='%s',mob=%d;if(!mob&&!D.BEAST[k])D.BEAST[k]={m:mm.GIANT[k].md,g:'valley',n:k,lv:60};const H=D.hero();const cp=mob?{x:H.p.x,z:H.p.z-9,r:'%s',n:1,ks:[k],lv:30,tmp:'co',on:true,t:0}:{...D.BEAST[k],x:H.p.x,z:H.p.z,r:D.BEAST[k].g,beast:k,nm:D.BEAST[k].n,n:1,ks:[D.BEAST[k].m],lv:60,tmp:'co',on:true,t:0};const n=mm.mobModel(k,mob?null:k);await c.need([n]);D.clearMobs();D.spawnMob(cp,0);window.MB=D.mobs[D.mobs.length-1];const bb=mm.GIANT[k]||{};window.HH=mob?1.2:bb.h;MB.p.copy(H.p);MB.p.z-=mob?6:HH*3.1;H.hp=1e9;window.rdy=1;})()"""%(k,mob,os.environ.get('RG','valley')));G.g.wait_for_function('!!window.rdy',timeout=60000)
    for i in range(24): G.ev("(()=>{G.rpg.dbg.hero().hp=1e9;MB.st='idle';MB.t=0;MB.v.set(0,0,0);MB.dir.set(.55,0,.83).normalize();G.once(1/30,false);})()")
    G.ev("(()=>{const m=MB.p,d=HH*3.1,g=G.rpg.dbg.LY;let ex=m.x-d*.05,ez=m.z+d,ey=m.y+HH*.9;const gy=g(ex,ez)+.4;if(ey<gy)ey=gy;window.FC=[ex,ey,ez,m.x,m.y+HH*.85+(MB.fy||0),m.z,42];})()"); G.step(.07); G.shot(k)
    if G.err: print(k,G.err[-1]); G.err.clear()
G.sheet(sys.argv[1],int(os.environ.get('C',5)))
