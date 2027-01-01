from h import *
A=Game(800,360,lvl=3,save=PRO.replace('"lv": 1','"lv": 12'))
g2=A.b.new_page(viewport={'width':800,'height':360});B=object.__new__(Game);B.g=g2;B.err=[];B.b=A.b;B.pw=A.pw;B.n=50;B.names=A.names
g2.on('pageerror',lambda e:(B.err.append(str(e)),print('ERR2',str(e)[:400])));g2.on('console',lambda m:print('CON2',m.text[:500]) if m.type=='error' and 'ERR_FAILED' not in m.text else None)
g2.route('**/cdn.jsdelivr.net/**',cdn)
g2.goto(f'http://127.0.0.1:{srv.server_port}/#test');g2.wait_for_function('window.G&&G.mode()==="menu"&&document.getElementById("load").hidden',timeout=120000);g2.evaluate('G.manual=1;G.lowres=1;G.setLvl(3)')
B.ev("localStorage.setItem('wsh_world',%r)"%PRO.replace('"shihab"','"shihab"'))
for q in (A,B): q.ev("window.WSH_RELAY=['ws://127.0.0.1:9001'];"+("window.RTCPeerConnection=undefined;" if 'relay' in sys.argv else ""))
D='G.rpg.dbg.'
def both(sec,fps=30):
    for i in range(int(sec*fps)):
        A.ev(f'G.once({1/fps},false)');B.ev(f'G.once({1/fps},false)')
A.world();A.step(1);A.ev("window.sy='';G.invite(t=>window.sy=t)");A.g.wait_for_function('/[0-9]{6}/.test(sy)',timeout=20000);t=A.ev("sy");print(t);code=re.search(r'\d{6}',t).group()
B.ev(f"G.lobby0()");B.g.wait_for_timeout(300);B.shot('lobby');B.ev(f"G.joinWorld('{code}')")
B.g.wait_for_function("G.mode()==='world'",timeout=240000)
st=lambda q:q.ev(f"(()=>{{const c={D}mates(),h={D}hero(),m=c&&c.mate;return [G.mode(),[+h.p.x.toFixed(1),+h.p.z.toFixed(1),+h.hp.toFixed(0)],m?[m.id,+m.p.x.toFixed(1),+m.p.z.toFixed(1),m.clip,+m.hp.toFixed(0),m.lv]:null,{D}mobs.length,{D}mobs.filter(m=>m.st!=='die').map(m=>[m.id,m.k,m.st,m.hp|0,+m.p.x.toFixed(0),+m.p.z.toFixed(0)]).slice(0,4)]}})()")
both(1.5);A.g.wait_for_timeout(500);both(1);print('A',st(A));print('B',st(B));A.shot('A_meet');B.shot('B_meet')
# walk to a camp together
A.ev(f"(()=>{{const c={D}camps.filter(q=>!q.beast).sort((a,b)=>a.lv-b.lv)[0];window.cc=c;{D}put(c.x+6,c.z)}})()");p=A.ev("[cc.x,cc.z,cc.lv]");B.ev(f"{D}put({p[0]-6},{p[1]})");both(2);A.g.wait_for_timeout(500);both(1.5);B.g.wait_for_timeout(500);both(1.5)
print('camp',p);print('A',st(A));print('B',st(B));A.shot('A_camp');B.shot('B_camp')
near=f"(()=>{{const h={D}hero(),m={D}mobs.filter(m=>m.st!=='die').sort((a,b)=>a.p.distanceTo(h.p)-b.p.distanceTo(h.p))[0];if(m){{h.p.set(m.p.x+1.7+m.r,m.p.y+.05,m.p.z);h.v.set(0,0,0);h.hp=100}}}})()"
x0=[q.ev(f"[{D}save().xp,{D}save().lv,{D}save().gl]") for q in(A,B)];A.ev(f"{D}hero().hp=100")
for i in range(26):
    B.ev(near);B.ev("G.act('hit');G.btn.hit=false");both(.3)
    if i==4: print('B hits: A',st(A)[4],' B',st(B)[4]);B.shot('B_hit');A.shot('A_sees')
    if not A.ev(D+"mobs.some(m=>m.st!=='die')"): break
print('after fight',i,'A',st(A)[3:],'B',st(B)[3:],'xp before',x0,'after',[q.ev(f"[{D}save().xp,{D}save().lv,{D}save().gl]") for q in(A,B)])
hurt=B.ev(f"{D}hero().hp");print('B hp',hurt)
B.ev(f"{D}save().lv=20;{D}save().rk=3;{D}hero().ul=100;G.act('ult')");both(1.2);print('B ult on',B.ev("!!G.stage().on"));A.shot('A_sees_ult');both(8)
A.ev(D+"openBag()");A.g.wait_for_timeout(300);A.shot('bag');A.ev("document.getElementById('bagX').click()");both(.4)
B.ev(D+"openMap()");both(1);print('B in map; A sees',st(A)[2]);B.ev("document.getElementById('mapX').click()");both(.5)
B.ev("G.rpg.coQuit()");A.g.wait_for_timeout(700);both(1);print('left: A',A.ev(f"[!!{D}mates(),document.getElementById('toast').textContent]"),'B',B.ev(f"[!!{D}mates(),G.mode()]"))
print(A.err,B.err);A.names=[n for n in A.names];A.sheet(cols=3,k=.8);A.end()
