from h import *
S=json.loads(PRO);S.update(q=100,act={},lv=70,rk=5,form=0,fl=1,lk=['wamid','karm','sword','horn'],wb=[],ka=1,eq=['wamid','karm','sword'],sk={})
G=Game(844,390,lvl=1,save=json.dumps(S));G.g.set_default_timeout(0);G.world();G.step(2,30)
G.g.evaluate("async()=>{const D=G.rpg.dbg,{need}=await import('./cast.js'),{mobModel}=await import('./mobs.js');for(const q of D.camps)q.t=1e15;D.clearMobs();const q=D.camps.find(q=>q.beast==='shardk');await need(q.ks.map(k=>mobModel(k,'shardk')).concat(['fenix']));D.put(-20,120);}")
for i in ['wamid','karm','sword']:
    G.ev(f"(()=>{{const D=G.rpg.dbg;D.clearMobs();D.hero().st='idle';D.cast('{i}')}})()")
    a=G.ev(f"(typeof G.rpg.dbg.cds==='function'?G.rpg.dbg.cds():G.rpg.dbg.cds)['{i}']")
    G.step(6,30)
    b=G.ev(f"(typeof G.rpg.dbg.cds==='function'?G.rpg.dbg.cds():G.rpg.dbg.cds)['{i}']")
    print(i,'rest at cast',a,'after 6s',b,G.ev("G.rpg.dbg.foes"))
print('err',G.err[:4]);G.end()
