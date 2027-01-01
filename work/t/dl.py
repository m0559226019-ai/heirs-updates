# duel bench: python dl.py n skill lv:pow:mf:ef:tough ...
from h import *
import sys,json
n=int(sys.argv[1]);sk=float(sys.argv[2])
G=Game(360,170,lvl=3,save=PRO);G.g.set_default_timeout(0)
G.ev('''()=>{window.RUN=async(f,n,skill)=>{const R=Math.random,out={w:0,t:[],hp:[],ko:[],st:{},maxhold:0,forms:0,bf:0};let T=0;const rst=setTimeout;
for(let k=0;k<n;k++){G.go({...f});for(let i=0;i<400&&G.mode()!=='play';i++)await new Promise(r=>rst(r,5));G.step2=0;let hitT=0,gT=0,t=0,hold=0,lastFree=0,cT=0;
 while(G.mode()!=='talk'&&t<240){const md=G.mode();if(md==='play'||md==='clash'){const P=G.P(),B=G.B(),d=P.p.distanceTo(B.p);out.st[P.st]=(out.st[P.st]||0)+1;if(['hurt','fly'].includes(P.st)){hold+=1/30;out.maxhold=Math.max(out.maxhold,hold)}else hold=0;
  if(md==='clash'){if(R()<.22)G.act('hit')}else{
   if(P.st==='guard'){gT-=1/30;if(gT<0&&!(B.st==='atk'&&d<3.5))G.btn.grd=false}
   else if(['hurt','fly'].includes(P.st)){if(P.str.n>3&&P.en>=35&&P.bc<=0&&R()<.08)G.act('grd');else if(P.st==='hurt'&&P.en>30&&R()<.03)G.act('dodge')}
   else if(P.st==='charge'){cT-=1/30;if(P.en>92&&(P.core>99||cT<0)||d<4.5){G.btn.chg=false;dispatchEvent(new Event('blur'))}}
   else if(B.st==='atk'&&d<3.4&&R()<skill*.13&&P.en>15){G.act('grd');gT=.35}
   else if(P.ul>=100&&!document.getElementById('ult').hidden&&B.st!=='fly'&&B.st!=='guard')G.act('ult');
   else if(P.form<P.maxForm&&R()<.05)G.act('form');
   else if(d>7&&P.en<45&&R()<.08){G.act('chg');cT=1.2}
   else if(P.en>=45&&P.bmc<=0&&d>5&&R()<.05)G.act('beam');
   else{G.mv.x=Math.sin(t*1.3)*.5;G.mv.y=d>2?-.8:0;hitT-=1/30;if(hitT<0){hitT=d>2.2?.5+R()*.6:.2+R()*.08;G.act(d>8&&R()<.3?'shot':'hit')}}
  }out.forms=Math.max(out.forms,P.form);out.bf=Math.max(out.bf,B.form)}
  if(md==='play'&&(G.P().hp<=0||G.B().hp<=0)&&out.w1!==k){out.w1=k;const w=G.B().hp<=0;out.w+=w?1:0;out.hp.push(Math.round(w?G.P().hp:-G.B().hp))}
  if(md==='end'&&out.w1!==k){out.w1=k;const w=G.B().hp<=0;out.w+=w?1:0;out.hp.push(Math.round(w?G.P().hp:-G.B().hp))}
  G.once(1/30,false);t+=1/30;}
 out.t.push(Math.round(t));await new Promise(r=>rst(r,0))}return out}}''')
import os
foe=os.environ.get('FOE','kusuf');no=os.environ.get('NO','')
for a in sys.argv[3:]:
    lv,pw,mf,ef,tg=[float(x) for x in a.split(':')]
    r=G.ev(f"RUN({{p:'shihab',e:'{foe}',a:'desert',no:[{no}],lv:{lv},pow:{pw},mf:{int(mf)},ef:{int(ef)},tough:{tg}}},{n},{sk})");tot=sum(r['st'].values())
    print(a,'wins %d/%d'%(r['w'],n),'time',r['t'],'hp',r['hp'],'hold %.1f'%r['maxhold'],'forms',r['forms'],r['bf'],{k:round(v/tot*100) for k,v in r['st'].items()},G.err[:2])
G.end()
