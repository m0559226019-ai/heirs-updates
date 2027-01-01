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
ex("localStorage.setItem('hm_news8','done');localStorage.setItem('wsh_world',"+json.dumps(json.dumps(S0))+");return 1");W('POST',S+'/refresh');time.sleep(6)
print(wait("return !!(window.G&&G.mode()==='menu'&&document.getElementById('load').hidden)"))
ex("window.__e=[];addEventListener('error',e=>__e.push(e.message));const o=console.error;console.error=(...a)=>{__e.push(a.map(q=>q&&q.stack?q.message+' '+q.stack:String(q)).join(' ').slice(0,700))};G.manual=1;G.lowres=1;G.setLvl(1);void G.enter();return 1")
print(wait("return (G.mode()==='world'||G.mode()==='cut')&&document.getElementById('load').hidden"))
st=lambda n,f=10:ex(f"for(let i=0;i<{n};i++)G.once({1/f},i%6===5);return [G.mode(),G.rpg.dbg.hero().st,G.rpg.dbg.hero().form,G.rpg.dbg.hero().core|0,innerWidth,innerHeight,window.__e]")
print(st(20));ex("G.rpg.dbg.put(-150,60);return 1");print(st(12));pic('a')
print(ex("G.rpg.dbg.hero().core=100;G.once(.1,true);const r=document.getElementById('form').getBoundingClientRect();return [r.x,r.y,r.width,r.height,G.rpg.shift(1)]"))
for i in range(9):
    print(st(9),flush=True);pic('b%d'%i) if i in(2,4,8) else 0
W('DELETE',S);P.kill()
