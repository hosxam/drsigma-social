"""stick thermometer, warmer lamp, bottle clamp; hands borrowed (read only) from other films"""
import sys;sys.path.insert(0,'/home/claude/px/vid/coldbaby')
from r3 import *
WHT=hx('4a4668 7a76a0 a8a6c8 cfcfe4 eceef8 ffffff ffffff');COR=hx('4a0e1c 7c1c2c b43a40 e06050 f88c70 fcbca0 ffe6d8');LCD=hx('6a8a62 86a878 a2c48e b6d6a0');DK=hx('141428 24243e 383858 565678 8080a0');GLO=hx('8a2408 c8480c f47a1c ffae3c ffda7c fff4c0 ffffff');STL=hx('2a3048 4c5674 76809e a4aec6 ced6e4 f0f4fa ffffff')
def therm(sc=46,w=270,h=90):
    s=S();s.at(rotm(12,0,0));s.box((.55,0,0),(1.55,.44,.20),.18,1,0);s.cone((-.95,0,0),(-1.9,0,0),.26,.13,1,0,.25);s.cone((-1.9,0,0),(-2.5,0,0),.11,.09,4,1,.02);s.ell((-2.5,0,0),(.12,.10,.10),4,1)
    s.box((.30,.02,.22),(.80,.30,.06),.05,3,3);s.box((.30,.02,.27),(.70,.22,.05),.03,5,4);s.ell((1.55,0,.20),(.20,.20,.10),2,5);o=s.render(w,h,-.15,0,sc,4,.4)
    return rgba(*shade(o,{1:(WHT,.3,1.05),2:(COR,.4,1.05),3:(COR,.2,1.),4:(STL,.6,1.1),5:(LCD,.05,1.25)},dz=.6,edge=.10,ol=(20,14,38)))
def lamp(on,w=300,h=110):
    s=S();s.at(rotm(-18,0,0));s.box((0,.35,0),(2.3,.34,.55),.18,1,0);s.box((0,-.02,.05),(2.05,.10,.42),.05,2,1)
    for x in(-1.3,0,1.3):s.cone((x-.5,-.14,.18),(x+.5,-.14,.18),.12,.12,3,2)
    s.cone((0,.6,0),(0,2.0,0),.13,.13,4,3);o=s.render(w,h,0,.30,56,4,.4);return rgba(*shade(o,{1:(WHT,.3,1.05),2:(DK,.2,1.),3:(GLO if on else STL,.2,1.7 if on else .6),4:(STL,.5,1.)},dz=.6,edge=.12,ol=(20,14,38)))
O=dict(th=therm(),l0=lamp(0),l1=lamp(1));V='/home/claude/px/vid/'
d=pickle.load(open(V+'kettleclock/a/hand_t.pkl','rb'))['pinL'][0];O['pin']=rgba(d['im'].astype(np.uint8),d['m'].astype(bool))
d=pickle.load(open(V+'paperpouch/a/hands.pkl','rb'))['grab'];O['grab']=[rgba(q['im'].astype(np.uint8),q['m'].astype(bool)) for q in d]
# older child: same face, friendly round open mouth painted in
K=pickle.load(open(AD+'kid.pkl','rb'));o=[]
for i,q in enumerate(K):
    a=q['im'].astype(np.uint8).copy();
    if True:
        cy=[269,272,280,283,285][i];ry=[6,12,20,24,25][i];rx=[22,25,28,29,29][i];Y,X=np.mgrid[0:a.shape[0],0:a.shape[1]].astype(float);e=np.hypot((X-150)/(rx+8),(Y-cy-2)/(ry+10));k=e<1;v=np.clip(.62-.012*(X-150)-.010*(Y-cy),0,.99);P=hx('6a1c22 984038 c2645a de8878 f4b0a0');a[k]=P[np.clip(np.floor(v*5+(np.tile(B8+.5,(70,40))[:a.shape[0],:a.shape[1]]-.5)*.8),0,4).astype(int)][k]
        a[k&(e>.94)]=(120,50,44);r=np.hypot((X-150)/rx,(Y-cy)/ry);k=r<1;a[k]=(58,10,24);t=np.hypot((X-150)/(rx*.72),(Y-cy-ry*.72)/(ry*.62));a[k&(t<1)]=(206,84,92);a[k&(t<.7)&(Y<cy+ry*.62)]=(234,120,122);k2=k&(Y<cy-ry*.52+1.5*np.cos((X-150)/6));a[k2]=(246,242,234);a[k2&(((X-150)%9)<1)]=(200,190,196)
    o.append(rgba(a,q['m'].astype(bool)))
O['kid']=o;pickle.dump(O,open(AD+'prop.pkl','wb'))
show([O['th'],O['l0'],O['l1'],*o[1:4]],D+'t/prop.png',2,bg=(150,90,120))
