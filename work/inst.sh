# put a built hero in its test copy: inst.sh A|B
X=$1; cd /home/claude/new9; rm -rf /tmp/ast; mkdir -p /tmp/ast/a; sed "s#new9/out/full#new9/out$X/full#" /tmp/ch.py > /tmp/chX.py; (cd /home/claude/tc; python3 /tmp/chX.py shihab | tail -1); cp /tmp/ast/a/shihab*.tc /tmp/con$X/a/; cp out$X/shihab.bin out$X/shihab.webp out$X/shihab_l.webp /tmp/con$X/m/
