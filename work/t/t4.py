src=open('/home/claude/t3.py').read()
head,rest=src.split("    g.click('#go',force=True)")
body='''
    F="G.go({p:'%s',e:'%s',a:'%s',lv:.3,mf:3,ef:1,post:[['nowara','تجربة']]})"
    for w,ar in [('saqr','tower'),('nowara','frost'),('kusuf','void'),('shihab','desert')]:
        g.evaluate(("G.go({p:'%s',e:'sakhr',a:'%s',lv:.3,mf:3,ef:1,pre:[['%s','تجربة']]})")%(w,ar,w));g.wait_for_timeout(2500);shot('t_'+w)
    g.evaluate(F%('shihab','saqr','void'));
    for k in range(3):
        g.evaluate("G.tf(G.P())");g.wait_for_function("G.P().hit===1",timeout=60000);g.wait_for_timeout(1500)
        if k>0: shot('f%d'%k)
        g.wait_for_function("G.s().mode==='play'",timeout=60000)
    g.evaluate("G.B().hp=.5")
    for i in range(60):
        g.evaluate("G.act('hit');G.P().hp=90;G.B().maxForm=0");g.wait_for_timeout(300)
        if g.evaluate("G.s().mode")=='end':break
    g.wait_for_function("G.s().mode==='talk'",timeout=90000);g.wait_for_timeout(1500);shot('post')
    g.evaluate("document.getElementById('talk').click()");g.wait_for_timeout(1500);shot('over')
    b.close()
'''
exec(head+body+rest.split("    b.close()\n")[1])
