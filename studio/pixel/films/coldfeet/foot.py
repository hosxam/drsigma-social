from cot import *
RF=rot(-66,24)
def fpose(toe=4,rx=0.):
    P=bedpose(0);P.update(ftR=(wd(.10,.98,.10+rx),wd(-.98,.12,.1)),toeR=toe,llR=wd(.98,-.10,.05),ulR=wd(.98,.10,.12));return P
def fshot(hand=None,toe=4,scale=165,aon=12,off=(0,0,0),rx=0.,dc=(0,0,0)):
    S,I=build(fpose(toe,rx),M=ML,T=TB_,foot_n=3,parts='foot',legs='R');cot(S,toy=False,rails=False,pillow=False);S.F=[f for f in S.F];b=I['X'](I['J']('toe2-1.R'));h=I['X'](I['J']('foot.R'));_,I0=None,None
    c=FC+np.array(dc)
    if hand:hand(S,np.array(FB_)+np.array(off))
    return shot(S,scale,c,300,520,R=RF,aon=aon)
_V,_I=pose(fpose());_X=lambda q:q@ML.T+np.array(TB_)
FB_=_X(_I['J']('toe2-1.R'));FH_=_X(_I['J']('foot.R'));FC=(FB_+FH_)/2+np.array([0,-.10,0])
# camera axes in world: right, up, toward viewer
CR,CU,CZ=RF[0],RF[1],RF[2]
cw=lambda r,u,z:nrm(CR*r+CU*u+CZ*z)
co=lambda r,u,z:CR*r+CU*u+CZ*z
def press(S,b):ahand(S,'R',b+co(.02,-.18,.10),'finger2-3.R',cw(-.62,.45,-.62),cw(.35,.75,.45),cw(-.62,.60,-.35)*1.,curl=[28,8,62,72,76])
def touch(S,b):ahand(S,'R',b+co(-.05,-.05,.20),'finger3-3.R',cw(-.72,.62,-.12),cw(.05,.12,1),cw(-.70,.62,-.15),curl=[8,5,6,9,12])
def cup(S,b):ahand(S,'R',b+co(-.62,-1.42,.02),'finger3-3.R',cw(-.97,-.02,.05),cw(-.05,-.95,.35),cw(-.85,.45,-.2),curl=[10,14,16,18,20])
if __name__=='__main__':
    import time;t=time.time();o=[]
    for f in(None,press,touch,cup):
        d,q=fshot(f,aon=8);o.append(tintT(d,.4 if f!=cup else 0));print(time.time()-t)
    cv2.imwrite('a/t4.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=1.6,fy=1.6,interpolation=0))
