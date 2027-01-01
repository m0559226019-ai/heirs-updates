# the owner's own full copy of the work: code, tools, notes and the private keys. For him alone, never for the repo.
import zipfile, os, glob, sys, time
SRC = sys.argv[1] if len(sys.argv) > 1 else 'g3'; out = sys.argv[2] if len(sys.argv) > 2 else 'Heirs-backup.zip'
R = """ورثة الشهب - نسخة احتياطية كاملة من الشغل (%s)

فيها إيه:
- game/   كود اللعبة كله
- tools/  أدوات الرسم والشخصيات والوحوش والاختبار
- apk/    ملفات بناء التطبيق وإرسال التحديثات
- keys/   المفاتيح الخاصة بالتحديثات - متبعتهاش لأي حد خالص
- NOTES.md  كل ملاحظات الشغل

الصور والمجسمات والأصوات الكبيرة موجودة في حسابك على GitHub:
https://github.com/m0559226019-ai/heirs-updates
(فرع main فيه ملفات تحديث الهواتف، وفرع gh-pages فيه نسخة الموقع كاملة)

لو حبيت تكمل اللعبة بعدين مع Claude: ابعت الملف ده وقوله "كمّل لعبة ورثة الشهب من النسخة دي".
""" % time.strftime('%Y-%m-%d %H:%M')
z = zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED, compresslevel=9); z.writestr('README.txt', '\ufeff' + R); n = 0
def add(p, a):
    global n
    if os.path.isfile(p) and os.path.getsize(p) < 3e6: z.write(p, a); n += 1
for p in glob.glob(SRC + '/*'):
    if p.endswith(('.js', '.css', '.html', '.txt', '.json', '.webmanifest')): add(p, 'game/' + os.path.basename(p))
for p in ('index.src.html', 'ui.css', 'NOTES.md'): add(p, p)
for d in ('.', 'base', 'new9', 'tc', 'lod', 'ui9', 'raw', 'sh', 'hd', 'vo', 'say', 'moc', 'art', 'vfx', 'sky', 'au', 'tk', 'fish', 'tx2', 'st9', 'bot9', 'store', 'store/src/com/heirsofmeteors/game'):
    for e in ('*.py', '*.js', '*.mjs', '*.sh', '*.c', '*.txt', '*.json'):
        for p in glob.glob(f'{d}/{e}'): add(p, 'tools/' + p.replace('./', ''))
for r, ds, fs in os.walk('apk'):
    if any(x in r for x in ('/out', '/dl', '__pycache__', '/fonts')): continue
    for f in fs:
        p = os.path.join(r, f)
        if f in ('key.jks', 'update.key', 'update.pub', 'own_shipped.txt'): add(p, 'keys/' + f)
        elif not f.endswith(('.apk', '.idsig')): add(p, p)
z.close(); print(out, n, 'files', os.path.getsize(out) // 1024, 'KB')
