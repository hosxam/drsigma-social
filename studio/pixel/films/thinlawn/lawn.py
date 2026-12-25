"""the lining as a lawn: blades in rows on a cut slab; the roots sit in the deep layer of the slab. All drawn live."""
from kit import *
import kit
TQ=np.tile(B8+.5,(90,80))[:H,:W]
GY=316                       # front edge of the slab
R9=9
GP=[hx('3e0c34 5e1644 84265a'),hx('6a1a4a 8e2c60 b84a78'),hx('8e2656 bc4270 e2688c'),hx('b03262 e05c84 fa94a4'),hx('c83e6c f0708e ffb4b8')]
rr=np.random.default_rng(11);ROW=[]
for i in range(R9):
    k=i/(R9-1);y=196+(GY-6-196)*k**1.35;s=.34+.78*k;n=int(lp(44,30,k));B=[]
    for j in range(n):B.append(((j+.5)/n*(W+40)-20+rr.uniform(-3,3),y+rr.uniform(-3,3)*s,s*rr.uniform(.78,1.16),rr.uniform(0,6.28),rr.uniform(-1,1),rr.uniform(0,1),rr.uniform(0,1)))
    ROW.append((k,s,B))
def sky_():
    """the hollow of the womb: dark plum, far wall with its own short pile, soft light from the upper left"""
    v=.20+.09*noise(H,W,24,3)+.05*noise(H,W,6,4)+.30*np.exp(-(((X_-96)/110)**2+((Y_-110)/90)**2));im=ramp(np.clip(v,0,.99),hx('16041e 28092e 3e1040 5a1c54 7c2c66 a04476'),.9)
    r=np.random.default_rng(4)          # roof fringe
    for b,(y0,c) in enumerate(((58,('2c0a30','4a164a')),(34,('4a1444','702656')),(8,('6e2050','a03e6c')))):
        for x in range(-6,W+8,7-b):
            yb=y0+26*((x-150)/150)**2+r.uniform(-3,3);L=r.uniform(10,20)*(1+.25*b);a,c2=[tuple(int(q) for q in hx(z)[0]) for z in c];xx=x+r.uniform(-3,3);cv2.ellipse(im,(int(xx),int(yb)),(5+b,int(L)),0,0,180,(22,4,26),-1);cv2.ellipse(im,(int(xx),int(yb)),(4+b,int(L)-1),0,0,180,a,-1);cv2.line(im,(int(xx)-2,int(yb)),(int(xx)-2,int(yb+L*.6)),c2,1)
            cv2.rectangle(im,(int(xx)-6,0),(int(xx)+6,int(yb)),a if b==2 else (22,4,26),-1) if b==2 else None
    return im
SKY=sky_()
def slab(glow):
    im=np.zeros((H,W,3),np.uint8);n1,n2=noise(H,W,1.3,7),noise(H,W,9,8);yy=Y_-GY
    v=.50+.06*n1+.07*n2-.0016*yy;im=ramp(np.clip(v,0,.99),hx('4c0c30 7a1c42 a83258 cc5470 e67e8a f8a8a4'),.9)
    mus=yy>70+3*np.sin(X_*.09)+3*n2;v=.40+.13*np.sin(yy*.42+2.2*np.sin(X_*.022)+1.3*n2)+.05*np.sin(X_*.3+yy*.12)+.04*n1;q=ramp(np.clip(v,0,.99),hx('320a1c 561428 7e2434 a63c42 c65c54 de806c'),.9);im[mus]=q[mus];e=mus&(yy<73+3*np.sin(X_*.09)+3*n2);im[e]=(48,8,28)
    r=np.random.default_rng(5)
    for x in range(12,W,46):         # coiled small arteries climbing from the muscle
        P=np.array([(x+22+4*math.sin(u*9+x),GY+150-u*142) for u in np.linspace(0,1,50)]);P=[np.round(P).astype(np.int32)];cv2.polylines(im,P,False,(58,6,24),7);cv2.polylines(im,P,False,(196,34,48),4);P2=[P[0]-[1,0]];cv2.polylines(im,P2,False,(250,120,104),1)
    for x in range(4,W+10,19):         # roots: the blind lower ends of the glands
        L=r.uniform(38,58);ph=r.uniform(0,6);P=np.array([(x+(1+3.4*u)*math.sin(u*7+ph),GY-4+u*L) for u in np.linspace(0,1,26)]);Q=[np.round(P).astype(np.int32)];c0=(70,10,40);a=np.array([226,96,124]);b=np.array([255,206,84]);c=tuple(int(z) for z in a*(1-glow)+b*glow);h_=tuple(int(z) for z in np.array([255,190,190])*(1-glow)+np.array([255,250,206])*glow)
        if glow>.2:cv2.polylines(im,Q,False,tuple(int(z) for z in np.array([190,70,40])*glow+np.array([150,40,70])*(1-glow)),13)
        cv2.polylines(im,Q,False,c0,9);e=tuple(Q[0][-1]);cv2.circle(im,(int(e[0]),int(e[1])),6,c0,-1);cv2.polylines(im,Q,False,c,6);cv2.circle(im,(int(e[0]),int(e[1])),4,c,-1);cv2.polylines(im,[Q[0]-[1,0]],False,h_,1);cv2.line(im,(int(e[0]),int(e[1])),(int(e[0]),int(e[1])-3),(120,20,50),1)
    return im
SLAB=[slab(k) for k in np.linspace(0,1,7)]
def blade(im,x,y,L,s,lean,pal,tip=None):
    """a plump soft blade; L length in px"""
    w=max(1.6,4.3*s)
    if L<3:L=3
    tx=x+lean*L;mx=x+lean*L*.30;P=[(x-w*.72,y),(mx-w*1.0,y-L*.5),(tx-w*.72,y-L*.86),(tx,y-L),(tx+w*.72,y-L*.86),(mx+w*1.0,y-L*.5),(x+w*.72,y)];Q=np.array(P)
    q=np.round(Q*16).astype(np.int32);a,b,c=[tuple(int(z) for z in p) for p in pal]
    cv2.fillPoly(im,[q],b,shift=4);cv2.fillPoly(im,[np.round(np.array([P[3],P[4],P[5],P[6],(x+w*.1,y),(mx+w*.25,y-L*.5),(tx+w*.1,y-L*.86)])*16).astype(np.int32)],a,shift=4);cv2.polylines(im,[q[1:6]],False,(38,5,34),1,shift=4)
    if s>.5:cv2.line(im,(int(mx-w*.45),int(y-L*.38)),(int(tx-w*.30),int(y-L*.84)),c,1 if s<.85 else 2)
    else:im[max(0,int(y-L*.8)):max(1,int(y-L*.5)),int(np.clip(mx-1,0,W-1))]=c
def meadow(t,h,cutx=None,stub=.12,glow=0.,wind=1.,mid=None,shed=None,film=0.,gloss=0.):
    """h height 0..1.2 ; cutx = everything left of x is raked down to stub ; mid=(row index, fn(im)) draws something standing in the lawn; shed 0..1 blades let go one by one"""
    im=SKY.copy();g=lerpslab(glow);yt=192
    # ground between the rows
    y=np.arange(H);im[yt:GY]=GRD[yt:GY];im[GY:]=g[GY:];bits=[]
    for i,(k,s,B) in enumerate(ROW):
        if mid is not None and mid[0]==i:mid[1](im)
        pal=GP[int(round(k*4))]
        for x,yb,z,ph,le,u,u2 in B:
            hh=h
            if cutx is not None and x<cutx+10*math.sin(ph):hh=stub if h>stub else h
            if shed is not None:
                q=cl((shed-u*.72)/.28)
                if q>0:
                    hh=lp(h,stub,min(1,q*5))
                    if q<1 and h>stub:bits.append((x+le*14*q+8*math.sin(q*6+ph),yb-66*z*h*(1-q)**1.0*.55-4,z,ph+q*5*le,q,pal))
            sw=.13*le+.10*wind*math.sin(t*1.9+x*.018+ph*.25+k*2);blade(im,x,yb,66*z*hh*(.92+.08*math.sin(ph*3)),s,sw,pal)
        if i==R9-1 or i%3==2:
            for bx,by,z,a,q,p in bits:
                L=30*z*(1-.55*q);dx,dy=math.sin(a)*L/2,math.cos(a)*L/2;A=(int(bx-dx),int(by+dy));C_=(int(bx+dx),int(by-dy));w=max(2,int(6*z*(1-.5*q)));cv2.line(im,A,C_,(38,5,34),w+2);cv2.line(im,A,C_,tuple(int(z_) for z_ in p[1]),w);cv2.line(im,(A[0]-1,A[1]),(C_[0]-1,C_[1]),tuple(int(z_) for z_ in p[2]),1)
            bits=[]
    if film>0:         # a thin red sheet running off the edge, small on purpose
        for j in range(int(26*film)):
            q=(t*.55+j*.381)%1;x=(j*47.3)%W;yy=lp(236,GY+2,q**.7) ;r=2 if j%3 else 3;cv2.circle(im,(int(x+4*math.sin(j)),int(yy)),r+1,(70,4,22),-1);cv2.circle(im,(int(x+4*math.sin(j)),int(yy)),r,(214,36,50),-1);im[max(0,int(yy)-1),int(np.clip(x+4*math.sin(j)-1,0,W-1))]=(255,170,160)
    return im
def lerpslab(g):return SLAB[int(round(cl(g)*6))]
_v=.32+.10*noise(H,W,7,12)+.05*noise(H,W,1.4,13)+.22*np.clip((Y_-192)/(GY-192),0,1);GRD=ramp(np.clip(_v,0,.99),hx('2c0828 4a1038 701e4c 9a3260 c04e74 dc6c86'),.9)
GRD[GY-3:GY]=(255,186,182);GRD[GY-1]=(70,10,40)
if __name__=='__main__':
    import time;L=[];t0=time.time()
    for a in(dict(h=.12),dict(h=.6),dict(h=1.1),dict(h=1.1,shed=.5,film=1),dict(h=1.05,cutx=160,glow=.5),dict(h=.12,glow=1.)):L.append(meadow(1.,**a))
    print((time.time()-t0)/6);cv2.imwrite('/home/claude/px/vid/thinlawn/t/lawn.png',np.concatenate(L,1)[...,::-1])
