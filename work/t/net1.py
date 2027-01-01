from h import *
RT=('rt' in sys.argv)
class Two(Game): pass
A=Game(800,360,lvl=3,save=PRO)
g2=A.b.new_page(viewport={'width':800,'height':360});B=object.__new__(Game);B.g=g2;B.err=[];B.b=A.b;B.pw=A.pw;B.n=0;B.names=A.names
g2.on('pageerror',lambda e:(B.err.append(str(e)),print('ERR2',str(e)[:400])));g2.on('console',lambda m:print('CON2',m.text[:500]) if m.type=='error' and 'ERR_FAILED' not in m.text else None)
g2.route('**/cdn.jsdelivr.net/**',cdn);g2.add_init_script("localStorage.setItem('wsh_world',%r)"%PRO)
g2.goto(f'http://127.0.0.1:{srv.server_port}/#test');g2.wait_for_function('window.G&&G.mode()==="menu"&&document.getElementById("load").hidden',timeout=120000);g2.evaluate('G.manual=1;G.lowres=1;G.setLvl(3)')
for q in (A,B): q.ev("window.WSH_RELAY=['ws://127.0.0.1:9001'];"+("window.RTCPeerConnection=undefined;" if 'relay' in sys.argv else ""))
ex=f"G.once"
def both(sec,fps=30):
    for i in range(int(sec*fps)):
        A.ev(f'G.once({1/fps},false)');B.ev(f'G.once({1/fps},false)')
A.ev("G.sel.p='shihab';G.sel.a='valley';G.lobby()");A.g.screenshot(path='/home/claude/sh/a0.png')
A.ev("G.hostRoom()");code=A.ev("document.getElementById('ntC').textContent");print('code',code);A.g.wait_for_timeout(1500);A.g.screenshot(path='/home/claude/sh/a1.png');print(A.ev("document.getElementById('ntT').textContent"))
B.ev(f"G.sel.p='nowara';G.lobby();G.joinUp('{code}',false)")
for q in (A,B): q.g.wait_for_function("G.mode()==='play'",timeout=60000)
print('both playing');st=lambda q:q.ev("(()=>{const f=x=>x?[x.id,x.st,+x.p.x.toFixed(1),+x.p.y.toFixed(1),+x.p.z.toFixed(1),+x.hp.toFixed(1),x.form,x.ul|0]:0;return [G.mode(),f(G.P()),f(G.B())]})()")
both(.6);print(st(A),st(B))
A.ev("G.act('hit')");both(1.0)
for i in range(10): A.ev("G.act('hit')");both(.3)
print('A hit B',st(A),st(B))
B.ev("G.mv.x=1;G.mv.y=.5");both(1);B.ev("G.mv.x=0;G.mv.y=0;G.act('shot')");both(.3);B.ev("G.act('shot')");both(1);print('B moved, shot',st(A),st(B))
def shots(n):
    for q,k in((A,'a'),(B,'b')): q.ev('G.once(.016,true)');p=f'/home/claude/sh/{k}{n}.png';q.g.screenshot(path=p,timeout=90000)
shots(2)
B.ev("G.P().en=100;G.act('beam')");both(1.4);shots(3);both(.8);print('B special',st(A),st(B))
A.ev("G.P().core=100;G.P().form=0;G.act('form')");both(1.5);print('A wake',st(A),st(B),B.ev('!!G.stage().on'));shots(4);both(5)
print('after',st(A),st(B))
for i in range(8):
    B.ev("G.P().ul=100;G.act('ult')");both(.2)
    if B.ev('!!G.stage().on'): break
both(2.5);shots(5);both(8);print('B ult',st(A),st(B))
for i in range(80):
    A.ev("G.P().en=100;G.act('hit')");both(.3)
    if A.ev("G.mode()")!='play': break
print('end?',st(A),st(B));both(5);print('over',st(A),st(B),A.ev("document.getElementById('os').textContent"),B.ev("document.getElementById('ot').textContent+document.getElementById('os').textContent"));shots(6)
A.ev("document.getElementById('or').click()");B.g.wait_for_timeout(400);print(B.ev("document.getElementById('os').textContent"));B.ev("document.getElementById('or').click()")
for q in (A,B): q.g.wait_for_function("G.mode()==='play'",timeout=60000)
both(1);print('again',st(A),st(B),'direct?',A.ev("RTCPeerConnection?1:0"));A.ev("document.getElementById('quit').click()");B.g.wait_for_timeout(900);print('left',A.ev('G.mode()'),B.ev('G.mode()'),B.ev("document.getElementById('ntT').textContent"))
ims=[cv2.imread(f'/home/claude/sh/{k}.png') for k in('a0','a1','a2','b2','a3','b3','a4','b4','a5','b5','a6','b6')]
cv2.imwrite('/home/claude/c1.png',cv2.vconcat([cv2.hconcat(ims[i:i+2]) for i in range(0,12,2)]));print(A.err,B.err);A.end()
