from ed4 import ed
R='/home/claude/g3/rpg.js'; G='/home/claude/g3/game.js'; I='/home/claude/index.src.html'; U='/home/claude/ui.css'
ed(R,[
("bulStep(dt, zk); hzStep(dt * zk); skillStep(dt);","bulStep(dt, zk); hzStep(dt * zk); burnStep(dt * zk); skillStep(dt);"),
("if (dead || wing.on || !f.gr || !(free(f) || f.st === 'atk' && f.t > f.B.hit)","if (dead || !f.gr && !wing.on || !(free(f) || f.st === 'atk' && f.t > f.B.hit)"),
("const k = Math.min(1, f.t * 3); f.v.x = f.v.z = 0; mo.sp = 0;","const k = Math.min(1, f.t * 3); f.v.x = f.v.z = 0; if (wing.on) f.v.y = 0; mo.sp = 0;"),
])
s=open(G).read()
import re
print(re.findall(r"import [^\n]*(?:bal|guard)\.js';",s)); print(s[:200])
