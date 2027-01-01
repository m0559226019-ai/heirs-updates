src=open('/home/claude/t3.py').read(); head=src.split("    g.click('#go',force=True)")[0].replace("'width':780,'height':390","'width':960,'height':480")
body='''
    w=lambda ms:g.wait_for_timeout(ms); ev=g.evaluate
    F="G.go({p:'%s',e:'%s',a:'%s',lv:.3,mf:3,ef:1})"
    ev(F%('shihab','saqr','tower'));g.wait_for_function("G.mode()==='play'",timeout=60000);w(1500)
    for i in range(3): ev("G.act('hit')");w(260)
    shot('hit');w(900)
    for i in range(9): ev("G.act('hit')");w(200)
    shot('hit2')
    ev("G.P().hp=100;G.P().en=100;G.P().st='idle';G.act('beam')");w(2300);shot('beam')
    ev("G.P().st='idle';G.B().st='idle';G.P().maxForm=3;G.P().form=2;G.tf(G.P())");w(900);shot('cineA');g.wait_for_function('G.P().hit===1',timeout=60000);w(1500);shot('cineB')
    g.wait_for_function("G.s().mode==='play'",timeout=60000);w(800);shot('form3')
    ev("G.clash()");w(1800);shot('clash')
    b.close()
'''
exec(head+body+src.split("    b.close()\n")[1])
