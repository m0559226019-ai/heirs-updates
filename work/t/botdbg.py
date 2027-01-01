from h import *
import sys,json,time
S=json.loads(PRO);S.update(q=0,sv=3)
G=Game(360,170,lvl=3,save=json.dumps(S));G.world();G.g.add_script_tag(content=open('/home/claude/bot.js').read())
G.ev("window.__p=BOT({end:3,skill:.55,wall:60000}).then(r=>window.__r=r).catch(e=>window.__e=e.stack)")
c=G.g.context.new_cdp_session(G.g);c.send('Profiler.enable');c.send('Profiler.setSamplingInterval',{'interval':1000})
for i in range(4):
    if i==1: c.send('Profiler.start')
    time.sleep(6)
    print(i,G.ev("JSON.stringify([G.mode(),G.rpg.dbg.save().q,G.rpg.dbg.save().act,document.getElementById('load').hidden,document.getElementById('tt').textContent.slice(0,40),G.rpg.busy(),performance.now()/1000|0,window.__o&&[__o.br,__o.it,__o.log.slice(-2)],String(window.__e||'')])"))
    if i==2:
        p=c.send('Profiler.stop')['profile'];nd={n['id']:n for n in p['nodes']};se={}
        for s,x in zip(p['samples'],p['timeDeltas']):
            n=nd[s];k=n['callFrame']['functionName']+' '+n['callFrame']['url'].split('/')[-1]+':'+str(n['callFrame']['lineNumber']+1);se[k]=se.get(k,0)+x
        for k,v in sorted(se.items(),key=lambda x:-x[1])[:12]: print('%7.1f ms  %s'%(v/1000,k))
G.end()
