# opens the game in WebKit, the engine of iPhone browsers: wk.py [url]
import subprocess,time,json,urllib.request,sys,threading,http.server,functools,os
G=sys.argv[1] if len(sys.argv)>1 else '/home/claude/bak/g3_v612'
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):
        if ' 404 ' in ' '.join(map(str,a)) or (len(a)>2 and str(a[1])=='404'): print('404',a[1] if len(a)>1 else a)
    def translate_path(s,p):
        if p.startswith('/three/'): return '/home/claude/g3/node_modules/'+p[1:]
        return super().translate_path(p)
    def end_headers(s): s.send_header('Access-Control-Allow-Origin','*');super().end_headers()
    def do_GET(s):
        if s.path=='/f.html':
            t=('<body style=margin:0><iframe id=f sandbox="allow-scripts allow-pointer-lock" allow="autoplay" style="width:100vw;height:100vh;border:0" src="/index.html"></iframe><script>window.L=[];addEventListener("message",e=>{if(e.data&&e.data.z)L.push(e.data.z)})</script>').encode();s.send_response(200);s.send_header('Content-Type','text/html');s.send_header('Content-Length',str(len(t)));s.end_headers();s.wfile.write(t);return
        if s.path in('/','/index.html'):
            t=open(G+'/index.html',encoding='utf8').read().replace('https://cdn.jsdelivr.net/npm/three@0.160.0/','/three/').replace('<head>','<head><script>addEventListener("error",e=>parent.postMessage({z:"err "+e.message+" "+e.filename+":"+e.lineno},"*"));addEventListener("unhandledrejection",e=>parent.postMessage({z:"rej "+e.reason},"*"));{const o=console.error;console.error=(...a)=>{parent.postMessage({z:"con "+a.map(q=>q&&q.stack?q.message+" "+q.stack:String(q)).join(" ").slice(0,700)},"*");o(...a)}}setInterval(()=>parent.postMessage({z:"lm "+(document.getElementById("lm")||{}).textContent+" "+(document.getElementById("load")||{}).hidden},"*"),4000)</script>').encode()
            s.send_response(200);s.send_header('Content-Type','text/html; charset=utf-8');s.send_header('Content-Length',str(len(t)));s.end_headers();s.wfile.write(t);return
        super().do_GET()
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8123),functools.partial(Q,directory=G));threading.Thread(target=srv.serve_forever,daemon=True).start()
subprocess.Popen(['Xvfb',':77','-screen','0','900x500x24'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1.5)
env={**os.environ,'DISPLAY':':77','LIBGL_ALWAYS_SOFTWARE':'1','WEBKIT_DISABLE_SANDBOX_THIS_IS_DANGEROUS':'1','NO_PROXY':'*','http_proxy':'','https_proxy':'','HTTP_PROXY':'','HTTPS_PROXY':''}
P=subprocess.Popen(['WebKitWebDriver','--port=4455'],env=env,stdout=open('/tmp/wd.log','w'),stderr=subprocess.STDOUT);time.sleep(2)
op=urllib.request.build_opener(urllib.request.ProxyHandler({}))
def W(m,p,d=None):
    r=urllib.request.Request('http://127.0.0.1:4455'+p,method=m,data=json.dumps(d or {}).encode() if m=='POST' else None,headers={'Content-Type':'application/json'})
    try: return json.loads(op.open(r,timeout=200).read())['value']
    except urllib.error.HTTPError as e: return {'err':e.read().decode()[:600]}
s=W('POST','/session',{'capabilities':{'alwaysMatch':{'webkitgtk:browserOptions':{'binary':'/usr/lib/x86_64-linux-gnu/webkit2gtk-4.1/MiniBrowser','args':['--automation']}}}});print(str(s)[:200]);S='/session/'+s['sessionId']
W('POST',S+'/window/rect',{'width':900,'height':460})
W('POST',S+'/timeouts',{'pageLoad':120000,'script':120000})
print(W('POST',S+'/url',{'url':'http://127.0.0.1:8123/'+(os.environ.get('PG') or 'index.html#test')}))
ex=lambda j:W('POST',S+'/execute/sync',{'script':j,'args':[]})
print(ex('return navigator.userAgent'))
print(ex("window.__e=[];addEventListener('error',e=>__e.push(e.message+' '+e.filename+':'+e.lineno));addEventListener('unhandledrejection',e=>__e.push('rej '+e.reason));const o=console.error;console.error=(...a)=>{__e.push('con '+a.map(q=>q&&q.stack?q.message+' '+q.stack:String(q)).join(' ').slice(0,900));o(...a)};return 1"))
import base64
for i in range(int(sys.argv[2]) if len(sys.argv)>2 else 14):
    time.sleep(8);r=ex("return [document.getElementById('lm')&&document.getElementById('lm').textContent,document.getElementById('load')&&document.getElementById('load').hidden,window.G?G.mode():null,window.__e]");print(r,flush=True)
    if r and isinstance(r,list) and (r[1] or 'تعذ' in (r[0] or '')): break
b=W('GET',S+'/screenshot');open('/home/claude/wk.png','wb').write(base64.b64decode(b)) if isinstance(b,str) else print(b)
if len(sys.argv)>3: 
    ex("localStorage.setItem('wsh_world',"+json.dumps(open('/tmp/sv.json').read())+");return 1");W('POST',S+'/refresh');time.sleep(25);ex("window.__e=[];const o=console.error;console.error=(...a)=>{__e.push(a.map(q=>q&&q.stack?q.message+' '+q.stack:String(q)).join(' ').slice(0,700))};addEventListener('unhandledrejection',e=>__e.push('rej '+e.reason));return 1");print(ex(sys.argv[3]))
    for i in range(60):
        time.sleep(5);r=ex("return [document.getElementById('lm').textContent,G.mode(),window.__e]");i%5==0 and print(r,flush=True)
        if r and r[1]=='cut': break
    for k in range(5): print(ex("for(let i=0;i<40&&G.mode()==='cut';i++)G.once(1/3,i%8===0);return [G.mode(),G.cut()&&G.cut().i,window.__e]"),flush=True)
W('DELETE',S);P.kill()
