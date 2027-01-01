src=open('/home/claude/t3.py').read(); head=src.split("    g.click('#go',force=True)")[0]
body='''
    w=lambda ms:g.wait_for_timeout(ms); D='G.rpg.dbg.'; ev=g.evaluate
    ev("document.getElementById('tb').click()");w(900);shot('tales');ev("document.querySelectorAll('#tlL .row')[1].click()");w(300);shot('tale');ev("document.getElementById('tlX').click()");w(200);ev("document.getElementById('tlX').click()");w(300)
    ev("document.getElementById('tw2').click()");w(900);shot('tower');ev("document.getElementById('tlX').click()");w(300)
    b.close()
'''
exec(head.replace("780,'height':390","1100,'height':520")+body)
