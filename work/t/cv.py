import sys,json,threading,http.server,functools
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/g3'));threading.Thread(target=srv.serve_forever,daemon=True).start()
def shoot(jobs):  # (file,W,H,list,cams)
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--disable-background-networking']);g=b.new_page(viewport={'width':1920,'height':1000});g.on('pageerror',lambda e:print('ERR',e));g.on('console',lambda m:print('CON',m.text[:900]) if m.type in('error','warning') and 'GPU stall' not in m.text else None)
        g.goto(f'http://127.0.0.1:{srv.server_port}/view.html');g.wait_for_function('window.ok',timeout=60000)
        for f,W,H,l,c in jobs: print(g.evaluate('a=>shoot(...a)',[W,H,l,c]));g.screenshot(path=f,clip=dict(x=0,y=0,width=W,height=H))
        b.close()
FACE=lambda y=1.62,x=0:[x+.12,y,1.15,x,y-.03,0,26]
FULL=lambda x=0,h=1.0:[x+.5,h+.15,4.3,x,h-.08,0,28]
if __name__=='__main__':
    n=sys.argv[1]; h=float(sys.argv[2]) if len(sys.argv)>2 else 1.62; k=h/1.62
    shoot([('/home/claude/v1.png',1900,900,[[n,'menu',0,0,0,0,0]],[FULL(0,k),[3.6,1.1*k,-2.6,0,.92*k,0,28],FACE(h)]),('/home/claude/v2.png',1900,900,[[n,sys.argv[3] if len(sys.argv)>3 else 'shihab_a1',.12,0,.5,1,1]],[FULL(0,k),[-2.2,1.2*k,3.2,0,.95*k,0,30],[.9,h-.05,1.0,0,h-.05,0,28]])])
