from h import *
S=json.loads(PRO);S.update(q=14,act={},lv=30,rk=3,form=2,fl=1,wk=30,xp=900,ka=1)
G=Game(844,390,lvl=1,save=json.dumps(S));G.g.set_default_timeout(0);G.world();G.step(1,30);ev=G.ev
ev("(()=>{const D=G.rpg.dbg;for(const q of D.camps)q.t=1e15;D.clearMobs();D.put(300,60)})()");G.step(1,30)
C=G.g.context.new_cdp_session(G.g);C.send('Emulation.setTouchEmulationEnabled',{'enabled':True,'maxTouchPoints':5})
def T(k,*p): C.send('Input.dispatchTouchEvent',{'type':k,'touchPoints':[{'x':x,'y':y,'id':i} for i,x,y in p]})
info="(()=>{const h=G.rpg.dbg.hero(),c=G.cam.position;return {d:+Math.hypot(c.x-h.p.x,c.y-h.p.y-1.4,c.z-h.p.z).toFixed(2),yaw:+Math.atan2(c.x-h.p.x,c.z-h.p.z).toFixed(2),cz:JSON.parse(localStorage.getItem('wsh_cfg')||'{}').cz,mv:[+G.mv.x.toFixed(2),+G.mv.y.toFixed(2)]}})()"
def go(name,a,b,n=8,first=None):
    st=[(1,*a[0]),(2,*a[1])]
    T('touchStart',st[0]);G.g.wait_for_timeout(40 if first is None else first);T('touchStart',*st)
    for i in range(1,n+1):
        q=[(j+1,a[j][0]+(b[j][0]-a[j][0])*i/n,a[j][1]+(b[j][1]-a[j][1])*i/n) for j in (0,1)];T('touchMove',*q);G.step(.03,30)
    mid=ev(info);T('touchEnd',(1,q[0][1],q[0][2]));T('touchEnd');G.step(1.2,30);print(name,'| during',mid,'| after',ev(info),flush=True)
print('start',ev(info));G.shot('a')
go('close fingers on open screen',((400,170),(560,170)),((455,170),(510,170)));G.shot('far')
go('spread fingers',((500,150),(540,175)),((400,90),(660,250)));G.shot('near')
go('spread across the stick side',((250,200),(520,200)),((330,200),(440,200)));G.shot('mid')
go('walk up while turning (together)',((110,300),(560,200)),((110,240),(640,200)))
go('walk then turn later',((110,300),(560,200)),((110,240),(480,200)),first=600)
go('one finger on the hit button',((520,150),(780,330)),((640,240),(720,290)));print('cz',ev(info))
go('back',((400,170),(560,170)),((440,170),(520,170)))
# one finger after a pinch still turns the view
a=ev(info);T('touchStart',(1,560,180));[ (T('touchMove',(1,560+i*12,180)),G.step(.03,30)) for i in range(1,9)];T('touchEnd');G.step(.5,30);print('one finger',a['yaw'],ev(info)['yaw'])
ev("G.rpg.dbg.look(0,.2)");G.g.mouse.move(560,150);G.g.mouse.wheel(0,400);G.step(1,30);print('wheel',ev(info))
print(G.err);G.sheet('/home/claude/work/t/pinch.png',2,.8);G.end()
