import cv as V
l=[['n_'+n,'talk',.4,i*1.25-4.4,0,0,0] for i,n in enumerate(['raeda','nour','hind','hadeed','salma','tajer','rahala','amina'])]
import os; have=[f[:-4] for f in os.listdir('/home/claude/g3/m') if f.startswith('n_') and f.endswith('.bin')]; print(have)
l=[[n,'talk',.4,i*1.2-(min(8,len(have))-1)*.6,0,0,0] for i,n in enumerate(sorted(have)[:8])]
V.shoot([('/home/claude/v2.png',1900,800,l,[[0,1.35,9.2,0,.95,0,24]])])
