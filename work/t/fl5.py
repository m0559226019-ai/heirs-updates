exec(open('fl.py').read().split("def run(")[0].replace("G.g.add_style_tag","(lambda **k:0)"))
info="(()=>{const h=G.rpg.dbg.hero(),w=G.rpg.dbg.wing,m=h.m.by.chest.children.find(o=>o.renderOrder===5);return [w.on,h.gr,h.st,h.clip,m?m.visible:'none',h.form]})()"
T="(()=>{const D=G.rpg.dbg,h=D.hero(),w=D.wing;D.put(40,-60);for(let i=0;i<5;i++)G.once(.033,false);G.act('chg');G.btn.chg=true;for(let i=0;i<40;i++)G.once(.033,false);G.btn.chg=false;})()"
G.step(12,30);G.ev("(()=>{const h=G.rpg.dbg.hero();h.form=0;h.m.setForm(0)})()");G.ev(T);print('took off',G.ev(info))
G.ev("G.btn.grd=true");G.step(5,30);G.ev("G.btn.grd=false");G.step(1,30);print('landed',G.ev(info))
G.ev(T);G.ev("(()=>{const D=G.rpg.dbg,h=D.hero();D.spawnMob&&0;G.act('hit')})()");G.step(.3,30);print('attack in air',G.ev(info));G.step(1.5,30);print('after',G.ev(info))
G.ev("G.act('dodge')");G.ev("G.mv.y=-1");G.step(1.5,30);G.ev("G.act('hit')");G.step(.5,30);print('dash+hit',G.ev(info));G.ev("G.mv.y=0;G.btn.grd=true");G.step(8,30);print('down again',G.ev(info))
print('ERR',G.err[:4]);G.end()
