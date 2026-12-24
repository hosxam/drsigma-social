"""running staff, waist and legs: scrubs in four colours"""
import sys;sys.path.insert(0,'/home/claude/px/vid/coldbaby')
import body as B
from body import *
import pickle,time;t0=time.time()
B.O._C['c_top']=[('c_top',shell(lambda c:(isarm(c)&(c[:,1]>.12))|((~isarm(c))&(c[:,1]>-.13)&(c[:,1]<.625)),.030,45))]
B.O._C['c_hand']=[('c_hand',shell(lambda c:isarm(c)&(c[:,1]<.14),0.))]
B.O._C['c_shoe']=[('c_shoe',shell(lambda c:c[:,1]<-.80,.016,14))]
B.O._C['c_sole']=[('c_sole',shell(lambda c:c[:,1]<-.893,.021,6))]
SC=[hx('04181c 0a2c34 12464e 1c646a 2c8688 46a6a4 72c4be a4deD6 d0f2ec f0fcfa ffffff'.lower()),hx('140a26 24123e 381e5c 502e7c 6c449c 8a60b8 a884d0 c6ace4 e0d2f2 f6eefc ffffff'),hx('081030 10204c 1a3470 284c98 3c68bc 5c88d6 86aae8 b0c8f4 d6e4fc f4f8ff ffffff'),hx('300818 500e26 781a3a a02c52 c4466c de6a8a f092aa fabcca fedce4 fff2f6 ffffff')]
SH=[hx('3a3a4c 5a5c70 80849a a4a8ba c4c8d4 dee0e8 f0f2f6 ffffff ffffff ffffff ffffff'),hx('4a2604 784408 a8660a d0880c eca818 fac22c ffd64a ffe678 fff2aa fffad8 ffffff')]
def pose(p):
    P={}
    for sd,q in(('L',p%1),('R',(p+.5)%1)):
        f=8+36*math.cos(2*math.pi*q);k=14+80*math.exp(-((q-.70)/.15)**2);P['hip'+sd]=(-f,0,0);P['kn'+sd]=(k,0,0);P['an'+sd]=(-18*math.exp(-((q-.95)/.1)**2)+25*math.exp(-((q-.5)/.12)**2),0,0);a=30*math.cos(2*math.pi*q);P['sh'+sd]=(a,0,8 if sd=='R' else -8);P['el'+sd]=(-80,0,0)
    P['rroot']=(8,0,0);P['root']=(0,.03*abs(math.sin(2*math.pi*p)),0);return P
def spr_(P,c,yaw=78):
    L=[('c_hand','.',B.SK,'skin'),('h_trou','.',SC[c],'bone'),('c_top','.',SC[c],'bone'),('c_shoe','.',SH[c%2],'bone')]
    d=sprite(L,cen=(0,-.32,0),ext=1.45,yaw=yaw,pitch=3,w=420,h=480,aol=.1,aon=10,deform=poser(P));return dict(im=d['im'],m=d['m'])
import math
if 't' in sys.argv:show([spr_(pose(q),i) for i,q in enumerate((0,.25,.5,.75))],D+'t/legs.png' if 'D' in globals() else '/home/claude/px/vid/coldbaby/t/legs.png')
else:
    o={}
    for c in range(4):
        o[c]=[spr_(pose(i/10),c) for i in range(10)];ST=dict(shL=(-34,0,-10),shR=(-34,0,10),elL=(-50,0,0),elR=(-50,0,0),hipL=(-6,0,-4),hipR=(4,0,4),knL=(8,0,0));o['s%d'%c]=spr_(ST,c,[20,-24,30,-14][c]);print(c,time.time()-t0,flush=True)
    pickle.dump(o,open('/home/claude/px/vid/coldbaby/a/legs.pkl','wb'))
