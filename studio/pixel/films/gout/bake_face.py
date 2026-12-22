import sys;sys.path.insert(0,'/home/claude/px/vid/heatstroke')
import body as B
from body import *
D_='/home/claude/px/vid/gout/'
S2=(P_['skin'].astype(float)*.62+P_['skindark']*.38).astype(np.uint8);GREY=hx('1a1a20 2a2a32 3c3c46 50505c 666674 7e7e8c 9898a6 b0b0bc c8c8d2 dedee6 f4f4f8')
HR=hx('08080c 101016 1a1a22 24242e 30303a 3c3c48 4a4a56 5a5a66 6c6c78 84848e a4a4ac');BR=hx('141014 1a1418 20181c 281e22 302428 382a2e 403034 48363a 503c40 5c484c 6c585c')
PJ=hx('141a30 1e2846 2a385e 384a78 485e92 5c74aa 748cbe 90a6d0 b0c2e0 d0dcf0 f4f8ff')
def man(sk,hr,sh,yaw,h,ext,cy,w):
    L=[('h_skinc','.',sk,'skin'),('h_hair','.',hr,'skin'),('h_brow','.',BR,'x'),('h_shirt','.',sh,'bone')];P=dict(neck=(8,0,4),shL=(0,0,-8),shR=(0,0,8));d=face(sprite(L,w,h,ext=ext,cen=(0,cy,0),yaw=yaw,pitch=4,aon=20,aol=.05,deform=poser(P)),P)
    X=d['P'];n=np.array(d['names']+['']);k=(n[d['pid']]=='h_skinc')&(X[...,1]<.765)&(X[...,1]>.685)&(X[...,2]>.02)&~((np.abs(X[...,0])<.026)&(np.abs(X[...,1]-.735)<.013));r=np.random.default_rng(2).random(k.shape)<.30;d['im'][k&r]=(d['im'][k&r]*.62).astype(np.uint8);return d
d=man(S2,HR,PJ,-16,420,.44,.745,270)
F=(P_['skin'].astype(float)*.95).astype(np.uint8);K=P_['skindark'];G2=hx('2a2a32 3a3a44 4a4a54 5a5a66 6a6a76 7c7c88 8e8e98 a0a0aa b2b2bc c6c6ce dcdce2')
T=hx('102a26 183c36 225048 2e665c 3c7c70 509486 6cac9e 8cc4b8 b0dad0 d4eee8 ffffff');M_=hx('2a1014 42181e 5c222a 762e36 903c44 a84e54 c0686a d48886 e6aca8 f4d2ce ffffff')
S3=[man(a,b,c,y,196,.40,.755,170) for a,b,c,y in((F,G2,T,-14),(S2,HR,PJ,-16),(K,HR,M_,-10))]
pickle.dump(((d['im'],d['m']),[(q['im'],q['m']) for q in S3]),open(D_+'man.pkl','wb'));show([d]+S3,D_+'p.png',k=1)
