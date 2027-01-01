# fast test harness: the page's own loop is off, the script steps the clock and draws only the frames it wants
import sys,threading,http.server,functools,os,cv2,glob,re
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=os.environ.get('GDIR','/home/claude/work/www')));srv.handle_error=lambda *a:None;threading.Thread(target=srv.serve_forever,daemon=True).start()
def cdn(r): r.fulfill(path='/home/claude/g3/node_modules/three/'+r.request.url.split('three@0.160.0/')[1],content_type='text/javascript',headers={'Access-Control-Allow-Origin':'*'})
class Game:
    def __init__(s,w=1100,h=500,lvl=0,save=None,init=None,news=False):
        s.pw=sync_playwright().start();s.b=s.pw.chromium.launch(args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--disable-background-networking','--enable-precise-memory-info']);s.g=s.b.new_page(viewport={'width':w,'height':h});s.err=[]
        s.g.on('response',lambda r:r.status>=400 and print('404',r.url.split('/',3)[3]))
        s.g.on('pageerror',lambda e:(s.err.append(str(e)),print('ERR',str(e)[:300])));s.g.on('console',lambda m:print('CON',m.text[:900],[a.evaluate('e=>e&&e.stack?e.stack:0') for a in m.args][:2]) if m.type=='error' and 'ERR_FAILED' not in m.text and '404' not in m.text else None)
        s.g.route('**/googleapis*/**',lambda r:r.abort());s.g.route('**/fonts.g*/**',lambda r:r.abort());s.g.route('**/cdn.jsdelivr.net/**',cdn)
        s.g.add_init_script("localStorage.setItem('hm_news8',%r)"%('0' if news else 'done'))
        if os.environ.get('KEEPGEO'): s.g.route('**/gfx.js*',lambda r:r.fulfill(body=open('/home/claude/work/www/gfx.js').read().replace('this.array = null;',''),content_type='text/javascript'))
        if os.environ.get('FCAM'): s.g.route('**/game.js*',lambda r:r.fulfill(body=open(os.environ['GDIR']+'/game.js').read().replace("draw = () => { scene.updateMatrixWorld();","draw = () => { if (window.FC) { const q = window.FC; cam.position.set(q[0], q[1], q[2]); cam.up.set(0, 1, 0); cam.lookAt(q[3], q[4], q[5]); cam.fov = q[6] || 50; cam.updateProjectionMatrix(); cam.updateMatrixWorld(); } scene.updateMatrixWorld();",1),content_type='text/javascript'))
        if init: s.g.add_init_script(init)
        if save is not None: s.g.add_init_script("localStorage.setItem('wsh_world',%r)"%save)
        s.d=f'/home/claude/sh/{os.getpid()}';os.makedirs(s.d,exist_ok=True)
        s.g.goto(f'http://127.0.0.1:{srv.server_port}/#test');s.g.wait_for_function('window.G&&G.mode()==="menu"&&document.getElementById("load").hidden',timeout=90000);s.ev('G.manual=1;G.lowres=1;G.setLvl(%d)'%lvl);s.n=0;s.names=[]
    def mem(s):
        import subprocess
        o=subprocess.run(['ps','-eo','rss,args','--no-headers'],capture_output=True,text=True).stdout;g=r=0
        for l in o.split('\n'):
            if 'chrome' in l and '--type=' in l:
                k=int(l.split()[0])//1024;
                if 'gpu-process' in l:g+=k
                elif 'renderer' in l:r+=k
        h=s.ev('performance.memory.usedJSHeapSize/1e6|0');i=s.ev('[G.rn.info.memory.geometries,G.rn.info.memory.textures]');return f'gpu {g} MB, page {r} MB, js {h} MB, {i}'
    def ev(s,js): return s.g.evaluate(js)
    def step(s,sec=.5,fps=30,draw=False): return s.ev(f"(()=>{{for(let i=0;i<{int(round(sec*fps))};i++)G.once({1/fps},{'true' if draw else 'false'});}})()")
    def world(s): s.ev("void G.enter()");s.g.wait_for_function("(G.mode()==='world'||G.mode()==='cut')&&document.getElementById('load').hidden",timeout=180000)
    def shot(s,name,clip=None,js=None):
        s.d=getattr(s,'d',None) or f'/home/claude/sh/{os.getpid()}';os.makedirs(s.d,exist_ok=True);s.ev('G.once(.016,true)');js and s.ev(js);p=f'{s.d}/{s.n:02d}_{name}.png';s.g.screenshot(path=p,timeout=90000,**({'clip':clip} if clip else {}));s.n+=1;s.names.append(p)
    def sheet(s,out='/home/claude/c1.png',cols=2,k=1.0,frm=0):
        a=[cv2.imread(f) for f in s.names[frm:]]
        while len(a)%cols: a.append(a[0]*0)
        cv2.imwrite(out,cv2.resize(cv2.vconcat([cv2.hconcat(a[i:i+cols]) for i in range(0,len(a),cols)]),None,fx=k,fy=k,interpolation=cv2.INTER_AREA))
    def end(s): s.b.close();s.pw.stop()

import json
PRO=json.dumps(dict(v=1,sv=3,r9=1,pro=1,q=0,act={'m':{'s':0,'c':0}},done=[],lv=1,xp=0,gl=0,up=dict(a=0,h=0,e=0,s=0),sh=[0],ch=[],st=[],be=[],form=0,hero='shihab',pos=None,eat=3,hr=8.5,bt=None,tr='m',at=1))
