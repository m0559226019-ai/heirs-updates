from h import *
G=Game();D='G.rpg.dbg.';G.shot('home');G.world();G.step(1);G.shot('stand')
G.ev("G.mv.y=-1");G.step(.7);G.shot('run');G.ev("G.mv.x=1;G.mv.y=0");G.step(.25);G.shot('turn');G.ev("G.mv.x=0;G.mv.y=-1");G.step(1.6);G.shot('sprint');print(G.ev(D+"mo.sp"))
G.ev("G.act('chg')");G.step(.3);G.shot('jump');G.ev("G.btn.chg=false;G.act('chg')");G.step(.2);G.shot('jump2');G.ev("G.btn.chg=true");G.step(1.2);G.shot('fly');G.ev("G.btn.chg=false");G.step(1.0);print(G.ev("JSON.stringify([G.rpg.dbg.hero().p,G.rpg.dbg.hero().clip])"))
G.ev("G.mv.y=0");G.step(1.2);G.ev("document.getElementById('setB').click()");G.shot('opts');G.ev("document.getElementById('opX').click()")
G.sheet(k=.8);G.end()
