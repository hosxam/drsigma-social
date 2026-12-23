"""flat props: tube, drip, tiles, bars, clock, germs, needle"""
from kit import *
import kit
N1=noise(H,W,1.2,3);N2=noise(H,W,3.2,4)
def shift(m,dx,dy):return cv2.warpAffine(m.astype(np.uint8),np.float32([[1,0,dx],[0,1,dy]]),(W,H),flags=0)>0
def ID_(im):I=Image.fromarray(im);return I,ImageDraw.Draw(I)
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
def _tubebg():return bgd('1a0c14 2e1620 4a2430 6a3840 8c5450',7,(110,170,130))
TBB=_tubebg()
def tube(t,k):
    """collection tube fills"""
    im=TBB.copy();x0,x1,y0,y1=106,194,120,430;R=(x1-x0)/2;cx=(x0+x1)/2;u=(X_-cx)/R;bot=y1-R*(1-np.sqrt(np.clip(1-u*u,0,1)))*.9;ins=(np.abs(u)<1)&(Y_>y0)&(Y_<bot);sh=shift(ins,12,12)&~ins;im[sh]=(im[sh]*.45).astype(np.uint8)
    im[ins]=ramp(np.clip(.30+.12*np.sqrt(np.clip(1-u*u,0,1))+.10*(u<0),0,.99),hx('16284a 24406a 3a5e8c 5a84ae 8cb4d0'),.8)[ins]
    lev=lp(y1-8,206,k)+1.5*np.sin(X_*.12+t*9)*(k<1);b=ins&(Y_>lev)&(np.abs(u)<.90);v=.30+.42*np.sqrt(np.clip(1-u*u,0,1))-.22*u+.03*N2;im[b]=ramp(np.clip(v,0,.99),hx('2a040c 4e0814 7a101e a81c2a cc3436 e85a4c'),.8)[b];s=ins&(np.abs(u)<.9)&(((X_-cx)/(R*.9))**2+((Y_-lev)/7)**2<1);im[s]=(214,58,56)
    if k<1:                               # stream
        w=5+1.2*math.sin(t*31);q=(np.abs(X_-cx-1.5*np.sin(Y_*.09+t*22))<w)&(Y_>y0+10)&(Y_<lev);im[q]=(196,36,44);q&=(X_<cx-1);im[q]=(240,96,84)
        for i in range(9):
            p=(t*2.3+i/9)%1;a=-math.pi*(.15+.7*((i*.618)%1));x,y=cx+34*p*math.cos(a),float(np.min(lev[0]))+0+34*p*math.sin(a)*(1-p)*2.2;cv2.circle(im,(int(x),int(y)),2,(236,84,76),-1)
    k_=ins&(np.abs(u+.62)<.07)&(Y_<y1-30)&(Y_>y0+8);im[k_]=(236,248,255);k_=ins&(np.abs(u+.48)<.025)&(Y_<y1-60);im[k_]=(190,220,240);k_=ins&(np.abs(u)>.93);im[k_]=(150,190,216);e=(cv2.dilate(ins.astype(np.uint8),np.ones((5,5)))>0)&~ins;im[e]=(10,14,30)
    I,d=ID_(im);d.rectangle((146,246,188,356),fill=(240,238,226),outline=(20,22,40));
    for y in(262,274,286):d.line((151,y,183,y),fill=(150,154,170))
    r=np.random.default_rng(3);x=151
    while x<181:w=int(r.integers(1,4));d.rectangle((x,300,x+w-1,344),fill=(20,22,40));x+=w+int(r.integers(1,4))
    d.rectangle((98,84,202,132),fill=(40,120,112),outline=(20,8,26));d.rectangle((102,88,122,128),fill=(110,196,180));[d.line((q,90,q,130),fill=(20,78,74)) for q in range(130,200,9)];d.rectangle((108,72,192,86),fill=(28,92,88),outline=(20,8,26));d.rectangle((146,-4,154,74),fill=(150,164,180),outline=(20,22,36));d.line((148,-4,148,74),fill=(250,253,255));im=np.array(I);return im
# ---- the drip
def _bag():
    im=bgd('140e26 22183e 34265a 4a387a 66529a',9,(150,150,130));q=(np.abs((X_-150)/84)**5+np.abs((Y_-168)/118)**5)**.2;s=(np.roll(np.roll(q,10,1),12,0)<1)&(q>=1);im[s]=(im[s]*.45).astype(np.uint8);return im,q
BAGB,BQ=_bag()
def drip(t,k=1.):
    im=BAGB.copy();ins=BQ<1;u=(X_-150)/84;w=(Y_-168)/118;lev=86+2*np.sin(X_*.07+t*3);v=.66-.22*u-.12*w+.05*np.sin(X_*.09+Y_*.03)+.02*N2;im[ins]=ramp(np.clip(v,0,.99),hx('4e7c8e 74a4b2 9cc6ce c2e2e4 e2f6f4 ffffff'),.8)[ins];l=ins&(Y_>lev);im[l]=ramp(np.clip(v-.06,0,.99),hx('3a4a1a 6a7c22 a0ac34 ccd058 e8ec90 fbfcd0'),.8)[l];s=ins&(np.abs(Y_-lev)<1.2);im[s]=(255,255,226)
    im[(BQ<1.03)&(BQ>=.985)]=(12,26,36);k_=ins&(np.abs(u+.80)<.035)&(np.abs(w)<.75);im[k_]=(255,255,255);k_=ins&(np.abs(u-.84)<.03)&(np.abs(w)<.7);im[k_]=(120,150,120)
    r=np.random.default_rng(2)
    for i in range(12):x=80+i*12+3*math.sin(t*2+i);y=266-((t*30*(.6+.1*(i%4))+i*37)%170);cv2.circle(im,(int(x),int(y)),2+i%2,(250,255,220),1) if y>94 else 0
    I,d=ID_(im);ol=(12,26,36);d.rectangle((90,120,210,208),fill=(246,241,226),outline=ol);d.rectangle((90,120,210,130),fill=(20,150,138));d.rectangle((90,198,210,208),fill=(20,150,138));d.ellipse((140,34,160,52),outline=ol,width=4);d.line((150,-4,150,40),fill=(170,186,198),width=4)
    d.rectangle((140,284,160,304),fill=(186,206,214),outline=ol);d.rectangle((132,304,168,392),fill=(178,214,222),outline=ol);d.rectangle((134,306,140,390),fill=(236,250,252));d.rectangle((134,364,166,390),fill=(216,220,116));d.line((134,364,166,364),fill=(255,255,220));d.rectangle((142,304,158,314),fill=(120,150,164),outline=ol);d.polygon([(136,392),(164,392),(154,406),(146,406)],fill=(150,180,190),outline=ol);d.rectangle((147,406,153,520),fill=(220,224,130),outline=ol)
    p=(t*3.1)%1;y=314+50*p*p
    if p<.93:d.ellipse((146,y-2,154,y+8),fill=(236,240,140),outline=(90,100,20));d.point((148,y+1),fill=(255,255,255))
    else:d.ellipse((140,360,160,367),outline=(255,255,230))
    for i in range(4):y=406+((t*120+i*34)%120);d.rectangle((149,y,151,y+8),fill=(255,255,236))
    im=np.array(I);txt(im,(150,153),'ANTI-',VT(32),(22,18,30),'mm');txt(im,(150,180),'BIOTIC',VT(32),(22,18,30),'mm');return im
def clock(v,x,y,r,mins,q=1.,wedge=None,col=(214,40,52)):
    """mins on the dial (0..60 = one turn). wedge=(a,b,colour) minutes filled"""
    y=int(lp(-60,y,ss(q,0,.18)));I=Image.fromarray(v);d=ImageDraw.Draw(I);d.ellipse((x-r,y-r+4,x+r+6,y+r+8),fill=(6,8,18));d.ellipse((x-r-4,y-r-4,x+r+4,y+r+4),fill=(14,16,32));d.ellipse((x-r-2,y-r-2,x+r+2,y+r+2),fill=(150,164,186));d.ellipse((x-r+1,y-r+1,x+r-1,y+r-1),fill=(246,241,226))
    if wedge and wedge[1]-wedge[0]>.1:d.pieslice((x-r+4,y-r+4,x+r-4,y+r-4),wedge[0]*6-90,wedge[1]*6-90,fill=wedge[2])
    for i in range(12):
        a=math.radians(i*30);R=r-(5 if r<40 else 9);px,py=x+R*math.cos(a),y+R*math.sin(a);b=(1 if r<40 else 2)+(i%3==0);d.rectangle((px-b//2,py-b//2,px+b//2,py+b//2),fill=(40,34,48))
    a=math.radians(mins*6/12+110-90);d.line((x,y,x+r*.48*math.cos(a),y+r*.48*math.sin(a)),fill=(18,16,24),width=4 if r<40 else 6);a=math.radians(mins*6-90);d.line((x,y,x+r*.76*math.cos(a),y+r*.76*math.sin(a)),fill=col,width=2 if r<40 else 4);d.ellipse((x-3,y-3,x+3,y+3),fill=(18,16,24));v[:]=np.array(I)
# ---- score: two pressures
BCOL=lambda k:(90,220,170) if k<.60 else (255,186,70) if k<.80 else (255,74,88)
def bars(v,t,a,b,al=1.,y=24):
    """PRESSURE above / below, 0..1"""
    x,w,h=12,246,62;y=int(lp(-80,y,al))
    if y<-60:return
    y0=max(0,y);v[y0+3:y+h+3,x+3:x+w+3]=(6,6,10);v[max(0,y-1):y+h+1,x-1:x+w+1]=(120,170,190);v[y0:y+h,x:x+w]=(10,18,28)
    if y<0:return
    for j,(n,k) in enumerate((('ABOVE',a),('BELOW',b))):
        yy=y+2+j*29;c=BCOL(k) if k>.32 else (80,170,250);txt(v,(x+7,yy),n,VT(32),(232,236,240));x0=x+82;m=13
        for i in range(m):
            q=x0+i*12;on=i<k*m-.25;f=on and (k<.8 or int(t*8+i*.3)%2==0 or i<k*m-3);v[yy+6:yy+23,q:q+9]=c if f else tuple(int(z*.6) for z in c) if on else (28,40,54)
            if on:v[yy+6:yy+9,q:q+9]=tuple(min(255,int(z*1.15+30)) for z in c)
    v[y+30,x+6:x+w-6]=(40,56,72)
# ---- the order, four tiles
def icon(v,x,y,k,on=True):
    """30x30 pictures: 0 blood tube 1 bag 2 scanner 3 needle"""
    I=Image.fromarray(v);d=ImageDraw.Draw(I);ol=(14,16,26);g=lambda c:c if on else tuple(int(sum(c)/3*.45+14) for _ in range(3))
    if k==0:d.rectangle((x+10,y+7,x+20,y+27),fill=g((214,232,240)),outline=ol);d.rectangle((x+11,y+14,x+19,y+26),fill=g((206,40,50)));d.rectangle((x+11,y+14,x+13,y+26),fill=g((248,110,100)));d.rectangle((x+8,y+2,x+22,y+8),fill=g((60,150,140)),outline=ol)
    if k==1:d.rounded_rectangle((x+6,y+2,x+24,y+22),3,fill=g((232,240,150)),outline=ol);d.rectangle((x+8,y+8,x+22,y+14),fill=g((250,248,236)));d.rectangle((x+14,y+9,x+16,y+13),fill=g((20,150,138)));d.rectangle((x+12,y+10,x+18,y+12),fill=g((20,150,138)));d.rectangle((x+13,y+22,x+17,y+28),fill=g((190,210,220)),outline=ol)
    if k==2:d.ellipse((x+2,y+1,x+28,y+27),fill=g((222,230,238)),outline=ol);d.ellipse((x+9,y+7,x+21,y+19),fill=(12,20,34),outline=ol);d.rectangle((x+11,y+14,x+19,y+29),fill=g((90,140,190)),outline=ol)
    if k==3:d.line((x+3,y+27,x+17,y+13),fill=ol,width=4);d.line((x+3,y+27,x+17,y+13),fill=g((226,236,244)),width=2);d.polygon([(x+14,y+10),(x+20,y+16),(x+28,y+8),(x+22,y+2)],fill=g((70,170,230)),outline=ol)
    v[:]=np.array(I)
NMS=['BLOOD','ANTIBIOTIC','SCAN','NEEDLE']
def rowt(v,t,slot,k,num=None,on=True,x=26,w=218,y0=96,dy=66,yy=None,hot=False,al=1.):
    y=int(yy if yy is not None else y0+slot*dy);h=54;v[y+4:y+h+4,x+4:x+w+4]=(6,6,12);v[y-2:y+h+2,x-2:x+w+2]=(255,214,110) if hot else (18,16,26);v[y:y+h,x:x+w]=CREAM[y:y+h,x:x+w] if on else (74,72,86);v[y:y+h,x:x+34]=(20,120,112) if on else (48,48,62)
    if num:txt(v,(x+17,y+26),str(num),VT(48),(250,246,232),'mm')
    icon(v,x+42,y+12,k,on);txt(v,(x+80,y+13),NMS[k],VT(32),(22,18,30) if on else (150,148,160))
def strip(v,t,cur,y=24,cut_=-1,order=(0,1,2,3),q=1.):
    """small order strip on top: cur = how many are done"""
    n=len(order);w=46;x=12
    for i,k in enumerate(order):
        on=i<cur;hot=i==cur;X0=x+i*(w+4);yy=int(lp(-60,y,ss(q,i*.04,i*.04+.14)))
        if yy<2:continue
        v[yy+3:yy+47,X0+3:X0+w+3]=(6,6,12);v[yy-1:yy+45,X0-1:X0+w+1]=(255,214,110) if hot and int(t*6)%2 else (16,16,28);v[yy:yy+44,X0:X0+w]=(236,230,212) if on or hot else (56,58,76);icon(v,X0+8,yy+7,k,on or hot)
        if on:
            for th,c in((5,(10,40,34)),(3,(40,200,140))):cv2.polylines(v,[np.array([(X0+30,yy+33),(X0+36,yy+39),(X0+47,yy+26)],np.int32)],False,c,th)
def tick(v,x,y,s=1.,c=(40,200,140)):
    P=[np.array([(x,y+6*s),(x+6*s,y+13*s),(x+18*s,y-3*s)],np.int32)];cv2.polylines(v,P,False,(8,24,22),int(7*s));cv2.polylines(v,P,False,c,int(4*s))
