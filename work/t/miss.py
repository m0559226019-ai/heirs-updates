import json,re,os,numpy as np
canon=lambda w:{'shihab':'me'}.get(w[2:] if w.startswith('f_') else w,w[2:] if w.startswith('f_') else w)
def key(w,s):
    h=0x811c9dc5
    for b in (canon(w)+'|'+s).encode('utf-8'): h=((h^b)*0x01000193)&0xffffffff
    return np.base_repr(h,36).lower()
L=json.load(open('/home/claude/say/lines.json')); k={key(l['w'],l['s']):l for l in L if len(re.findall(r'[\u0621-\u064a]',l['s']))>1}; m=[l for x,l in k.items() if not os.path.exists(f'/home/claude/say/clips/{x}.opus')]; print(len(k),'missing',len(m),[l['w'] for l in m][:12])
