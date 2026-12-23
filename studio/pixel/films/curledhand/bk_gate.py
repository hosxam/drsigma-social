"""a strip of nerve membrane with three gates, five states of opening; a drip bag and chamber"""
import sys;sys.path.insert(0,'/home/claude/px/vid/curledhand')
from r3 import *
W,H=300,520
HD=hx('0c2a30 144850 206c70 309088 50b4a0 80d2b8 b4ead0 e4fcec ffffff');TL=hx('3a2010 6a4018 9c6826 c89440 e8c06c f8e0a0 fff6d4');GT=hx('2c0626 540c40 84185a b42c6c d84c74 f07a80 fcaa98 ffd6c0 fff2e6');DR=hx('3a1404 6e2a08 a84a10 d87420 f4a03c fcc870 ffe6b0 fff8e4')
SC=40.;GX=(62,150,238);CY=270
def strip(op):
    s=S();s.at(rotm(20,0,0));r=np.random.default_rng(3);gx=[(x-150)/SC for x in GX]
    for zi in range(4):
        z=-1.35+zi*.9
        for i in range(27):
            x=-4.5+i*.345+(zi%2)*.17
            if min(abs(x-g) for g in gx)<.60 and abs(z)<.8:continue
            for sd in(1,-1):
                y=sd*(.80+.04*r.standard_normal());s.ell((x,y,z),(.175,.165,.175),1)
                if zi>=2 or sd>0:
                    for q in(-.055,.055):s.chain([(x+q,y-sd*.14,z),(x+q*1.5+.03*r.standard_normal(),y-sd*.42,z),(x+q+.04*r.standard_normal(),y-sd*.72,z)],[.036,.034,.030],2)
    for g in gx:
        for sd in(-1,1):
            x=g+sd*.45;s.chain([(x+sd*.04,1.30,.15),(x,.75,.2),(x-sd*.04,0,.2),(x,-.75,.2),(x+sd*.05,-1.22,.15)],[.27,.30,.27,.30,.25],3,3,.10)
            s.chain([(x+sd*.05,1.2,-.6),(x,.0,-.6),(x+sd*.05,-1.1,-.6)],[.28,.30,.27],3,3,.10);s.ell((x+sd*.10,1.42,.12),(.24,.17,.30),3,3,.12);s.ell((x+sd*.12,-1.30,.1),(.22,.15,.28),3,3,.12)
            # a leaf of the gate, hinged at the shoulder
            a=np.radians(4+op*82);h=np.array([x-sd*.02,1.50,.35]);d=np.array([-sd*np.cos(a),np.sin(a),0]);s.cone(h,h+d*.44,.135,.105,4,4 if sd>0 else 5,.02);s.ell(h,(.17,.17,.24),4,4 if sd>0 else 5,.05)
    o=s.render(W,220,0,0,SC,6,.45);n=noise(220,W,2,4);im,M=shade(o,{1:(HD,.45,1.),2:(TL,.15,.95),3:(GT,.40,1.02),4:(DR,.5,1.05)},dz=.8,edge=.10,ol=(20,6,26),tint=.035*n);return im,M
GL=hx('1c3450 2c5474 4a7c9c 76a8c0 a4ccd8 cce6ea ecf8f8 ffffff')
if __name__=='__main__':
    o=dict(st=[strip(k/5) for k in range(6)]);pickle.dump(o,open(AD+'gate.pkl','wb'));show([rgba(*q) for q in(o['st'][0],o['st'][2],o['st'][5])],D+'t/gate.png',k=2,cols=1)
