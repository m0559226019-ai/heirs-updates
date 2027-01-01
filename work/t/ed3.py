p='/home/claude/g3/forms.js'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
i=s.index("const AF = `"); j=s.index("const AG = ")
s=s[:i]+"""const AF = `uniform float time,k,sd;uniform vec3 c,c2;uniform sampler2D nz;varying vec2 u;
void main(){if(k<.004)discard;float x=u.x,y=u.y,t=time;float n=texture2D(nz,vec2(x*.42+sd,y*.42-t*.70)).r*.58+texture2D(nz,vec2(x*1.0-sd,y*1.05-t*1.45)).g*.42;x+=(texture2D(nz,vec2(y*.6-t*.6,sd)).g-.5)*.30*y;
 float w=.66*pow(max(0.,1.-y),.60)*sqrt(smoothstep(-.02,.24,y)),d=abs(x)/max(w,.02),e=1.-d*d+(n-.52)*(.75+y*2.3);
 float a=smoothstep(.0,.07,e),in1=smoothstep(.10,.55,e),b=smoothstep(.16,.24,e)*(1.-smoothstep(.28,.62,e)),h=smoothstep(.0,.05,e)*(1.-smoothstep(.05,.13,e));float f=smoothstep(1.,.78,y)*smoothstep(.0,.10,y);
 float lick=smoothstep(.56,.72,n)*in1*(.35+y);
 vec3 q=c*(a*(1.-in1*.86))*.62+mix(c,c2,.6)*b*.42+(c2*.5+.45)*h*.70+c*lick*.30;gl_FragColor=vec4(q*f*min(k,1.2),0.);}`;
"""+s[j:]
r("m.xy+=(x*position.x*1.75+y*(position.y*3.9*hi-.45))*s;m.z-=.55*s;","m.xy+=(x*position.x*1.55+y*(position.y*3.5*hi-.30))*s;m.z-=.50*s;")
r("if (R() < .30 * k) fx.flame(around(p, .42, 0, .7), rnd(.45, .8), c, c2, rnd(.35, .6), 2.2, .8);","if (R() < .22 * k) fx.flame(around(p, .55, -.1, .3), rnd(.22, .42), c, c2, rnd(.35, .6), 1.6, 1);")
i=s.index("  shihab: [0,\n"); j=s.index("  mirror: [0, { hg:",i)
s=s[:i]+"""  shihab: [0,
    { hg: ['#ff3a1a', .75], eye: .9, pw: .13, crack: .42, list: [{ k: 'halo', t: 'ring', r: .92, spin: .3 }, { k: 'fan', n: 11, r: .98, s: .21, a0: -8, a1: 188, w: .16, fall: .35 }, { k: 'orb', n: 6, r: 1.0, s: .060, h: [-.7, .6], spin: 1.3, w: .55 }, { k: 'orb', t: 'glow', n: 6, r: 1.0, s: .26, h: [-.7, .6], spin: 1.3 }] },
    { hg: ['#8c6bff', .70], eye: 1, pw: .15, crack: .5, list: [{ k: 'halo', t: 'chart2', r: 1.0, spin: .32 }, { k: 'halo', t: 'ring', r: 1.16, spin: -.2, z: -.36 }, { k: 'fan', n: 11, r: 1.10, s: .20, a0: -18, a1: 198, w: .18, fall: .3 }] },
    { hg: ['#7af0ff', .26], gal: ['#8a4cff', 1], eye: 1, pw: .13, crack: .34, list: [{ k: 'halo', t: 'chart1', r: 1.26, spin: .12, z: -.44 }, { k: 'halo', t: 'chart2', r: .80, spin: -.22, z: -.42 }, { k: 'wing', n: 5, L: 2.2, W: .19, fall: .48 }, { k: 'fan', n: 12, r: 1.24, s: .14, a0: 0, a1: 330, w: .22, z: -.44 }, { k: 'orb', t: 'star4', n: 12, r: 1.0, s: .085, h: [-.9, .8], spin: .6 }] }],
"""+s[j:]
for a,b in (("hg: ['#ffffff', .7], eye: 1, pw: .36, crack: .8","hg: ['#ffffff', .3], eye: 1, pw: .14, crack: .55"),("hg: ['#ff5a1a', 1.6], eye: .8, pw: .34, crack: .35","hg: ['#ff5a1a', .85], eye: .8, pw: .14, crack: .3"),("hg: ['#ffb03a', 1.0], eye: .6, pw: .28, crack: .25","hg: ['#ffb03a', .5], eye: .6, pw: .12, crack: .2"),("hg: ['#ff4a12', 1.5], eye: .9, pw: .30, crack: 1.35","hg: ['#ff4a12', .8], eye: .9, pw: .13, crack: 1.1"),("hg: ['#ff2550', 1.1], eye: 1, pw: .42, crack: .6","hg: ['#ff2550', .6], eye: 1, pw: .16, crack: .5"),("hg: ['#ffa23a', 1.0], eye: .8, pw: .30, crack: 1.1","hg: ['#ffa23a', .55], eye: .8, pw: .13, crack: .9"),("hg: ['#ff6ab0', .9], eye: 1, pw: .36, crack: .4","hg: ['#ff6ab0', .5], eye: 1, pw: .15, crack: .35"),("hg: ['#dff6ff', .8], eye: .7, pw: .32, crack: .3","hg: ['#dff6ff', .4], eye: .7, pw: .13, crack: .25")): r(a,b)
r("vec3 k=mix(c2*1.25,c,smoothstep(0.,.55,y+(n-.5)*.3))*a*1.15+(vec3(.9)+c2*.7)*vein*tip*(1.-y)*.9;","vec3 k=mix(mix(c,c2,.5),c,smoothstep(0.,.45,y+(n-.5)*.3))*a*.85+(vec3(.6)+c2*.6)*vein*tip*(1.-y*.6)*.75;k*=smoothstep(.0,.22,y);")
r("vec3 k=(c*t.r+c2*t.g)*hot;gl_FragColor=","vec3 k=(c*t.r*.95+mix(c,c2,.75)*t.g*.85)*hot*(md<.5?.72:1.);gl_FragColor=")
open(p,'w').write(s)
p='/home/claude/g3/toonmat.js'; s=open(p).read()
r("t=smoothstep(.22,1.,y);col+=hg.rgb*hg.a*t*t*","t=smoothstep(.38,1.,y);col+=hg.rgb*hg.a*t*t*")
open(p,'w').write(s)
