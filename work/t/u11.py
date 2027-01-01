from h import *
G=Game(915,412,lvl=1,save=PRO);ev=G.ev;G.step(5);G.shot('home')
for a,p,e in(('desert','saqr','dab3'),('frost','ramad','sakhr'),('tower','nowara','rasool')):
    ev("G.go({p:'%s',e:'%s',a:'%s',lv:.3,mf:1,ef:1})"%(p,e,a));G.g.wait_for_function("G.s().mode==='play'",timeout=60000);G.step(1.6);G.shot(a)
print('title top',ev("document.getElementById('tlT')?1:0"),'err',G.err);G.sheet(cols=2,k=.9);G.end()
