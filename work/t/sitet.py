import sys;sys.path.insert(0,'/home/claude')
import http.server,threading,functools,time
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/site'));threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']+sys.argv[1:])
    g=b.new_page(viewport={'width':844,'height':390});g.on('pageerror',lambda e:print('ERR',str(e)[:200]));g.on('response',lambda r:r.status>399 and print(r.status,r.url));g.on('request',lambda r:'127.0.0.1' not in r.url and not r.url.startswith(('blob','data')) and print('OUT',r.url))
    g.goto(f'http://127.0.0.1:{srv.server_port}/')
    for i in range(12):
        time.sleep(5);r=g.evaluate("[lm.textContent,load.hidden]");
        if r[1] or 'تعذ' in r[0]: break
    print(r)
