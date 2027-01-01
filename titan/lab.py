"""python3 lab.py OUT name scale 'yaw,pitch,dist,ty,tz,fov' ... : photographs of a model in its real shader"""
import sys, threading, http.server, os, cv2, numpy as np, math, json, subprocess
from playwright.sync_api import sync_playwright
V = '/home/claude/work/v10'; O = '/home/claude/titan/out'
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s, *a): pass
    def translate_path(s, p):
        p = p.split('?')[0]; b = os.path.basename(p)
        if b == '_lab.html': return '/home/claude/titan/lab.html'
        if p.startswith('/m/') and os.path.exists(f'{O}/{b}'): return f'{O}/{b}'
        return V + p
def lab(W=900, H=760):
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), Q); threading.Thread(target=srv.serve_forever, daemon=True).start(); pw = sync_playwright().start(); b = pw.chromium.launch(args=['--no-sandbox', '--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader']); g = b.new_page(viewport={'width': W, 'height': H}); g.on('pageerror', lambda e: print('ERR', str(e)[:600])); g.on('console', lambda m: print('CON', m.text[:1500]) if m.type in ('error', 'warning') and 'GPU stall' not in m.text else None)
    g.goto(f'http://127.0.0.1:{srv.server_port}/_lab.html'); g.wait_for_function('window.ready', timeout=60000); return g
def webp(n):  # the ordinary pictures for machines without the phone's form
    for k in 'cn':
        s = f'{O}/{n}_{k}.png'; d = f'{O}/{n}_{k}.webp'
        if not os.path.exists(d) or os.path.getmtime(d) < os.path.getmtime(s): im = cv2.imread(s, cv2.IMREAD_UNCHANGED); im = cv2.resize(im, (2048, 2048), interpolation=cv2.INTER_AREA) if im.shape[0] > 2048 else im; cv2.imwrite(d, im[..., :3], [cv2.IMWRITE_WEBP_QUALITY, 93]); cv2.imwrite(d[:-5] + '_m.webp', cv2.merge([im[..., 3]] * 3), [cv2.IMWRITE_WEBP_QUALITY, 93])
def snap(g, spec): y, p, d, ty, tz, f = spec; a = [0, ty, tz]; e = [d * math.sin(y) * math.cos(p), ty + d * math.sin(p), tz + d * math.cos(y) * math.cos(p)]; g.evaluate(f'shoot({json.dumps(e)},{json.dumps(a)},{f})'); return cv2.imdecode(np.frombuffer(g.screenshot(timeout=90000), np.uint8), 1)
if __name__ == '__main__':
    out, n, s = sys.argv[1], sys.argv[2], float(sys.argv[3]); webp(n); g = lab(); print('corners', g.evaluate(f"put('{n}',{s},{sys.argv[4] if len(sys.argv) > 4 and sys.argv[4][0] == '{' else '{}'})")); sp = [tuple(map(float, a.split(','))) for a in sys.argv[4:] if a[0] != '{']; I = [snap(g, a) for a in sp]
    while len(I) % 2: I.append(I[0] * 0)
    cv2.imwrite(out, cv2.vconcat([cv2.hconcat(I[i:i + 2]) for i in range(0, len(I), 2)]), [1, 90])
