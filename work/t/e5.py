from h import *
G=Game(800,360,lvl=1,save=PRO);ev=G.ev;G.g.on('console',lambda m:print('MSG',m.type,m.text[:1500]))
print(ev("""async()=>{try{await Promise.race([G.enter(),new Promise((r,j)=>setTimeout(()=>j(new Error('slow')),60000))]);return 'mode '+G.mode()+' '+document.getElementById('lm').textContent}catch(e){return String(e.stack||e)}}"""));print(G.err);G.end()
