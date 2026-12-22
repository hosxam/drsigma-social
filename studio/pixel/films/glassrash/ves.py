"""inside the blood vessel, cut lengthways and standing upright. diplococci tear the lining"""
from arm import *
XL,XR=92,212                               # inner faces of the wall
CH_=40                                     # height of one lining cell
LIM=hx('1c3206 3c6410 6ca01c a4d434 d8f470 f8ffc8')
def _dip(sz=36):
    """two coffee beans, flat sides facing, with fine hairs. 24 angles"""
    o=[]
    for i in range(24):
        a=i/24*math.pi*2;Y,X=np.mgrid[0:sz,0:sz]-(sz-1)/2.;U=X*math.cos(a)+Y*math.sin(a);V=-X*math.sin(a)+Y*math.cos(a);im=np.zeros((sz,sz,4),np.uint8)
        for j in range(18):
            b=j/18*2*math.pi;x0,y0=8.8*math.cos(b),6.2*math.sin(b);L=5.4+1.6*math.sin(j*2.7);c,s=math.cos(a),math.sin(a);p=lambda u,v:(int(round(u*c-v*s+(sz-1)/2)),int(round(u*s+v*c+(sz-1)/2)));z=im.copy();cv2.line(z,p(x0,y0),p(x0+L*math.cos(b),y0+L*math.sin(b)*1.1+math.sin(j)),(170,214,96,255),1);im=z
        for sg in(-1,1):
            u=(U*sg-5.1)/4.9;v=V/7.0;d=np.hypot(u,v);den=((U*sg+1.6)/3.4)**2+(V/4.6)**2<1;m=(d<1)&~den;e=(np.hypot(u/1.28,v/1.2)<1)&~m&(U*sg>.4);im[e]=(16,30,6,255)
            nz=np.sqrt(np.clip(1-d*d,0,1));ux,uy=u*sg*math.cos(a)-v*math.sin(a),u*sg*math.sin(a)+v*math.cos(a);q=.30+.42*nz+.36*(-ux*.6-uy*.75)+.4*(np.hypot(ux+.38,uy+.42)<.24);c=ramp(np.clip(q,0,.99),LIM,.6);im[m,:3]=c[m];im[m,3]=255
        o.append(im)
    return o
DIP=_dip();DIPs=[cv2.resize(a,None,fx=.62,fy=.62,interpolation=0) for a in DIP]
def dip(im,x,y,a,s=0):M.spr(im,(DIPs if s else DIP)[int((a/(2*math.pi)*24)%24)],x,y)
def _cell(seed):
    """lining cell of the left wall, standing up. lumen to the right"""
    h,w=CH_+4,30;Y,X=np.mgrid[0:h,0:w].astype(float);v=(Y-h/2)/(CH_/2);d_=1-np.abs(v);bul=5.5*np.exp(-(v/.42)**2);xr=17+bul-6*np.clip(1-d_/.16,0,1)**2;xl=5+4*np.clip(1-d_/.14,0,1)**2;m=(X>xl)&(X<xr)&(d_>.03);im=np.zeros((h,w,4),np.uint8);o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;im[o]=(40,8,28,255)
    q=.40+.46*(X-xl)/(xr-xl)-.14*v+.05*noise(h,w,1.2,seed);c=ramp(np.clip(q,0,.99),hx('5c1838 902a4a c04862 e6786c f8a890 ffd8c0 fff2e2'),.7);im[m,:3]=c[m];n=((X-13)/4.4)**2+(v/.33)**2;im[n<1,:3]=(82,28,92);im[n<.62,:3]=(128,58,142);im[(n<.62)&(Y<h/2-1)&(X<14)]=(190,122,196,255);return im
CEL=[_cell(i) for i in range(4)];CER=[c[:,::-1] for c in CEL]
def _bg():
    im=np.zeros((H,W,3),np.uint8);v=.40+.12*N3+.06*N2;im[:]=ramp(np.clip(v,0,.99),hx('0c1430 14204a 1e3064 2c4680 42629a 6488b6'),.9);r=np.random.default_rng(6)
    for i in range(90):                     # collagen running up and down
        x0=r.choice([r.uniform(-20,XL-14),r.uniform(XR+14,W+20)]);y0=r.uniform(-40,H);q=[np.round(bez([(x0,y0),(x0+r.uniform(-14,14),y0+30),(x0+r.uniform(-14,14),y0+70),(x0+r.uniform(-18,18),y0+110)],12)).astype(np.int32)];cv2.polylines(im,q,False,(14,18,48),3);cv2.polylines(im,q,False,[(128,164,206),(94,130,184),(170,196,220)][i%3],1 if i%3 else 2)
    for x,y in((22,90),(36,300),(18,440),(276,160),(262,390),(284,300)):M.blob(im,x,y,7,18,hx('241650 3a2878 5a44a4 846cc8 b4a0e4'),(12,8,34),rot=r.uniform(-.3,.3))
    lu=(X_>XL)&(X_<XR);d=np.minimum(X_-XL,XR-X_)/72;im[lu]=ramp(np.clip(.16+.42*np.clip(d,0,1)**.7+.07*N3+.03*N2,0,.99),hx('1c040c 340812 520e1a 721824 92262e b03a38'),.9)[lu]
    for s,x in((-1,XL),(1,XR)):            # membrane + thin outer coat
        z=lambda a,b,s=s,x=x:(X_*s>=(x*s+a))&(X_*s<(x*s+b));k=z(17,21);im[k]=(222,190,150);k=z(19,21);im[k]=(150,110,96);k=z(21,23);im[k]=(20,10,34)
    return im
BGV=_bg()
_g=np.random.default_rng(4)
RC=[(_g.uniform(XL+15,XR-15),_g.uniform(0,H+30),int(_g.integers(8)),_g.uniform(62,86),_g.uniform(0,9),int(_g.random()<.4)) for i in range(74)]
BU=[(_g.uniform(XL+20,XR-20),_g.uniform(0,H+40),_g.uniform(40,66),_g.uniform(0,6.28),_g.uniform(-1,1)) for i in range(17)]
JT=[(-1,196),(1,262),(-1,342),(1,132),(1,410)]   # torn joints: side, y (multiple of cells handled below)
def _plt():
    o=[]
    for i in range(4):
        z=np.zeros((25,25,3),np.uint8);z[:]=(1,2,3)
        for j in range(7):a=j/7*6.283+i;cv2.line(z,(12,12),(int(12+9.5*math.cos(a)),int(12+9.5*math.sin(a))),(60,34,74),3)
        for j in range(7):a=j/7*6.283+i;cv2.line(z,(12,12),(int(12+9*math.cos(a)),int(12+9*math.sin(a))),(226,206,240),1)
        M.blob(z,12,12,5.6,5.2,hx('6a4c8a 9a7cb8 c8b0de ece0f6 ffffff'),(44,24,60),seed=i);a=(z!=(1,2,3)).any(-1);o.append(np.dstack([z,a*255]).astype(np.uint8))
    return o
PLT=_plt()
FI=[]
for i in range(34):
    a=_g.uniform(0,math.pi);x,y=_g.normal(0,24),_g.normal(0,24);L=_g.uniform(18,40);FI.append([(x-L*math.cos(a),y-L*math.sin(a)),(x+_g.normal(0,15),y+_g.normal(0,15)),(x+L*math.cos(a),y+L*math.sin(a))])
PL=[(_g.normal(0,20),_g.normal(0,19),i%4) for i in range(24)];PR_=[(_g.normal(0,22),_g.normal(0,22),int(_g.integers(8))) for i in range(13)]
def clot(im,x,y,k,t,sc=1.):
    """a plug of platelets, fibrin and stuck red cells grows"""
    if k<=0:return
    for a,b,q in PR_[:int(len(PR_)*k)]:M.spr(im,RB[0][q],cl(x+a*sc,XL+10,XR-10),y+b*sc)
    for i,q in enumerate(FI[:int(len(FI)*k)]):
        g=[np.array([(cl(x+u*sc*1.2,XL-2,XR+2),y+w*sc*1.2) for u,w in q],np.float32)];g=[np.round(bez(g[0],8)).astype(np.int32)];cv2.polylines(im,g,False,(70,34,24),3);cv2.polylines(im,g,False,(250,226,170) if i%3 else (255,248,220),1)
    for a,b,q in PL[:int(len(PL)*k)]:M.spr(im,PLT[q],cl(x+a*sc,XL+9,XR-9),y+b*sc)
def vessel(t,tear=0.,leak=0.,cl_=0.,bugs=1.,stick=0.):
    im=BGV.copy();slow=1-.72*cl_;ph=t
    g=tear*25
    joint={}
    for s,y in JT:joint[(s,round(y/CH_))]=1
    # blood already lying in the tissue
    if leak>0:
        for s,y0 in JT:
            j=round(y0/CH_);y=j*CH_
            for i in range(20):
                z=(i*.618+j*.37)%1;born=i/20*.8
                if leak<born:continue
                q=cl((leak-born)*2.6);x0=XL if s<0 else XR;d=lp(-10,18+66*z,q**.8);x=x0+s*d;yy=y+(math.sin(i*2.4+j)*(6+30*z))*max(0,q-.25)+1.2*math.sin(t*1.5+i);M.spr(im,RB[0][(i*3+int(q*5))%8],x,yy)
            k=(np.hypot((X_-(XL-26 if s<0 else XR+26))/46,(Y_-y)/40)<1)&(DM<.32*leak)&((X_<XL-14) if s<0 else (X_>XR+14));im[k]=np.clip(im[k]*.6+np.array([140,14,40])*.42,0,255).astype(np.uint8)
    # lining
    for s in(-1,1):
        cs=CEL if s<0 else CER;x=XL-13 if s<0 else XR+13
        for j in range(-1,14):
            y=j*CH_+CH_/2;a=joint.get((s,j),0);b=joint.get((s,j+1),0);f=1-(a+b)*g/CH_*.5;dy=(a-b)*g*.25;c=cs[j%4];jit=0
            if (a or b) and 0<tear<1:jit=1.2*math.sin(t*44+j)
            if f<.995:c=cv2.resize(c,(30,max(8,int((CH_+4)*f))),interpolation=0)
            M.spr(im,c,x+jit,y+dy)
        if g>2:                            # torn membrane + frayed ends
            for (ss_,j) in joint:
                if ss_!=s:continue
                y=j*CH_;x0=XL-22 if s<0 else XR+17;h=int(g*.42);a,b=int(cl(y-h,0,H-1)),int(cl(y+h,0,H-1));im[a:b,x0-1:x0+7]=np.where((DM[a:b,x0-1:x0+7]<.5)[...,None],(104,20,34),(140,34,40))
                for e in(-1,1):
                    for q in range(3):yy=int(y+e*h);cv2.line(im,(x0+q*2,yy),(x0+q*2-s*0+int(3*math.sin(t*5+q)),yy-e*int(3+q*1.5)),(236,206,170),1)
    off=ph*1.
    for x,y0,k,v,p,l in RC:
        y=H+15-((y0+t*v*slow*1.15)%(H+30));pw=1.4*math.sin(t*2+p)
        if cl_>.3:
            for cy,cs_ in CLO:
                if abs(y-cy)<30*cl_ and y<cy+30:y=cy+30*cl_+(y0%22)
        M.spr(im,RB[0][int(k+t*1.6+p)%8],x+pw,y)
    n=int(len(BU)*bugs)
    for i,(x,y0,v,a,w) in enumerate(BU[:n]):
        y=H+20-((y0+t*v*slow)%(H+40));
        if i<len(JT) and stick>0:
            s,yj=JT[i];yj=round(yj/CH_)*CH_;tx=XL+13 if s<0 else XR-13;q=ss(stick,i*.10,i*.10+.5);x=lp(x,tx+1.5*math.sin(t*30+i)*(tear<1),q);y=lp(y,yj+1.2*math.cos(t*27+i),q)
        else:x+=5*math.sin(t*1.3+a)
        dip(im,x,y,a+w*t*(1.2 if not(i<len(JT) and stick>.6) else .1),0)
    if stick>.4:                           # a second one beside each tear
        for i,(s,yj) in enumerate(JT):
            q=ss(stick,.4+i*.06,.9);yj=round(yj/CH_)*CH_;dip(im,(XL if s<0 else XR)-s*lp(70,24,q)+math.sin(t*29+i),yj+18*(1 if i%2 else -1)+math.cos(t*23),i*1.1+t*.2,0)
    if cl_>0:
        for i,(cy,s_) in enumerate(CLO):clot(im,150+(-22 if i%2 else 20),cy,cl(cl_*1.5-i*.22),t,s_);clot(im,150+(26 if i%2 else -26),cy+8,cl(cl_*1.5-.2-i*.22),t,s_*.9)
    return im
CLO=[(230,1.25),(400,1.05),(84,1.05)]
if __name__=='__main__':
    import time;o=[]
    for a in((0,0,0,1,0),(.6,.1,0,1,1),(1,.9,0,1,1),(1,1,.5,1,1),(1,1,1,1,1)):
        q=time.time();im=vessel(2.3,*a);print(time.time()-q);o.append(view(im,150,262,1.12)[0])
    cv2.imwrite('/tmp/gr/ves.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=1.6,fy=1.6,interpolation=0))
