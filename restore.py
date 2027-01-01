"""put the parts together, check every file against MANIFEST.txt, and lay everything where the scripts expect it"""
import os,sys,hashlib,glob,shutil
here=os.path.dirname(os.path.abspath(__file__)); check='--check' in sys.argv; home=os.environ.get('HEIRS_HOME','/home/claude'); bad=n=0
SP={'release/upd.py':['/tmp/heirsbk_woEv/apk/upd.py'],'release/own_shipped.txt':['/tmp/heirsbk_woEv/keys/own_shipped.txt']}
for l in open(here+'/MANIFEST.txt',encoding='utf8'):
    h,size,p=l.rstrip('\n').split(' ',2); f=f'{here}/{p}'; src=[f] if os.path.exists(f) else sorted(glob.glob(glob.escape(f)+'.part[0-9][0-9]')); b=b''.join(open(x,'rb').read() for x in src); n+=1
    if not src or hashlib.sha256(b).hexdigest()!=h: bad+=1; print('BAD',p); continue
    if check: continue
    for d in SP.get(p) or (['/tmp/'+p[8:]] if p.startswith('release/') else [f'{home}/{p}']):
        if os.path.exists(d) and open(d,'rb').read()!=b and '--force' not in sys.argv: print('kept the different file already at',d); continue
        os.makedirs(os.path.dirname(d),exist_ok=True); open(d,'wb').write(b)
print(n,'files,',bad,'bad'); sys.exit(bad>0)
