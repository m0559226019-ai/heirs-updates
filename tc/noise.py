import sys;sys.path.insert(0,'/home/claude/tx2');from lib import *
n=256
def f(per,seed,o,g=.5):return norm01(fbm(per,seed,o,g,n=n),0,100)
r=f(4,11,5);g=f(16,23,3,.45);X,Y=grid(12,n);a,b,_,_,_=cells(X,Y,12,5,.9,1.,1.);w=norm01(a);bl=np.random.RandomState(2).rand(n,n).astype(np.float32)
for i in range(6):bl=norm01(bl-blur(bl,1.6),0,100);o=np.argsort(np.argsort(bl.ravel()));bl=(o/(n*n-1.)).reshape(n,n).astype(np.float32)
z=np.dstack([w,g,r]);cv2.imwrite('/home/claude/g3/m/nz.png',(z*255+.5).astype(np.uint8));cv2.imwrite('/home/claude/g3/m/nzb.png',(bl*255+.5).astype(np.uint8))
