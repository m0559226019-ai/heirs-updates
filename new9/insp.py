import json,struct,sys,numpy as np,cv2,os
f=sys.argv[1];o=sys.argv[2];os.makedirs(o,exist_ok=True)
d=open(f,'rb').read();n=struct.unpack('<I',d[12:16])[0];J=json.loads(d[20:20+n]);B=d[28+n:]
for i,im in enumerate(J['images']):
    bv=J['bufferViews'][im['bufferView']];a=B[bv.get('byteOffset',0):bv.get('byteOffset',0)+bv['byteLength']];open(f"{o}/i{i:02d}.png",'wb').write(a);q=cv2.imdecode(np.frombuffer(a,np.uint8),-1);print('img',i,im.get('name'),q.shape)
tx=lambda m:(lambda t:J['textures'][t['index']]['source'] if t else None)(m.get('pbrMetallicRoughness',{}).get('baseColorTexture'))
for i,m in enumerate(J['materials']): print('mat',i,m['name'],'tex',tx(m),'alpha',m.get('alphaMode'),m.get('doubleSided'),m.get('pbrMetallicRoughness',{}).get('baseColorFactor'))
for me in J['meshes']:
    c={}
    for p in me['primitives']: k=p['material'];c.setdefault(k,[0,0]);c[k][0]+=J['accessors'][p['indices']]['count']//3;c[k][1]=J['accessors'][p['attributes']['POSITION']]['count']
    print(me['name'],{J['materials'][k]['name']:v for k,v in c.items()},'targets',len(me['primitives'][0].get('targets',[])))
    if me['primitives'][0].get('targets'): print([ (me.get('extras') or {}).get('targetNames') or me['primitives'][0].get('extras',{}).get('targetNames')])
print(json.dumps(J['extensions']['VRM']['blendShapeMaster']['blendShapeGroups'],ensure_ascii=False)[:1800] if 'VRM' in J['extensions'] else '')
