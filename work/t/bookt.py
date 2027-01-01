from h import *
for i,(egg,lk,wb) in enumerate([(None,['horn'],['ramk']),(dict(n=4),['karm','wamid'],['kirin','fenix'])]):
    S=json.loads(PRO);S.update(q=100,act={},lv=60,rk=6,form=0,fl=1,lk=lk,wb=wb,ka=1)
    if egg: S['egg']=egg
    G=Game(844,390,lvl=2,save=json.dumps(S));G.g.set_default_timeout(0);G.world();G.step(1,30)
    G.ev("document.getElementById('mnB').click()") ;G.step(.3,20)
    print(G.ev("(()=>{const b=[...document.querySelectorAll('#tree button,#tree [role=button]')].find(e=>e.textContent.includes('الكتاب'));if(!b)return 'no node';b.click();const l=[...document.querySelectorAll('.bl button')].find(e=>e.textContent==='طريقة الفتح');if(!l)return 'no page';l.click();return document.querySelector('.bd').innerText.length})()"))
    print(G.ev("(()=>{const d=document.querySelector('.bd');return [d.scrollHeight,d.clientHeight,d.clientWidth,[...d.querySelectorAll('*')].filter(e=>e.scrollWidth>e.clientWidth+2&&e.clientWidth).map(e=>e.className+':'+e.textContent.slice(0,20))]})()"))
    G.step(.2,20)
    for k in range(5):
        G.ev("(()=>{const e=document.querySelector('.bd');e.scrollTop=%d})()"%([0,290,1700,1980,2260][k]));__import__('time').sleep(.4);G.shot('b%d%d'%(i,k))
    print(G.err)
    if i==0: n=[]
    else: G.names=n+G.names;G.sheet('/home/claude/work/t/book.png',cols=2,k=1)
    G.end()
