import h;from h import *
srv2=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/tmp/apkx/assets/www'));threading.Thread(target=srv2.serve_forever,daemon=True).start()
h.srv.server_port=srv2.server_port; out=[]
o=h.cdn
def cdn(r): out.append(r.request.url); r.abort()
h.cdn=cdn
G=Game(915,412,lvl=1);G.g.on('request',lambda r: out.append(r.url) if '127.0.0.1' not in r.url and not r.url.startswith(('data:','blob:')) else None);G.shot('home');ev=G.ev
ev("void G.enter()");G.g.wait_for_function("G.mode()==='cut'",timeout=240000);G.step(5.5,24);G.shot('film');ev("appBack()");G.step(.2);G.g.wait_for_function("G.mode()==='world'||G.mode()==='talk'",timeout=30000);G.g.wait_for_timeout(1500);G.step(1.2);G.g.wait_for_timeout(900);G.step(.6);G.shot('first')
print('astc',ev("!!G.rn.getContext().getExtension('WEBGL_compressed_texture_astc')"));ev('0');print('outside',out);print('fonts',ev("[...document.fonts].filter(f=>f.status==='loaded').map(f=>f.family+f.weight).join()"));print('err',G.err);G.sheet(cols=1,k=1);G.end()
