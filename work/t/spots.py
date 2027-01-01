from h import *
G=Game(600,300,lvl=3,save=PRO);ev=G.ev;G.world()
r=G.g.evaluate("""async()=>{const L=await import('./land.js'),D=G.rpg.dbg,V=G.rpg.dbg.hero().p.clone();const o={};for(const k in L.REG)o[k]=[];for(let x=-600;x<=600;x+=8)for(let z=-600;z<=600;z+=8){const y=L.landY(x,z);if(y<1)continue;if(L.roadD(x,z)<16)continue;let ok=true;for(const p in L.PL)if(Math.hypot(x-L.PL[p].x,z-L.PL[p].z)<L.PL[p].r+42){ok=false;break}if(!ok)continue;let c=1e9;for(const q of D.camps)c=Math.min(c,Math.hypot(q.x-x,q.z-z));for(const q of D.nests)c=Math.min(c,Math.hypot(q.p.x-x,q.p.z-z));if(c<40)continue;let mx=0;for(let i=0;i<12;i++)for(const rr of [5,10]){const a=i/12*6.283,X=x+Math.cos(a)*rr,Z=z+Math.sin(a)*rr;const h=L.landY(X,Z);mx=Math.max(mx,Math.abs(h-y));V.set(X,h,Z);L.pushOut(V,1);if(Math.hypot(V.x-X,V.z-Z)>.05){ok=false;break}}if(!ok||mx>3.4)continue;o[L.regionAt(x,z)].push([x,z,+mx.toFixed(1),Math.round(c)])}return o}""")
print(sorted([q for q in r["desert"]+r["void"] if ((q[0]-545)**2+(q[1]-10)**2)**.5<170],key=lambda q:q[2]-q[3]*.02)[:20])
print(ev("G.rpg.dbg.camps.reduce((o,q)=>{if(!q.beast)o[q.r]=(o[q.r]||0)+1;return o},{})"))
G.end()
