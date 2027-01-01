"""python paintz.py NAME [yawguess]: NAME2.png laid on NAME7.ply; what the drawing does not show is taken from the other flank (mirror) or from the nearest like-facing skin -> NAME8.npz, cam_NAME.npy"""
import sys,os; n=sys.argv[1]
s=open('col_phx.py').read().replace('phx7.ply',n+'7.ply').replace('phx2.png',n+'2.png').replace('cam_phx.npy',f'cam_{n}.npy'); open(f'col_{n}.py','w').write(s)
from paint3 import *; ns=load(f'col_{n}.py')
if not os.path.exists(f'cam_{n}.npy') or '-c' in sys.argv: exec(compile(s,'col','exec'),{'__name__':'x'})
cam=np.load(f'cam_{n}.npy'); m=trimesh.load(n+'7.ply',process=False); V=np.array(m.vertices,float); F=np.array(m.faces); N=np.array(m.vertex_normals); img,al=bleed(ns['a']); ok,U=seen(ns,cam,V,N,al,face=.16); D=smoother(F,len(V)); C0=look(img,U)
rng=np.random.default_rng(1); P=V[rng.choice(len(V),9000,False)]; T=cKDTree(V[::6])
# the plane that parts left from right
def mir(X,a,o): q=np.array([np.cos(a),0,np.sin(a)]); return X-2*((X@q)-o)[...,None]*q
from scipy.optimize import minimize
def mc(z): return np.minimum(T.query(mir(P,z[0],z[1]),workers=-1)[0],.15).mean()
b=min(((mc((a,o)),a,o) for a in np.linspace(-1.4,1.4,29) for o in (-.1,0,.1))); r=minimize(mc,b[1:],method='Nelder-Mead'); a,o=r.x; print('mirror',np.degrees(a).round(1),o.round(3),'miss',r.fun.round(4))
q=np.array([np.cos(a),0,np.sin(a)]); g=np.nonzero(ok)[0]; w=.16; nm=N-2*(N@q)[:,None]*q; TT=cKDTree(np.vstack([np.hstack([V[g],N[g]*w]),np.hstack([mir(V[g],a,o),(N[g]-2*(N[g]@q)[:,None]*q)*w])])); k=8; d,i=TT.query(np.hstack([V,N*w]),k=k,workers=-1); i%=len(g); iw=1/(d+.006)**2; iw/=iw.sum(1,keepdims=True); C1=(C0[g][i]*iw[...,None]).sum(1)
for _ in range(3): C1=.5*C1+.5*(D@C1)
# hidden skin keeps the value and the strength of colour it was drawn with
conf=ok.astype(float)
for _ in range(25): conf=.5*conf+.5*(D@conf)
conf=np.clip((conf-.3)/.4,0,1); C=C0*conf[:,None]+C1*(1-conf[:,None]); X=V.copy()
for _ in range(5): X=X+(D@X-X)*.4*(1-conf)[:,None]
hair,_=hairness(m,V,F,D); M=trimesh.Trimesh(X,F,process=False); NN=np.array(M.vertex_normals); np.savez(f'{n}8.npz',V=X,F=F,C=C,N=NN,hair=hair,conf=conf,mir=[a,o]); sheet(X,F,C,NN,f'/tmp/{n}8.png',views=((-.5,.05),(.6,.05),(1.57+.5,.05),(3.3,.2))); print(len(V),'seen',ok.mean().round(3))
