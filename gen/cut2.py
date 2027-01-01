import sys,cv2,numpy as np
from rembg import remove,new_session
from PIL import Image
S=[new_session(m) for m in ('isnet-anime','isnet-general-use')]
for p,n in (('5190d8f7','drg'),('ee3d8cf4','phx')):
    a=Image.open(f'/mnt/user-data/uploads/{p}-image.png').convert('RGB'); o=np.array(a)[...,::-1].copy(); A,B=[np.array(remove(a,session=s))[...,3] for s in S]; np.savez(n+'_m.npz',A=A,B=B)
    h=cv2.cvtColor(o,cv2.COLOR_BGR2HSV); cv2.imwrite(n+'_o.png',o); cv2.imwrite(f'/tmp/{n}m.jpg',cv2.resize(np.hstack([o,cv2.merge([A]*3),cv2.merge([B]*3)]),None,fx=.45,fy=.45))
