src=open('/home/claude/t3.py').read(); head=src.split("    g.click('#go',force=True)")[0].replace("shot('home')","shot('home')")
body='''
    w=lambda ms:g.wait_for_timeout(ms)
    g.evaluate("G.enter()");g.wait_for_function("G.mode()==='world'",timeout=120000);w(5000);shot('village')
    D='G.rpg.dbg.'
    def at(n,x,z,y,p,h): g.evaluate(f"{D}save().hr={h};{D}put({x},{z});{D}look({y},{p})");w(3500);shot(n)
    at('oldtree',118,-60,.7,.12,10);at('desert',430,190,.2,.15,17.6);at('coast',110,500,2.6,.12,11);at('tower',-440,110,.9,.05,18.2);at('frost',-130,-370,.0,.1,9);at('void',400,-385,-.7,.02,21)
    b.close()
'''
exec(head+body+src.split("    b.close()\n")[1])
