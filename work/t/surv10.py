# works out the ground once and stores it: g3/m/land.bin
from h import *
import base64
if os.path.exists('/home/claude/work/v10/m/land.bin'): os.remove('/home/claude/work/v10/m/land.bin')
G=Game(360,170,lvl=3,save=PRO);s=G.ev("(async()=>{const L=await import('./land.js');const D=await L.surveyLand();const u=L.saveSurvey(D);const b=await new Response(new Blob([u]).stream().pipeThrough(new CompressionStream('gzip'))).arrayBuffer();const a=new Uint8Array(b);let s='';for(let i=0;i<a.length;i+=32768)s+=String.fromCharCode.apply(null,a.subarray(i,i+32768));return btoa(s)})()")
open('/home/claude/work/v10/m/land.bin','wb').write(base64.b64decode(s));print(os.path.getsize('/home/claude/work/v10/m/land.bin'),G.err);G.end()
