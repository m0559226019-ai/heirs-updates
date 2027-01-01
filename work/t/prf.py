from h import *
G=Game(900,420,lvl=1,save=PRO)
c=G.g.context.new_cdp_session(G.g);c.send('Profiler.enable');c.send('Profiler.setSamplingInterval',{'interval':2000});c.send('Profiler.start')
import time;t=time.time();G.world();print('load s',time.time()-t)
p=c.send('Profiler.stop')['profile'];dt=p['timeDeltas'];n={q['id']:q for q in p['nodes']};S={}
for i,d in zip(p['samples'],dt):
    f=n[i]['callFrame'];k=(f['functionName'] or 'anon')+' '+f['url'].split('/')[-1]+':'+str(f['lineNumber']+1);S[k]=S.get(k,0)+d
for k,v in sorted(S.items(),key=lambda x:-x[1])[:22]: print(round(v/1e6,2),k)
G.end()
