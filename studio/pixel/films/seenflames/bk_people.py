import sys;sys.path.insert(0,'/home/claude/px/vid/seenflames')
import bk_clin as B
from bk_clin import *
A=sys.argv[1:]
WHT=hx('2a3450 445070 646f8e 8890aa a8b0c4 c4cad8 dadee8 ebeef4 f7f9fc ffffff ffffff')
RUBY=hx('22040e 40081a 640e28 8c1636 b02444 cc3c56 e05e70 ee8890 f8b2b2 fdd8d4 fff2ee');CRM=hx('3a3a4c 5c5a6c 84808e a8a2aa c8c0c0 e0d8d2 f0e9e0 f9f4ec ffffff ffffff ffffff')
SEA=hx('03181e 062a34 0b404c 125a66 1e7680 32929a 56aeb2 82c8c8 aedede d6f0ee f4fcfb');SLT=hx('0a1424 101f36 182d4a 223d60 2f5078 416690 5880a8 789cc0 9ebad6 c6d8ea ecf4fa');EMB=hx('300a10 5a1418 8a2420 b43c26 d85a2c f07c38 fca050 ffc074 ffdc9e fff0cc fffbea')
WOD=hx('140a10 26121a 3c1e26 562e32 723f3c 8c5446 a66c54 be8868 d4a684 e8c6a8 f8e6d0')
C_.update(hij=CRM,dress=RUBY,tile=SEA,bed=SLT,low=SLT,lin=WHT,wood=WOD);SKW[:]=SKM
_c0=B.clinic
def clinic():
    o=[]
    for q in _c0():
        n=q[4]
        if n=='wall':q=q[:2]+(SLT,)+q[3:]
        if n in('dado','floor'):q=q[:2]+(hx('0a0c1c 12162c 1c223e 283052 364068 465280 5a6898 7684ae 9aa6c6 c2cade e8ecf6'),)+q[3:]
        if n=='poster':q=q[:2]+(CRM,)+q[3:]
        if n=='pane':q=q[:2]+(EMB[4:].repeat(2,0)[:11],)+q[3:]
        o.append(q)
    return o
B.clinic=clinic
if 'clin' in A:
    n=[0,.34,.67,1] if 'q' not in A else [0]
    o=[clin(k) for k in n]+([clin(0,.05)] if 'q' not in A else []);pickle.dump(dict(fr=o,pos=[tuple(float(a) for a in proj(CCL,np.array([(x,y,-1.215)]))[0,:2]) for x,y in((-.12,1.36),(.42,.70))]),open(A_+'clin.pkl','wb'));cv2.imwrite(HERE+'t/clin.png',np.concatenate(o,1)[...,::-1])
if 'trio' in A:
    cam=camera(0,6,300,(0,.42,0));VIO=hx('140a2c 24144a 38226c 503690 6c50b0 8a6eca a890de c4b2ec dcd0f6 f0eafc ffffff');MNT=hx('04201a 08342a 0e4c3e 186856 288672 42a28c 68bca8 94d4c4 bee8dc e2f6f0 ffffff')
    L=[]
    for i,(x,z,h_,d_,ry) in enumerate(((-.27,-.25,VIO,MNT,14),(.27,-.25,EMB,SLT,-14),(0,.12,MNT,VIO,0))):
        P=dict(root=(x,-.02 if i<2 else -.12,z),rroot=(0,ry,0),waist=(0,0,0),neck=(0,0,0),shL=(4,0,-14),shR=(4,0,14),elL=(-10,0,0),elR=(-10,0,0));q=lady(P,hij=h_,dr=d_,preg=False,feet=False,nm='T%d'%i);L+=[a for a in q if not a[4].startswith(('lap','trou','shoe'))]
    r=render(L,cam,aon=8,aol=.3,edge=.02,pls=PLD);o=[]
    for op in(1.,.05):
        m=c=None
        for i in range(3):
            r2=dict(r);r2['names']=[('fskin' if n=='fskinT%d'%i else 'zz' if n=='fskin' else n) for n in r['names']];paint(r2,o=op,mouth=0.,brow=.3,bd=False,gaze=0.,gy=0.,who='fskin')
            if m is None:m,c=r2['ovm'].copy(),r2['ovc'].copy()
            else:q=r2['ovm'];m|=q;c[q]=r2['ovc'][q]
        r['ovm'],r['ovc']=m,c;e=r['e'];v=pal_(r,.14+.74*r['v']+.18*np.minimum(r['PL'][0]*1.4,1));v[e]=(14,10,24);o.append(dict(im=np.clip(v,0,255).astype(np.uint8),m=r['m']))
    pickle.dump(o,open(A_+'trio.pkl','wb'));q=o[0]['im'].copy();q[~o[0]['m']]=(40,60,90);cv2.imwrite(HERE+'t/trio.png',q[...,::-1])
