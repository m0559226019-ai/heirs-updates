# joins the page and its styles into one file
import re
h = open('/home/claude/index.src.html').read(); c = open('/home/claude/ui.css').read(); c = re.sub(r'/\*.*?\*/', '', c, flags=re.S); c = re.sub(r'\n+', '\n', c).strip()
open('/home/claude/g3/index.html', 'w').write(h.replace('/*CSS*/', c)); print(len(h), len(c))
