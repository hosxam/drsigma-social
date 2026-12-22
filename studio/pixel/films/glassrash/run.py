"""the trolley, the runners"""
from sets_ import *
from sets_ import _spots
def limb(im,P,r0,r1,pal,line=(12,16,36),fold=0.,seed=1.):
    P=np.array(P,float);x0,y0=np.floor(P.min(0)-max(r0,r1)-3).astype(int);x1,y1=np.ceil(P.max(0)+max(r0,r1)+3).astype(int);x0,y0=max(0,x0),max(0,y0);x1,y1=min(W,x1),min(H,y1)
    if x1-x0<3 or y1-y0<3:return
    X,Y=X_[y0:y1,x0:x1],Y_[y0:y1,x0:x1];d,u=polyd(X,Y,P);R=r0+(r1-r0)*u;q=np.clip(d/R,0,1);h=np.sqrt(1-q*q)*R;gy,gx=np.gradient(np.where(d<R*.97,h,0));n=np.sqrt(gx*gx+gy*gy+.8);df=np.clip((gx*.5+gy*.62+.62)/n,0,1);v=.10+.72*df+fold*np.sin(u*24+X*.12+seed*3)*np.sin(u*9+seed)+.02*N1[y0:y1,x0:x1];z=im[y0:y1,x0:x1];e=(d>=R)&(d<R+1.5);z[e]=line;m=d<R;z[m]=ramp(np.clip(v,0,.99),pal,.7)[m]
SCR=[hx('06202a 0a3440 104c58 186874 268690 42a6a8 78cac2'),hx('1a1038 2a1c54 3e2c74 564096 7058b4 9480d0 c0b2ea')]
SHO=hx('3a4258 6a7288 9ca4b4 c8ced8 eceff2 ffffff');SKN=hx('5e2220 86392c aa553c c87350 de9068 eeac82 f8c69e')
def leg(im,hx_,hy,ph,pal,s=1.,dark=False):
    """running to the left. ph 0..1"""
    a=2*math.pi*ph;th=.12+.72*math.sin(a);kn=.18+.95*max(0,math.sin(a-1.75))**1.2+.25*max(0,math.sin(a+.4));T_=92*s;S=88*s
    k=(hx_-T_*math.sin(th),hy+T_*math.cos(th));b=th-kn;f=(k[0]-S*math.sin(b),k[1]+S*math.cos(b));p=pal if not dark else (pal*.55).astype(int).astype(float);l=(8,10,24)
    limb(im,[(hx_,hy),((hx_+k[0])/2-2,(hy+k[1])/2),k],19*s,14*s,p,l,.05,ph);limb(im,[k,((k[0]+f[0])/2+1,(k[1]+f[1])/2),f],14*s,10*s,p,l,.05,ph+1)
    fa=b*.9;c,sn=math.cos(fa),math.sin(fa);h_=(f[0]+5*c,f[1]+7);t_=(f[0]-20*c,f[1]+9-20*sn*-1*.6);limb(im,[h_,t_],7*s,5.5*s,SHO if not dark else (SHO*.6),l)
FLY=432
def _hall():
    v=.50+.02*N1-.10*(Y_/300);im=ramp(np.clip(v,0,.99),hx('16284a 22406a 34608c 4e84aa 78aac4 a8ccd8'),.8);k=(Y_>236)&(Y_<252);im[k]=(222,232,236);im[252:254]=(20,34,60);im[234:236]=(20,34,60);k=Y_>FLY-34;im[k]=ramp(np.clip(.70-.35*(Y_-FLY+34)/110+.03*N1,0,.99),hx('16224a 26386a 3c5690 5a7ab0 8aa4cc bccfe4'),.8)[k];im[FLY-36:FLY-33]=(14,22,46);return im
HAL=_hall()
def _tro():
    """trolley with the patient under a blanket, head on the left. returns rgb, mask"""
    im=np.zeros((H,W,3),np.uint8);im[:]=(1,2,3);I,d=ID_(im);ol=(14,18,38);T=262
    d.rectangle((14,T+14,310,T+26),fill=(176,190,206),outline=ol);d.line((15,T+16,310,T+16),fill=(246,250,252));d.rectangle((14,T-4,310,T+14),fill=(44,66,150),outline=ol);d.line((15,T-3,310,T-3),fill=(110,140,226));d.line((15,T+6,310,T+6),fill=(28,40,104))
    for a,b in(((58,T+26),(232,FLY-22)),((232,T+26),(58,FLY-22))):d.line((*a,*b),fill=ol,width=9);d.line((*a,*b),fill=(150,164,186),width=5);d.line((a[0]-1,a[1],b[0]-1,b[1]),fill=(232,240,246),width=1)
    d.rectangle((36,FLY-28,270,FLY-18),fill=(136,150,174),outline=ol);d.line((37,FLY-26,269,FLY-26),fill=(230,238,244));d.rounded_rectangle((18,T-34,104,T-2),12,fill=(214,224,238),outline=ol);d.line((26,T-32,96,T-32),fill=(255,255,255),width=2);im=np.array(I)
    a_,m=LI_,LM;ys,xs=np.nonzero(m);hx0=xs.min();dx,dy=34-hx0,0;hb=np.nonzero(m[:,hx0:hx0+60].any(1))[0].max();dy=T-10-hb;z=np.zeros((H,W,3),np.uint8);zm=np.zeros((H,W),bool)
    for y in range(m.shape[0]):
        Y=y+dy
        if 0<=Y<T+0:
            x_=np.nonzero(m[y])[0];X=x_+dx;g=(X<W)&(X>=0);z[Y,X[g]]=a_[y,x_[g]];zm[Y,X[g]]=True
    im[zm]=z[zm]
    # fever cheeks and the first spots on the neck
    bl=np.full(W,T-2.);xs=np.arange(W);top=np.interp(xs,[106,114,128,150,180,230,300],[T-4,T-44,T-80,T-98,T-102,T-100,T-98])+2*np.sin(xs/9.);k=(X_>106)&(Y_>top[None])&(Y_<T+20+3*np.sin(X_/8));f=.62-.34*np.clip((Y_-top[None])/120,0,1)+.12*np.sin(X_/10+Y_/26)*np.clip((Y_-top[None])/50,0,1)+.07*np.sin(X_/5.2-Y_/40+1)+.02*N1;im[k]=ramp(np.clip(f,0,.99),hx('3a2008 6e3c0c a8621a d88e30 f4b858 fcdc94 fff2cc'),.8)[k];e=(cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0)&~k;im[e]=ol;fo=k&(X_<124+4*np.sin(Y_/7));im[fo]=ramp(np.clip(f+.18,0,.99),hx('a8621a d88e30 f4b858 fcdc94 fff2cc ffffff'),.8)[fo]
    r=np.random.default_rng(3)
    for i in range(26):
        x,y=int(r.uniform(74,112)),int(r.uniform(T-48,T-8))
        if zm[y-2:y+3,x-2:x+3].all() and not k[y,x]:cv2.circle(im,(x,y),int(r.integers(1,3)),(96,14,48),-1)
    return im,(im!=(1,2,3)).any(-1)
TRO,TRM=_tro()
def wheel(im,x,y,t):
    cv2.circle(im,(x,y),15,(10,12,26),-1);cv2.circle(im,(x,y),13,(44,48,64),-1);cv2.circle(im,(x,y),8,(170,182,200),-1);a=-t*26
    for j in range(4):q=a+j*math.pi/2;cv2.line(im,(x,y),(int(x+8*math.cos(q)),int(y+8*math.sin(q))),(40,46,70),2)
    cv2.circle(im,(x,y),3,(240,246,250),-1);cv2.rectangle(im,(x-4,y-24),(x+4,y-12),(120,134,158),-1)
def medic(im,x,ph,pal,t,s=1.):
    by=5*abs(math.sin(2*math.pi*ph));hy=236-by;leg(im,x+5,hy,ph+.5,pal,s,True)
    limb(im,[(x,hy),(x-10,hy-76),(x-24,hy-160)],31,35,pal,(8,10,24),.05,ph)            # leaning torso
    leg(im,x,hy,ph,pal,s)
    sh=(x-26,hy-140);el=(x-38,hy-74);hd=(x-60,168);limb(im,[sh,el],15,12,pal,(8,10,24),.04,1);limb(im,[el,((el[0]+hd[0])/2,(el[1]+hd[1])/2+3),hd],9,7,SKN,(60,20,20));limb(im,[hd,(hd[0]-9,hd[1]+5)],8,7,GLOVE,(4,30,40))
def runner(t):
    im=HAL.copy();v=430
    for j in range(4):                    # doors and lamps rush past
        x=int((j*150+t*v)%600-170);I,d=ID_(im);d.rectangle((x,70,x+76,FLY-36),fill=(40,72,116),outline=(12,20,44));d.rectangle((x+6,78,x+70,FLY-36),fill=(66,108,150));d.rectangle((x+16,96,x+40,170),fill=(170,226,236),outline=(12,20,44));d.line((x+20,100,x+20,166),fill=(240,252,255),width=3);d.rectangle((x+60,236,x+66,262),fill=(230,236,240));im[:]=np.array(I)
    for j in range(5):x=int((j*110+t*v*1.0)%550-120);cv2.rectangle(im,(x,34),(x+60,42),(255,250,220),-1);cv2.rectangle(im,(x,42),(x+60,44),(150,190,214),-1)
    r=np.random.default_rng(1)
    for i in range(26):y=int(r.uniform(FLY-26,515));L=int(r.uniform(30,110));x=int((r.uniform(0,500)+t*v*(1+(y-FLY)/160))%500-110);cv2.line(im,(x,y),(x+L,y),(176,198,224) if i%2 else (40,58,100),1)
    q=t*2.35;medic(im,276,q%1,SCR[1],t);medic(im,194,(q+.37)%1,SCR[0],t)
    cv2.ellipse(im,(150,FLY+4),(140,9),0,0,360,(18,28,58),-1);jy=int(round(1.4*math.sin(t*34)));m=shift(TRM,0,jy) if jy else TRM;im[m]=np.roll(TRO,jy,0)[m]
    for x in(58,240):wheel(im,x,FLY-8+(1 if math.sin(t*41+x)>0 else 0),t)
    for i in range(12):                   # speed lines
        y=int(r.uniform(60,420));x=int((r.uniform(0,500)+t*1100)%560-140);L=int(r.uniform(40,120));z=im[y:y+1,max(0,x):max(0,x+L)];z[:]=np.clip(z*.5+128,0,255)
    return im
if __name__=='__main__':
    o=[view(im,150,262,1.12)[0] for im in(runner(.1),runner(.22),runner(.34),runner(.46),back(1,1),body(1.2,.9),tube(1,.5),fever(1.))]
    cv2.imwrite('/tmp/gr/run.png',cv2.resize(np.concatenate([np.concatenate(o[:4],1),np.concatenate(o[4:],1)])[...,::-1],None,fx=1.6,fy=1.6,interpolation=0))
