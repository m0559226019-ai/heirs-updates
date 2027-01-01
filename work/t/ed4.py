def ed(p,l):
    s=open(p).read()
    for a,b in l:
        assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
    open(p,'w').write(s)
if __name__=="__main__": ed('/home/claude/g3/stage.js',[("fx.pillar(G0, 2.6, 36, c1, brief ? .9 : 1.5); fx.pillar(G0, 1.3, 44, c2, brief ? .7 : 1.1);","fx.pillar(G0, 1.7, 40, c1, brief ? .6 : .85); fx.pillar(G0, .9, 46, c2, brief ? .5 : .75);"),
 ("s.ev = [[0, () => { pose(f, 'cine'); sfx.rise();","s.ev = [[0, () => { pose(f, 'ul_gather'); f.m.veil && f.m.veil(); sfx.rise();")])
if __name__=="__main__": ed('/home/claude/g3/cast.js',[("  A.open = v =>","  A.veil = () => { if (dc[form]) dc[form].m.visible = false; };\n  A.open = v =>"),("h('ul_rise', [","h('ul_gather', [[0, 'cine0', 'o'], [1.15, 'cine0', 's'], [1.42, 'inP', 'o']], { shake: 1, face: 1, b: .16 }); h('ul_rise', [")])
