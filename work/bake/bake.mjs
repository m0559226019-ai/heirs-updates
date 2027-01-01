// the ground alone: everything in land.js up to the makers, run without a browser
import fs from 'fs'; import zlib from 'zlib';
const V='/home/claude/work/v10/'; let s=fs.readFileSync(V+'land.js','utf8');
const a=s.indexOf('// KM:'), b=s.indexOf('const loadSurvey');
let t=s.slice(a,b); const sv=s.slice(s.indexOf('export const saveSurvey'), s.indexOf('/* the star that broke'));
fs.writeFileSync('ground.mjs',`import * as T from '${V}lib/three.js';import { mergeGeometries } from './mg.mjs';\n`+t+sv+'\nexport { HT };');
fs.writeFileSync('mg.mjs','export const mergeGeometries=()=>null;');
// rain: drops run down the slopes, cut valleys and lay down what they carried
globalThis.WEAR=(h,M,C,dist)=>{const keep=new Float32Array(M*M);for(let j=0;j<M;j++)for(let i=0;i<M;i++){const d=dist(i,j);keep[j*M+i]=Math.max(0,Math.min(1,d/60));}
let sd=7;const r=()=>(sd=(sd*16807)%2147483647)/2147483647,B=[];for(let y=-2;y<=2;y++)for(let x=-2;x<=2;x++){const w=Math.max(0,2.6-Math.hypot(x,y));if(w)B.push([x,y,w]);}const bw=B.reduce((a,q)=>a+q[2],0);
for(let n=0;n<520000;n++){let x=2+r()*(M-6),y=2+r()*(M-6),dx=0,dy=0,v=1,w=1,c=0;for(let t=0;t<70;t++){const i=x|0,j=y|0,u=x-i,q=y-j,k=j*M+i,a=h[k],b=h[k+1],e=h[k+M],f=h[k+M+1],gx=(b-a)*(1-q)+(f-e)*q,gy=(e-a)*(1-u)+(f-b)*u,z=a*(1-u)*(1-q)+b*u*(1-q)+e*(1-u)*q+f*u*q;if(z<.5)break;dx=dx*.25-gx*.75;dy=dy*.25-gy*.75;const l=Math.hypot(dx,dy);if(l<1e-6)break;dx/=l;dy/=l;const X=x+dx,Y=y+dy;if(X<3||Y<3||X>M-5||Y>M-5)break;const I=X|0,J=Y|0,U=X-I,Q=Y-J,K=J*M+I,Z=h[K]*(1-U)*(1-Q)+h[K+1]*U*(1-Q)+h[K+M]*(1-U)*Q+h[K+M+1]*U*Q,D=Z-z,cap=Math.max(-D/C,.02)*v*w*7;
if(c>cap||D>0){const m=D>0?Math.min(D,c):(c-cap)*.3;c-=m;const s=keep[k];h[k]+=m*(1-u)*(1-q)*s;h[k+1]+=m*u*(1-q)*s;h[k+M]+=m*(1-u)*q*s;h[k+M+1]+=m*u*q*s;}else{const m=Math.min((cap-c)*.32,-D);c+=m;for(const [bx,by,g] of B){const o=(j+by)*M+i+bx;h[o]-=m*g/bw*keep[o];}}v=Math.sqrt(Math.max(.01,v*v-D*.55));w*=.975;x=X;y=Y;}}};
const L=await import('./ground.mjs?'+Date.now()); const t0=Date.now(); const D=await L.surveyLand(); const u=L.saveSurvey(D); fs.writeFileSync(V+'m/land.bin',zlib.gzipSync(u,{level:9})); console.log((Date.now()-t0)/1000,'s',fs.statSync(V+'m/land.bin').size); fs.writeFileSync('pl.json',JSON.stringify(L.PL));
