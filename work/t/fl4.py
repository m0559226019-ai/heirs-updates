exec(open('fl3.py').read().split("run('cruise'")[0])
for pitch in (.22,):
    run('cruise',mvy=-1)
    print(G.ev("(()=>{const h=G.rpg.dbg.hero(),c=h.m.by.chest,m=c.children.find(o=>o.material&&o.material.uniforms&&o.material.uniforms.fl);if(!m)return 'none';const U=m.material.uniforms,e=m.matrixWorld.elements;return [m.visible,U.o.value,U.fl.value,U.hot.value,m.scale.x,m.rotation.x,'x',e[0],e[1],e[2],'y',e[4],e[5],e[6],h.m.root.visible, m.parent.visible]})()"))
G.end()
