s=open('/home/claude/t3.py').read().split("    g.click('#go',force=True)")[0]
s=s.replace("directory='/home/claude/g3'","directory='/tmp/apkx/assets/www'").replace("    g.route('**/googleapis*/**',lambda r:r.abort());g.route('**/fonts.g*/**',lambda r:r.abort());g.route('**/cdn.jsdelivr.net/**',cdn)","    out=[];g.route('**/*',lambda r:r.continue_() if '127.0.0.1' in r.request.url or r.request.url.startswith(('data:','blob:')) else (out.append(r.request.url),r.abort()))").replace("'width':780,'height':390","'width':915,'height':412")
s+='''
    w=lambda ms:g.wait_for_timeout(ms); ev=g.evaluate
    ev("G.enter()");g.wait_for_function("G.mode()==='world'",timeout=120000);w(3500);shot('world');ev("G.rpg.dbg.speak('zahra')");w(3000);shot('talk')
    print('outside requests',out);print('fonts',ev("[...document.fonts].filter(f=>f.status==='loaded').map(f=>f.family+f.weight).join()"));print('sound',snd)
    b.close()
'''
exec(s)
