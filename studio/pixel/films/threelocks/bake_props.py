from geo import *
from film3 import ramp
from bake_door import BRS,IRON,EN,OL
Y,X=np.mgrid[0:H,0:W].astype(float);RD=hx('30040c 640c18 a01c28 d43a3c f4685c ffa08c ffd8c8 ffffff')
def key():
    s=S();s.at(rotm(8,-10,0));a=np.linspace(0,2*np.pi,22);s.chain([(-1.0+.34*math.cos(q),.34*math.sin(q),0) for q in a],[.10]*22,1,0,0);s.cone((-.62,0,0),(.86,0,0),.085,.075,1,0,.05)
    for x,l in((.44,.30),(.60,.20),(.76,.32)):s.box((x,-l/2-.03,0),(.055,l/2+.03,.05),.02,1,0,.02)
    s.ell((-.56,0,0),(.13,.15,.13),1,0,.04);s.box((-1.32,-.62,.05),(.26,.17,.04),.04,2,1,0,rot=(0,0,-14))
    o=s.render(170,110,-.12,-.14,58,4,.4);return rgba(*shade(o,{1:(BRS,.5,1.05),2:(EN[0],.3,.85)},dz=.7,edge=.09,ol=OL))
def phone(up):
    s=S();s.at(rotm(10,-18,0));s.box((0,-.3,0),(1.0,1.25,.22),.18,1,0,0);s.box((0,-.75,.22),(.62,.55,.05),.08,2,1,0)
    for i in range(3):
        for j in range(4):s.box((-.36+.36*i,-.40-.24*j,.30),(.12,.085,.05),.03,3,2,0)
    for x in(-.62,.62):s.box((x,.52,.26),(.22,.16,.12),.06,1,0,.05)
    R=rotm(0,0,-28*up)@rotm(10,-18,0);T=np.array([.10*up,1.05*up,.35*up]);s.at(R,T);s.chain([(-.80,.60,.62),(-.45,.78,.72),(.45,.78,.72),(.80,.60,.62)],[.20,.19,.19,.20],4,3,.10);s.ell((-.92,.50,.52),(.34,.24,.30),4,3,.12);s.ell((.92,.50,.52),(.34,.24,.30),4,3,.12)
    o=s.render(W,H,0,.35,74,5,.45);return rgba(*shade(o,{1:(RD,.3,.92),2:(IRON,.2,.7),3:(hx('6a7494 98a4c0 c6d0e2 e8eef8 ffffff'),.2,1.),4:(RD,.4,1.0)},dz=.7,edge=.10,ol=OL))
if __name__=='__main__':
    P=pickle.load(open('/home/claude/px/vid/coveredexit/a/props.pkl','rb'));Q=pickle.load(open('/home/claude/px/vid/coveredexit/a/hands.pkl','rb'));M=pickle.load(open('/home/claude/px/vid/slowdoor/a/misc.pkl','rb'));HN=pickle.load(open('/home/claude/px/vid/pph/assets_local/hands.pkl','rb'))
    g=lambda d:(d['im'],d['m']>0) if isinstance(d,dict) else (d[0],d[1]>0)
    b=M['belly'].astype(int);l=(b@np.array([.3,.59,.11]))/255;SH=hx('2a3458 4a5884 7484ac a2b2d0 c8d4e6 e6eef8 fafcff ffffff');be=ramp(np.clip(l*1.02-.02,0,.99),SH,.8);st=np.sin((X*.25+Y*.97)/9.)>.95;be[st]=(be[st]*np.array([.42,.55,.95])).astype(np.uint8)
    O=dict(key=key(),phone=[phone(u) for u in(0,.35,.7,1.)],baby=[g(x) for x in P['baby']],drip=g(P['drip']),thea=P['thea'],glove=[g(Q['soft']),g(Q['open'])],belly=be.astype(np.uint8),rub=(M['rub'][0],M['rub'][1]>0),fist=[g(x) for x in HN['fist']])
    pickle.dump(O,open(AD+'props.pkl','wb'));PP=pickle.load(open(AD+'people.pkl','rb'));a=PP['wall'].copy();f,m=PP['bed'][0][0];a[m]=f[m]
    show([a,O['key'],O['phone'][0],O['phone'][3],O['belly'],rgba(*O['fist'][8]),rgba(*O['drip'])],D+'tmp/r.png',k=1)
