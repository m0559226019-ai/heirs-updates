import sys,shutil,os,subprocess as sp,hashlib,glob,filecmp
sys.path.insert(0,'/tmp/heirsbk_woEv/apk');import upd
O='/home/claude/work/www';S='/home/claude/work/v10';D='/home/claude/heirs-updates';OWN='/tmp/heirsbk_woEv/keys/own_shipped.txt'
upd.release(S,D,1025,'9.5',OWN)
L=open(D+'/list.txt','rb').read();s,b=L.split(b'\n',1);open('/tmp/s.bin','wb').write(bytes.fromhex(s.decode()));open('/tmp/b.bin','wb').write(b)
print(sp.run('openssl dgst -sha256 -verify /home/claude/apk/update.pub -keyform DER -signature /tmp/s.bin /tmp/b.bin',shell=True,capture_output=True,text=True).stdout)
own=open(OWN).read();miss=bad=0
for l in b.decode().split('\n')[1:]:
    if not l: continue
    h,n,p=l.split(' ',2);f=f'{D}/b/{h}'
    if os.path.exists(f): bad+=hashlib.sha256(open(f,'rb').read()).hexdigest()!=h
    elif h not in own: miss+=1
print('missing',miss,'bad',bad)
W=glob.glob('/tmp/web_*/web')[0]
for p in ['rpg.js','cast.js','fly.js','moves.js','game.js']: shutil.copy(f'{S}/{p}',f'{W}/{p}')
i=open(W+'/index.html').read();j=i.replace('id="ver">9.4','id="ver">9.5');assert i!=j;open(W+'/index.html','w').write(j)
a=j.split('\n');c=open(S+'/index.html').read().split('\n');print('html line diffs',[k for k in range(max(len(a),len(c))) if a[k:k+1]!=c[k:k+1]])
