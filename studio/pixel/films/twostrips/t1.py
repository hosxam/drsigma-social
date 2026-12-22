from cast import *
P=dict(SITP);o=[]
Pb=dict(P,neck=(12,0,0));tg=poser(Pb)(np.array([SP(.075),SP(.075)]),'h_syb')[0]+np.array((-.025,-.07,.02));B=hand_target(Pb,'R',tg);print(B)
o.append(shot(1,B,extra=SYR,brow=.5,open=.5,cm=CB)['im'])
setbed(3)
FL_=dict(rroot=(-90,0,0),waist=(2,0,0),neck=(6,0,0),hipL=(-2,0,-3),hipR=(-2,0,3),shL=(4,0,-14),shR=(4,0,14),elL=(-12,0,0),elR=(-12,0,0))
UP=dict(FL_,hipL=(-46,0,-3),hipR=(-46,0,3))
o.append(shot(1,FL_,cm=SC)['im'])
NP=dict(root=(-.52,.0,.62),rroot=(0,120,0),waist=(6,0,0),neck=(4,0,0))
f=poser(UP);v=SKN.vertices
for sd,s in(('R',1),('L',-1)):
    k=(np.abs(v[:,1]+.76)<.02)&(v[:,0]*(1 if sd=='L' else -1)>0);tt=f(v[k],'h_skinc').mean(0)+np.array([0,-.06,0]);print(tt)
    NP=hand_target(NP,'L' if sd=='R' else 'R',tt)
o.append(duo(UP,NP)['im'])
cv2.imwrite('/tmp/ts/t.png',np.concatenate(o[:4],1)[...,::-1])
