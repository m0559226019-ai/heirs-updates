import sys,re,glob
pat=sys.argv[1]; n=int(sys.argv[2]) if len(sys.argv)>2 else 80
fs=sys.argv[3:] or sorted(glob.glob('g3/*.js'))+['index.src.html']
for f in fs:
    s=open(f,encoding='utf8').read()
    for m in re.finditer(pat,s):
        ln=s.count('\n',0,m.start())+1
        print(f"{f}:{ln}: "+s[max(0,m.start()-n):m.end()+n].replace('\n','⏎'))
