"""steel tray over her blanket; a syringe that rolls; a gloved hand that stops it"""
import sys;sys.path.insert(0,'/home/claude/px/vid/luckyslice')
import w_bake as WB
from w_bake import *
HERE='/home/claude/px/vid/luckyslice/';T='q' in sys.argv;an=4 if T else 16
COR=hx('3a0610 640c1c 921a2a be2e3a dc4a4c ee6c62 f8907e fcb29c fed2c0 ffeae0 fff8f4');TEA=hx('04261e 083e30 0e5c46 187c5e 2a9c78 48b892 70d0ae 9ce4ca c6f2e2 e4faf2 f8fffc')
GLV=hx('1a0a34 2c1450 44246e 5e388e 7a50ac 966cc4 b08cd8 c8ace8 dccaf4 eee4fc fcf8ff');SLW=hx('2a3450 46506e 646e8c 828ca6 a0a8be bcc4d4 d4dae6 e6eaf2 f4f6fa ffffff ffffff');BLK2=hx('04201e 083430 0e4c46 16665c 228274 389c8a 58b4a0 82ccb8 aee0d0 d6f0e6 f4fcf8')
C1=dict(w=300,h=520,ext=6.6,cen=(.1,0,.35),yaw=0,pitch=58,aon=an,aol=.35,edge=.004)
def lx2(r,x0,x1,a0,a1):return grid(lambda u,v:(lp_(x0,x1,v),r*np.cos(lp_(a0,a1,u)),r*np.sin(lp_(a0,a1,u))),30,8)
def syr2(o,roll=0.):
    syr('a',o,0);X,r=o,roll
    reg('alb',MV(lx2(.180,-.86,.16,r-1.9,r+1.9),o));reg('abar',MV(cat(lx2(.184,-.86,-.66,r-1.9,r+1.9),*[lx2(.184,-.52+.09*i,-.52+.09*i+(.05 if i%2 else .03),r-.5,r+1.1) for i in range(7)]),o))
def SYR(p):return [('afl','.',p,'cartilage'),('agl','.',CLR,'cartilage'),('apl','.',P_l['sheet'],'cartilage'),('acp','.',P_l['yel'],'cartilage'),('alb','.',P_l['sheet'][4:],'x'),('abar','.',p,'x'),('atk','.',P_l['black'],'x')]
if __name__=='__main__':
    o={};Z0=-.35
    reg('pan',cat(rbox(-2.35,2.45,-.30,-.20,-2.3,.62,.05,3),*[rbox(a,b,-.30,.06,c,e,.05,3) for a,b,c,e in((-2.42,-2.30,-2.35,.64),(2.40,2.52,-2.35,.64),(-2.42,2.52,-2.40,-2.27))],rbox(-2.42,2.52,-.30,-.14,.58,.68,.04,3)))
    reg('clo',grid(lambda u,v:(lambda x,z:(x,-1.5+.10*np.sin(x*1.6+z*1.1)+.06*np.sin(x*3.4-z*2.3)+.03*np.sin(x*7+z*2),z))(lp_(-6.5,6.5,u),lp_(-8.5,8.5,v)),110,150))
    d=sprite([('pan','.',P_l['steel'],'cartilage'),('clo','.',BLK2,'bone')],**C1);o['bg']=light2(d,(.84,.84,.96),(-.5,.4,-.3,2.6))
    o['roll']=[]
    for k in range(2 if T else 10):
        syr2((0,0,0),k*2*np.pi/(2 if T else 10));d=sprite(SYR(COR),**C1);o['roll'].append((light2(d,(.98,.95,.98)),d['m']))
    syr2((0,0,0),1.2);d=sprite(SYR(TEA),**C1);o['good']=(light2(d,(.98,.96,.98)),d['m'])
    P=cat;C2=dict(C1,pitch=0,roll=0,yaw=0,ext=5.2,cen=(-.1,0,0));
    G={2:(34,50,34),3:(36,52,36),4:(38,54,36),5:(40,54,36),1:(20,26,22)};S0={2:2,3:0,4:-2,5:-4,1:-16};O={2:(6,18,12),3:(8,20,12),4:(10,22,12),5:(12,24,14),1:(-2,8,8)};So={2:8,3:2,4:-5,5:-12,1:8};TT_=rot(0,180,0)
    def go(k,L,z,rx=20):
        C={f:tuple(np.array(O[f])*(1-k)+np.array(G[f])*k) for f in G};S={f:So[f]*(1-k)+S0[f]*k for f in G};M=TT_@rot(rx,0,0)@B;g,J=mk(G,S0,M,(0,0,0));q=lambda j:np.mean([J[f][j] for f in(2,3,4,5)],0);c=(q(0)+q(2))/2;c=c+(c-q(1))*.45;off=np.array([.30,0,z])-c
        h,J=mk(C,S,M,off+np.array([0,.45*(1-k),.18*(1-k)]));reg('gh',h);w=off+np.array([0,.45*(1-k),.18*(1-k)]);d_=M@np.array([0,-1,0]);reg('cu',cyl(w+d_*.75,w+d_*.95,.40,40));reg('sl',sleeve(w+d_*.92,d_,.46,.72,9))
        d=sprite([('gh','.',GLV,'skin'),('cu','.',GLV,'x'),('sl','.',SLW,'bone')]+L,**C1);return light2(d,(.97,.95,1.0)),d['m']
    syr2((0,0,0),1.2);o['open']=[go(k,[],0) for k in((0,) if T else (0,.5))];o['hold']=go(1,SYR(COR),0);o['holdg']=go(1,SYR(TEA),0)
    o['ppu']=520/6.6
    if not T:pickle.dump(o,open(HERE+'a/tray.pkl','wb'))
    f=lambda q:np.where(q[1][...,None],q[0],o['bg']);cv2.imwrite(HERE+'t/tr.png',np.hstack([f(o['roll'][0]),f(o['roll'][1]),f(o['good']),f(o['open'][0]),f(o['hold'])])[...,::-1])
