# trials bench: python tr.py rk n skill
from h import *
import sys,json,subprocess
n=int(sys.argv[2]);sk=float(sys.argv[3]);wall=float(sys.argv[4]) if len(sys.argv)>4 else 100
for rk in [int(x) for x in sys.argv[1].split(',')]:
    js='''const g=await import('/home/claude/g3/grow.js'),b=await import('/home/claude/g3/bal.js'),s=await import('/home/claude/g3/saga.js');const rk=%d,lv=g.RANKS[rk].cap;const S=JSON.parse(process.argv[1]);const q=s.MAIN.findIndex(q=>q.lv>=lv);const eq=g.LADDER.filter(e=>e.k==='skill'&&(e.rk!==undefined?rk>=e.rk:lv>=e.lv)).slice(-2).map(e=>e.id);while(eq.length<2)eq.push(null);console.log(JSON.stringify({...S,sv:3,q,lv,rk,form:g.FORM_AT[rk],wk:30,eq,sh:[0,1,2,3],up:{a:Math.min(3+rk*3,lv*.28|0),h:Math.min(3+rk*3,lv*.24|0),e:Math.min(3+rk*3,lv*.12|0),s:Math.min(3+rk*3,lv*.14|0)}}))'''%rk
    S=json.loads(subprocess.run(['node','--input-type=module','-e',js,'--',PRO],capture_output=True,text=True).stdout)
    G=Game(360,170,lvl=3,save=json.dumps(S));G.g.set_default_timeout(0);G.world();src=open('/home/claude/bot.js').read()
    src=src.replace("while (S().q < o.end && rnow() - t0 < lim) {","let tr = 0, wins = 0, res = [], t9 = 0, h9 = 100; while (tr < o.n && rnow() - t0 < lim) { if (S().rk !== o.rk) { wins++; tr++; res.push(['W', Math.round(T - t9), Math.round(h9)]); S().rk = o.rk; S().form = o.form; S().lv = o.lv; h().maxForm = o.form; continue; } if (!D.rf()) S().eat = 4; if (D.rf()) { h9 = h().hp; } else if (S().tl) { S().tl = 0; tr++; res.push(['L', Math.round(T - t9), window.__rfi]); } else if (0 && D.ripe() && G.mode() === 'world' && !G.rpg.busy() && h().hp > 0 && t9 && T - t9 > 8 && window.__rfs) { window.__rfs = 0; tr++; res.push(['L', Math.round(T - t9), window.__rfi]); } if (!D.rf() && G.mode() === 'world' && !G.rpg.busy() && h().hp > 0 && h().p.y > -50) { t9 = T; } if (D.rf()) { window.__rfs = 1; window.__rfi = D.rf().i; } ")
    src=src.replace("stop(); return { ...out,","stop(); return { res, wins, ...out,")
    G.g.add_script_tag(content=src);G.ev('window.__hl=[]');r=G.ev(f"BOT({{end:999,skill:{sk},wall:{wall*1000},n:{n},rk:{rk},form:{S['form']},lv:{S['lv']}}})")
    print('rank',rk,'lv',S['lv'],'wins',r['wins'],r['res'],'real',r['real'],G.err[:2])
    if os.environ.get('HL'):
        import collections
        c=collections.Counter();
        for h in G.ev('window.__hl'): c[tuple(h[:4])+(h[5],)]+=h[4]
        print(c.most_common(14))
    G.end()
