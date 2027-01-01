from ed30 import E
E('g3/fly.js',[
("// Flight. He keeps the height he is at.","// Flight. He keeps the height he is at, even a hand's breadth above the grass."),
("tired: false, t: 0, lift: 0 };","tired: false, t: 0, lift: 0, keep: 2, sank: false };"),
("s.roll = s.rr = s.spin = s.boost = s.path = 0;","s.roll = s.rr = s.spin = s.boost = s.path = 0; s.keep = 2; s.sank = false;"),
("const low = f.p.y - g; if (!i.down && low < 2.0) vt = Math.max(vt, (2.0 - low) * 5.5);","""const low = f.p.y - g;
    // near the ground he stays as low as he brought himself; only land rising ahead lifts him, and just by what it rises
    if (i.up || s.lift > 0) { s.keep = clamp(low, s.keep, 2); s.sank = false; } else if (i.down) { s.keep = clamp(Math.min(low, high), .25, 2); s.sank = true; } if (!i.down && low < s.keep) vt = Math.max(vt, Math.min(16, (s.keep - low) * 6));
    // low and slow after coming down: his feet reach for the ground by themselves
    s.land = s.sank && !i.up && !go && !fast && high < .75 && s.S < 2.5 && i.aim == null; if (s.land) vt = -1.8;"""),
])
E('g3/rpg.js',[("if (wing.on && f.p.y <= fl + .02 && f.st !== 'dive' && !B.grd && !wing.tired && vy > -8) f.p.y = fl + .3;","if (wing.on && f.p.y <= fl + .02 && f.st !== 'dive' && !B.grd && !wing.tired && !wing.land && vy > -8) f.p.y = fl + .25;")])
