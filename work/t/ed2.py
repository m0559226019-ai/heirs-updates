p='/home/claude/g3/moves.js'; s=open(p).read()
k="  s_shade: 'sp 16;"; assert s.count(k)==1
s=s.replace(k,"""  // the great moves: gathering, lifting the sky, hurling, stamping, snapping, writing in the air, waking
  inP: 'pos 0,-7,0;hip 8,-28,0;sp 10,10,0;ch 6,10,0;hd -8,12,0;aL -36,-24,14;fL -114;gL 90;aR 18,0,28;fR -66;gR 92;tL -28,6,12;sL 38;tR 12,-4,16;sR 30;kR 8',
  skyP: 'pos 0,2,0;hip 0,-10,0;sp -10,-4,0;ch -12,-6,0;hd -26,6,0;aR -174,0,6;fR -6;wR -30;gR 0;aL 16,0,40;fL -40;gL 55;tL -12,6,8;sL 16;kL 10;tR 8,-4,10;sR 12;kR 14',
  ulT: 'pos 0,-7,10;hip 26,32,0;sp 24,14,0;ch 16,20,0;hd -28,-42,0;aR -60,30,8;fR -8;wR -40;gR 0;aL 22,0,54;fL -50;gL 60;tL -60,0,10;sL 60;tR 32,0,12;sR 24;kR 36',
  wakeP: 'pos 0,2,0;hip -8;sp -16;ch -18;hd -24;aL 16,0,74;fL -28;wL -20;gL 10;aR 16,0,74;fR -28;wR -20;gR 10;tL -14,8,14;sL 22;kL 18;tR 6,8,16;sR 24;kR 28',
  snapP: 'hip 0,-22,0;sp -4,8,0;ch -4,8,0;hd -2,18,0;aR -60,12,34;fR -94;wR -12;gR 48;aL 8,0,14;fL -24;gL 40;tL -8,8,6;sL 10;tR 4,-4,8;sR 6',
  snapQ: 'hip 0,-24,0;sp -2,8,0;ch -4,8,0;hd 4,20,0;aR -54,12,36;fR -86;wR 18;gR 92;aL 8,0,14;fL -24;gL 40;tL -8,8,6;sL 10;tR 4,-4,8;sR 6',
  stompW: 'pos 0,8,0;hip -8;sp 6;ch 2;hd -10;tR -98,0,12;sR 104;kR 10;tL 2,0,4;sL 8;aL -30,0,64;fL -80;aR -30,0,64;fR -80;gL 92;gR 92',
  stompP: 'pos 0,-28,0;hip 14;sp 18;ch 10;hd -26;tR -56,16,24;sR 78;kR -14;tL -44,16,24;sL 82;kL -14;aL 12,0,50;fL -62;aR 12,0,50;fR -62;gL 95;gR 95',
  fistU: 'pos 0,-10,0;hip 0,-14,0;sp -8,0,0;ch -10,6,0;hd -24,8,0;aR -132,0,18;fR -58;gR 96;aL 12,0,40;fL -66;gL 95;tL -34,14,20;sL 54;kL -8;tR -14,14,22;sR 44;kR -6',
  howlP: 'pos 0,-9,0;hip -8;sp -18;ch -18;hd -36;aL 12,0,68;fL -62;gL 62;aR 12,0,68;fR -62;gR 62;tL -26,14,22;sL 44;kL -8;tR -8,14,24;sR 36',
  stillP: 'sp -2;ch -2;hd 6;aL 2,0,8;fL -8;gL 15;aR 2,0,8;fR -8;gR 15;tL -2,0,3;tR 2,0,3;sL 2;sR 2',
  wr1: 'hip 0,20,0;sp 0,10,0;ch 0,10,0;hd 0,-34,0;aR -110,40,20;fR -30;gR 60;aL 6,0,14;fL -40;gL 40;tL -8,4,6;sL 12;tR 6,0,6;sR 8',
  wr2: 'hip 0,20,0;sp 2,14,0;ch 2,16,0;hd 0,-40,0;aR -80,66,10;fR -10;gR 60;aL 6,0,14;fL -40;gL 40;tL -8,4,6;sL 12;tR 6,0,6;sR 8',
  wr3: 'hip 0,20,0;sp -4,8,0;ch -6,6,0;hd -14,-28,0;aR -140,26,24;fR -20;gR 60;aL 6,0,14;fL -40;gL 40;tL -8,4,6;sL 12;tR 6,0,6;sR 8',
"""+k)
open(p,'w').write(s)
p='/home/claude/g3/cast.js'; s=open(p).read(); k="const tA = blank(), tB = blank()"; assert s.count(k)==1
s=s.replace(k,"""{ const h = (n, k, o = {}) => clips[n] = { k: [...k, [99, k[k.length - 1][1], 'l']], b: .10, ...o }; h('ul_in', [[0, 'cine0', 'o'], [.10, 'cine0', 's'], [.34, 'inP', 'o']], { face: 1 }); h('ul_rise', [[0, 'squash', 'o'], [.09, 'squash', 'i'], [.18, 'up', 'o'], [.55, 'hover', 's']], { b: .06, sway: 1 }); h('ul_sky', [[0, 'cine0', 'o'], [.30, 'cine0', 's'], [.58, 'skyP', 'o']], { sway: 1 }); h('ul_throw', [[0, 'skyP', 'o'], [.12, 'smashW', 's'], [.24, 'ulT', 'o']], { b: .06, face: 1 }); h('ul_spread', [[0, 'cine0', 'o'], [.16, 'cine0', 's'], [.34, 'wakeP', 'o']], { face: 1 }); h('ul_kneel', [[0, 'squash', 'o'], [.12, 'pound', 's'], [.8, 'pound', 'l'], [1.3, 'kneel', 's']], { b: .05 }); h('ul_spin', [[0, 'cutRW', 'o'], [.10, 'spin', 'o'], [.44, 'cutR', 'o']], { spin: 720, b: .05 }); h('ul_snap', [[0, 'rest', 'o'], [.30, 'snapP', 's'], [.56, 'snapP', 'l'], [.62, 'snapQ', 'o']], { b: .2, idle: .5 }); h('ul_stomp', [[0, 's_sakhr', 'o'], [.22, 'stompW', 's'], [.36, 'stompP', 'i']], { face: 1 }); h('ul_fist', [[0, 'stompP', 'o'], [.6, 'fistU', 's']], { shake: .7, face: 1 }); h('ul_pound', [[0, 'smashW', 'o'], [.22, 'smashW', 's'], [.37, 'pound', 'o']], { face: 1 }); h('ul_crown', [[0, 'cross', 'o'], [.45, 'kuU', 's']], { face: 0 }); h('ul_howl', [[0, 'agony', 'o'], [.18, 'agony', 's'], [.34, 'howlP', 'o']], { shake: .8, face: 1 }); h('ul_still', [[0, 'stillP', 'l']], { idle: .4 }); h('ul_palm', [[0, 'palmW', 'o'], [.10, 'palm', 'o']], { b: .05 }); h('ul_write', [[0, 'wr3', 'o'], [.28, 'wr2', 's'], [.55, 'wr1', 's'], [.80, 'wr3', 's'], [1.1, 'wr2', 's']], { b: .2 }); h('ul_wake', [[0, 'cine0', 'o'], [.07, 'wakeP', 'o'], [1.0, 'wakeP', 'l'], [1.7, 'proud', 's']], { b: .05, face: 1, sway: 1 }); h('ul_done', [[0, 'land', 'o'], [.3, 'proud', 's']], { idle: .6 }); }
"""+k)
open(p,'w').write(s)
p='/home/claude/g3/forms.js'; s=open(p).read(); k="/* small things that happen all the time around a woken fighter */"; assert s.count(k)==1
s=s.replace(k,"export const orbiters = list => { const m = new T.Mesh(shape(list), mat()); m.frustumCulled = false; m.renderOrder = 5; return { m, U: m.material.uniforms, free() { m.geometry.dispose(); m.material.dispose(); } }; };\n\n"+k)
open(p,'w').write(s)
p='/home/claude/g3/sound.js'; s=open(p).read(); k="export const sfx = {\n"; assert s.count(k)==1
s=s.replace(k,k+"  hush: d => duck(.03, d),\n").replace("['الصوت', 'من غير مزيكا', 'صامت']","['الصوت', 'بلا موسيقى', 'صامت']")
open(p,'w').write(s)
p='/home/claude/g3/stage.js'; s=open(p).read()
a="fx.flock(T0, 'star4' in TILE ? 'petal' : 'petal', s.c2, 1, 1); "; assert s.count(a)==1; s=s.replace(a,"")
a="C.w<-.5?op:1."; assert s.count(a)==1; s=s.replace(a,"C.w<-.01?op:1.")
a="vec3 fl=vec3(-B.x,0.,-B.z);"; assert s.count(a)==1; s=s.replace(a,"vec3 fl=vec3(B.x,0.,B.z)*(C.z>2.5?-1.:1.);")
open(p,'w').write(s)
