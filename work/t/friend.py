from h import *
import json
D='G.rpg.dbg.'
S=json.loads(PRO);S.update(q=60,act={},lv=17,rk=3,form=1,wk=2,eq=['pulse','snatch'],rl=None,up=dict(a=8,h=8,e=6,s=6))
G=Game(780,360,lvl=2,save=json.dumps(S),init="localStorage.setItem('hm_arc','1')");ev=G.ev;G.world();seen=[]
for i in range(44):
    G.step(.4,10);G.g.wait_for_timeout(110);x=ev(f"{D}hero().st+'/'+{D}hero().form+(document.body.classList.contains('film')?'F':'')+(document.getElementById('gain').classList.contains('on')?' N:'+document.getElementById('gnT').textContent:'')");seen.append(x)
    if x=='cine/2F' and 'film' not in G.names[-1:][0:1].__str__(): G.shot('film')
    if 'N:' in x and 'note' not in str(G.names): G.shot('note')
print(' > '.join(dict.fromkeys(seen)),'|',ev(f"JSON.stringify([{D}hero().form,{D}hero().maxForm,{D}save().form,{D}save().nf,{D}save().wk])"),G.err)
ev(f"{D}hero().core=100;{D}hero().form=0;{D}hero().m.setForm(0)");G.step(.2,20);b=G.g.query_selector('#cor').bounding_box();G.g.mouse.click(b['x']+30,b['y']+30);G.step(.3,20);G.shot('cards')
ev("location.reload()");G.g.wait_for_function('window.G&&G.mode()==="menu"&&document.getElementById("load").hidden',timeout=90000);ev('G.manual=1;G.lowres=1;G.setLvl(2)');G.world();G.step(8,10);print('second time',ev(f"JSON.stringify([{D}hero().st,{D}hero().form,{D}hero().maxForm,{D}save().nf])"));G.sheet(cols=3,k=.8);G.end()
