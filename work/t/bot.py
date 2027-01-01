# python bot.py start end [skill] [sides 0/1] [wall s] [save file in] [save file out]
from h import *
import sys,json
a=sys.argv[1:];st=int(a[0]);en=int(a[1]);sk=float(a[2]) if len(a)>2 else .55;sd=int(a[3]) if len(a)>3 else 0;wall=int(a[4]) if len(a)>4 else 500;fi=a[5] if len(a)>5 else '';fo=a[6] if len(a)>6 else ''
S=json.loads(PRO);S.update(q=st,sv=3)
if fi and os.path.exists(fi): S=json.load(open(fi));S.pop('__T',0)
if st and not fi:
    import subprocess
    js='''const s=await import('/home/claude/work/www/saga.js'),g=await import('/home/claude/work/www/grow.js'),b=await import('/home/claude/work/www/bal.js');const lv=s.MAIN[%d].lv,rk=g.rankOf(lv);const S=JSON.parse(process.argv[1]);const eq=g.LADDER.filter(e=>e.k==='skill'&&(e.rk!==undefined?rk>=e.rk:lv>=e.lv)).slice(-2).map(e=>e.id);while(eq.length<2)eq.push(null);console.log(JSON.stringify({...S,lv,rk,form:g.FORM_AT[rk],wk:30,eq,sh:[0,1,2,3,4,5,6,7,8].slice(0,2+lv/3|0),up:{a:Math.min(3+rk*3,lv*.28|0),h:Math.min(3+rk*3,lv*.24|0),e:Math.min(3+rk*3,lv*.12|0),s:Math.min(3+rk*3,lv*.14|0)}}))'''%st
    S=json.loads(subprocess.run(['node','--input-type=module','-e',js,'--',json.dumps(S)],capture_output=True,text=True).stdout)
if not isinstance(S.get('lk'),list) or 1:
    lv=S.get('lv',1);S['lk']=[k for k,l in (('horn',11),('wings',27),('sword',34)) if lv>=l];S['eq']=(S['lk']+[None]*3)[:3];S.setdefault('ld',{});S.pop('rl',None)
G=Game(360,170,lvl=3,save=json.dumps(S),init="localStorage.setItem('hm_arc','1');localStorage.setItem('wsh_cfg','{\"rn\":1}')");G.g.set_default_timeout(0)
G.world();G.g.add_script_tag(content=open('/home/claude/work/t/bot.js').read())
r=G.ev(f"BOT({{end:{en},skill:{sk},sides:{sd},wall:{wall*1000}}})")
sv=r.pop('save');
if fo: open(fo,'w').write(sv)
q=r.pop('q');lg=r.pop('log');lv=r.pop('lv');k=r.pop('kinds')
print('hours %.2f'%(r['T']/3600),{x:r[x] for x in r if x not in('T',)});print('kinds',{x:(round(k[x][0]/60,1),k[x][1],round(k[x][0]/max(1,k[x][1]),0)) for x in k});print('quests',' '.join(f'{a}:{b}' for a,b in q.items()));print('levels',' '.join(lv));print('\n'.join(lg));print('ERR',G.err[:6]);G.end()
