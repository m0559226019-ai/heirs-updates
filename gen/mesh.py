import sys,yaml,time,torch,numpy as np,trimesh; sys.path.insert(0,'hy')
from safetensors import safe_open
from scipy import ndimage as N
from skimage import measure
from hy3dgen.shapegen.pipelines import instantiate_from_config
lat,out,R1,MUL=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); T=time.time()
cfg=yaml.safe_load(open('w/dit/config.yaml')); f=safe_open('w/dit/m.safetensors','pt'); v=instantiate_from_config(cfg['vae']); v.load_state_dict({k[4:]:f.get_tensor(k).float() for k in f.keys() if k.startswith('vae.')},strict=False); v.eval()
with torch.inference_mode():
    z=v(torch.load(lat)/v.scale_factor)
    def ask(P):
        o=[v.geo_decoder(queries=torch.from_numpy(P[i:i+30000][None]).float(),latents=z)[0,:,0].numpy() for i in range(0,len(P),30000)]; return np.concatenate(o)
    def pts(ix,R): return ix/(R-1)*2.02-1.01
    G=ask(pts(np.stack(np.meshgrid(*[np.arange(R1)]*3,indexing='ij'),-1).reshape(-1,3).astype(np.float32),R1)).reshape(R1,R1,R1); print(round(time.time()-T),'coarse',(G>0).mean(),flush=True)
    R2=(R1-1)*MUL+1; H=N.zoom(G,R2/R1,order=1,grid_mode=False); s=G>0; e=N.binary_dilation(s,iterations=1)&~N.binary_erosion(s,iterations=1); e|=N.binary_dilation(np.abs(G)<.35)&N.binary_dilation(s,iterations=2)
    ne=N.zoom(e.astype(np.uint8),R2/R1,order=0,grid_mode=False)>0; ix=np.argwhere(ne).astype(np.float32); print('fine points',len(ix),flush=True); H[ne]=ask(pts(ix,R2)); print(round(time.time()-T),'fine',flush=True)
V,F,_,_=measure.marching_cubes(H,0.); M=trimesh.Trimesh(pts(V,R2),F[:,::-1],process=True); C=sorted(M.split(only_watertight=False),key=lambda q:-len(q.faces)); print('pieces',[len(c.faces) for c in C[:6]]); M=trimesh.util.concatenate([c for c in C if len(c.faces)>600]); M.export(out); print(round(time.time()-T),'faces',len(M.faces),M.bounds.round(2).tolist(),'volume',M.volume)
