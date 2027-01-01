from h import *
import sys
G=Game(900,410,lvl=2);ev=G.ev
ev("void G.enter()");G.g.wait_for_function("G.mode()==='cut'",timeout=180000)
ev("(()=>{window.LG=[];const c=document.getElementById('capT'),w=document.getElementById('capW'),b=document.getElementById('cap');let last='';window.TT=0;window.lg=()=>{const s=b.classList.contains('on')?(w.textContent+'|'+c.textContent):'';if(s!==last){LG.push([+TT.toFixed(1),s]);last=s}}})()")
print(ev("(async()=>{const {speech}=await import('./say.js');await speech.ready;return [speech.dur('nar','فانكسر النجم.'),speech.dur('star','شهاب.'),speech.dur('me','وأنا؟')]})()"))
for i in range(75):
    ev("(()=>{for(let i=0;i<10;i++){G.once(1/30,false);TT+=1/30;lg()}})()")
    if i in(30,): G.shot(f'f{i}')
    if ev("G.mode()")!='cut': break
print(ev('JSON.stringify(LG.slice(0,12))'))
print('end',ev('TT'),ev('G.mode()'),G.err);G.sheet(k=.6);G.end()
