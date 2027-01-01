import re
src=open('/home/claude/wk8.py').read()
# reuse the server and driver part of wk8, then play
head=src.split("for i in range(int(sys.argv[2])")[0]
exec(head)
import json,base64
S0=json.load(open('/tmp/sv17.json'))
def wait(cond,n=60):
    for i in range(n):
        time.sleep(4);r=ex(cond)
        if r is True: return True
    print('timeout',ex("return [document.getElementById('lm').textContent,window.G?G.mode():0,window.__e]"));return False
def pic(n):
    b=W('GET',S+'/screenshot');open(f'/home/claude/wk_{n}.png','wb').write(base64.b64decode(b)) if isinstance(b,str) else print(b)
W('POST',S+'/window/rect',{'width':667,'height':330})
ex("localStorage.setItem('hm_news8','done');localStorage.setItem('wsh_world',"+json.dumps(json.dumps(S0))+");return 1");W('POST',S+'/refresh');time.sleep(6)
print(wait("return !!(window.G&&G.mode()==='menu'&&document.getElementById('load').hidden)"))
ex("window.__e=[];addEventListener('error',e=>__e.push(e.message));const o=console.error;console.error=(...a)=>{__e.push(a.map(q=>q&&q.stack?q.message+' '+q.stack:String(q)).join(' ').slice(0,700))};G.manual=1;G.lowres=1;G.setLvl(1);void G.enter();return 1")
print(wait("return (G.mode()==='world'||G.mode()==='cut')&&document.getElementById('load').hidden"))
st=lambda n,f=10:ex(f"for(let i=0;i<{n};i++)G.once({1/f},i%6===5);return [G.mode(),G.rpg.dbg.hero().st,G.rpg.dbg.hero().form,G.rpg.dbg.hero().core|0,innerWidth,innerHeight,window.__e]")
print(st(20));ex("G.rpg.dbg.put(-150,60);return 1");print(st(12));pic('n0')

tap=lambda k:ex("const e=document.getElementById('%s'),r=e.getBoundingClientRect(),o={bubbles:true,cancelable:true,pointerId:7,isPrimary:true,pointerType:'touch',clientX:r.x+r.width/2,clientY:r.y+r.height/2};e.dispatchEvent(new PointerEvent('pointerdown',o));e.dispatchEvent(new PointerEvent('pointerup',o));for(let i=0;i<3;i++)G.once(.05,i===2);return [e.offsetParent!==null,r.y|0,G.rpg.dbg.hero().st]"%k)
print(tap('mnB'));time.sleep(2);pic('n1');print(tap('trQ'));print(st(20))
print(tap('cor'),ex("return document.getElementById('toast').textContent"));ex("G.rpg.dbg.hero().core=100;return 1");st(4);print(tap('cor'))
for i in range(8): print(st(9)[:4],flush=True)
print(tap('cor'));time.sleep(.5);pic('n2');print(st(20));W('DELETE',S);P.kill()
