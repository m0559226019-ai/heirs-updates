import sys
from gradio_client import Client,handle_file
B="https://microsoft-trellis-2.hf.space"; c=Client(B,verbose=False); c.predict(api_name="/start_session")
from gradio_client import utils
import httpx
r=httpx.post(B+c.config.get('api_prefix','/gradio_api')+'/upload',files=[('files',('kin2.png',open(sys.argv[1],'rb'),'image/png'))],timeout=90); p=r.json()[0]; u=B+'/gradio_api/file='+p
print(u, httpx.get(u,timeout=60).status_code)
