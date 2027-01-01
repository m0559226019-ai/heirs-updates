"""Update tools. own(www, out, v, url): list inside the app. release(www, dest, v, name, ownlist): signed list + only the files the app lacks."""
import os, hashlib, subprocess as sp, shutil
A='/home/claude/apk'
def scan(www):
    l=[]
    for r,_,fs in os.walk(www):
        for f in fs: p=os.path.join(r,f); d=open(p,'rb').read(); l.append((hashlib.sha256(d).hexdigest(),len(d),os.path.relpath(p,www)))
    return sorted(l,key=lambda x:x[2])
def own(www,out,v,url): open(out,'w').write(f'{v} {url}\n'+''.join(f'{h} {n} {p}\n' for h,n,p in scan(www)))
def release(www,dest,v,name,ownlist):
    have={l.split(' ',1)[0] for l in open(ownlist).read().split('\n')[1:] if l}; l=scan(www); b=dest+'/b'; os.makedirs(b,exist_ok=True); want=set(); t=0
    for h,n,p in l:
        if h in have: 
            if any(x.rstrip('\n').endswith(' '+p) and x.startswith(h) for x in open(ownlist)): continue
        want.add(h); t+=n; shutil.copy(f'{www}/{p}',f'{b}/{h}')
    for f in os.listdir(b):
        if f not in want: os.remove(f'{b}/{f}')
    body=(f'{v} {name}\n'+''.join(f'{h} {n} {p}\n' for h,n,p in l)).encode(); s=sp.run(['openssl','dgst','-sha256','-sign',A+'/update.key'],input=body,capture_output=True,check=True).stdout.hex()
    open(dest+'/list.txt','wb').write(s.encode()+b'\n'+body); print('version',v,name,len(want),'files',round(t/1e6,1),'MB')
