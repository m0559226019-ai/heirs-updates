"""my own concept pictures: python draw.py jobs.json  ({name:[prompt,seed,...]})"""
import sys,json,time,torch; from diffusers import StableDiffusionPipeline,LCMScheduler
t=time.time(); p=StableDiffusionPipeline.from_single_file('w/sd/DreamShaper8_LCM.safetensors',config='w/sd',torch_dtype=torch.float32,safety_checker=None,requires_safety_checker=False,local_files_only=True); p.scheduler=LCMScheduler.from_config(p.scheduler.config); p.set_progress_bar_config(disable=True); print('ready',time.time()-t,flush=True)
ST=', full body, whole creature visible from nose to tail, three quarter front view, standing, centered, plain light grey background, fantasy game creature concept art, clean cel shading, smooth sculpted forms, bold shapes, sharp silhouette, vivid flat colors, highly detailed'
NEG='cropped, cut off, text, watermark, frame, scenery, landscape, blurry, photo, noisy, extra limbs, extra heads, deformed, multiple creatures, rider, human'
for n,(pr,*sd) in json.load(open(sys.argv[1])).items():
    for s in sd:
        im=p(pr+ST,negative_prompt=NEG,num_inference_steps=7,guidance_scale=2.0,width=640,height=640,generator=torch.Generator().manual_seed(s)).images[0]; im.save(f'art/{n}_{s}.png'); print(n,s,round(time.time()-t),flush=True)
