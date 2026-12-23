"""mother leaning over the cot (rose hijab, teal dress) and her real hand with one finger out; hand round a bottle"""
import sys
T='/home/claude/px/vid/brokenwheel/'
W=sys.argv[1]
if W=='mom':
    sys.path.insert(0,T);src=open('/home/claude/px/vid/saltboy/bake_mom.py').read().split("if __name__=='__main__'")[0]
    import geo;exec(src)
    HJb=hx('2a0616 480c26 6e163a 942450 b63a66 d05a80 e4809e f2a8be fad0dc fef0f4 ffffff');TUb=hx('04181c 0a2c32 12464c 1c6468 2c8486 48a4a2 74c2bc a4dcd4 d0f0ea f0fcf8 ffffff');geo.TUc=hx('1c0610 320c1e 4e1630 6e2244 8e345a aa5074 c47490 da9cb0 ecc4d0 f8e4ea ffffff')
    import os
    if not os.path.exists(D+'robe.glb'):prep()
    import pickle
    if 't' in sys.argv:
        L=[mom(a=20,yaw=-66,lean=3,w=230,h=300,aon=5),mom(a=30,yaw=-70,w=230,h=300,aon=5),mom(a=26,yaw=-58,lean=8,w=230,h=300,aon=5)];show(L,T+'w/mom.png',bg=(60,90,90),k=1)
    else:
        d=mom(a=23,yaw=-63,lean=5,w=300,h=390,aon=18);d={k:v for k,v in d.items() if k not in('pix','view')};d['P']=d['P'].astype('f4');pickle.dump(d,open(D+'mom.pkl','wb'))
else:
    sys.path.insert(0,'/home/claude/px/vid/mondaytablet')
    import bk_hand as BKH
    from bk_hand import *
    BKH.CUF=hx('04181c 0a2c32 12464c 1c6468 2c8486 48a4a2 74c2bc a4dcd4 d0f0ea f0fcf8 ffffff');BKH.SKN_=(P_['skin'].astype(float)*.86+P_['skindark']*.14).astype(np.uint8)
    C={2:(2,6,4),3:(52,84,50),4:(62,86,52),5:(66,84,50),1:(20,36,30)};S={2:2,3:0,4:-2,5:-4,1:-6};a=6 if 't' in sys.argv else 22;K=dict(C=C,S=S,w=420,h=420)
    if 't' in sys.argv:
        L=[prick(0,8,100,a,ext=1.75,cen=(-.30,.91,0),**K),prick(0,8,60,a,ext=1.75,cen=(-.30,.91,0),**K),prick(0,170,100,a,ext=1.75,cen=(-.30,.91,0),**K),prick(180,8,-100,a,ext=1.75,cen=(-.30,.91,0),**K)];show(L,T+'w/hand.png',bg=(60,90,90),k=1)
        G={2:(16,62,46),3:(16,64,48),4:(18,64,48),5:(22,60,46),1:(6,14,14)}
    else:
        o=prick(0,170,100,a,ext=2.05,cen=(-.30,.80,0),**K);pickle.dump({k:o[k] for k in('im','m','J')},open(T+'a/hand.pkl','wb'));show([o],T+'w/hand.png',bg=(60,90,90),k=1);print(o['J'][2])
