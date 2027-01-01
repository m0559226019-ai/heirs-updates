from h import *
G=Game(400,200,lvl=1,save=PRO);print(G.ev("(async()=>{const m=await import('./toonmat.js');const s=m.SURF.value,h=m.HUE.value;const d=t=>t?[t.constructor.name,t.format,t.colorSpace,t.mipmaps&&t.mipmaps.length,t.mipmaps&&t.mipmaps[0]&&[t.mipmaps[0].width,t.mipmaps[0].data.length],t.image&&t.image.width]:null;return [d(s),d(h)]})()"));G.end()
