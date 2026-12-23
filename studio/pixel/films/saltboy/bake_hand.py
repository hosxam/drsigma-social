"""her real hand, one finger out for him to hold ; lilac sleeve"""
import sys;sys.path.insert(0,'/home/claude/px/vid/mondaytablet')
import bk_hand as BKH
from bk_hand import *
T='/home/claude/px/vid/saltboy/'
BKH.CUF=hx('0a1020 141e3a 20305a 30467c 46629c 6282b8 86a4d0 acc4e4 cfe0f2 ecf4fc ffffff')
BKH.SKN_=(P_['skin'].astype(float)*.82+P_['skindark']*.18).astype(np.uint8)
C={2:(2,6,4),3:(52,84,50),4:(62,86,52),5:(66,84,50),1:(20,36,30)};S={2:2,3:0,4:-2,5:-4,1:-6}
t='t' in sys.argv
o=prick(0,8,100,6 if t else 24,C=C,S=S,w=420,h=420,ext=1.75,cen=(-.30,.91,0))
print({k:np.round(v[3]).tolist() for k,v in o['J'].items()},np.round(o['J'][2]).tolist())
pickle.dump({k:o[k] for k in('im','m','J')},open(T+'a/hand.pkl','wb'));show([o],T+'t/hand.png',bg=(60,90,90),k=1)
