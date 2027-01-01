"""python cutz.py IN OUT : clean cutout of a picture drawn on a plain ground"""
import sys,cv2,numpy as np; from rembg import remove,new_session; from PIL import Image
a=Image.open(sys.argv[1]).convert('RGB'); o=np.array(a)[...,::-1]; m=[np.array(remove(a,session=new_session(s)))[...,3] for s in ('isnet-anime','isnet-general-use')]; A=np.maximum(*m)
n,l,st,_=cv2.connectedComponentsWithStats((A>110).astype(np.uint8)); k=1+st[1:,4].argmax(); A=np.where((l==k)|(A<=110),A,0); A[cv2.dilate((l==k).astype(np.uint8),np.ones((5,5)))==0]=0
ys,xs=np.nonzero(A>110); y0,y1,x0,x1=ys.min(),ys.max(),xs.min(),xs.max(); s=int(max(y1-y0,x1-x0)*1.16); c=np.zeros((s,s,4),np.uint8); oy,ox=(s-(y1-y0))//2,(s-(x1-x0))//2; c[oy:oy+y1-y0,ox:ox+x1-x0]=np.dstack([o,A])[y0:y1,x0:x1]; c=cv2.resize(c,(1024,1024),interpolation=cv2.INTER_CUBIC); cv2.imwrite(sys.argv[2],c)
g=np.full((1024,1024,3),(60,170,60),np.uint8); t=c[...,3:]/255.; cv2.imwrite('/tmp/cutz.jpg',(c[...,:3]*t+g*(1-t)).astype(np.uint8))
