from view9 import *
from wrap import *
s=Base('C').use();b=vb.Body(leg=1.07,torso=1.03,arm=1.04,sh=1.24,hip=.97,waist=1.02,depth=1.08,thick=(1.24,1.18,1.12,1.08),neck=1.16,head=.96,hand=1.05,musc=.55);print('H',b.H,{k:np.round(v,3).tolist() for k,v in b.Q.items() if k in('hips','chest','neck','head','arL','foL','haL','thL','shL','ftL')})
