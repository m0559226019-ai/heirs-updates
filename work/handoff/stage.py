import os,sys,subprocess as sp,hashlib,numpy as np,json
R='/home/claude/heirs-updates'; H='/home/claude'; LIM=95*1024*1024; env={**os.environ,'GIT_INDEX_FILE':'/home/claude/work/handoff/index'}
if os.path.exists(env['GIT_INDEX_FILE']): os.remove(env['GIT_INDEX_FILE'])
git=lambda *a,**k:sp.run(['git','-C',R,*a],env=env,check=True,capture_output=True,**k).stdout
BADDIR={'__pycache__','node_modules','venv','.git','.cache'}; BADEXT=('.key','.jks','.keystore','.p12','.pem','.safetensors')
files=[]; 
def add(src,dst): files.append((src,dst))
def walk(d,skip=()):
    for r,ds,fs in os.walk(f'{H}/{d}'):
        ds[:]=[x for x in ds if x not in BADDIR and os.path.relpath(f'{r}/{x}',H) not in skip]
        for f in fs: p=f'{r}/{f}'; add(p,os.path.relpath(p,H))
G={'1-v10':['work/v10'],'2-tests':['work/t'],'3-sculpts':['gen'],'4-creatures':['titan'],'5-people':['new9'],'6-tools':['work/bake','work/rock','tc']}
manifest=[]; notes=[]; commits=[]; par=None
def commit(msg):
    global par
    t=git('write-tree').decode().strip(); c=git('commit-tree',t,*(['-p',par] if par else []),'-m',msg).decode().strip(); par=c; commits.append(c); print(msg,c,flush=True)
def put(paths):
    lines=[]
    for src,dst in paths:
        if dst.lower().endswith(BADEXT): notes.append(('skipped',dst)); continue
        use=src; sha=None
        if src.endswith('.npz'):
            z=np.load(src,allow_pickle=True); tmp='/tmp/hand.npz'; np.savez_compressed(tmp,**{k:z[k] for k in z.files}); y=np.load(tmp,allow_pickle=True)
            assert all(z[k].dtype==y[k].dtype and z[k].tobytes()==y[k].tobytes() for k in z.files),src
            if os.path.getsize(tmp)<os.path.getsize(src): use=tmp
        b=open(use,'rb').read(); manifest.append((hashlib.sha256(b).hexdigest(),len(b),dst)); parts=[(dst,b)] if len(b)<=LIM else [(f'{dst}.part{i:02d}',b[o:o+LIM]) for i,o in enumerate(range(0,len(b),LIM))]
        if len(parts)>1: notes.append(('split',dst,len(parts)))
        for d,x in parts: lines.append(f"100644 {git('hash-object','-w','--stdin',input=x).decode().strip()}\t{d}\n")
    git('update-index','--add','--index-info',input=''.join(lines).encode())
for name,ds in G.items():
    files=[]
    for d in ds: walk(d,skip={'gen/venv','gen/w','gen/hy'})
    if name=='3-sculpts': add(f'{H}/gen/w/dit/config.yaml','gen/w/dit/config.yaml')
    if name=='6-tools':
        for f in('surf','surf_m','hue','hue_m'): add(f'{H}/work/v10_small/m/{f}.webp',f'work/v10_small/m/{f}.webp')
        for f in('surf','surf_2k','hue','hue_2k'): add(f'{H}/work/v10_small/a/{f}.tc',f'work/v10_small/a/{f}.tc')
        add(f'{H}/work/NOTES-REMAKE.md','work/NOTES-REMAKE.md'); add(f'{H}/work/inst.sh','work/inst.sh'); add(f'{H}/work/handoff/stage.py','work/handoff/stage.py')
        for f in sorted(os.listdir(f'{H}/work')):
            if f in('world-new.jpg','map-new.jpg','kirin-color.png','kirin-sculpt.png','kirin-in-game.jpg','dragon-in-game.jpg','phoenix-in-game.jpg','world-wide.png'): add(f'{H}/work/{f}',f'work/{f}')
        import glob
        for f in sorted(glob.glob('/tmp/rel*.py')): add(f,'release/'+os.path.basename(f))
        add('/tmp/heirsbk_woEv/apk/upd.py','release/upd.py'); add('/tmp/heirsbk_woEv/keys/own_shipped.txt','release/own_shipped.txt')
        for f in('lod.mjs','package.json','package-lock.json'): add('/tmp/lod/'+f,'release/lod/'+f)
        for r,_,fs in os.walk('/tmp/lod/src'):
            for f in fs: add(f'{r}/{f}','release/lod/'+os.path.relpath(f'{r}/{f}','/tmp/lod'))
        if os.path.exists('/tmp/ch.py'): add('/tmp/ch.py','release/ch.py')
    put(files); commit(name+f' ({len(files)} files)')
json.dump(dict(manifest=manifest,notes=notes,commits=commits),open('state.json','w')); print(len(manifest),sum(m[1] for m in manifest)/1e6,'MB',notes)
