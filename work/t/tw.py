from h import *
import re
src=open('/home/claude/dl.py').read();js=re.search(r"G\.ev\('''(.*?)'''\)",src,re.S).group(1)
G=Game(360,170,lvl=3,save=PRO);G.g.set_default_timeout(0);G.ev(js);sk=float(sys.argv[1]);n=int(sys.argv[2])
G.ev("import('./tales.js').then(m=>{window.TL=m})");G.g.wait_for_function('window.TL')
for f in (1,5,10,20,30,40):
    r=G.ev(f"(async()=>{{const f=TL.floorOf({f},'shihab');f.pre=f.post=null;window.FF=f;const r=await RUN(f,{n},{sk});return r}})()");print('floor',f,G.ev("JSON.stringify([FF.e,FF.lv,FF.pow,FF.mf,FF.ef])"),'wins %d/%d'%(r['w'],n),r['t'],r['hp'],flush=True)
t=G.ev("Object.entries(TL.TALES).map(([k,q])=>[k,q.s.length])")
for k,l in t:
    for i in range(l):
        r=G.ev(f"(async()=>{{const s=TL.TALES['{k}'].s[{i}];return await RUN({{p:'{k}',e:s.e,a:s.a,lv:s.lv,pow:1.1-s.lv*.35,mf:s.mf,ef:s.ef}},3,{sk})}})()");print(k,i,'wins %d/3'%r['w'],r['t'],r['hp'],flush=True)
print(G.err);G.end()
