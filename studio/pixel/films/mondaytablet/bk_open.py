from bk_hand import *
import hands as HN
HN.BRN=SKN_;HN.SLV=CUF
d=HN.shot(*HN.OPEN,w=300,h=520,ext=3.7,cen=(0,.18,0),aon=22);pickle.dump(d,open(HERE+'a/open.pkl','wb'));show([d],HERE+'t/op.png',bg=(60,90,90),k=1)
