from playwright.sync_api import sync_playwright as P
with P() as p:
    b=p.chromium.launch();g=b.new_page(viewport=dict(width=800,height=360));g.add_init_script("window.C=[];window.AppShell={ok(){C.push('ok')},apply(){C.push('apply')},again(){C.push('again')}}")
    er=[];g.on('pageerror',lambda e:er.append(str(e)));import http.server,threading,functools
    import os,zipfile;zipfile.ZipFile('/home/claude/work/Heirs-10.1.apk').extractall('/tmp/dlx')
    H=functools.partial(http.server.SimpleHTTPRequestHandler,directory='/tmp/dlx/assets/www');s=http.server.ThreadingHTTPServer(('127.0.0.1',8931),H);threading.Thread(target=s.serve_forever,daemon=True).start()
    g.goto('http://127.0.0.1:8931/index.html');g.evaluate("appUpdate('get',42)");g.wait_for_timeout(700);g.screenshot(path='/tmp/d1.png');g.evaluate("appUpdate('off',0)");g.wait_for_timeout(100);g.screenshot(path='/tmp/d2.png');g.click('#r');g.evaluate("appUpdate('ready',100)");g.wait_for_timeout(1200);print(g.evaluate('C'),er)
