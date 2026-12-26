"""lines of seventy-four years"""
import numpy as np
def seg(x,y,pts,w):
    d=np.full(x.shape,9.)
    for (a,b),(c,e) in zip(pts,pts[1:]):vx,vy=c-a,e-b;q=np.clip(((x-a)*vx+(y-b)*vy)/(vx*vx+vy*vy),0,1);d=np.minimum(d,np.hypot(x-a-vx*q,y-b-vy*q))
    return np.exp(-(d/w)**2)
def age(im,P,sk):
    """lines of seventy years, light grey brows"""
    im=im.astype(float);x,y,z=P[...,0].astype(float),P[...,1].astype(float),P[...,2];k=sk&(z>-.045);L=np.zeros(x.shape);cx=-.006
    for i,yy in enumerate((.802,.812,.822)):L=np.maximum(L,(.8-.12*i)*seg(x,y,[(cx-.036,yy-.003),(cx-.018,yy+.0015),(cx,yy-.001),(cx+.018,yy+.0015),(cx+.036,yy-.003)],.0010))
    for s in(-1,1):
        ex=cx+s*.0365;o=ex+s*.0195
        for a,b in((.010,.006),(.011,.000),(.009,-.006)):L=np.maximum(L,.85*seg(x,y,[(o,.763+b*.5),(o+s*a,.763+b*1.5)],.0009))
        L=np.maximum(L,.75*seg(x,y,[(ex-s*.013,.7535),(ex,.7488),(ex+s*.014,.7520)],.0010));L=np.maximum(L,.45*seg(x,y,[(ex-s*.008,.7465),(ex+s*.004,.7430),(ex+s*.016,.7455)],.0010))
        L=np.maximum(L,1.*seg(x,y,[(cx+s*.0185,.7265),(cx+s*.0285,.7135),(cx+s*.0330,.7020)],.0013));L=np.maximum(L,.6*seg(x,y,[(cx+s*.0275,.6930),(cx+s*.0300,.6840)],.0012));L=np.maximum(L,.5*seg(x,y,[(cx+s*.0045,.780),(cx+s*.0040,.787)],.0009))
        L=np.maximum(L,.35*seg(x,y,[(cx+s*.042,.735),(cx+s*.046,.718)],.0012))
    for q in(-.012,-.006,0,.006,.012):L=np.maximum(L,.35*seg(x,y,[(cx+q,.7095),(cx+q*.95,.7125)],.0007))
    im[k]=(im*(1-.46*L[...,None])+np.array([70,26,26])*.10*L[...,None])[k]
    bh=np.zeros(x.shape,bool)
    for c0 in((44,24,26),(82,48,42)):bh|=(np.abs(im-np.array(c0)).sum(-1)<14)
    bh&=k&(y>.771);im[bh]=np.where((((x*2600).astype(int)+(y*1700).astype(int))%3==0)[...,None],np.array([206,198,190]),np.array([142,130,126]))[bh];return np.clip(im,0,255).astype(np.uint8)
