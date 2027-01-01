from h import *
import json,sys
S=json.loads(PRO);S.update(sv=3)
G=Game(360,170,lvl=3,save=json.dumps(S));G.world();G.step(2)
c=G.g.context.new_cdp_session(G.g);c.send('Profiler.enable');c.send('Profiler.setSamplingInterval',{'interval':500});c.send('Profiler.start')
import time
t=time.time();G.ev("(()=>{for(let i=0;i<300;i++)G.once(1/30,false)})()");dt=time.time()-t;p=c.send('Profiler.stop')['profile'];print('300 steps in %.1f s = %.1f ms each'%(dt,dt/300*1000))
nd={n['id']:n for n in p['nodes']};self_={};
d=p['timeDeltas'];
for s,x in zip(p['samples'],d):
    n=nd[s];k=n['callFrame']['functionName']+' '+n['callFrame']['url'].split('/')[-1]+':'+str(n['callFrame']['lineNumber']+1);self_[k]=self_.get(k,0)+x
for k,v in sorted(self_.items(),key=lambda x:-x[1])[:25]: print('%7.1f ms  %s'%(v/1000,k))
G.end()
