src=open('/home/claude/t3.py').read(); head=src.split("    g.click('#go',force=True)")[0].replace("'width':780,'height':390","'width':900,'height':440")
body='''
    w=lambda ms:g.wait_for_timeout(ms); ev=g.evaluate
    ck=lambda s:ev(f"document.querySelector('{s}').click()")
    def skip():
        for i in range(60):
            if ev("G.mode()")!='talk': return i
            ev("(()=>{const p=document.querySelector('#tc .pickl');(p||document.getElementById('talk')).click()})()"); w(60)
    ck('#tb'); w(400); ev("document.querySelectorAll('#tlL .row')[1].click()"); w(300); ev("document.querySelectorAll('#tlL .row')[0].click()")
    g.wait_for_function("G.mode()==='talk'||G.mode()==='play'",timeout=90000); w(2500); shot('tale_talk'); print('lines',skip()); w(2500); shot('tale_fight')
    g.wait_for_function("G.mode()==='play'",timeout=60000); ev("G.end();G.B().p.copy(G.P().p);G.B().p.x+=1.2")
    for i in range(40):
        ev("G.B()&&(G.B().hp=Math.min(G.B().hp,.1));G.act('hit')"); w(300)
        if ev("G.mode()") not in ('play','ko'): break
    w(4000); print(ev("G.mode()")); skip(); w(2500); shot('tale_over'); print(ev("localStorage.wsh_deed"))
    ev("[...document.querySelectorAll('#over button')].map(b=>b.id+':'+b.textContent).join('|')")
    H=ev("Object.keys(G.CH)"); print(H)
    for i,h in enumerate(H):
        n1=ev(f"G.CH['{h}'].forms.length-1")
        ev(f"G.go({{p:'{h}',e:'{H[(i+3)%len(H)]}',a:'{['desert','frost','tower','coast','void'][i%5]}',lv:.05,mf:{n1},ef:1}})"); 
        g.wait_for_function("G.s().mode==='play'",timeout=60000); w(1500)
        for k in range(n1): ev("G.tf(G.P())"); w(400); g.wait_for_function("G.s().mode==='play'",timeout=60000)
        w(1200); shot(h); print(h,'form',ev("G.P().form"),'of',n1)
    b.close()
'''
exec(head+body)
