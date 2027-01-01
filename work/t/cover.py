# cover art and app icon: a painted night with the broken star of the story, and the hero himself drawn by the game in front of it
import math,numpy as np,cv2,cairocffi as C,sys
from h import *
def noise(h,w,s,seed,oc=5):
    r=np.random.default_rng(seed);o=np.zeros((h,w),np.float32);a=1;t=0
    for i in range(oc): k=max(2,int(s*2**i));o+=a*cv2.resize(r.random((k*h//w+2,k+2)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC);t+=a;a*=.55
    return o/t
hx=lambda s:np.array([int(s[i:i+2],16) for i in(1,3,5)],np.float32)/255
def backdrop(W,H,cx,cy,R,seed=5,ridge=True):
    y,x=np.mgrid[0:H,0:W].astype(np.float32);v=y/H
    stops=[(0,'#070a24'),(.35,'#1b1a55'),(.62,'#5a2a78'),(.82,'#d8566a'),(1,'#ffb45e')];im=np.zeros((H,W,3),np.float32)
    for c in range(3): im[...,c]=np.interp(v,[a for a,_ in stops],[hx(b)[c] for _,b in stops])
    n=noise(H,W,3,seed);m=noise(H,W,6,seed+1);cl=np.clip((n-.47)*5,0,1)*np.clip((m-.35)*2.4,0,1);im+=cl[...,None]*(hx('#3f7fd0')*(1-v[...,None])+hx('#ff8a7a')*v[...,None])*.42
    d=np.hypot(x-cx,y-cy)/R;im+=np.exp(-(d*1.05)**2)[...,None]*hx('#ffcf7a')*.62+np.exp(-(d*.45)**2)[...,None]*hx('#c8508a')*.22
    r=np.random.default_rng(seed);
    for i in range(int(W*H/3800)):
        px,py=r.random()*W,r.random()**1.6*H*.75;b=r.random()**4;cv2.circle(im,(int(px*16),int(py*16)),int((.5+b*1.9)*16*W/1600),tuple(float(q) for q in np.array([.75,.85,1])*(.35+b)),-1,cv2.LINE_AA,4)
    s=C.ImageSurface(C.FORMAT_ARGB32,W,H);c=C.Context(s)
    # the great star: an eight-pointed star of facets, split by cracks, with an engraved ring
    c.translate(cx,cy)
    for rr,w,a in((1.10,.012,.8),(1.16,.004,.7),(.90,.004,.5)): c.arc(0,0,R*rr,0,7);c.set_line_width(R*w);c.set_source_rgba(1,.86,.55,a);c.stroke()
    for i in range(64):
        a=i*math.pi/32;l=.05 if i%4 else .10;c.move_to(math.cos(a)*R*1.18,math.sin(a)*R*1.18);c.line_to(math.cos(a)*R*(1.18+l),math.sin(a)*R*(1.18+l));c.set_line_width(R*.006);c.set_source_rgba(1,.86,.55,.75);c.stroke()
    for i in range(8):
        a=i*math.pi/4-math.pi/2;L=R*(1.5 if i%2==0 else 1.02);off=R*(.03+.035*((i*5)%3));w=.27
        for sd,col in((-1,('#fff6d2','#ffc765')),(1,('#ffb648','#a8461f'))):
            ox,oy=math.cos(a)*off,math.sin(a)*off;c.move_to(ox,oy);c.line_to(ox+math.cos(a+sd*math.pi/8)*R*w*1.35,oy+math.sin(a+sd*math.pi/8)*R*w*1.35);c.line_to(ox+math.cos(a)*L,oy+math.sin(a)*L);c.close_path();g=C.LinearGradient(0,0,math.cos(a)*L,math.sin(a)*L);g.add_color_stop_rgb(0,*hx(col[0]));g.add_color_stop_rgb(1,*hx(col[1]));c.set_source(g);c.fill()
    rr=np.random.default_rng(3)
    for k in range(5):
        a=k*1.26+.5;px=py=0;c.move_to(0,0)
        for j in range(5): a+=rr.uniform(-.55,.55);px+=math.cos(a)*R*.07;py+=math.sin(a)*R*.07;c.line_to(px,py)
        c.set_line_width(R*.018);c.set_source_rgba(.20,.95,.88,.95);c.stroke()
    c.identity_matrix()
    # falling shards
    for k,(fx,fy,l,w) in enumerate(((.10,.16,.20,.010),(.27,.08,.12,.005),(.80,.13,.22,.011),(.93,.34,.16,.007),(.68,.05,.10,.004),(.04,.42,.12,.006))):
        x1,y1=fx*W,fy*H;l*=W;w*=W;dx,dy=-.80,.60
        g=C.LinearGradient(x1-dx*l,y1-dy*l,x1,y1);g.add_color_stop_rgba(0,1,.45,.4,0);g.add_color_stop_rgba(.8,1,.72,.42,.65);g.add_color_stop_rgba(1,1,1,.92,1);c.move_to(x1-dx*l,y1-dy*l);c.line_to(x1-dy*w*.5,y1+dx*w*.5);c.line_to(x1+dy*w*.5,y1-dx*w*.5);c.close_path();c.set_source(g);c.fill();c.arc(x1,y1,w*.5,0,7);c.set_source_rgba(1,.98,.88,1);c.fill();q=C.RadialGradient(x1,y1,0,x1,y1,w*2.6);q.add_color_stop_rgba(0,1,.85,.5,.7);q.add_color_stop_rgba(1,1,.5,.3,0);c.set_source(q);c.arc(x1,y1,w*2.6,0,7);c.fill()
    L=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4).astype(np.float32)/255;L=L[...,[2,1,0,3]];im=im*(1-L[...,3:])+L[...,:3];g=cv2.GaussianBlur(cv2.resize(L[...,:3],(W//4,H//4)),(0,0),R/26);im+=cv2.resize(g,(W,H))*.55
    if ridge:
        for i,(b,am,col) in enumerate(((.74,.13,'#6a3a78'),(.82,.10,'#3a2358'),(.90,.07,'#150f30'))):
            p=noise(1,W,5+i*4,seed+20+i,6)[0];p=np.convolve(np.pad(p,4,mode='edge'),np.ones(9)/9,'valid');e=(b-(p-.5)*am*2.6)*H;k=np.clip(y-e[None],0,1)[...,None];im=im*(1-k)+hx(col)*k*(1+.5*np.clip((e[None]+26-y)/26,0,1)[...,None])
    return (np.clip(im,0,1)[...,::-1]*255).astype(np.uint8)
def shoot(W,H,bg,eye,hero_x,clip,sec,form=0,face=0):
    G=Game(W,H,lvl=0,save=PRO);ev=G.ev;ev("G.lowres=1.5;G.setLvl(0);document.querySelectorAll('body>*').forEach(e=>{if(e.tagName!=='CANVAS')e.style.visibility='hidden'})");cv2.imwrite('/home/claude/g3/view_bg.png',bg)
    G.g.evaluate("""([e,cl,fo])=>(async()=>{const T=await import('three'),{GX}=await import('./gfx.js');const P=await G.hero('shihab');P.clip=cl;P.form=fo;P.m.setForm(fo);P.dir.set(0,0,1);const t=await new T.TextureLoader().loadAsync('./view_bg.png');t.colorSpace=T.SRGBColorSpace;const fo2=e[6]*Math.PI/360,D=9,h=2*D*Math.tan(fo2),m=new T.Mesh(new T.PlaneGeometry(h*innerWidth/innerHeight,h),new T.ShaderMaterial({uniforms:{t:{value:t}},vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'uniform sampler2D t;varying vec2 u;void main(){vec3 c=texture2D(t,u).rgb;gl_FragColor=vec4(c*1.02,1.);}'}));
     G.scene.add(m);const y=P.p.y;G.eye=[e[0],y+e[1],e[2],e[3],y+e[4],e[5],e[6]];window.go2=()=>{G.arena().G.visible=false;m.position.copy(G.cam.position);m.quaternion.copy(G.cam.quaternion);m.translateZ(-D);GX.sun.value.set(-.55,.42,.72).normalize();GX.sunC.value.set('#fff0e2').multiplyScalar(1.18);GX.skyA.value.set('#8fa4ff').multiplyScalar(.62);GX.gndA.value.set('#ff9a7a').multiplyScalar(.40);GX.fogR.value.set(400,.0001,1.3,0);GX.cl.value.set(0,0,.005,0);G.GU.rayK.value=0;P.m.bt=9;P.m.wind.set(2.4,.5,-1.2)};window.kk=1})()""",[eye,clip,form]);G.g.wait_for_function('window.kk')
    for i in range(int(sec*30)): ev("go2();G.once(1/30,false)")
    ev("go2();for(let i=0;i<20;i++)G.P().m.look(.05,%d);G.once(.001,true);go2();G.once(.0001,true)"%face);G.g.screenshot(path='/tmp/cov.png',timeout=90000);print(G.err);G.end();os.remove('/home/claude/g3/view_bg.png');return cv2.imread('/tmp/cov.png')
if __name__=='__main__':
    k=sys.argv[1]
    if k=='cover': cv2.imwrite('/tmp/cover.png',shoot(1600,900,backdrop(1600,900,520,330,300),[-.35,.96,2.85,.52,1.27,0,34],0,'ul_still',1.2,0,0))
    if k=='icon': cv2.imwrite('/tmp/icon.png',shoot(1000,1000,backdrop(1000,1000,500,420,300,9,False),[-.40,1.73,2.0,.03,1.74,0,26],0,'rest',1.2,0,0))
