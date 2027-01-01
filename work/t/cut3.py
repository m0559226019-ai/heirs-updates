import cv2,numpy as np
a=cv2.imread('/home/claude/c1.png')
g=lambda i:a[(i//2)*620:(i//2+1)*620,(i%2)*1000:(i%2+1)*1000]
for n,k in enumerate(['kirin','fenix','draco','malik']): cv2.imwrite(f'/tmp/{k}.jpg',np.vstack([np.hstack([g(3*n),g(3*n+1)]),np.hstack([g(3*n+2),g(3*n+2)*0])])[:1240],[1,90])
cv2.imwrite('/tmp/four.jpg',np.vstack([np.hstack([g(0),g(3)]),np.hstack([g(6),g(9)])]),[1,92])
cv2.imwrite('/tmp/face.jpg',np.vstack([np.hstack([g(1),g(4)]),np.hstack([g(7),g(10)])]),[1,92])
