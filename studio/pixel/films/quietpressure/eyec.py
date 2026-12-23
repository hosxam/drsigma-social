from anat import *
X,Y=X_,Y_
BB=lambda h,w:np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]
def _fund():
    im=np.zeros((H,W,3),np.uint8);n=noise(H,W,2,3);nb=noise(H,W,22,6);cx,cy=150,240;R=np.hypot(X-cx,Y-cy)
    v=.56+.05*nb+.03*n-.0010*R;im[:]=ramp(np.clip(v,0,.99),hx('6a1408 a02c10 d0501c ee7c30 fcac58 ffd890'),.9)
    mx,my=112,248;d=np.hypot(X-mx,Y-my);k=BB(H,W)<.75*np.exp(-(d/24)**2);im[k]=(im[k]*.62).astype(np.uint8);im[d<2]=(255,214,140)
    dx,dy=206,236;P=[]
    for s in(-1,1):
        Z=bez([(dx,dy),(dx-6,dy+s*46),(dx-70,dy+s*104),(dx-150,dy+s*88),(dx-190,dy+s*40)],30);N_=bez([(dx,dy),(dx+12,dy+s*40),(dx+42,dy+s*80),(dx+80,dy+s*120)],20)
        br=lambda Q,i,*q:bez([Q[i]]+[Q[i]+np.array([a,s*b]) for a,b in q],16)
        P+=[(Z,3.4),(N_,2.6),(br(Z,7,(-2,30),(4,70),(-14,110)),1.9),(br(Z,14,(-16,20),(-30,50),(-60,80)),1.8),(br(Z,11,(-14,-4),(-26,-14),(-36,-36)),1.3),(br(Z,18,(-12,-8),(-22,-24),(-20,-44)),1.2),(br(Z,3,(-14,2),(-30,-2),(-46,4)),1.0),(br(N_,9,(2,26),(16,50),(20,90)),1.4)]
    for i,(Q,r) in enumerate(P):
        for off,c1,c2,w in((5,(84,8,22),(120,18,34),1.25),(0,(176,24,20),(255,150,100),.9)):
            q=Q+np.array([off,off*.4]);d,u=polyd(X,Y,q);rr=r*w*(1-.55*u);im[d<rr]=c1;im[(d<rr*.35)&(u<.85)]=c2
    d=np.hypot((X-dx)/19.,(Y-dy)/22.);k=d<1;im2=ramp(np.clip(.60+.26*np.exp(-(d/.42)**2)+.04*n,0,.99),hx('d88030 f4b050 fcd888 fff4c8 ffffff'),.8);kk=k&~((im[...,0]<200)&(d>.45)&(im[...,1]<60));im[kk]=im2[kk];im[np.abs(d-1)<.05]=(190,84,36)
    return im
FUND=_fund();VSM=(FUND[...,0]<200)&(FUND[...,1]<60)&(FUND[...,2]>16);FA_=np.hypot(X-150,Y-240)
def fundus(t,op):
    """seen through the doctor's scope; op 0..1 opening"""
    im=FUND.copy();sx,sy=150+30*math.sin(t*1.9),240+22*math.cos(t*1.4);g=np.hypot(X-sx,Y-sy);k=(BB(H,W)<.55*np.exp(-(g/70)**2));im[k]=np.minimum(255,im[k].astype(int)+[26,30,30]).astype(np.uint8);k=(g>84)&(BB(H,W)<.45);im[k]=(im[k]*.66).astype(np.uint8)
    p=(t*1.25)%1;d=np.hypot(X-206,Y-236);k=(np.abs(d-22-p*120)<7)&VSM;im[k]=(236,50,44)
    R=112*op;o=FA_>R;im[o]=(8,7,12);k=(FA_>R)&(FA_<R+11);im[k]=ramp(np.clip(.5-.3*np.cos(np.arctan2(Y-240,X-150)-.9)+.0*X,0,.99),hx('14161e 303644 5c6678 98a4b4 dce4ea'),.7)[k];im[(np.abs(FA_-R)<1.2)|(np.abs(FA_-R-11)<1.2)]=(4,4,8);return im
