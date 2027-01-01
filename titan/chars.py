"""python3 chars.py OUT H name[:clip] ... : people in the game's own shader, front three quarters and back"""
import sys; from lab import *
def people(W=420, H=760):
    g = lab(W, H); g.evaluate("""(async()=>{const c=await import('./cast.js');window.CS=c;window.AC=null;window.who=async(n,clip,tm)=>{await c.need([n]);if(AC){sc.remove(AC.root);}const a=AC=new c.Actor(n);sc.add(a.root);a.play(clip||'rest');for(let i=0;i<40;i++){a.pose(tm??i/30,1/30,0);a.cloth&&a.cloth(1/30);}a.look&&a.look(1/30);a.root.updateMatrixWorld(true);return 1};window.rdy=1})()"""); g.wait_for_function('!!window.rdy'); return g
if __name__ == '__main__':
    import glob; [webp(os.path.basename(f)[:-6]) for f in glob.glob(O + '/g_*_c.png')]; g = people(); R_ = []
    for a in sys.argv[3:]:
        n, *cl = a.split(':'); g.evaluate(f"who('{n}',{json.dumps(cl[0] if cl else 'rest')})"); I = [snap(g, (y, .03, 5.2, .96, 0, 24)) for y in (.4, 3.5)]; R_.append(cv2.hconcat(I))
    k = int(sys.argv[2]); 
    while len(R_) % k: R_.append(R_[0] * 0)
    cv2.imwrite(sys.argv[1], cv2.vconcat([cv2.hconcat(R_[i:i + k]) for i in range(0, len(R_), k)]), [1, 88])
