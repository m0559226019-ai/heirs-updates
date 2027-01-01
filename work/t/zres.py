src=open('ztour.py').read().split("STEP=")[0]
import sys; sys.argv=['x','1','0']
exec(src)
# a man who had finished part one, went back to Shihab, and comes in again
ev("(()=>{const s=G.rpg.save();s.done=['z1','z2','z3','z4','z5','z6','z7','z8'];s.act={};s.tr='m';s.zc=5;s.lv=14;s.rk=5;s.form=2;s.lk=['abyss','vthunder'];s.eq=['abyss','vthunder',null]})()")
G.step(1,20);print(ev("[G.mode(),G.rpg.busy()]"))
def w(c):
    for i in range(150):
        if ev(c): return True
        G.g.wait_for_timeout(100);G.step(.1,20)
    return False
w("G.mode()==='world'&&!G.rpg.busy()");ev("void G.rpg.zBack()");print('back',w("!G.rpg.zo().on&&!G.rpg.busy()"));ev("void G.rpg.zGo()");print('in',w("G.rpg.zo().on&&G.rpg.dbg.hero().id==='zohan'"));print(ev("JSON.stringify([G.rpg.save().act,G.rpg.save().tr,G.rpg.save().lv,G.rpg.save().lk])"))
for i in range(60): G.g.wait_for_timeout(100);G.step(.1,20)
G.shot('resume');print(ev("document.getElementById('qk').textContent+' | '+document.getElementById('qa').textContent+' | '+document.getElementById('qb').textContent"),G.err[:4]);G.end()
