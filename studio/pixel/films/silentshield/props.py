"""painted things: dusk city behind the windows, the road ahead, blood tube, chart, clock"""
from world import *
hx_=hx
def pano():
    w=900;h=520;Y,X=np.mgrid[0:h,0:w].astype(float);b=np.tile(B8+.5,(66,113))[:h,:w];f=lambda v,p:p[np.clip((np.clip(v,0,.99)*len(p)+(b-.5)*.95).astype(int),0,len(p)-1)]
    cl_=np.stack([np.interp(X[0]%w,np.arange(w),noise(1,w,30,3)[0])]*h);sky=f(.08+Y/210+.05*np.sin(Y/9+X*2*np.pi/w*3)*(Y<150),hx('1c1450 3a1e6c 6a2c7c a43e78 d8605e f48c4c fcb85c fee08c')).astype(np.uint8);r=np.random.default_rng(5);far=sky.copy()
    def sky_(im,n,hmin,hmax,base,pal,lit,wd):
        x=0
        while x<w:
            bw=int(r.integers(*wd));bh=int(r.integers(hmin,hmax));x1=min(w,x+bw);c=pal[int(r.integers(len(pal)))];im[base-bh:,x:x1]=c;im[base-bh:,x:x+1]=np.clip(c*1.4+16,0,255);im[base-bh,x:x1]=np.clip(c*1.6+20,0,255)
            if r.random()<.3:im[base-bh-14:base-bh,(x+x1)//2:(x+x1)//2+2]=c
            for yy in range(base-bh+5,base+60,6):
                for xx in range(x+3,x1-3,5):
                    if r.random()<lit:im[yy:yy+3,xx:xx+2]=(255,206,110) if r.random()<.7 else (150,220,255)
            x=x1+int(r.integers(0,5))
    sky_(far,0,20,86,170,hx('54306e 603674 4a2a66'),.16,(16,44));near=np.zeros((h,w,3),np.uint8)+0;nm=np.zeros((h,w),bool);t2=np.full((h,w,3),255,np.uint8)
    sky_(t2,0,6,48,200,hx('241640 2c1a4a 1e1238'),.30,(26,66));nm=(t2!=255).any(-1);return far,t2,nm
FAR,NEAR_,NEM=pano()
def city(t,sp=1.,y0=0):
    a=int(t*26*sp)%900;b=int(t*92*sp)%900;im=np.roll(FAR,-a,1)[:,:300].copy();n=np.roll(NEAR_,-b,1)[:,:300];m=np.roll(NEM,-b,1)[:,:300];im[m]=n[m]
    for j in range(2):          # lamp posts rush past
        x=int((330-(t*330*sp+j*260)%520))
        if -20<x<310:im[60:,max(0,x-2):max(0,x+3)]=(20,14,34);im[58:62,max(0,x-22):max(0,x+3)]=(20,14,34);cv2.circle(im,(x-20,64),13,(214,130,84),-1) if x>8 else 0;cv2.circle(im,(x-20,64),7,(255,240,180),-1) if x>8 else 0
    return np.roll(im,y0,0) if y0 else im
def sweep(im,t,k=1.,m=None):
    """lamps sweep through the car"""
    u=((t*330/520)%1)*760-160;d=np.abs((X_+.35*Y_)-(460-u*1.0));g=np.clip(1-d/62,0,1)*k;q=np.floor(g*4+BT*.95)/4;return np.clip(im+im*(q[...,None]*np.array([.42,.30,.10]))+q[...,None]*np.array([20,10,0]),0,255).astype(np.uint8)
def pov(t,k):
    """road ahead at dusk, the hospital comes nearer ; k 0..1"""
    hz=196;im=np.zeros((H,W,3),np.uint8);im[:]=FAR[:,300:600];im=np.roll(im,26,0).copy();im[:26]=im[26:27];v=.30+.10*n3+.05*n1+.0012*(Y_-hz);g=ramp(np.clip(v,0,.99),hx('140e24 1e1632 2a2042 3a2e54 4c3e66'),.9);im[hz:]=g[hz:]
    d=np.maximum(Y_-hz,.6);xc=150+18*math.sin(t*.8)*(1-np.clip(d/200,0,1));wz=d*1.15+3;u=(X_-xc)/wz;z=60/d;ground=Y_>hz;s=ground&(np.abs(u)>1.0);gr=ramp(np.clip(.4+.12*n3+.10*np.sin(z*9+t*18)*(d>12),0,.99),hx('241028 3a1a34 5a2c44 7e4650 a86a5c'),.9);im[s]=gr[s];e=ground&(np.abs(np.abs(u)-.96)<.028);im[e]=(250,220,170);l=ground&(np.abs(np.abs(u)-.30)<.018+.004*0)&(((z*2.2+t*3.2)%1)<.5);im[l]=(255,246,220)
    # the hospital
    sc=lp(.62,1.35,k);w,h=int(120*sc),int(74*sc);x0,y0=150-w//2,hz+3-h;bp=hx('1c2a4c 2a4068 3c5a86 5a7ea8');im[y0:hz+3,x0:x0+w]=ramp(np.clip(.62-.3*(X_-x0)/w+.05*n1,0,.99),bp,.8)[y0:hz+3,x0:x0+w];im[y0-1:y0+1,x0-2:x0+w+2]=(190,214,236);cv2.rectangle(im,(x0-1,y0-1),(x0+w,hz+3),(12,12,28),1)
    st=max(5,int(11*sc))
    for yy in range(y0+int(26*sc),hz-2,st):
        for i,xx in enumerate(range(x0+6,x0+w-6,st)):im[yy:yy+max(2,int(5*sc)),xx:xx+max(2,int(6*sc))]=(255,226,140) if (i*7+yy)%5 else (110,160,200)
    cy=y0+int(13*sc);rr=int(11*sc);cv2.rectangle(im,(150-rr-1,cy-rr-1),(150+rr+1,cy+rr+1),(12,12,28),-1);cv2.rectangle(im,(150-rr,cy-rr),(150+rr,cy+rr),(30,130,214),-1);b=max(2,int(3.4*sc));q=int(7*sc);im[cy-q:cy+q+1,150-q:150-q+b]=255;im[cy-q:cy+q+1,150+q-b+1:150+q+1]=255;im[cy-b//2:cy+b//2+1,150-q:150+q]=255
    gl=np.clip(1-np.hypot(X_-150,(Y_-cy)*1.1)/(70*sc),0,1)*.5;kk=BT<gl*.7;im[kk]=np.clip(im[kk]*.8+np.array([20,50,80]),0,255)
    for j in range(5):          # street lamps on both sides
        q=((t*.9+j/5)%1);dd=2+230*q**2.6;y=hz+dd;hh=dd*1.25+6
        for s_ in(-1,1):
            x=int(150+s_*(dd*1.42+8));cv2.line(im,(x,int(y)),(x,int(y-hh)),(16,10,28),max(1,int(dd/28)));cv2.line(im,(x,int(y-hh)),(int(x-s_*dd*.3),int(y-hh)),(16,10,28),max(1,int(dd/32)));cv2.circle(im,(int(x-s_*dd*.3),int(y-hh)),int(3+dd/16),(236,150,84),-1);cv2.circle(im,(int(x-s_*dd*.3),int(y-hh)),int(2+dd/26),(255,244,190),-1)
    # dashboard, pillar, wheel
    dy=402+10*np.sin((X_-60)/80);m=Y_>dy;im[m]=ramp(np.clip(.60-.006*(Y_-dy)+.05*n1,0,.99),hx('0c0a16 1a1628 2c263e 443a58 645678'),.85)[m];im[np.abs(Y_-dy)<1.3]=(10,6,16)
    r=np.hypot(X_-196,(Y_-486)*1.06);w_=np.abs(r-96);k_=w_<9;im[k_]=ramp(np.clip(.72-.05*w_*np.sign(r-96)-.002*(X_-120),0,.99),hx('0a0a12 1c1c28 363648 5c5c74 9090a8'),.8)[k_];im[np.abs(w_-9.5)<.9]=(8,6,14);k_=(np.abs(Y_-478)<9)&(r<90);im[k_]=(38,36,54)
    return im
# ---- blood tube
TBG=bgd('0a1026 121c3e 1e2e58 32487e',14,(120,210,120))
def tube(t,k):
    """k = filling 0..1"""
    im=TBG.copy();x,y0,y1,r=112,92,408,34;u=(X_-x)/r;ins=(np.abs(u)<1)&(Y_>y0)&((Y_<y1-r)|(np.hypot(X_-x,Y_-(y1-r))<r));o=(np.abs(X_-x)<r+4)&(Y_>y0)&((Y_<y1-r)|(np.hypot(X_-x,Y_-(y1-r))<r+4));sh=np.roll(np.roll(o,9,0),8,1)&~o;im[sh]=(im[sh]*.5).astype(np.uint8);im[o]=(10,14,30);sv=.62-.40*np.abs(u+.25)+.04*n1;im[ins]=ramp(np.clip(sv*.8+.1,0,.99),hx('24344e 3c5678 648cae a4c8dc e0f2f6'),.8)[ins]
    ly=lp(y1-8,196,k)+2*np.sin(X_/9+t*6);b=ins&(Y_>ly);im[b]=ramp(np.clip(.60-.44*np.abs(u+.22)-.05*n2*.4+.03*n1,0,.99),hx('2c040c 5a0a18 8e1424 c42434 e84a48 ff8a78'),.8)[b];e=ins&(np.abs(Y_-ly-2.5)<2.6);im[e]=(244,112,100)
    if 0<k<1:s=(np.abs(X_-x+4+1.5*np.sin(Y_/9+t*20))<2.6)&(Y_>y0)&(Y_<ly);im[s]=(206,36,50)
    k_=ins&(np.abs(u+.62)<.09)&(Y_<y1-46);im[k_]=(246,252,255);cap=(np.abs(X_-x)<r+9)&(Y_>y0-34)&(Y_<y0+14);im[cap]=ramp(np.clip(.72-.45*np.abs((X_-x)/(r+9)+.3)+.10*np.sin(X_*1.1),0,.99),hx('3a2004 7a4a08 bc7e14 ecb43a fce088'),.8)[cap];cv2.rectangle(im,(x-r-10,y0-35),(x+r+10,y0+14),(20,10,8),2)
    la=(np.abs(X_-x)<r)&(Y_>270)&(Y_<346);im[la]=ramp(np.clip(.86-.35*np.abs(u+.2),0,.99),hx('8a7a70 c0b2a2 e8dcc6 fbf4e4'),.8)[la]
    for j in range(4):im[284+j*15:287+j*15,x-22:x+(20 if j%2 else 12)]=(110,96,110)
    return im
# ---- the chart : level against hours, one falling line, starts at 4 h
CX0,CX1,CY0,CY1=82,250,120,372
chx=lambda h:CX0+(CX1-CX0)*h/24.
cly=lambda h:lp(166,322,(h-4)/20.)
def chart(t,q,dot,hot):
    """q line drawn 0..1, dot 0..1 drop, hot pulse on"""
    im=np.zeros((H,W,3),np.uint8);im[:]=ramp(np.clip(.45+.12*n5+.05*n1,0,.99),hx('241a3c 32264e 443662 5a4a78'),.9);y0,y1,x0,x1=74,420,36,264;im[y0+7:y1+7,x0+7:x1+7]=(im[y0+7:y1+7,x0+7:x1+7]*.45).astype(np.uint8);im[y0:y1,x0:x1]=ramp(np.clip(.90-.10*np.abs(n5)*.5+.02*n1,0,.99),hx('c8b898 e2d4b6 f2e8d0 fbf6e8'),.8)[y0:y1,x0:x1];cv2.rectangle(im,(x0,y0),(x1,y1),(20,14,30),2)
    im[CY0:CY1:21,CX0:CX1]=(206,190,172)
    for h in range(0,25,4):x=int(chx(h));im[CY0:CY1,x:x+1]=(206,190,172)
    if q>0:
        xm=lp(chx(4),chx(24),q);xs=(X_>=chx(4))&(X_<xm)&(Y_>CY0)&(Y_<CY1);ln=cly((X_-CX0)/(CX1-CX0)*24);a=xs&(Y_<ln)&(BT<(.62 if not hot else .62+.25*math.sin(t*12)));im[a]=(240,120,110);b=xs&(Y_>=ln)&(BT<.45);im[b]=(120,206,170);e=xs&(np.abs(Y_-ln)<2.1);im[e]=(150,20,44)
    im[CY0:CY1+3,CX0-2:CX0+1]=(30,20,40);im[CY1:CY1+3,CX0:CX1]=(30,20,40)
    for h in(4,8,16,24):txt(im,(int(chx(h)),CY1+17),str(h),VT(32),(30,20,40),'mm')
    txt(im,((CX0+CX1)//2,CY1+39),'HOURS',VT(32),(90,70,96),'mm')
    for i,ch in enumerate('LEVEL'):txt(im,(60,176+i*28),ch,VT(32),(90,70,96),'mm')
    if dot>0:
        x,y=chx(4),lp(CY0-60,132,dot);im[int(max(CY0,0)):CY1,int(x):int(x)+1]=(150,20,44) if dot<1 else (206,120,110);cv2.circle(im,(int(x),int(y)),10,(30,8,16),-1);cv2.circle(im,(int(x),int(y)),8,(224,30,50),-1);cv2.circle(im,(int(x)-3,int(y)-3),2,(255,214,200),-1)
        if hot:r=int(12+16*((t*1.8)%1));cv2.circle(im,(int(x),int(y)),r,(224,30,50),2)
    return im
def clock(v,x,y,r,h,wedge=None,glow=(222,120,74),hands=True,wc=(244,150,120)):
    x,y,r=int(x),int(y),int(r)
    if y<-r:return
    cv2.circle(v,(x+3,y+4),r+4,(8,6,12),-1);cv2.circle(v,(x,y),r+4,(20,12,18),-1);cv2.circle(v,(x,y),r+3,glow,-1);cv2.circle(v,(x,y),r,(20,12,18),-1);cv2.circle(v,(x,y),r-1,(250,242,222),-1)
    if wedge:a,b=wedge;P=[(x,y)]+[(x+(r-2)*math.sin(q*math.pi/6),y-(r-2)*math.cos(q*math.pi/6)) for q in np.linspace(a,b,30)];cv2.fillPoly(v,[np.array(P).astype(np.int32)],wc)
    for i in range(12):
        a=i*math.pi/6;r0=r*(.70 if i%3==0 else .80);cv2.line(v,(int(round(x+r0*math.sin(a))),int(round(y-r0*math.cos(a)))),(int(round(x+(r-3)*math.sin(a))),int(round(y-(r-3)*math.cos(a)))),(40,26,34),2 if i%3==0 and r>18 else 1)
    if hands:
        for a,l,w,c in((h%12*math.pi/6,.50,max(2,r//9),(30,20,30)),(h%1*2*math.pi,.76,max(1,r//14),(206,44,52))):cv2.line(v,(x,y),(int(round(x+r*l*math.sin(a))),int(round(y-r*l*math.cos(a)))),c,w)
    cv2.circle(v,(x,y),max(1,r//12),(30,20,30),-1)
if __name__=='__main__':
    o=[city(1.),city(1.6),pov(1.,.2),pov(1.5,.9),tube(1.,.8),chart(1.,1,1,True)];cv2.imwrite('/home/claude/px/vid/silentshield/ref/pr.png',np.concatenate(o,1)[...,::-1])
