from rembg import remove,new_session
from PIL import Image
a=Image.open('/mnt/user-data/uploads/64cedb10-image.png').convert('RGB')
for m in ('isnet-anime','isnet-general-use'):
    try:
        r=remove(a,session=new_session(m)); r.save(f'cut_{m}.png'); print(m,'ok')
    except Exception as e: print(m,str(e)[:200])
