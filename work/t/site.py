"""The web edition for iPhones: takes the built www folder, adds the home-screen bits and pushes it to the gh-pages branch. python3 site.py [push]"""
import os,shutil,subprocess as sp,sys,json,glob,re
W='/home/claude/apk/out/assets/www';S='/home/claude/site'
if not os.path.exists(S+'/.git'):
    sp.run(['git','init','-q','-b','gh-pages',S],check=True);u=sp.run(['git','-C','/home/claude/heirs-updates','remote','get-url','origin'],capture_output=True,text=True).stdout.strip();sp.run(['git','-C',S,'remote','add','origin',u],check=True)
    for k in('user.name','user.email'):
        v=sp.run(['git','-C','/home/claude/heirs-updates','config',k],capture_output=True,text=True).stdout.strip()
        if v: sp.run(['git','-C',S,'config',k,v])
for f in glob.glob(S+'/*'): shutil.rmtree(f) if os.path.isdir(f) else os.remove(f)
shutil.copytree(W,S,dirs_exist_ok=True)
for f in glob.glob(S+'/a/*_2k.tc'): os.remove(f) # the largest pictures are too heavy for a browser page on a phone
L=json.load(open(S+'/a/list.json'));L={k:[x for x in v if not x.endswith('_2k')] for k,v in L.items()};json.dump(L,open(S+'/a/list.json','w'))
h=open(S+'/index.html',encoding='utf8').read();src=open('/home/claude/index.src.html',encoding='utf8').read()
if '__sorry' not in h:
    g=re.search(r"<script>\(\(\)=>\{const lm=.*?</script>",src,re.S).group(0);i=re.search(r'<script type="module"[^>]*>',h).start();h=h[:i]+g+'\n'+h[i:]
    p=S+'/game.js';t=open(p,encoding='utf8').read();a="boot.catch(e => { console.error(e); ";assert t.count(a)==1;open(p,'w',encoding='utf8').write(t.replace(a,"window.__go = 1; boot.catch(e => { console.error(e); if (window.__sorry) return window.__sorry(e); "))
h=h.replace('<meta charset="utf-8">','<meta charset="utf-8"><meta name="robots" content="noindex"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-status-bar-style" content="black-translucent"><meta name="apple-mobile-web-app-title" content="ورثة الشهب"><link rel="apple-touch-icon" href="./icon.png"><link rel="manifest" href="./app.webmanifest">',1)
open(S+'/index.html','w',encoding='utf8').write(h);open(S+'/.nojekyll','w').close()
from PIL import Image
ic='ic_bg + ic_fg';im=Image.open('/home/claude/apk/res/drawable-nodpi/ic_bg.png').convert('RGBA');im.alpha_composite(Image.open('/home/claude/apk/res/drawable-nodpi/ic_fg.png').convert('RGBA').resize(im.size));z=im.size[0]//6;im=im.crop((z,z,im.size[0]-z,im.size[1]-z));bg=Image.new('RGBA',im.size,'#0b0a19');bg.alpha_composite(im);bg.convert('RGB').resize((512,512),Image.LANCZOS).save(S+'/icon.png');print('icon from',ic,im.size)
json.dump(dict(name='ورثة الشهب | Heirs of the Meteors',short_name='ورثة الشهب',start_url='./',display='fullscreen',orientation='landscape',background_color='#0b0a19',theme_color='#0b0a19',icons=[dict(src='icon.png',sizes='512x512',type='image/png')]),open(S+'/app.webmanifest','w'),ensure_ascii=False)
big=[f for f in glob.glob(S+'/**/*',recursive=True) if os.path.isfile(f) and os.path.getsize(f)>95e6];assert not big,big
if len(sys.argv)>1:
    v=re.search(r'id="ver">([^<]*)',h).group(1)
    for c in(['add','-A'],['commit','-qm','Web edition '+v],['push','-q','origin','gh-pages']): sp.run(['git','-C',S]+c,check=True)
    print('pushed',v)
