from handrig import *
import time
OUT='/home/claude/px/vid/curledhand/t/'
def pose(q):
    """q 0 relaxed open .. 1 spasm"""
    A={2:(6,10,6),3:(8,12,6),4:(10,14,7),5:(12,14,7),1:(-4,4,8)};Bq={2:(72,4,2),3:(76,4,2),4:(80,4,2),5:(84,5,2),1:(20,26,8)}
    s0=dict(SPR);s1={2:-4,3:0,4:3,5:7,1:0}
    return dict(flex=-8+63*q,curl={f:tuple(a*(1-q)+b*q for a,b in zip(A[f],Bq[f])) for f in A},spr={f:s0[f]*(1-q)+s1[f]*q for f in s0},op=(45*q,0))
if __name__=='__main__':
    I=[];t0=time.time()
    for R,c in((Rv(-n,lat),wr+u*.35+n*.6),(Rv(-n,lat*.8+n*.6),wr+u*.35+n*.6),(Rv(-n*.9,lat*.7+u*.55),wr+u*.35+n*.5),(Rv(u,-lat*.0+n),wr+u*.35)):
        for q in(0,1.):I.append(view(shot(R,c,5.0,240,340,6,sub=1,**pose(q))));print(time.time()-t0)
    cv2.imwrite(OUT+'h.png',cv2.resize(np.concatenate([np.concatenate(I[::2],1),np.concatenate(I[1::2],1)],0),None,fx=1.5,fy=1.5,interpolation=0)[...,::-1])
