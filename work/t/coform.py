import json
from h import *
D='G.rpg.dbg.';relay='relay' in sys.argv
A=Game(800,360,lvl=3,save=PRO.replace('"lv": 1','"lv": 12'))
def more(tag,nm,tn):
    g2=A.b.new_page(viewport={'width':800,'height':360});B=object.__new__(Game);B.g=g2;B.err=[];B.b=A.b;B.pw=A.pw;B.n=50;B.names=A.names
    g2.on('pageerror',lambda e:(B.err.append(str(e)),print('ERR'+tag,str(e)[:400])));g2.on('console',lambda m:print('CON'+tag,m.text[:300]) if m.type=='error' and 'ERR_FAILED' not in m.text and '404' not in m.text else None)
    g2.route('**/cdn.jsdelivr.net/**',cdn)
    g2.goto(f'http://127.0.0.1:{srv.server_port}/#test');g2.wait_for_function('window.G&&G.mode()==="menu"&&document.getElementById("load").hidden',timeout=180000);g2.evaluate('G.manual=1;G.lowres=1;G.setLvl(3)')
    B.ev("localStorage.setItem('wsh_world',%r)"%PRO);B.ev(f"G.cfg.nm='{nm}';G.cfg.tn={tn}");return B
B=more('B','سالم',0);B.ev("localStorage.setItem('wsh_world',%r)"%json.dumps({**json.loads(PRO),'lv':17,'rk':3,'form':1,'q':60,'act':{}}));B.g.reload();B.g.wait_for_function('window.G&&G.mode()==="menu"&&document.getElementById("load").hidden',timeout=180000);B.g.evaluate('G.manual=1;G.lowres=1;G.setLvl(3)');B.ev("G.cfg.nm='سالم'");C=None;X=None;A.ev("G.cfg.nm='كريم';G.cfg.tn=0")
P3=[A,B]
for q in P3: q.ev("window.WSH_RELAY=['ws://127.0.0.1:9001'];"+("window.RTCPeerConnection=undefined;" if relay else ""))
def all3(sec,l=None,fps=15):
    for i in range(int(sec*fps)):
        for q in l or P3: q.ev(f'G.once({1/fps},false)')
st=lambda q:q.ev(f"(()=>{{const c={D}mates(),h={D}hero();return [G.mode(),[+h.p.x.toFixed(0),+h.p.z.toFixed(0),+h.hp.toFixed(0)],c?[...c.ms.values()].map(m=>[m.n,m.it.nm,m.far?'far':'',m.g?[m.g.id,+m.g.p.x.toFixed(0),+m.g.p.z.toFixed(0),+m.g.hp.toFixed(0)]:null,c.tn[m.n].n]):null,c&&c.tn[c.me].n,{D}mobs.filter(m=>m.st!=='die').length]}})()")
show=lambda t:[print(t,n,st(q)) for n,q in zip('ABC',P3)]
A.world();A.step(1);A.ev("window.sy='';G.invite(t=>window.sy=t)");A.g.wait_for_function('/[0-9]{6}/.test(sy)',timeout=60000);code=re.search(r'\d{6}',A.ev("sy")).group();print('code',code)
B.ev(f"G.joinWorld('{code}')");B.g.wait_for_function("G.mode()==='world'",timeout=240000);all3(1.5,[A,B]);A.g.wait_for_timeout(400);all3(1,[A,B]);print('two',st(A),st(B))

p=A.ev(f"[{D}hero().p.x,{D}hero().p.z]");B.ev(f"{D}put({p[0]+3},{p[1]+3});{D}hero().core=100")
for i in range(6): all3(.5);A.g.wait_for_timeout(200)
def tap(q,i): b=q.g.query_selector('#'+i).bounding_box();q.g.mouse.move(b['x']+20,b['y']+30);q.g.mouse.down();all3(.05);q.g.mouse.up();all3(.1)
tap(B,'cor')
f=lambda:(B.ev(f"[{D}hero().st,{D}hero().form]"),A.ev(f"[...{D}mates().ms.values()].map(m=>m.g&&[m.g.form,m.g.st])"))
for i in range(24): all3(.5);A.g.wait_for_timeout(150);i%4==0 and print(f(),flush=True)
print(f());A.shot('A');B.shot('B');print(A.err,B.err);A.sheet(cols=2);A.end()
