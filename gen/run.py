import sys,gc,time,yaml,torch,numpy as np; sys.path.insert(0,'hy')
from safetensors import safe_open
from PIL import Image
from hy3dgen.shapegen.pipelines import instantiate_from_config,Hunyuan3DDiTFlowMatchingPipeline,export_to_trimesh
img,out,seed,steps,octr=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5])
torch.set_num_threads(2); T=time.time(); log=lambda *a:print(round(time.time()-T),*a,flush=True)
cfg=yaml.safe_load(open('w/dit/config.yaml')); f=safe_open('w/dit/m.safetensors','pt'); K=list(f.keys()); log({k.split('.')[0] for k in K})
def load(name):
    torch.set_default_dtype(torch.float32)
    import contextlib
    with (contextlib.nullcontext() if name=='vae' else torch.device('meta')): m=instantiate_from_config(cfg[name])
    sd={k[len(name)+1:]:f.get_tensor(k).float() for k in K if k.startswith(name+'.')}; r=m.load_state_dict(sd,strict=False,assign=True); log(name,'missing',r.missing_keys[:5],'extra',r.unexpected_keys[:3])
    for mod in m.modules():
        for n,b in list(mod._buffers.items()):
            if b is not None and b.is_meta: log('meta buffer',n)
    return m.eval()
class P(Hunyuan3DDiTFlowMatchingPipeline):
    device=torch.device('cpu'); dtype=torch.float32
    def __init__(s): pass
p=P(); p.scheduler=instantiate_from_config(cfg['scheduler']); p.image_processor=instantiate_from_config(cfg['image_processor'])
with torch.inference_mode():
    import os
    cf=out+'_cond.pt'
    if os.path.exists(cf): cond=torch.load(cf)
    else:
        c=load('conditioner'); d=p.prepare_image(Image.open(img)); im=d.pop('image'); log('image',im.shape); cond=c(im.float(),**{k:v for k,v in d.items() if k=='mask' and 0}); torch.save(cond,cf); del c; gc.collect(); log('cond')
    lf=f'{out}_{seed}_lat.pt'
    if os.path.exists(lf): lat=torch.load(lf)
    else:
        m=load('model'); g=torch.Generator().manual_seed(seed); lat=torch.randn((1,3072,64),generator=g)
        sig=np.linspace(0,1,steps); p.scheduler.set_timesteps(sigmas=sig,device='cpu'); ts=p.scheduler.timesteps; gd=torch.tensor([5.0])
        for i,t in enumerate(ts):
            tt=t.expand(1).float()/p.scheduler.config.num_train_timesteps; n=m(lat,tt,cond,guidance=gd); lat=p.scheduler.step(n,t,lat).prev_sample; log('step',i)
        torch.save(lat,lf); del m; gc.collect()
    v=load('vae'); from hy3dgen.shapegen.models.autoencoders.volume_decoders import HierarchicalVolumeDecoding
    z=v(lat/v.scale_factor); gc.collect(); log('vae ok')
    L=HierarchicalVolumeDecoding()(z,v.geo_decoder,bounds=1.01,num_chunks=20000,mc_level=0.,octree_resolution=octr,enable_pbar=False); log('grid',L.shape)
np.save(out+'_grid.npy',L[0].numpy().astype(np.float16))
from skimage import measure
G=np.nan_to_num(L[0].numpy(),nan=-1); V,F,_,_=measure.marching_cubes(G,0.); V=V/(octr)*2.02-1.01
import trimesh; M=trimesh.Trimesh(V,F[:,::-1]); C=max(M.split(only_watertight=False),key=lambda q:len(q.faces)); C.export(out+'.ply'); log('done',len(C.faces))
