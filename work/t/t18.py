src=open('/home/claude/t3.py').read(); head=src.split("    g.click('#go',force=True)")[0].replace("'width':780,'height':390","'width':900,'height':440")
body='''
    w=lambda ms:g.wait_for_timeout(ms); ev=g.evaluate
    ev("G.go({p:'shihab',e:'saqr',a:'desert',lv:.05,mf:3,ef:1})"); g.wait_for_function("G.s().mode==='play'",timeout=60000); w(1500)
    ev("G.tf(G.P())"); w(400); g.wait_for_function("G.s().mode==='play'",timeout=60000)
    for i in range(5):
        w(1000); shot('s%d'%i); print(ev("(()=>{const P=G.P();return [P.p.toArray().map(v=>+v.toFixed(1)),P.m.root.position.toArray().map(v=>+v.toFixed(1)),P.m.root.visible,P.st,P.m.root.children.length,P.clip,P.t]})()"))
    b.close()
'''
exec(head+body)
