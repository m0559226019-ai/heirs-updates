from ed4 import ed
ed('/home/claude/g3/stage.js',[
 ("q+=vec3(1.,.95,.85)*exp(-r*r*46.)*2.4+c2*exp(-r*r*9.)*.7;","q*=smoothstep(.0,.16,r)*.75+.25;q+=vec3(1.,.95,.85)*exp(-r*r*90.)*1.5+c2*exp(-r*r*16.)*.42;"),
 ("fx.blast(p, r, s.c, smoke, { n: 8 }); fx.pillar(","fx.blast(p, r * 1.15, s.c, smoke, { n: 9, life: 1.25 }); fx.put(p, V(), .75, r * 1.1, r * 2.3, TILE.glow, s.c, s.c2, 1, 0, 0, 0, 0, 0, 0, 1.5); fx.put(p, V(), .42, r * 1.6, r * 2.6, TILE.burst2, s.c2, '#ffffff', 1, 0, 0, 0, 0, R() * 6, 0, 1.5); fx.put(p, V(), .60, r * .8, r * 1.5, TILE.glow, s.c2, '#ffffff', 1, 0, 0, 0, 0, 0, 0, 1.6); fx.pillar("),
])
ed('/home/claude/g3/arena.js',[("const hm = makePlain(6),","const hm = makePlain(a.markL ?? 6),")])
s=open('/home/claude/g3/data.js').read()
for k,l in (('markAt: [-34, -72, 1.25, .44] }',5),('markAt: [-30, -76, 1.5, .5] }',2),('markAt: [-58, -46, 1.1, .6] }',5),('markAt: [-32, -76, 1.35, .42] }',2)):
    assert s.count(k)==1,k; s=s.replace(k,k[:-2]+', markL: %d }'%l)
open('/home/claude/g3/data.js','w').write(s)
