from playwright.sync_api import sync_playwright
import h
from h import *
import time
for k in range(8):
    pw=sync_playwright().start()if k==0 else pw
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);g=b.new_page(viewport={'width':360,'height':170});g.route('**/cdn.jsdelivr.net/**',cdn);g.route('**/googleapis*/**',lambda r:r.abort())
    g.on('pageerror',lambda e:print('PE',e.stack[:900]));g.on('console',lambda m:print('CON',m.text[:300],m.location,[a.evaluate("e=>e&&e.stack||String(e)")[:900] for a in m.args]) if m.type=='error' and 'ERR_' not in m.text else None)
    t=time.time();g.goto(f'http://127.0.0.1:{srv.server_port}/#test')
    try: g.wait_for_function('window.G&&G.mode()==="menu"&&document.getElementById("load").hidden',timeout=60000);print(k,'ok',round(time.time()-t,1))
    except Exception as e: print(k,'FAIL')
    b.close()
