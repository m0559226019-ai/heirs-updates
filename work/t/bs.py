# beasts bench: python bs.py n skill [names]
from h import *
from fgt import S0
import sys,json
n=int(sys.argv[1]);sk=float(sys.argv[2]);names=sys.argv[3].split(',') if len(sys.argv)>3 else None
import subprocess
lv=json.loads(subprocess.run(['node','--input-type=module','-e',"const {MAIN}=await import('/home/claude/g3/saga.js');const o={};MAIN.forEach((q,i)=>q.s.forEach(s=>{if(s.k==='beast')o[s.b]=q.lv;if(s.k==='dive'&&s.boss&&!(s.boss in o))o[s.boss]=q.lv}));console.log(JSON.stringify(o))"],capture_output=True,text=True).stdout)
for b in (names or lv):
    S=S0(max(1,lv[b]));S['eat']=4;G=Game(360,170,lvl=3,save=json.dumps(S));G.g.set_default_timeout(0);G.world();src=open('/home/claude/bot.js').read()
    src=src.replace("while (S().q < o.end && rnow() - t0 < lim) {","""const rs = []; for (const q of D.camps) q.t = 1e15; const B0 = D.BEAST[o.b]; for (let i = 0; i < o.n; i++) { D.put(300, 60); const cp = { ...B0, x: h().p.x, z: h().p.z - 12, r: B0.g, beast: o.b, nm: B0.n, n: 1, ks: [B0.m], tr: 1, lv: o.lv, tmp: 'co', on: true, t: 0 }; h().hp = 100; h().en = 100; h().core = 60; h().ul = 30; S().eat = 4; h().form = 0; h().m.setForm(0); for (const k in D.cds) D.cds[k] = 0; D.spawnMob(cp, 0); const m = D.mobs.at(-1); m.al = 99; const t1 = T; while (D.mobs.some(m => m.st !== 'die') && h().hp > 0 && T - t1 < 400) { if (G.mode() !== 'world') { await step(3); continue; } await fight(); } rs.push([h().hp > 0 ? 'W' : 'L', Math.round(T - t1), Math.round(h().hp), Math.round(Math.max(0, m.hp / m.mx * 100)), S().eat]); while (h().hp <= 0) await step(5); await step(60); D.clearMobs(); await step(5); } return { rs };
 while (S().q < o.end && rnow() - t0 < lim) {""")
    G.g.add_script_tag(content=src);r=G.ev(f"BOT({{end:999,skill:{sk},n:{n},lv:{lv[b]},b:'{b}'}})")
    print('%-8s lv %2d'%(b,lv[b]),sum(x[0]=='W' for x in r['rs']),'/',n,r['rs'],G.err[:1],flush=True);G.end()
