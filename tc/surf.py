import sys;sys.path.insert(0,'/home/claude/tc');from tc import *
L='grass soil rock sand snow plaster stone wood roof bark flags zellij'.split();a=np.stack([np.load(f'/home/claude/tx2/{k}.npy') for k in L]);pack('surf',a,5,False,60.)
W=np.concatenate(list(a),0);cv2.imwrite('/home/claude/g3/m/surf.webp',W[...,[2,1,0]],[cv2.IMWRITE_WEBP_QUALITY,90]);cv2.imwrite('/home/claude/g3/m/surf_m.webp',W[...,3],[cv2.IMWRITE_WEBP_QUALITY,70])
