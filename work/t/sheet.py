import cv2,base64
from playwright.sync_api import sync_playwright
def crop(n,o,r=.72):
    a=cv2.imread(n);h,w=a.shape[:2];c=int(h*r);cv2.imwrite(o,cv2.resize(a[4:-4,(w-c)//2:(w+c)//2],(1080,1500),interpolation=cv2.INTER_AREA))
crop('scA4.png','/home/claude/work/hero-comet-poster.png');crop('scB5.png','/home/claude/work/hero-night-heir-poster.png')
b=lambda n:'data:image/png;base64,'+base64.b64encode(open(n,'rb').read()).decode()
with sync_playwright() as p:
    import h
    br=p.chromium.launch(**({'executable_path':h.EXE} if hasattr(h,'EXE') else {}));g=br.new_page(viewport={'width':1500,'height':1000})
    for X,t,s,c,o in (('A','التصميم الأول · المذنَّب','شال من نجوم، وذراع مشقوقة بنور الشهاب','#eaf8ff','hero-comet-sheet'),('B','التصميم الثاني · وارث الليل','معطف أسود طويل، أطرافه نار بنفسجية','#f0e6ff','hero-night-heir-sheet')):
        g.set_content(f'''<body style="margin:0;background:#0d1030;direction:rtl;font-family:'Noto Kufi Arabic','Noto Sans Arabic',sans-serif"><div style="display:flex;width:1500px;height:1000px;direction:ltr"><div style="width:500px;background:url({b(f'card{X}_front.png')}) center/auto 1130px"></div><div style="width:500px;background:url({b(f'card{X}_face.png')}) center/auto 1000px"></div><div style="width:500px;background:url({b(f'card{X}_back.png')}) center/auto 1130px"></div></div><div style="position:absolute;right:0;left:0;bottom:0;padding:70px 40px 26px;background:linear-gradient(transparent,rgba(8,8,34,.82));color:{c}"><div style="font-size:44px;font-weight:800">{t}</div><div style="font-size:25px;opacity:.9;margin-top:4px">{s}</div></div></body>''');g.wait_for_timeout(500);g.screenshot(path=f'/home/claude/work/{o}.png')
    br.close()
