import sys,yaml,torch; sys.path.insert(0,'hy')
from safetensors import safe_open
from hy3dgen.shapegen.pipelines import instantiate_from_config
cfg=yaml.safe_load(open('w/dit/config.yaml')); f=safe_open('w/dit/m.safetensors','pt'); K=list(f.keys()); v=instantiate_from_config(cfg['vae']); print(v.load_state_dict({k[4:]:f.get_tensor(k).float() for k in K if k.startswith('vae.')},strict=False).missing_keys[-3:])
lat=torch.load('a_7_lat.pt'); print('lat',lat.mean(),lat.std(),lat.abs().max(),lat.isnan().any()); c=torch.load('a_cond.pt'); print({k:(x.shape,x.std(),x.isnan().any()) for k,x in c.items()})
with torch.inference_mode(): z=v(lat/v.scale_factor); q=torch.rand(1,20000,3)*2-1; o=v.geo_decoder(queries=q,latents=z); print(z.std(),o.min(),o.max(),(o>0).float().mean())
