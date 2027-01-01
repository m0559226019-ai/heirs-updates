from h import *
S=json.loads(PRO);S.update(q=999,act={},lv=78,rk=7,form=4,fl=1,lk=['karm','dawn','vthunder'],wb=['kirin','fenix','draco','malik','emperor','salaf'],ka=1,gv=1,hv=1,gf=[1,2,3,4],gn=['a1','a2','a3','b4'])
G=Game(844,390,lvl=2,save=json.dumps(S));G.g.set_default_timeout(0);G.world();G.step(1,30)
G.ev("document.getElementById('mnB').click()");G.step(.3,20)
print(G.ev("(()=>{const b=[...document.querySelectorAll('#tree button,#tree [role=button]')].find(e=>e.textContent.includes('الكتاب'));if(!b)return 'no node';b.click();const l=[...document.querySelectorAll('.bl button')].find(e=>e.textContent==='الأرض المقدّسة');if(!l)return [...document.querySelectorAll('.bl button')].map(e=>e.textContent);l.click();return 'ok'})()"));G.step(.2,20);G.shot('a');G.ev("document.querySelector('.bd').scrollTop=420");G.shot('b')
print(G.ev("(()=>{const l=[...document.querySelectorAll('.bl button')].find(e=>e.textContent==='التحوّلات');l&&l.click();return !!l})()"));G.g.wait_for_timeout(600);G.shot('c');print(G.err);G.sheet('/home/claude/work/t/book3.png',2,.8);G.end()
