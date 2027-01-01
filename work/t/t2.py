from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    g=b.new_page(viewport={'width':390,'height':760});g.on('pageerror',lambda e:print('ERR',e))
    g.route('**/*googleapis*/**',lambda r:r.abort())
    g.goto('file:///home/claude/index.html#test');g.click('#easy');seen=0
    for i in range(300):
        g.evaluate("G.P().en=G.B().en=100;G.P().hp=G.B().hp=90;G.act('beam');if(G.P().st==='beamup'&&G.B().st!=='beamup'){G.B().st='beamup';G.B().t=.1;G.B().hit=0}");g.wait_for_timeout(60)
        if g.evaluate('G.s.mode')=='clash':
            seen=1;g.wait_for_timeout(500);g.screenshot(path='4.png')
            for k in range(60):
                g.evaluate("G.act('hit')");g.wait_for_timeout(50)
                if g.evaluate('G.s.mode')!='clash':break
            print('resolved',k,g.evaluate('G.s'));break
    print('clash',seen);b.close()
import cv2
cv2.imwrite('all.png',cv2.hconcat([cv2.imread(f'{i}.png') for i in range(1,6) if cv2.imread(f'{i}.png') is not None]))
