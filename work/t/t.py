from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    g=b.new_page(viewport={'width':390,'height':760})
    g.on('pageerror',lambda e:print('ERR',e))
    g.route('**/*googleapis*/**',lambda r:r.abort())
    g.goto('file:///home/claude/index.html#test');g.wait_for_timeout(1200);g.screenshot(path='1.png')
    s=lambda:print(g.evaluate('G.s'))
    g.click('#easy')
    for i in range(12): g.click('#hit',force=True);g.wait_for_timeout(120)
    g.screenshot(path='2.png');s()
    g.evaluate("G.P().core=100;G.P().hp=90");g.wait_for_timeout(1200)
    for i in range(20):
        g.evaluate("G.P().core=100;G.act('form')")
        if g.evaluate('G.s.mode')=='cine':break
        g.wait_for_timeout(100)
    g.wait_for_timeout(1900);g.screenshot(path='3.png');s()
    seen=0
    for i in range(500):
        g.evaluate("G.P().en=100;G.P().hp=Math.max(G.P().hp,40);G.B().en=80;G.act(['beam','hit','shot','hit'][%d%%4])"%i);g.wait_for_timeout(60)
        st=g.evaluate('G.s')
        if st['mode']=='clash' and not seen: seen=1;g.wait_for_timeout(150);g.screenshot(path='4.png');s()
        if st['mode']=='menu':break
    print(i,'clash',seen);s();g.screenshot(path='5.png');b.close()
import cv2
cv2.imwrite('all.png',cv2.hconcat([cv2.imread(f'{i}.png') for i in range(1,6) if cv2.imread(f'{i}.png') is not None]))
