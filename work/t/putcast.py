# puts the new cast into g9: models, pictures, and their colours in looks.js
import sys, re, json, shutil, os
sys.path[:0]=['/home/claude/new9','/home/claude/base']
import cast9
G='/home/claude/g9/'; O='/home/claude/new9/out/'
P=cast9.PEOPLE; names=sys.argv[1:] or list(P)+['mirror']
t=open(G+'looks.js',encoding='utf8').read(); i=t.index('{'); 
m=re.search(r'export const LOOK = (\{.*?\n?\});?\n',t,re.S) 
j=t.index('export const LOOK = ')+len('export const LOOK = '); dec=json.JSONDecoder(); L,e=dec.raw_decode(t[j:]); rest=t[j+e:]
base=L['n_omran']
for n in names:
    hc=P[n]['hc'] if n in P else ('#d8dfee','#8fb8ff','#ffffff')
    if n not in L: L[n]=dict(pal=list(base['pal']),core=base['core'],tx=n)
    L[n]['pal'][1]=hc[0]; L[n].update(v9=1,tip=hc[1],sheen=hc[2])
    for x in ('.bin','.webp','_l.webp'): shutil.copy(O+n+x,G+'m/'+n+x)
open(G+'looks.js','w',encoding='utf8').write(t[:j]+'{'+',\n'.join(json.dumps(k,ensure_ascii=False)+': '+json.dumps(v,ensure_ascii=False) for k,v in L.items())+'}'+rest)
l=json.load(open(G+'a/list.json'))
for k,v in l.items():
    if isinstance(v,list): n0=len(v); l[k]=[x for x in v if re.sub(r'_(l|2k)$','',x) not in names]; print(k,n0,len(l[k]))
json.dump(l,open(G+'a/list.json','w')); print(len(names))
