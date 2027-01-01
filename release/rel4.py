import sys,shutil,os,subprocess as sp,hashlib,glob,filecmp
sys.path.insert(0,'/tmp/heirsbk_woEv/apk');import upd
O='/home/claude/work/www';S='/home/claude/work/v10';D='/home/claude/heirs-updates';OWN='/tmp/heirsbk_woEv/keys/own_shipped.txt'
upd.release(S,D,1026,'9.6',OWN)
L=open(D+'/list.txt','rb').read();s,b=L.split(b'\n',1);open('/tmp/s.bin','wb').write(bytes.fromhex(s.decode()));open('/tmp/b.bin','wb').write(b)
print(sp.run('openssl dgst -sha256 -verify /home/claude/apk/update.pub -keyform DER -signature /tmp/s.bin /tmp/b.bin',shell=True,capture_output=True,text=True).stdout)
own=open(OWN).read();miss=bad=0
for l in b.decode().split('\n')[1:]:
    if not l: continue
    h,n,p=l.split(' ',2);f=f'{D}/b/{h}'
    if os.path.exists(f): bad+=hashlib.sha256(open(f,'rb').read()).hexdigest()!=h
    elif h not in own: miss+=1
print('missing',miss,'bad',bad)
W=glob.glob('/tmp/web_*/web')[0];n=[]
for f in sorted(os.listdir(S)):
    if f.endswith('.js') and not (os.path.exists(f'{W}/{f}') and filecmp.cmp(f'{S}/{f}',f'{W}/{f}',False)): shutil.copy(f'{S}/{f}',f'{W}/{f}');n.append(f)
w=open(W+'/index.html').read().split('\n');c=open(S+'/index.html').read().split('\n');keep=w[1];assert keep!=c[1];c[1]=keep;open(W+'/index.html','w').write('\n'.join(c));print('web',n)
