import sys,shutil
from gradio_client import Client,handle_file
c=Client("https://microsoft-trellis-2.hf.space")
c.predict(api_name="/start_session")
p=c.predict(input=handle_file(sys.argv[1]),api_name="/preprocess_image"); p=p['path'] if isinstance(p,dict) else p; shutil.copy(p,sys.argv[2]+'_in.png'); print('pre ok',flush=True)
r=c.predict(image=handle_file(p),seed=int(sys.argv[3]),resolution=sys.argv[4],api_name="/generate_glb"); r=r.get('value',r) if isinstance(r,dict) else r; shutil.copy(r,sys.argv[2]+'.glb'); print('done',r)
