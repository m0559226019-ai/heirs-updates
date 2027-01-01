import os; os.environ['GDIR']='/home/claude/work/v10'; os.environ['FCAM']='1'
from h import *
from fgt import S0
import sys,json
S=S0(62);S['eat']=5;S['hr']=8.2;G=Game(1100,620,lvl=0,save=json.dumps(S));G.g.set_default_timeout(0);G.world();G.ev('G.lowres=0')
G.ev("""(()=>{const D=G.rpg.dbg;for(const q of D.camps)q.t=1e15;const B0=({...D.BEAST.kirin,m:"draco",n:"x",g:"frost",x:-430*2.5,z:-560*2.5});D.put(B0.x,B0.z+26);const cp={...B0,x:B0.x,z:B0.z,r:B0.g,beast:'draco',nm:B0.n,n:1,ks:[B0.m],lv:66,tmp:'co',on:true,t:0};window.CP=cp;window.SP=D.spawn||D.spawnMob;})()""")

G.ev("""(async()=>{const c=await import('./cast.js');await c.need(['draco']);const D=G.rpg.dbg;D.clearMobs();D.spawnMob(CP,0);window.MB=D.mobs.find(m=>m.big);MB.p.copy(D.hero().p);MB.p.z-=24;D.hero().hp=1e9;window.rdy=1;})()""");G.g.wait_for_function('!!window.rdy')
def cam(yaw,p,d,h,fov=38,side=0): G.ev(f"(()=>{{const m=MB.p,y=Math.atan2(MB.dir.x,MB.dir.z)+{yaw},g=G.rpg.dbg.LY;let ex=m.x+Math.sin(y)*{d}*Math.cos({p}),ez=m.z+Math.cos(y)*{d}*Math.cos({p}),ey=m.y+{h}+Math.sin({p})*{d};const gy=g(ex,ez)+1.1;if(ey<gy)ey=gy;window.FC=[ex,ey,ez,m.x,m.y+{h},m.z,{fov}];}})()")
if __name__=='__main__':
    G.ev("(()=>{const s=document.createElement('style');s.textContent='body *:not(canvas):not(style){visibility:hidden!important}canvas#c{visibility:visible!important}';document.head.append(s)})()")
    H='G.rpg.dbg.hero().hp=1e9;'
    G.ev(H+"MB.p.set(G.rpg.dbg.hero().p.x,G.rpg.dbg.hero().p.y,G.rpg.dbg.hero().p.z-19);G.rpg.save().hr=10.2");G.step(.6)
    def free(st,atk='slam'): G.ev(f"(()=>{{MB.st='{st}';MB.t=0;MB.atk='{atk}';MB.v.set(0,0,0);}})()")
    def hold(sec,st,atk,w=None):
        n=int(sec*30)
        for i in range(n): G.ev(f"(()=>{{{H}MB.st='{st}';MB.atk='{atk}';MB.v.set(0,0,0);MB.t={(i/30 if w is None else i/30/w)}*({1 if w is None else 'MB.d.w'});G.once(1/30,false);}})()")
    G.ev("MB.p.y+=6;G.rpg.save().hr=10")
    hold(.7,'idle','slam');cam(.35,-.05,62,17,46);G.shot('a')
    hold(.25,'idle','slam');cam(.35,-.05,62,17,46);G.shot('b')
    hold(1.0,'wind','slam',1.0);cam(.8,-.05,62,18,50);G.shot('c')
    hold(.6,'idle','slam');cam(2.5,.15,62,17,46);G.shot('d')
    print(G.err[:3]);G.sheet(sys.argv[1],2)
