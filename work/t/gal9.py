# python gal9.py from to step [lines] -> talk shots of the story, c1.png
from h import *
import json,sys
QS=[int(x) for x in sys.argv[1].split(',')] if ',' in sys.argv[1] else None; a,b,st=[int(x) for x in sys.argv[1:4]] if not QS else (QS[0],0,1); ln=int(sys.argv[4]) if len(sys.argv)>4 else 6; out=sys.argv[5] if len(sys.argv)>5 else '/home/claude/c1.png'
s=json.loads(PRO); s.update(q=a,act={'m':{'s':0,'c':0}},lv=40,rk=5,pm=['zahra','hind','omran','star','me','borai','rayhana','sabr','nowara','saqr','sakhr','kusuf','luli','yam','misbah','manar','aida','ghareeb','naseem','sokoon','ramad','rasool','dab3','nour','salem','sohail','abur','ghumaisa','mirror','man','page','far']); G=Game(640,296,lvl=0,save=json.dumps(s)); ev=G.ev; G.world(); G.step(1)
ev("import('./saga.js').then(m=>window.SG=m)"); G.g.wait_for_function('window.SG');
for q in (QS or range(a,b,st)):
    stp=ev("(()=>{const P=window.SG.MAIN[%d];return P?P.s.map((s,i)=>s.k==='talk'&&!s.play?i:-1).filter(i=>i>=0):[]})()"%q)
    if not stp: continue
    j=stp[(q//st)%len(stp)]
    ev("(()=>{const D=G.rpg.dbg,S=G.rpg.save();S.q=%d;S.act={m:{s:%d,c:0}};S.tr='m';const g=D.goal('m');if(g){D.hero().p.set(g.x+1.8,g.y+.3,g.z+1.4);D.hero().v.set(0,0,0)}})()"%(q,j))
    for i in range(7): G.step(.35,fps=12); G.g.wait_for_timeout(220)
    ev("(()=>{const D=G.rpg.dbg,g=D.goal('m');if(g){D.hero().p.set(g.x+1.8,g.y+.3,g.z+1.4)}})()"); G.step(.4,fps=12)
    l=ev("G.rpg.dbg.nearL()"); 
    if not l or 'تحدّث' not in l: print(q,j,'near',l); continue
    ev("G.rpg.dbg.use()"); k=0
    for i in range(24):
        G.step(.5,fps=12)
        if ev("G.mode()")!='talk': break
        if ev("!!document.querySelector('#tc .pickl')"): ev("document.querySelector('#tc .pickl').click()"); continue
        if k<ln: G.shot('q%d_%d'%(q,i)); k+=1; im=cv2.imread(G.names[-1]); cv2.putText(im,'%d:%d'%(q,j),(4,60),0,.8,(0,0,255),2); cv2.imwrite(G.names[-1],im)
        ev("document.getElementById('talk').click()")
    for i in range(6):
        if ev("G.mode()")=='cut': ev("filmSkip()")
        G.step(.3,fps=10); G.g.wait_for_timeout(80)
        ev("document.getElementById('fin').hidden||document.getElementById('fiG').click()")
G.sheet(out=out,cols=6,k=.5); print(len(G.names),G.err[:4]); G.end()
