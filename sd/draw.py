"""python draw.py name:seed ... ; full Z-Image-Turbo on the processor, weights read from disk as needed"""
import sys,os,time,json,glob,numpy as np,torch; from safetensors.torch import load_file; from PIL import Image
from prompts import P; torch.set_num_threads(2); T=time.time(); log=lambda *a:print(round(time.time()-T),*a,flush=True)
jobs=[(a.split(':')[0],int(a.split(':')[1])) for a in sys.argv[1:]]; jobs=[j for j in jobs if not os.path.exists('art/%s_%d.png'%j)]
import hashlib; ef=lambda n:'emb/%s_%s.pt'%(n,hashlib.md5(P[n][2].encode()).hexdigest()[:6]); os.makedirs('emb',exist_ok=True); need=[n for n in dict.fromkeys(j[0] for j in jobs) if not os.path.exists(ef(n))]
from contextlib import nullcontext
def put(m,fs,pre=''):
    sd={}; [sd.update(load_file(f)) for f in fs]; r=m.load_state_dict({k[len(pre):] if k.startswith(pre) else k:v for k,v in sd.items()},strict=False,assign=True); log('missing',r.missing_keys[:4],'extra',r.unexpected_keys[:4]); return m.eval()
with torch.inference_mode():
    if need:
        from transformers import AutoTokenizer,AutoConfig,Qwen3Model; tk=AutoTokenizer.from_pretrained('z/tok'); c=AutoConfig.from_pretrained('z/te'); c._attn_implementation='sdpa'
        with torch.device('meta'): te=Qwen3Model(c).to(torch.bfloat16)
        from transformers.models.qwen3.modeling_qwen3 import Qwen3RotaryEmbedding; te.rotary_emb=Qwen3RotaryEmbedding(c); put(te,sorted(glob.glob('z/te/*.safetensors')),'model.')
        for n in need:
            s=tk.apply_chat_template([dict(role='user',content=P[n][2])],tokenize=False,add_generation_prompt=True,enable_thinking=True); i=tk(s,return_tensors='pt'); torch.save(te(input_ids=i.input_ids,attention_mask=i.attention_mask,output_hidden_states=True).hidden_states[-2][0].clone(),ef(n)); log('text',n)
        del te; import gc; gc.collect()
    from diffusers import ZImageTransformer2DModel,FlowMatchEulerDiscreteScheduler,AutoencoderKL; from diffusers.pipelines.z_image.pipeline_z_image import calculate_shift
    cf=json.load(open('z/tr/config.json'))
    with torch.device('meta'): tr=ZImageTransformer2DModel.from_config(cf).to(torch.bfloat16)
    put(tr,sorted(glob.glob('z/tr/?.safetensors'))); vae=AutoencoderKL.from_config(json.load(open('z/vae/config.json'))); vae.load_state_dict(load_file('z/vae/diffusion_pytorch_model.safetensors')); vae=vae.to(torch.bfloat16).eval(); vae.enable_tiling()
    for n,s in jobs:
        w,h,_=P[n]; k=float(os.environ.get('K','1')); w,h=[int(v*k)//16*16 for v in (w,h)]; e=[torch.load(ef(n))]; x=torch.randn((1,16,h//8,w//8),generator=torch.Generator().manual_seed(s))
        sc=FlowMatchEulerDiscreteScheduler.from_config(json.load(open('z/sch.json'))); N=9; sc.set_timesteps(sigmas=np.linspace(1.0,0.0,N+1)[:-1].tolist() if 0 else np.linspace(1.0,1/N,N).tolist(),mu=calculate_shift(h*w//256,256,4096,.5,1.15)); sc.set_begin_index(0)
        for t in sc.timesteps:
            v=tr([x[0].to(torch.bfloat16).unsqueeze(1)],((1000-t)/1000).expand(1),e,return_dict=False)[0][0]; x=sc.step(-v.float().squeeze(1)[None],t,x,return_dict=False)[0]; log(n,'step',round(float(t)))
        im=vae.decode((x/vae.config.scaling_factor+vae.config.shift_factor).to(torch.bfloat16),return_dict=False)[0][0].float(); Image.fromarray(((im.permute(1,2,0)/2+.5).clamp(0,1)*255).round().byte().numpy()).save(f'art/{n}_{s}.png'); log('DONE',n,s)
