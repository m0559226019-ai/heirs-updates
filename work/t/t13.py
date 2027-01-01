src=open('/home/claude/t3.py').read(); head=src.split("    g.click('#go',force=True)")[0]
body='''
    w=lambda ms:g.wait_for_timeout(ms); D='G.rpg.dbg.'; ev=g.evaluate
    ev("document.getElementById('tb').click()");w(900);shot('tales');ev("document.querySelectorAll('#tlL .row')[1].click()");w(300);shot('tale');ev("document.getElementById('tlX').click()");w(200);ev("document.getElementById('tlX').click()");w(300)
    ev("document.getElementById('tw2').click()");w(900);shot('tower');ev("document.getElementById('tlX').click()");w(300)
    ev("G.enter()");g.wait_for_function("G.mode()==='world'",timeout=120000);w(1500)
    ev("window.requestAnimationFrame=()=>0")  # stop drawing: the bot drives the logic itself
    r=ev("""()=>{const D=G.rpg.dbg,S=()=>D.save(),o=[];const cl=()=>{let n=0;while(G.mode()==='talk'&&n++<80)document.getElementById('talk').click();return n};D.speak('hind');o.push(G.mode(),cl(),JSON.stringify(S().act));D.adv('kite');o.push(JSON.stringify(S().act),JSON.stringify(D.cur('kite')));D.speak('hind');o.push(G.mode(),document.getElementById('tt').textContent,cl(),G.mode(),JSON.stringify(S().act),S().done.join());return o}""")
    print(r)
    b.close()
'''
exec(head+body)
