from h import *
import numpy as np,base64,subprocess
G=Game(init='''window.REC=[];const C=AudioNode.prototype.connect;AudioNode.prototype.connect=function(d,...r){if(d instanceof AudioDestinationNode&&!this.context.tap){const c=this.context,p=c.createAnalyser();p.fftSize=32768;c.tap=p;window.AC=c;C.call(this,p);window.last=c.currentTime}return C.call(this,d,...r)};''',w=640,h=300,lvl=3,save=PRO.replace('"form": 0','"form": 3').replace('"lv": 1','"lv": 30'));ev=G.ev
print('ctx before',ev("window.__A=1"))
ev('''()=>{window.SAID=[];const s0=G.voice.say.bind(G.voice);G.voice.say=(f,k,...r)=>{const o=s0(f,k,...r);SAID.push([f.id,k,o?1:0]);return o}}''')
G.g.mouse.click(5,5);ev("G.startAudio()");G.g.wait_for_timeout(200)
import time
ev('''()=>{window.GRAB=()=>{if(!window.AC)return;const n=Math.min(32768,Math.round((AC.currentTime-last)*AC.sampleRate));if(n<1)return;last=AC.currentTime;const b=new Float32Array(32768);AC.tap.getFloatTimeDomainData(b);REC.push(b.slice(32768-n));}}''')
def run(sec,js='',fps=20):
    t0=time.time();n=0
    while time.time()-t0<sec:
        ev(f"(()=>{{{js};G.once({1/fps},false);GRAB()}})()");n+=1;d=t0+n/fps-time.time()
        if d>0: time.sleep(d)
ev("G.go({p:'shihab',e:'nowara',a:'desert',lv:.5,pow:1,mf:3,ef:1,tough:3})");run(2)
print("rec",ev("[REC.length,!!window.AC,window.AC&&AC.state]"));AI="const P=G.P(),B=G.B();if(P&&G.mode()==='play'){P.hp=Math.max(P.hp,60);B.hp=Math.max(B.hp,60);window.k=(window.k||0)+1;G.mv.y=P.p.distanceTo(B.p)>2?-.8:0;if(k%6===0)G.act('hit');if(k%50===0){P.en=100;G.act('beam')}}"
m0=ev("REC.reduce((a,r)=>a+r.length,0)");run(16,AI);print('fight said',ev("(()=>{const o={};for(const [i,k,v] of SAID)o[i+':'+k+':'+v]=(o[i+':'+k+':'+v]||0)+1;SAID.length=0;return o})()"));m1=ev("REC.reduce((a,r)=>a+r.length,0)")
ev("G.P().core=100;G.act('form')");run(6);print('wake',ev("SAID.splice(0)"));m2=ev("REC.reduce((a,r)=>a+r.length,0)")
for i in range(20):
    ev("G.P().ul=100;G.P().st==='idle'&&G.act('ult')");run(.2)
    if ev("!!G.stage().on"): break
run(6);print('ult',ev("SAID.splice(0)"));m3=ev("REC.reduce((a,r)=>a+r.length,0)")
b=ev("(()=>{const n=REC.reduce((a,r)=>a+r.length,0),o=new Float32Array(n);let q=0;for(const r of REC){o.set(r,q);q+=r.length}let s='';const u=new Uint8Array(o.buffer);for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode(...u.subarray(i,i+32768));return [btoa(s),1]})()")
x=np.frombuffer(base64.b64decode(b[0]),'<f4');np.save('/tmp/mix.npy',x);sr=44100
for t,a,c in(('fight',m0,m1),('wake',m1,m2),('ult',m2,m3)):
    y=x[a:c];print(t,len(y)/sr,'peak',round(float(np.abs(y).max()),2),'rms',round(float(np.sqrt((y**2).mean())),3),'over1',int((np.abs(y)>1).sum()))
print(G.err);G.end()
