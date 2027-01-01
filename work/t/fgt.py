# open-field fights: python fgt.py lv n skill kinds
from h import *
import sys,json,subprocess
def S0(lv):
    js='''const g=await import('/home/claude/work/www/grow.js'),b=await import('/home/claude/work/www/bal.js'),s=await import('/home/claude/work/www/saga.js');const lv=%d,rk=g.rankOf(lv);const S=JSON.parse(process.argv[1]);const q=s.MAIN.findIndex(q=>q.lv>=lv),Q=q<0?s.MAIN.length:q;const eq=g.LADDER.filter(e=>e.k==='skill'&&(e.rk!==undefined?rk>=e.rk:lv>=e.lv)).slice(-2).map(e=>e.id);while(eq.length<2)eq.push(null);console.log(JSON.stringify({...S,sv:3,q:Q,act:{},lv,rk,form:g.FORM_AT[rk],wk:30,eq,eat:0,sh:[0,1,2,3],up:{a:Math.min(3+rk*3,lv*.28|0),h:Math.min(3+rk*3,lv*.24|0),e:Math.min(3+rk*3,lv*.12|0),s:Math.min(3+rk*3,lv*.14|0)}}))'''%lv
    S=json.loads(subprocess.run(['node','--input-type=module','-e',js,'--',PRO],capture_output=True,text=True).stdout);S['lk']=[k for k,l in (('horn',11),('wings',27),('sword',34)) if lv>=l];S['eq']=(S['lk']+[None]*3)[:3];S['ld']={};S.pop('rl',None);return S
if __name__=='__main__':
    n=int(sys.argv[2]);sk=float(sys.argv[3]);kinds=sys.argv[4].split(',')
    for lv in [int(x) for x in sys.argv[1].split(',')]:
        S=S0(lv);G=Game(360,170,lvl=3,save=json.dumps(S));G.g.set_default_timeout(0);G.world();src=open('/home/claude/work/t/bot.js').read()
        src=src.replace("while (S().q < o.end && rnow() - t0 < lim) {","""const { MOB } = await import('./mobs.js'), { mobModel, need } = await import('./cast.js').then(async m => ({ need: m.need, mobModel: (await import('./mobs.js')).mobModel })); const RES = {}; for (const q of D.camps) q.t = 1e15;
 for (const kk of o.kinds) { const ks = kk.split('+'); await need(ks.map(k => mobModel(k))); const rec = { w: 0, t: 0, hp: 0, n: 0, ults: 0 }; for (let i = 0; i < o.n; i++) { D.put(300, 60); const cp = { x: h().p.x, z: h().p.z - 9, r: 'desert', ks, n: ks.length, lv: o.lv, tmp: 'co', on: true, t: 0 }; h().hp = 100; h().en = 60; h().core = 30; h().ul = 20; h().form = 0; h().m.setForm(0); for (const k in D.cds) D.cds[k] = 0; for (let j = 0; j < ks.length; j++) { D.spawnMob(cp, j); const m = D.mobs.at(-1); m.al = 99; } const t1 = T; while (D.mobs.some(m => m.st !== 'die') && h().hp > 0 && T - t1 < 150) { if (!['world'].includes(G.mode())) { await step(3); continue; } const f9 = h().hp; await fight(); if (h().hp > 0) rec.last = h().hp; } if (h().hp > 0) { rec.w++; rec.hp += h().hp; } rec.t += T - t1; rec.n++; while (h().hp <= 0) await step(5); await step(60); D.clearMobs(); await step(5); } RES[kk] = [rec.w + '/' + rec.n, 't ' + (rec.t / rec.n).toFixed(1), 'hp ' + (rec.w ? rec.hp / rec.w : 0).toFixed(0)]; } return { RES, real: (rnow() - t0) / 1000 | 0 };
 while (S().q < o.end && rnow() - t0 < lim) {""")
        G.g.add_script_tag(content=src);r=G.ev(f"BOT({{end:999,skill:{sk},n:{n},lv:{lv},kinds:{json.dumps(kinds)}}})")
        print('lv',lv,' | '.join(f"{k}: {' '.join(v)}" for k,v in r['RES'].items()),'real',r['real'],G.err[:2]);G.end()
