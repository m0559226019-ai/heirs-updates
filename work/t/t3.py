import sys,threading,http.server,functools,mimetypes,os,cv2
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8123),functools.partial(Q,directory='/home/claude/g3'));threading.Thread(target=srv.serve_forever,daemon=True).start()
def cdn(r):
    f='/home/claude/g3/node_modules/three/'+r.request.url.split('three@0.160.0/')[1]
    r.fulfill(path=f,content_type='text/javascript',headers={'Access-Control-Allow-Origin':'*'})
os.makedirs('/home/claude/sh',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required','--disable-background-networking'])
    g=b.new_page(viewport={'width':780,'height':390})
    g.on('pageerror',lambda e:print('ERR',e));g.on('console',lambda m:print('CON',m.text[:600]) if m.type=='error' else None)
    g.route('**/googleapis*/**',lambda r:r.abort());g.route('**/fonts.g*/**',lambda r:r.abort());g.route('**/cdn.jsdelivr.net/**',cdn)
    snd=[];g.on('response',lambda r:snd.append((r.url.split('/')[-1],r.status)) if '/snd/' in r.url else None)
    n=[0]
    def shot(name): g.screenshot(path=f'/home/claude/sh/{n[0]}_{name}.png',timeout=60000);n[0]+=1;print(name,g.evaluate('G.s()'))
    g.goto('http://127.0.0.1:8123/#test');g.wait_for_function('window.G',timeout=60000);g.wait_for_timeout(3000);shot('home')
    g.click('#go',force=True);g.wait_for_timeout(300);g.evaluate("document.querySelector('.row').click()");g.wait_for_timeout(2500);shot('talk')
    for i in range(3): g.evaluate("document.getElementById('talk').click()");g.wait_for_timeout(1500) if i==0 else 0
    g.wait_for_timeout(2500);shot('play')
    F="G.go({p:'%s',e:'%s',a:'%s',lv:.3,mf:3,ef:1})"
    g.evaluate(F%('shihab','kusuf','desert'));g.wait_for_timeout(1500)
    for i in range(6): g.evaluate("G.act('hit')");g.wait_for_timeout(400)
    shot('fight')
    g.evaluate("G.tf(G.P())");g.wait_for_timeout(4000);
    g.wait_for_function("G.P().hit===1||G.s().mode!=='cine'",timeout=60000);g.wait_for_timeout(1300);shot('form1')
    g.wait_for_function("G.s().mode==='play'",timeout=60000);g.evaluate('G.clash()');g.wait_for_timeout(2500);shot('clash')
    g.evaluate(F%('nowara','sakhr','frost')+";G.P().en=100;G.act('beam')");g.wait_for_timeout(4500);shot('rain')
    g.evaluate("document.getElementById('quit').click()");g.wait_for_timeout(800);g.evaluate("document.getElementById('vs').click()");g.wait_for_timeout(1500);shot('pick')
    g.set_viewport_size({'width':390,'height':780});g.wait_for_timeout(1500);g.screenshot(path='/home/claude/rot.png')
    b.close()
fs=sorted(os.listdir('/home/claude/sh'));ims=[cv2.imread('/home/claude/sh/'+f) for f in fs]
import numpy as np
if len(ims)%2: ims.append(np.zeros_like(ims[0]))
cv2.imwrite('/home/claude/all3.png',cv2.vconcat([cv2.hconcat(ims[i:i+2]) for i in range(0,len(ims),2)]))
