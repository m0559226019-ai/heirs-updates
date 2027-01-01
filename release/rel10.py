import sys,shutil,os,subprocess as sp,hashlib,glob,filecmp
sys.path.insert(0,'/tmp/heirsbk_woEv/apk');import upd
O='/home/claude/work/www';S='/home/claude/work/r101';D='/home/claude/heirs-updates';OWN='/tmp/heirsbk_woEv/keys/own_shipped.txt'
upd.release(S,D,1032,'10.1',OWN)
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
keepf={'a/list.json','a/surf_2k.tc','a/hue_2k.tc','index.html'}
for r,_,fs in os.walk(S):
    for f in fs:
        p=os.path.relpath(os.path.join(r,f),S)
        if p in keepf: continue
        if not (os.path.exists(f'{W}/{p}') and filecmp.cmp(f'{S}/{p}',f'{W}/{p}',False)): os.makedirs(os.path.dirname(f'{W}/{p}') or W,exist_ok=True);shutil.copy(f'{S}/{p}',f'{W}/{p}');n.append(p)
import json
a=json.load(open(S+'/a/list.json'));w=json.load(open(W+'/a/list.json'))
for q in a['astc']:
    if (q.startswith('e_') or q.split('_l')[0] in ('jamr','nasl','torin','n_kin','n_kasbar','n_daryos','n_falor','n_orion','zohan','drake','n_sila','n_layan') or q in ('n_layan','n_layan_l','n_sila','n_sila_l','zohan','zohan_l','drake','drake_l')) and q not in w['astc']: w['astc'].append(q)
w['astc'].sort();json.dump(w,open(W+'/a/list.json','w'),separators=(',',':'))
w=open(W+'/index.html').read().split('\n');c=open(S+'/index.html').read().split('\n');k=w[1];assert k!=c[1];c[1]=k;open(W+'/index.html','w').write('\n'.join(c));print('web',len(n),n)
