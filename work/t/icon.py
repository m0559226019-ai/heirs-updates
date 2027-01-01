# App icon: Shihab, the game's own hero, over the broken star of the story.
import cv2,numpy as np,math,cairocffi as C
import cv as V
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--disable-background-networking']);g=b.new_page(viewport={'width':1200,'height':1200})
    g.goto(f'http://127.0.0.1:{V.srv.server_port}/view.html');g.wait_for_function('window.ok',timeout=60000)
    im=[]
    for col in ('#000','#fff'):
        g.evaluate(f"()=>{{GP.visible=false;S.fog=null;S.background=new TH.Color('{col}')}}")
        g.evaluate('a=>shoot(...a)',[1200,1200,[['shihab','menu',0,0,-.25,0,0]],[[.10,1.50,1.55,.0,1.47,0,27]]]); f='/tmp/ic.png'; g.screenshot(path=f); im.append(cv2.imread(f).astype(np.float32))
    b.close()
k,w=im; al=1-np.clip((w-k).mean(2)/255,0,1); rgb=np.where(al[...,None]>.004,k/np.maximum(al[...,None],.004),0).clip(0,255)
fg=np.dstack([rgb,al*255]).astype(np.uint8); cv2.imwrite('/tmp/fg.png',fg); print(al.mean(), np.argwhere(al>.5).min(0), np.argwhere(al>.5).max(0))
def bg(S):
    s=C.ImageSurface(C.FORMAT_RGB24,S,S);c=C.Context(s);c.scale(S,S)
    q=C.LinearGradient(0,0,.3,1);q.add_color_stop_rgb(0,.10,.05,.20);q.add_color_stop_rgb(.55,.36,.10,.30);q.add_color_stop_rgb(1,1,.48,.27);c.set_source(q);c.paint()
    q=C.RadialGradient(.5,.42,0,.5,.42,.5);q.add_color_stop_rgba(0,1,.86,.5,.9);q.add_color_stop_rgba(1,1,.5,.3,0);c.set_source(q);c.paint()
    c.translate(.5,.44)
    for i in range(8):
        a=i*math.pi/4+.2;L=.40 if i%2==0 else .27;W=.052;c.save();c.rotate(a);c.translate(.035,0);c.move_to(0,-W);c.line_to(L,0);c.line_to(0,W);c.line_to(.02,0);c.close_path();c.set_source_rgb(*((1,.95,.78) if i%2==0 else (.35,.94,.88)));c.fill();c.restore()
    d=np.frombuffer(s.get_data(),np.uint8).reshape(S,S,4)[...,:3];return d.copy()
def comp(B,F): a=F[...,3:]/255.;return (B*(1-a)+F[...,:3]*a).astype(np.uint8)
def place(S,scale,cx,cy): # hero cut-out scaled so 1200px -> scale*S
    M=np.float32([[scale*S/1200,0,S*cx-600*scale*S/1200],[0,scale*S/1200,S*cy-600*scale*S/1200]]);pm=fg.astype(np.float32);pm[...,:3]*=pm[...,3:]/255
    n=cv2.resize(pm,None,fx=scale*S/1200,fy=scale*S/1200,interpolation=cv2.INTER_AREA);o=np.zeros((S,S,4),np.float32);x=round(S*cx-n.shape[1]/2);y=round(S*cy-n.shape[0]/2)
    x0,y0=max(x,0),max(y,0);x1,y1=min(S,x+n.shape[1]),min(S,y+n.shape[0]);o[y0:y1,x0:x1]=n[y0-y:y1-y,x0-x:x1-x];a=o[...,3:];o[...,:3]=np.where(a>1,o[...,:3]*255/np.maximum(a,1),0);return o.clip(0,255).astype(np.uint8)
R='/home/claude/apk/res/'
F=place(432,.86,.5,.60);cv2.imwrite(R+'drawable-nodpi/ic_fg.png',F);B=bg(432);cv2.imwrite(R+'drawable-nodpi/ic_bg.png',B)
S=768;Z=comp(bg(S),place(S,1.05,.5,.62));m=np.zeros((S,S),np.uint8);r=170;cv2.rectangle(m,(r,8),(S-r,S-8),255,-1);cv2.rectangle(m,(8,r),(S-8,S-r),255,-1);[cv2.circle(m,(x,y),r-8,255,-1) for x in(r,S-r) for y in(r,S-r)]
cv2.imwrite(R+'mipmap-xxxhdpi/ic_launcher.png',cv2.resize(np.dstack([Z,m]),(192,192),interpolation=cv2.INTER_AREA))
prev=comp(B,F);mm=np.zeros((432,432),np.uint8);cv2.circle(mm,(216,216),144,255,-1);cv2.imwrite('/home/claude/v1.png',np.hstack([prev,np.where(mm[...,None]>0,prev,255),cv2.resize(Z,(432,432))]))
