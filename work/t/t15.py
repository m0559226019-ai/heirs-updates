src=open('/home/claude/t14.py').read()
i=src.index("    for k in ('wave'"); j=src.index("    b.close()\n'''")
src=src[:i]+'''    go('seq'); ev(f"(()=>{{const p={D}goal('m');{D}put(p.x+1.5,p.z);{D}hero().hp=100}})()"); w(3000)
    print(ev(f"[{D}cur('m'),{D}hero().p.distanceTo({D}goal('m')),document.getElementById('use')&&document.getElementById('use').textContent,G.mode(),{D}save().act.m]"))
    for rd in range(3):
        ev(D+"acts.use()"); print('after use',ev(f"[{D}run.m.busy,{D}run.m.on,{D}run.m.seq]"))
        try: g.wait_for_function("(()=>{const r=G.rpg.dbg.run.m;return r&&r.on&&!r.busy})()",timeout=20000)
        except Exception as e: print('no turn'); break
        sq=ev(D+"run.m.seq")
        for z in sq:
            ev(f"(()=>{{const q={D}run.m.s[{z}].p;{D}hero().p.set(q.x+1.2,q.y,q.z)}})()"); w(100); ev("G.rpg.tick(.21,true)"); print(z,ev(f"[{D}run.m.k,{D}run.m.on,{D}run.m.busy,document.getElementById('use').textContent,getComputedStyle(document.getElementById('use')).display,G.mode(),{D}hero().p.toArray().map(v=>v|0),{D}run.m.s.map(q=>q.p.distanceTo({D}hero().p)|0),{D}hero().st]")); ev(D+"acts.use()"); w(150)
        w(1500); print('seq',rd,ev(D+"save().act.m"),ev(D+"save().q"))
        if ev(D+"cur('m').k")!='seq': break
    shot('seqend')
'''+src[j:]
exec(src)
