from h import *
from fgt import S0
SA=S0(34);SB=S0(22);C=lambda n,t:json.dumps(dict(nm=n,tn=t))
A=Game(915,412,lvl=3,save=json.dumps(SA));A.ev("localStorage.setItem('wsh_cfg',%r)"%C('أحمد',0));A.g.reload();A.g.wait_for_function('window.G&&G.mode()==="menu"&&document.getElementById("load").hidden',timeout=120000);A.ev('G.manual=1;G.lowres=1;G.setLvl(3)')
cx=A.b.new_context(viewport={'width':915,'height':412});g2=cx.new_page();B=object.__new__(Game);B.g=g2;B.err=[];B.b=A.b;B.pw=A.pw;B.n=50;B.names=A.names
g2.on('pageerror',lambda e:(B.err.append(str(e)),print('ERR2',str(e)[:400])));g2.on('console',lambda m:print('CON2',m.text[:500]) if m.type=='error' and 'ERR_FAILED' not in m.text and '404' not in m.text else None)
g2.route('**/cdn.jsdelivr.net/**',cdn);g2.add_init_script("localStorage.setItem('wsh_world',%r);localStorage.setItem('wsh_cfg',%r)"%(json.dumps(SB),C('كريم',0)))
g2.goto(f'http://127.0.0.1:{srv.server_port}/#test');g2.wait_for_function('window.G&&G.mode()==="menu"&&document.getElementById("load").hidden',timeout=120000);g2.evaluate('G.manual=1;G.lowres=1;G.setLvl(3)')
for q in (A,B): q.ev("window.WSH_RELAY=['ws://127.0.0.1:9001'];"+("window.RTCPeerConnection=undefined;" if 'relay' in sys.argv else ""))
D='G.rpg.dbg.'
def both(sec,fps=30):
    for i in range(int(sec*fps)):
        A.ev(f'G.once({1/fps},false)');B.ev(f'G.once({1/fps},false)')
st=lambda q:q.ev("(()=>{const f=x=>x?[x.id,x.st,+x.hp.toFixed(1),x.form,x.maxForm,x.core|0,x.nm,x.tone,x.sk||'']:0;return JSON.stringify([G.mode(),f(G.P()),f(G.B())])})()")
if 'world' not in sys.argv:
    A.ev("G.sel.md='hero';G.lobby0()");A.g.wait_for_timeout(200);A.shot('lobby0');A.ev("G.lobby()");A.g.wait_for_timeout(200);A.shot('lobby');A.ev("G.hostRoom()");code=A.ev("document.getElementById('ntC').textContent");A.g.wait_for_timeout(1200)
    B.ev(f"G.sel.p='nowara';G.sel.md='eq';G.lobby();G.joinUp('{code}',false)")
    for q in (A,B): q.g.wait_for_function("G.mode()==='play'",timeout=60000)
    both(.8);print('start',st(A),st(B));A.shot('A0');B.shot('B0')
    A.ev("G.P().core=100;G.act('form')");both(8);print('A wake',st(A),st(B))
    A.ev("G.P().core=100");both(.2);A.ev("document.getElementById('form').dispatchEvent(new PointerEvent('pointerdown',{pointerId:5}));document.getElementById('form').dispatchEvent(new PointerEvent('pointerup',{pointerId:5}))");both(.2);A.shot('Astrip')
    A.ev("document.querySelector('#fms button[data-i=\"1\"]').dispatchEvent(new PointerEvent('pointerdown',{pointerId:6}))");both(.6);print('A down to 1',st(A),st(B))
    A.ev("G.P().core=100;document.getElementById('form').dispatchEvent(new PointerEvent('pointerdown',{pointerId:5}));document.getElementById('form').dispatchEvent(new PointerEvent('pointerup',{pointerId:5}));document.querySelector('#fms button[data-i=\"3\"]').dispatchEvent(new PointerEvent('pointerdown',{pointerId:6}))");both(.5);print('A quick to 3',st(A),st(B));B.shot('B sees 3');both(6)
    for k in ('s1','s2'):
        B.ev("G.P().en=100;G.act('%s')"%k);both(.35);print('B',k,st(A),st(B));A.shot('A sees '+k);both(1.4)
    h0=st(A)
    for i in range(14): A.ev("G.P().en=100;G.act('hit')");both(.3)
    print('A hits',st(A),st(B))
    for i in range(14): B.ev("G.P().en=100;G.act('hit')");both(.3)
    print('B hits',st(A),st(B))
    B.ev("document.getElementById('quit').click()");A.g.wait_for_timeout(900);print('left',A.ev('G.mode()'),B.ev('G.mode()'))
else:
    A.world();A.step(1);A.ev("window.sy='';G.invite(t=>window.sy=t)");A.g.wait_for_function('/[0-9]{6}/.test(sy)',timeout=20000);code=re.search(r'\d{6}',A.ev("sy")).group();B.ev(f"G.joinWorld('{code}')");B.g.wait_for_function("G.mode()==='world'",timeout=240000)
    both(1.5);A.g.wait_for_timeout(500);both(1);ap=A.ev(f"[{D}hero().p.x,{D}hero().p.z]");B.ev(f"{D}put({ap[0]+2.4},{ap[1]+1})");both(1.2);A.g.wait_for_timeout(400);both(.6);A.shot('A world');B.shot('B world')
    print('use',A.ev(D+"nearL()"),B.ev(D+"nearL()"));A.ev(D+"use()");B.g.wait_for_timeout(500);both(.3);print('ask',B.ev("[document.getElementById('ask').hidden,document.getElementById('askT').textContent]"));B.shot('B ask');B.ev("document.getElementById('askY').click()");
    for q in (A,B): q.g.wait_for_function("G.mode()==='play'",timeout=90000)
    both(1);print('duel',st(A),st(B));A.shot('A duel')
    A.ev("G.B().hp=.5;G.act('hit')")
    for i in range(20):
        A.ev("G.act('hit')");both(.3)
        if A.ev("G.mode()")!='play': break
    B.ev("0");both(5);print('over',st(A),st(B),A.ev("document.getElementById('om').textContent"));A.ev("document.getElementById('om').click()")
    for q in (A,B): q.g.wait_for_function("G.mode()==='world'",timeout=90000)
    both(2);A.g.wait_for_timeout(600);both(1.5);print('back',A.ev(f"[G.mode(),!!{D}mates(),!!({D}mates()||{{}}).mate]"),B.ev(f"[G.mode(),!!{D}mates(),!!({D}mates()||{{}}).mate]"));A.shot('A back')
print(A.err,B.err);A.sheet(cols=2,k=.75);A.end()
