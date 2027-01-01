import sys; sys.path.insert(0,'/home/claude/titan'); import trimesh,numpy as np,cv2,view
from sculpt import Part
m=trimesh.load(sys.argv[1],process=False); V=m.vertices.astype(float); V=V-(V.max(0)+V.min(0))/2
view.PAINT.update(hide=(.62,.60,.64)); view.parts([Part(V,m.faces,None,'hide')],[(0,.05),(.5,.05),(1.57,.05),(2.6,.15)],sys.argv[2],at=(0,0,0),dist=5.6,W=560,H=640)
