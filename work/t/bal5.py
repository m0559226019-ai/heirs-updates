# python bal5.py LV n skill names...   the player as he really is: every legend before this one beaten, the skills they left in his buttons
from h import *
from fgt import S0
import sys,json
lv=int(sys.argv[1]);n=int(sys.argv[2]);sk=float(sys.argv[3]);names=sys.argv[4].split(',')
ORD=['kirin','fenix','haris','draco','malik','emperor'];ADD=dict(kirin=4,fenix=5,haris=2,draco=4,malik=5,emperor=6);LEG={'kirin':'karm','fenix':'wamid','draco':'dbreath','malik':'azure'}
for b in names:
    gal=b in('haris','draco','malik','emperor') or b.startswith('g:');boss=b in ORD
    wb=[k for k in (ORD[:ORD.index(b)] if boss else ['kirin','fenix']+(['draco'] if gal else [])) if k!='haris'];S=S0(lv);S.update(eat=5,wb=wb,ka=1,gv=1,wk=30);S['lk']=['horn','wings','sword']+[LEG[k] for k in wb];S['eq']=(['sword']+[LEG[k] for k in wb if k!='malik'])[-3:];S['eq']=(S['eq']+['wings','horn'])[:3];S['gf']=[1,2,3]+([4] if 'draco' in wb else [])
    G=Game(360,170,lvl=3,save=json.dumps(S));G.g.set_default_timeout(0);G.world()
    if gal: G.ev("(async()=>{const {setWorld}=await import('./spoils.js');setWorld(true)})()")
    src=open('/home/claude/work/t/bot.js').read()
    cp="{ ...B0, x: h().p.x, z: h().p.z - 12, r: B0.gal ? 'star' : B0.g, beast: o.b, nm: B0.n, n: 1, ks: [B0.m], lv: Math.min(80, o.lv + o.add), tmp: 'co', on: true, t: 0, isl: null }" if boss else "{ x: h().p.x, z: h().p.z - 11, r: o.gal ? 'star' : 'desert', ks: o.ks, n: o.ks.length, lv: Math.min(80, o.lv + 1), tmp: 'co', on: true, t: 0 }"
    src=src.replace("while (S().q < o.end && rnow() - t0 < lim) {","""const rs = []; for (const q of D.camps) q.t = 1e15; const B0 = D.BEAST[o.b]; for (let i = 0; i < o.n; i++) { D.put(300, 60); const cp = """+cp+"""; h().hp = 100; h().en = 100; h().core = 70; h().ul = 30; S().eat = 5; h().form = 0; h().maxForm = o.mf; window.__hl = window.__hl || []; h().m.setForm(0); for (const k in D.cds) D.cds[k] = 0; for (let j = 0; j < cp.n; j++) { D.spawnMob(cp, j); D.mobs.at(-1).al = 99; } const m = D.mobs.at(-1), t1 = T, fm = {}; while (D.mobs.some(m => m.st !== 'die') && h().hp > 0 && T - t1 < 420) { if (G.mode() !== 'world') { await step(3); continue; } fm[h().form] = (fm[h().form] || 0) + 1; await fight(); } rs.push([h().hp > 0 ? 'W' : 'L', Math.round(T - t1), Math.round(h().hp), Math.round(Math.max(0, m.hp / m.mx * 100)), S().eat, JSON.stringify(fm)]); while (h().hp <= 0) await step(5); await step(60); D.clearMobs(); await step(5); } return { rs, hl: [window.__hl.length / o.n, window.__hl.reduce((p, c) => p + c[4], 0) / Math.max(1, window.__hl.length), Math.max(0, ...window.__hl.map(c => c[4]))] };
 while (S().q < o.end && rnow() - t0 < lim) {""")
    G.g.add_script_tag(content=src);ks=[] if boss else b.replace('g:','').split('+')
    r=G.ev(f"BOT({{end:999,skill:{sk},n:{n},lv:{lv},b:'{b}',add:{ADD.get(b,0)},mf:{4 if not gal or 'draco' in wb else 3},gal:{'true' if gal else 'false'},ks:{json.dumps(ks)}}})");R=r['rs'];w=sum(x[0]=='W' for x in R)
    print('%-22s lv %d  won %d/%d  mean %ds  hp %d  dates left %.1f'%(b,lv,w,n,sum(x[1] for x in R)/n,sum(x[2] for x in R)/n,sum(x[4] for x in R)/n),[x[:4] for x in R],G.err[:2],'hits/fight %.0f, avg %.1f, top %.0f'%tuple(r['hl']),flush=True);G.end()
