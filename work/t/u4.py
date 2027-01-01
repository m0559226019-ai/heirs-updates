from h import *
import sys
G=Game(960,440);G.ev("document.getElementById('cnB').click()");G.g.wait_for_function("G.mode()==='cut'",timeout=240000);G.g.wait_for_timeout(500)
fps=24;out=[(1,6),(3,3.4),(4,3),(5,1.2),(9,1.5),(9,3.4),(10,.6),(10,2.2),(12,2.2),(13,1.5),(13,5.4),(14,2.6),(15,2.6),(15,6.6),(16,1.8),(17,2.0),(17,3.9),(18,1.2)]
T=[8.5,6.5,6.5,5.6,5.2,3.0,2.6,2.6,5.0,2.75,2.75,2.75,6.6,5.4,7.6,5.4,4.6,4.4];cur=0
try:
  for i,t in out:
    g=sum(T[:i-1])+t;n=int((g-cur)*fps);G.step(n/fps,fps);cur+=n/fps;G.shot('%02d_%.1f'%(i,t))
  print('err',G.err)
finally:
  G.sheet(cols=3,k=.68)
G.step(8,fps);G.g.wait_for_timeout(500);print(G.ev("G.mode()"));pass;G.end()
