from h import *
D='G.rpg.dbg.';S=json.loads(PRO);S.update(q=200,act={},lv=17,rk=3,form=1,wk=2)
G=Game(667,290,lvl=0,save=json.dumps(S),init="localStorage.setItem('hm_arc','1')");ev=G.ev;G.world();G.step(1,20)
for i in range(4): print(ev(f"[{D}hero().maxForm,{D}hero().form,{D}save().form,{D}save().nf||0,document.getElementById('wak').hidden,document.getElementById('cor').hidden,document.body.className,G.mode(),{D}hero().st]"));G.step(2,10)
G.shot('a');G.sheet(cols=1);G.end()
