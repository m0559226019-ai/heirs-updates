import sys,threading,http.server,functools,cv2,numpy as np
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude'));threading.Thread(target=srv.serve_forever,daemon=True).start()
f,out=sys.argv[1],sys.argv[2];ex=sys.argv[3] if len(sys.argv)>3 else ''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);g=b.new_page(viewport={'width':620,'height':900})
    g.on('console',lambda m:print(m.text[:300]) if m.type=='error' else None);g.goto(f'http://127.0.0.1:{srv.server_port}/new9/vv.html?f=/{f}{ex}');g.wait_for_function('window.ok',timeout=90000);print(g.evaluate('info()'))
    h=g.evaluate('info()')[1][1];l=[]
    for c in ((0,h*.52,3.9,0,h*.52,0,27),(2.4,h*.6,3.0,0,h*.52,0,27),(0,h*.52,-3.9,0,h*.52,0,27),(.0,h*.90,1.1,0,h*.885,0,24),(.62,h*.90,.95,0,h*.885,0,24),(1.1,h*.9,0,0,h*.885,0,24)):
        g.evaluate('c=>shot(...c)',list(c));p2='/tmp/_v.png';g.screenshot(path=p2);l.append(cv2.imread(p2))
    cv2.imwrite(out,cv2.hconcat(l));b.close()
