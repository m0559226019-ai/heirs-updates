# lords bench: python lords.py n skill names [dlv]   the hero stands dlv levels above the lord's floor
from h import *
from fgt import S0
import sys,json
n=int(sys.argv[1]);sk=float(sys.argv[2]);names=sys.argv[3].split(',');dl=int(sys.argv[4]) if len(sys.argv)>4 else 0
LV=dict(ramk=9,serpk=14,crabk=18,hawkk=24,shardk=30,apek=36,spidk=42,mantk=50,kirin=62,fenix=66,draco=64,malik=68,haris=64)
for b in names:
    lv=LV[b]+dl;S=S0(lv);S['eat']=5;G=Game(360,170,lvl=3,save=json.dumps(S));G.g.set_default_timeout(0);G.world();G.ev("(async()=>{if(%d){const {setWorld}=await import('./spoils.js');G.rpg.dbg.save().gf=[1,2,3];setWorld(true)}})()"%(b in ('draco','malik','haris')));src=open('/home/claude/bot.js').read()
    src=src.replace("while (S().q < o.end && rnow() - t0 < lim) {","""const rs = []; for (const q of D.camps) q.t = 1e15; const B0 = D.BEAST[o.b]; for (let i = 0; i < o.n; i++) { D.put(300, 60); const cp = { ...B0, x: h().p.x, z: h().p.z - 12, r: B0.gal ? 'star' : B0.g, beast: o.b, nm: B0.n, n: 1, ks: [B0.m], lv: Math.max(B0.lv||1, o.lv + ({kirin:3,fenix:4,draco:4,malik:5}[o.b]||2)), tmp: 'co', on: true, t: 0 }; h().hp = 100; h().en = 100; h().core = 60; h().ul = 30; S().eat = 5; h().form = 0; h().m.setForm(0); for (const k in D.cds) D.cds[k] = 0; window.__hl = window.__hl || []; D.spawnMob(cp, 0); const m = D.mobs.at(-1); m.al = 99; const t1 = T, at = {}; let la = ''; while (D.mobs.some(m => m.st !== 'die') && h().hp > 0 && T - t1 < 400) { if (G.mode() !== 'world') { await step(3); continue; } if (m.st === 'strike' && la !== m.atk + m.t) { if (la.split(' ')[0] !== m.atk || m.t < .05) at[m.atk] = (at[m.atk] || 0) + 1; la = m.atk + ' ' + m.t; } await fight(); } rs.push([h().hp > 0 ? 'W' : 'L', Math.round(T - t1), Math.round(h().hp), Math.round(Math.max(0, m.hp / m.mx * 100)), S().eat, JSON.stringify(at)]); while (h().hp <= 0) await step(5); await step(60); D.clearMobs(); await step(5); } const HL = {}; for (const q of window.__hl || []) { const k = q[3] + (q[6] === 'guard' ? '*' : ''); HL[k] = HL[k] || [0, 0]; HL[k][0]++; HL[k][1] += q[4]; } return { HL, rs, wb: S().wb, rl: S().rl };
 while (S().q < o.end && rnow() - t0 < lim) {""")
    G.g.add_script_tag(content=src);r=G.ev(f"BOT({{end:999,skill:{sk},n:{n},lv:{lv},b:'{b}'}})")
    print('%-7s lv %2d'%(b,lv),sum(x[0]=='W' for x in r['rs']),'/',n,r['rs'],r['HL'],G.err[:2],flush=True);G.end()
