from h import *
D='G.rpg.dbg.'
def go(S,t):
    G=Game(780,360,lvl=3,save=json.dumps(S),init="localStorage.setItem('hm_arc','1');localStorage.setItem('wsh_cfg','{\"fw\":0}')");ev=G.ev;G.world();G.step(1,20)
    s=lambda:ev(f"(s=>JSON.stringify([s.lk,s.eq,s.ld,s.wb,s.rl,s.nk]))({D}save())");print(t,s());return G,ev,s
S=json.loads(PRO);S.update(q=60,act={},lv=24,rk=4,form=2,wk=6,eq=['pulse','snatch'],rl='horn',wb=['ramk','serpk']);G,ev,s=go(S,'old');G.g.wait_for_timeout(3500);G.step(9,10);G.shot("note");print(ev("document.getElementById('gain').textContent"),G.err);ev(f"{D}openPath()");G.g.wait_for_timeout(300);G.shot('path')
ev(f"window.kill=k=>{{const B={D}BEAST[k];{D}lordFell({{cp:{{...B,beast:k,nm:B.n}}}})}};0")
ev("document.getElementById('ptX').click()")
for k in ('hawkk','hawkk','hawkk','hawkk','hawkk','hawkk','crabk','kirin'):
    ev(f"kill('{k}')");G.step(1,10);print(k,s(),ev("document.getElementById('gain').textContent"))
print(G.err);G.sheet(cols=2);G.end()
S=json.loads(PRO);S.update(q=30,act={},lv=17,rk=3,form=2,wk=6,eq=['pulse','snatch'],wb=[]);G,ev,s=go(S,'friend');G.end()
S=json.loads(PRO);S.update(q=3,act={},lv=7,rk=1,wb=[]);G,ev,s=go(S,'young');print(G.err);G.end()
