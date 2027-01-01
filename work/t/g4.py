from ed4 import ed
R='/home/claude/g3/rpg.js'; G='/home/claude/g3/game.js'; I='/home/claude/index.src.html'; U='/home/claude/ui.css'; TM='/home/claude/g3/toonmat.js'; C='/home/claude/g3/cast.js'
ed(TM,[
("uniform vec4 hg,gal;uniform vec3 rimC,coreC,flashC,tint,hairS;","uniform vec4 hg,gal,dye;uniform vec3 rimC,coreC,flashC,tint,hairS;"),
("  vec3 night=vec3(0.);float gk=0.;","  // a player's own colour on the coloured cloth\n  if(dye.a>0.&&kd==0.&&lm.r<.1){float mx=max(base.r,max(base.g,base.b)),mn=min(base.r,min(base.g,base.b));base=mix(base,dye.rgb*(mx*1.25+.03),smoothstep(.30,.55,(mx-mn)/(mx+.002))*dye.a);}\n  vec3 night=vec3(0.);float gk=0.;"),
])
s=open(TM).read(); i=s.index('gal:'); print(s[i-200:i+200])
