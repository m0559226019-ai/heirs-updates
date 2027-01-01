from h import *
G=Game(1000,450,lvl=1,save=PRO);ev=G.ev;W=G.g.wait_for_timeout
def click(s): ev(f"document.querySelector('{s}').click()");W(500);G.step(.6)
print(ev("[...document.querySelectorAll('#home button')].map(b=>b.id+':'+b.textContent.trim())"))
G.step(1);G.shot('home')
for b in ev("[...document.querySelectorAll('#home button')].map(b=>b.id)"):
    if b in('go','onl','wld') or not b: continue
    t=ev(f"document.getElementById('{b}').textContent")
    click('#'+b);v=ev("[...document.querySelectorAll('.scr')].filter(e=>!e.hidden).map(e=>e.id)");print(b,t,v,ev('G.mode()'))
    if v and v[0]!='home': G.shot(b)
    G.g.keyboard.press('Escape');ev('window.appBack()');W(200);G.step(.3)
    if ev('G.mode()')!='menu': break
G.world();G.step(1.5,30);click('#mapB');G.shot('map');click('#mapX');click('#bagB');G.shot('bag');click('#bagX')
print(G.err);G.sheet(cols=2,k=.9);G.end()
