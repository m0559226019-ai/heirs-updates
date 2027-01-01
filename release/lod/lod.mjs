// lighter versions of every model that share the same points: only the list of triangles changes
import fs from 'fs';import zlib from 'zlib';import path from 'path';import {MeshoptSimplifier as S} from 'meshoptimizer';import {MeshoptEncoder as E} from 'meshoptimizer';
await S.ready;await E.ready;const dir=process.env.DIR||'/home/claude/g9/m/',src=process.env.SRC||'/home/claude/lod/src9/';fs.mkdirSync(src,{recursive:true});
const names=process.argv.slice(2).length?process.argv.slice(2):fs.readdirSync(dir).filter(f=>f.endsWith('.bin')&&f!=='moc.bin').map(f=>f.slice(0,-4));let t0=0,t1=0,t2=0;
for(const n of names){const f=dir+n+'.bin';if(!fs.existsSync(src+n+'.bin')||process.env.FRESH)fs.copyFileSync(f,src+n+'.bin');const raw=zlib.gunzipSync(fs.readFileSync(src+n+'.bin')),hl=raw.readUInt32LE(0),h=JSON.parse(raw.subarray(4,4+hl).toString()),b=raw.buffer.slice(raw.byteOffset+4+hl,raw.byteOffset+raw.length);
 const V=h.v,at=h.at,I0=h.big?new Uint32Array(b,at.i[0],at.i[1]):new Uint16Array(b,at.i[0],at.i[1]),q=new Uint16Array(b,at.p[0],at.p[1]),P=new Float32Array(V*3);for(let i=0;i<V*3;i++){const a=i%3;P[i]=h.lo[a]+q[i]/65535*(h.hi[a]-h.lo[a]);}
 const nn=new Int8Array(b,at.n[0],at.n[1]),uv=new Uint16Array(b,at.u[0],at.u[1]),A=new Float32Array(V*5);for(let i=0;i<V;i++){A[i*5]=nn[i*3]/127;A[i*5+1]=nn[i*3+1]/127;A[i*5+2]=nn[i*3+2]/127;A[i*5+3]=uv[i*2]/65535;A[i*5+4]=uv[i*2+1]/65535;}
 // the face keeps its detail: points that move with expressions are locked in the first step
 const lock=new Uint8Array(V);const mk=Object.keys(at).filter(k=>k.startsWith('m_'));for(const k of mk){const m=new Int8Array(b,at[k][0],at[k][1]);for(let i=0;i<V;i++)if(m[i*3]||m[i*3+1]||m[i*3+2])lock[i]=1;}
 const I=new Uint32Array(I0),tri=I.length/3,big=mk.length>0,want=big?[.42,.13]:tri>9000?[.40,.12]:tri>2500?[.45,.16]:[.6,.3];const out=[];
 for(let k=0;k<2;k++){const [r]=S.simplifyWithAttributes(I,P,3,A,5,[.35,.35,.35,.6,.6],k===0&&big?lock:null,Math.floor(tri*want[k])*3,k?.05:.018,k?['Prune']:[]);out.push(E.reorderMesh?r:r);}
 const Arr=h.big?Uint32Array:Uint16Array,w=h.big?4:2;let bytes=Buffer.from(b);const add=a=>{while(bytes.length%4)bytes=Buffer.concat([bytes,Buffer.alloc(1)]);const o=bytes.length;bytes=Buffer.concat([bytes,Buffer.from(new Arr(a).buffer)]);return[o,a.length];};h.at.i1=add(out[0]);h.at.i2=add(out[1]);
 let js=Buffer.from(JSON.stringify(h));while(js.length%4)js=Buffer.concat([js,Buffer.from(' ')]);const hd=Buffer.alloc(4);hd.writeUInt32LE(js.length);fs.writeFileSync(f,zlib.gzipSync(Buffer.concat([hd,js,bytes]),{level:9}));t0+=tri;t1+=out[0].length/3;t2+=out[1].length/3;console.log(n.padEnd(12),tri,'->',out[0].length/3|0,out[1].length/3|0,(fs.statSync(f).size/1024|0)+'KB');}
console.log('all',t0,t1|0,t2|0);
