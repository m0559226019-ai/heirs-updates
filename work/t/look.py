# python look.py hero [clip] [form] [mood]: the hero in the real engine, whole body and close
from h import *
import sys
n=sys.argv[1];clip=sys.argv[2] if len(sys.argv)>2 else '';form=int(sys.argv[3]) if len(sys.argv)>3 else 0;tm=float(sys.argv[4]) if len(sys.argv)>4 else .3
G=Game(1500,900,lvl=0,save=PRO);ev=G.ev;ev("document.querySelectorAll('body>*').forEach(e=>{if(e.tagName!=='CANVAS')e.style.visibility='hidden'})");ev("G.hero('%s').then(()=>window.k1=1)"%n);G.g.wait_for_function('window.k1');
ev("(()=>{const P=G.P();%s;P.form=%d;if(P.form)P.m.setForm(P.form);})()"%(("P.clip='%s'"%clip) if clip else '',form));
y=ev("G.P().p.y")
def eye(*a): ev('G.eye=%s'%json.dumps(list(a)))
cams=[(1.0,y+1.15,4.4,0,y+.93,0,27),(-2.6,y+1.5,-3.6,0,y+.95,0,27),(.55,y+1.62,1.5,0,y+1.50,0,27),(-.9,y+1.5,1.7,0,y+1.35,0,30)]
G.step(1.2)
for i,c in enumerate(cams):
    eye(*c);ev("G.P().t=%f"%tm);G.shot('v%d'%i)
G.sheet(cols=2,k=.8);print(G.err);G.end()
