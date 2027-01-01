import sys,shutil,os,subprocess as sp,re
sys.path.insert(0,'/tmp/heirsbk_woEv/apk');import upd
S='/home/claude/work/www';D='/home/claude/heirs-updates'
upd.release(S,D,1023,'9.3','/tmp/heirsbk_woEv/keys/own_shipped.txt')
L=open(D+'/list.txt','rb').read();s,b=L.split(b'\n',1);open('/tmp/s.bin','wb').write(bytes.fromhex(s.decode()));open('/tmp/b.bin','wb').write(b)
print(sp.run('openssl dgst -sha256 -verify /home/claude/apk/update.pub -keyform DER -signature /tmp/s.bin /tmp/b.bin',shell=True,capture_output=True,text=True).stdout)
import hashlib;own=open('/tmp/heirsbk_woEv/keys/own_shipped.txt').read();miss=bad=0
for l in b.decode().split('\n')[1:]:
    if not l: continue
    h,n,p=l.split(' ',2);f=f'{D}/b/{h}'
    if os.path.exists(f): bad+=hashlib.sha256(open(f,'rb').read()).hexdigest()!=h
    elif h not in own: miss+=1
print('missing',miss,'bad',bad)
W=[q for q in __import__('glob').glob('/tmp/web_*/web')][0]
for f in os.listdir(S):
    if f.endswith('.js') and open(S+'/'+f,'rb').read()!=(open(W+'/'+f,'rb').read() if os.path.exists(W+'/'+f) else b''): shutil.copy(S+'/'+f,W+'/'+f);print('web',f)
i=open(W+'/index.html').read();n=re.sub(r'(id="ver">)9\.2',r'\g<1>9.3',i);assert n!=i;open(W+'/index.html','w').write(n)
a=n.split('\n');c=open(S+'/index.html').read().split('\n');print('html line diffs',[k for k in range(max(len(a),len(c))) if (a[k:k+1]!=c[k:k+1])])
