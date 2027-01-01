src=open('/home/claude/t3.py').read(); head=src.split("    g.click('#go',force=True)")[0].replace("'width':780,'height':390","'width':1280,'height':640")
body='''
    w=lambda ms:g.wait_for_timeout(ms); ev=g.evaluate
    print(ev("document.getElementById('lm').textContent"))
    ev("G.enter()"); g.wait_for_function("G.mode()==='world'",timeout=120000); w(3500); shot('world')
    ev("G.rpg.dbg.speak('zahra')"); w(2500); shot('talk')
    b.close()
'''
exec(head+body)
