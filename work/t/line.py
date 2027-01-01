from cv import *
L=['shihab','nowara','saqr','sakhr','kusuf','dab3','rasool','ramad']
shoot([('/home/claude/v1.png',1900,860,[[n,'menu' if i%2 else 'rest2',0,(i-3.5)*1.02,0,0,0] for i,n in enumerate(L)],[[0,1.25,10.6,0,.98,0,23]]),
 ('/home/claude/v2.png',1900,620,[[n,'rest2',0,(i-3.5)*3,0,0,0] for i,n in enumerate(L)],[[(i-3.5)*3+.10,h,1.05,(i-3.5)*3,h-.03,0,30] for i,h in zip((3,4,5,6,7),(1.90,1.86,1.74,1.74,1.66))])])
