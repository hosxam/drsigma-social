import sys;sys.path.insert(0,'/home/claude/px');sys.path.insert(0,'/home/claude/px/vid/lastwall')
from kit import *
import kit;from kit import _b
from scen import *
A=lambda n:pickle.load(open(HERE+f'a_{n}.pkl','rb'))
C,DUR=cues('lastwall',dict(by=('and by',0,-.05),still=('hes still',0,-.06),how=('how is',0,-.08),shop=('in the workshop',0,-.08),clean=('for cleaning',0,-.04),allday=('all day',1,-.08),cloud=('a cloud',0,-.10),look=('look at',0,-.08),gap=('theres a gap',0,-.08),beard=('where his',0,.10),lifts=('lifts the',0,0),filt=('the filter',0,-.08),fullc=('once its',0,-.06),walks=('the vapor',0,-.08),thru=('straight through',0,.02),fresh=('first',0,-.08),boss=('the boss',0,-.08),buy=('buy him',0,-.06),but=('but count',0,-.08),count=('count the',0,-.02),one=('one',0,-.06),face=('and its',0,-.06),fan=('a fan',0,-.08),moves=('moves the',0,-.05),nextm=('to the next',0,-.05),back=('go back',0,-.08),rid=('can you get',0,-.04),swap=('can you use',0,-.06),ifnot=('if not',0,-.08),lid=('put a lid',0,-.04),suck=('suck the',0,-.06),src=('right where',0,-.04),change=('then change',0,-.08),last=('the mask comes',0,-.08),comes=('comes last',0,0),wears=('he still wears',0,-.06),wall=('but its the',0,-.05),dont=('dont dress',0,-.08),take=('take the',0,-.10),away=('away',1,0)),tail=1.1)
c=C
def cache(f,fn):
    p=HERE+f
    if not os.path.exists(p):pickle.dump(fn(),open(p,'wb'))
    return pickle.load(open(p,'rb'))
ROOM,TANK,LID,HOOD,YARD=cache('c_bg.pkl',lambda:(room(),tank(),lidspr(),hood(),yard()))
WORK,LUNGW,DIZZY,STAND,MATE,MATED,BOSS,HEAD,FRONT,EDGE,FRESH,GHOST,MSK=[A(n) for n in('work','lung_w','dizzy','stand','mate','mated','boss','head','front','edge','fresh','ghost','mask')]
VC=[tuple(int(x) for x in VIO[i]) for i in range(7)]
def cyc(L,t,f=5.):return L[int(t*f)%len(L)]
def pv(im,d,x,y,sc=1.,**k):return put(im,d['im'],d['m'],x,y,sc,**k)
def paste(im,s,x,y,al=None):
    b,m=s[0],s[1];h,w=m.shape;x,y=int(round(x)),int(round(y));x0,y0,x1,y1=max(0,x),max(0,y),min(im.shape[1],x+w),min(im.shape[0],y+h)
    if x1<=x0 or y1<=y0:return
    q=m[y0-y:y1-y,x0-x:x1-x]
    if al is not None:q=q&(TILE[y0:y1,x0:x1]<al)
    im[y0:y1,x0:x1][q]=b[y0-y:y1-y,x0-x:x1-x][q]
def puff(im,x,y,r,a,col=VC[3],hi=VC[5]):
    """dithered vapour ball, local window"""
    x0,y0,x1,y1=int(max(0,x-r)),int(max(0,y-r)),int(min(im.shape[1],x+r+1)),int(min(im.shape[0],y+r+1))
    if x1<=x0 or y1<=y0 or a<=0:return
    yy,xx=np.mgrid[y0:y1,x0:x1];d=((xx-x)**2+(yy-y)**2)/(r*r);k=np.clip(1-d,0,1)**.8*a*1.25>TILE[y0:y1,x0:x1]*.95;w=im[y0:y1,x0:x1];w[k]=(w[k]*.22+np.array(col)*.78).astype(np.uint8);k2=(((xx-x+r*.3)**2+(yy-y+r*.35)**2)<(r*.42)**2)&(a*.55>TILE[y0:y1,x0:x1]);w[k2]=(w[k2]*.25+np.array(hi)*.75).astype(np.uint8)
def dotv(im,x,y,s=2,col=None):
    x,y=int(x),int(y)
    if 1<x<im.shape[1]-s-2 and 1<y<im.shape[0]-s-2:im[y-1:y+s+1,x-1:x+s+1]=VC[0];im[y:y+s,x:x+s]=col or VC[4];im[y,x]=VC[6]
def shadow(im,x,y,rx,ry,k=.5):
    q=(((X_-x)/rx)**2+((Y_-y)/ry)**2<1)&(TILE<.8);im[q]=(im[q]*k).astype(np.uint8)
TX,TY=150,290                                    # tank origin
def liquid(im,t,x=TX,y=TY,pal=VIO,al=1.,calm=1.):
    ins=TANK[2][:48];h,w=ins.shape;x,y=int(x),int(y)
    if y<0 or x>=W or x+w<=0:return
    x0,x1=max(0,x),min(W,x+w);q=ins[:,x0-x:x1-x];xx=X_[:h,:x1-x0]+(x0-x);yy=Y_[:h,:x1-x0];v=.40+.13*np.sin(xx/6.+t*2.6+np.sin(yy/2.3+t*1.7))+.10*np.sin(xx/15.-t*1.9+yy*.5)+.007*(yy-16)*3;q=q&(yy>19)
    if al<1:q=q&(TILE[:h,:x1-x0]<al)
    im[y:y+h,x0:x1][q]=ramp(np.clip(v,0,.99),pal,.8)[q]
def bathp(im,t,x=TX,y=TY,pal=None,al=1.):
    paste(im,TANK[:2],x,y);liquid(im,t,x,y,CLR if pal is None else pal,al)
CLR=hx('1a2a34 2c4854 46707c 6e9ca4 a0c4c6 d0e6e2 f8fffc')
def cloud(im,t,k,cx=225,top=70,left=0.,seed=5,n=84,sink=None):
    """vapour off the bath, k=amount 0..1; left = lean towards his face; sink=(x,y,strength) extraction"""
    r=np.random.default_rng(seed)
    for i in range(n):
        q=(t*r.uniform(.16,.30)+r.uniform())%1;on=r.random();bx=cx+r.uniform(-52,52);sp=r.uniform(-1,1);rr=r.uniform(9,20);ph=r.uniform(0,6)
        if on>k:continue
        x=bx+(sp*70+left*90)*q**1.3+7*math.sin(q*7+ph+t);y=lp(312,top,q**.85);a=.78*min(1,q*6)*(1-q)**.55
        if sink:
            u=q**.8;x=lp(bx,sink[0]+(bx-sink[0])*.25,u);y=lp(312,sink[1],u);a=.7*min(1,q*6)*(1-q*.4);rr=rr*(1-.4*u)
        puff(im,x,y,rr*(.6+.8*q) if not sink else rr,a)
        if i%2==0:dotv(im,x+5*math.sin(t*3+i),y-4,1+i%2)
def gauge(v,t,lv,x=12,y=26,t0=None):
    dy=0 if t0 is None else int(-60*(1-ss(t,t0,t0+.16)));y+=dy
    if y<0:return
    w,h=148,34;hot=lv>.6;col=(214,120,255) if hot else (170,130,230) if lv>.2 else (90,220,170);v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y-1:y+h+1,x-1:x+w+1]=(12,10,16);v[y:y+h,x:x+w]=(24,16,34);v[y:y+2,x:x+w]=col;txt(v,(x+7,y+5),'CLOUD IN THE ROOM',SK,(214,196,240))
    n=14;on=lv*n+(.35*math.sin(t*9) if hot else 0)
    for i in range(n):
        a=x+7+i*10;v[y+18:y+29,a-1:a+8]=(10,6,16);v[y+19:y+28,a:a+7]=(54,38,72)
        if i<on-.3:v[y+19:y+28,a:a+7]=VC[3] if i<9 else VC[4];v[y+19:y+21,a:a+7]=VC[5];v[y+27,a:a+7]=VC[2]
def flip(im,t,q=None,x=116,y=66):
    """flip clock, q = seconds since the leaf began to fall (None: settled at 4:00)"""
    I=Image.fromarray(im);d=ImageDraw.Draw(I);ol=(14,8,10);d.rectangle((x-1,y+3,x+81,y+45),fill=(20,10,10));d.rectangle((x-4,y-4,x+80,y+42),fill=(126,82,48),outline=ol);d.rectangle((x-3,y-3,x+79,y-1),fill=(186,132,82));f=VT(48)
    def face(s):
        J=Image.new('RGB',(76,38),(28,24,30));e=ImageDraw.Draw(J);e.fontmode='1'
        for a,b,g in((0,24,s[0]),(32,52,s[2]),(54,74,s[3])):e.rectangle((a+1,1,b+1,36),fill=(44,38,46));e.text(((a+b)//2+2,18),g,font=f,fill=(255,240,206),anchor='mm')
        e.rectangle((27,11,29,14),fill=(255,190,80));e.rectangle((27,23,29,26),fill=(255,190,80));return np.array(J)
    new=face('4:00');a=np.array(I)
    if q is None or q>.24:g=new
    else:
        old=face('3:59');g=new.copy();u=max(0,q)/.24;g[19:]=old[19:]
        if u<.5:hh=max(1,int(19*(1-2*u)));g[19-hh:19]=cv2.resize(old[:19],(76,hh),interpolation=0)
        else:hh=max(1,int(19*(2*u-1)));g[19:19+hh]=cv2.resize(new[19:],(76,hh),interpolation=0)
        if q<=0:g=old
    g[18:20]=(12,8,12);a[y:y+38,x:x+76]=g;im[:]=a
def part(im,x,y,rot=0.,wet=False):
    """steel gear on a hook"""
    a=np.arange(0,2*math.pi,2*math.pi/36);R=[17 if (i%4)<2 else 13 for i in range(36)];P=np.array([(x+r*math.cos(b+rot),y+r*math.sin(b+rot)*.95) for r,b in zip(R,a)]).astype(np.int32)
    cv2.fillPoly(im,[P+1],(10,8,12));cv2.fillPoly(im,[P],(150,164,172));cv2.polylines(im,[P],True,(16,12,18),1);cv2.circle(im,(int(x),int(y)),9,(104,120,130),-1);cv2.circle(im,(int(x)-1,int(y)-1),9,(206,218,222),1);cv2.circle(im,(int(x),int(y)),4,(24,16,20),-1);cv2.line(im,(int(x)-9,int(y)-9),(int(x)-6,int(y)-12),(250,255,255),2)
def chain(im,x0,y0,x1,y1):
    n=max(2,int(math.hypot(x1-x0,y1-y0)/4))
    for i in range(n+1):
        x,y=int(lp(x0,x1,i/n)),int(lp(y0,y1,i/n));im[y-1:y+3,x-1:x+2]=(16,12,16);im[y:y+2,x]=(214,220,220) if i%2 else (130,140,146)
def tiltv(im,cx,cy,z,ang):
    w,h=VW/z,VH/z;a=math.radians(ang);ca,sa=math.cos(a)/z,math.sin(a)/z;M_=np.array([[ca,-sa,cx-ca*VW/2+sa*VH/2],[sa,ca,cy-sa*VW/2-ca*VH/2]],np.float32);return cv2.warpAffine(im,M_,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
def ghostv(v,k,t):
    """double vision"""
    if k<=0:return v
    s=int(round(7*k*math.sin(t*3.4)));z=np.roll(np.roll(v,s,1),int(2*k*math.cos(t*2.7)),0);m=TILE[:VH,:VW]<.45;o=v.copy();o[m]=z[m];return o
HX,HY=88,264                                     # worker sprite centre
def hand(d,sc=.95,x=HX,y=HY,i=0):return x+(d['hand'][i][0]-150)*sc,y+(d['hand'][i][1]-210)*sc
FC=(HX+(WORK[0]['face'][0]-150)*.95,HY+(WORK[0]['face'][1]-210)*.95)
def workscene(t,dip=None,cl_=0.,clk=None,cal=None):
    im=ROOM.copy();flip(im,t,clk);shadow(im,92,452,72,9);shadow(im,226,456,82,8);bathp(im,t);d=cyc(WORK,t,5)
    y=(306+22*math.sin(t*1.6)) if dip is None else dip;hx_,hy_=hand(d);sx=216+3*math.sin(t*1.9);
    if y>306:                                    # wet part hides under the surface
        J=im.copy();part(J,sx,y,.3*math.sin(t));k=Y_<316;im[k]=J[k]
        for r in(20,27):cv2.ellipse(im,(int(sx),316),(int(r+3*math.sin(t*6)),4),0,0,360,(226,244,244),1)
    else:part(im,sx,y,.3*math.sin(t));[dotv(im,sx-8+7*j,y+16+((t*46+j*17)%30),1,(190,226,230)) for j in range(3) if y<296]
    if cl_>0:cloud(im,t,cl_,left=-.9 if cl_>.5 else -.3)
    chain(im,hx_,hy_-2,sx,min(y,316)-15);pv(im,d,HX,HY,.95);return im
def hookframe(t):
    q=t-.24;im=ROOM.copy();flip(im,t,q);shadow(im,92,452,72,9);shadow(im,226,456,82,8);bathp(im,t)
    if t<.40:
        d=WORK[int(t*12)%8];hx_,hy_=hand(d);y=lp(276,300,ss(t,0,.4));part(im,216,y,.2);chain(im,hx_,hy_-2,216,y-15)
    else:                                        # he loses it: part drops, splash
        d=DIZZY[int((t-.4)*7+3)%12];u=t-.40;y=300+240*u*u+60*u
        if y<330:J=im.copy();part(J,216+6*u,y,.2+3*u);k=Y_<316;im[k]=J[k]
        if .05<u<.75:
            r=np.random.default_rng(3)
            for i in range(30):
                a=r.uniform(-2.6,-.5);s=r.uniform(60,190);uu=u-.05;x=218+math.cos(a)*s*uu;yy=314+math.sin(a)*s*uu+330*uu*uu
                if yy<330:dotv(im,x,yy,1+i%2,(196,230,234))
    pv(im,d,HX+(0 if t<.4 else 8*math.sin((t-.4)*2.4)),HY,.95)
    k=ss(t,.34,.52)*(1-.25*ss(t,1.2,2.6));an=k*(9*math.cos((t-.40)*3.1)+4) if t>.34 else 0;z=lp(1.10,1.30,ss(t,.34,.6));cx,cy=lp(150,146,k),lp(262,236,k)
    if t<.34:v,_=view(im,150,262,1.10)
    else:v=tiltv(im,cx+6*k*math.sin(t*4),cy,z,-an)
    return ghostv(v,k*.8,t)
# ---------- macro: the edge of the mask
def _skin():
    s=338+5*np.sin(X_/31.)+3*np.sin(X_/13.+1);dp=Y_-s;n=noise(H,W,3,4);n2=noise(H,W,11,6);im=np.zeros((H,W,3),np.uint8)
    e=(dp>=0)&(dp<22);rd=22+7*np.sin(X_/9.)+3*np.sin(X_/4.3);e=(dp>=0)&(dp<rd);cellx=np.sin(X_*1.1+np.sin(Y_*.9)*1.4)*np.sin(Y_*1.05);im[:]=ramp(np.clip(.42+.10*n2+.07*n+.05*np.sin(X_/5.+Y_/9.+3*n2)-.0009*(Y_-340),0,.99),hx('3a0e14 641c22 8e3430 b05248 cc7862 e2a084 f4c8a8'),.9);im[e]=ramp(np.clip(.60-.016*dp+.10*cellx+.10*(dp<4),0,.99),hx('4a1c14 74301e 9c4c2e c07048 dc9468 f0b88c fcdcb8'),.9)[e];l=np.abs(dp-rd)<1.2;im[l]=(70,20,24);im[(dp>=0)&(dp<1.6)]=(40,14,12)
    r=np.random.default_rng(5)
    for i in range(7):                           # small capillaries and glands
        x=20+i*44;P=bez([(x,520),(x-10,470),(x+12,430),(x+4,386)],20);q=[np.round(P).astype(np.int32)];cv2.polylines(im,q,False,(70,8,20),5);cv2.polylines(im,q,False,(214,58,60),3);cv2.polylines(im,q,False,(255,140,120),1)
    return im,s
SKN_,SURF=cache('c_skin.pkl',_skin)
HAIRS=[(x,h_,b) for x,h_,b in zip(np.linspace(18,196,13),np.random.default_rng(3).uniform(38,74,13),np.random.default_rng(4).uniform(14,34,13))]
def sealscene(t,up):
    """up 0..1 how far the beard holds the rim off the skin"""
    im=SEALBG.copy();ins=X_>(176+.20*(300-Y_));im[ins]=SEALIN[ins];k=Y_>=SURF;im[k]=SKN_[k];gap=30*up
    # silicone rim: section of the lip, inside of the mask at right
    base=SURF-3-gap;x0=92-6*up;foot=(X_>x0)&(X_<214)&(Y_<base)&(Y_>base-26-.0042*np.clip(X_-150,-60,60)**2);u=(X_-168)/46;wallk=(np.abs(X_-(176+.20*(300-Y_)))<27-.02*(300-Y_))&(Y_<base-14);m=foot|wallk
    v=.56+.26*np.exp(-((X_-(160+.20*(300-Y_)))/9)**2)*(Y_<base-22)+.16*np.exp(-((Y_-(base-24))/5)**2)-.010*np.clip(X_-178-.2*(300-Y_),0,40)-.012*np.clip(Y_-(base-16),0,30)+.04*NZ;im[m]=ramp(np.clip(v,0,.99),hx('0a1018 16283a 24465e 38688a 5c90ae 8cb8cc c2dee6 f4fcff'),.85)[m]
    e=m&~(cv2.erode(m.astype(np.uint8),np.ones((3,3)))>0);im[e]=(8,8,16)
    # hairs
    for i,(x,h_,b) in enumerate(HAIRS):
        sy=float(SURF[300,int(x)]);under=x>x0-14;hh=h_ if not under else min(h_,gap+10);P=bez([(x+5,sy+54),(x+3,sy+20),(x,sy),(x-b*.35,sy-hh*.55),(x-b-(22*(1-up) if under else 0),sy-hh)],22);q=[np.round(P).astype(np.int32)];cv2.polylines(im,q,False,(10,4,6),7);cv2.polylines(im,q,False,(66,42,34),4);cv2.polylines(im,[np.round(P-[1,0]).astype(np.int32)],False,(150,110,88),1);p=P[0].astype(int);cv2.circle(im,tuple(int(z) for z in p),6,(40,10,14),-1);cv2.circle(im,tuple(int(z) for z in p),4,(226,150,120),-1);cv2.circle(im,(int(p[0])-1,int(p[1])-1),1,(255,226,200),-1)
    # vapour: outside at left, streams through the gap when open
    r=np.random.default_rng(9)
    for i in range(30):
        q=(t*r.uniform(.12,.22)+r.uniform())%1;x=lp(-20,118-30*r.random(),q)+6*math.sin(t*2+i);y=r.uniform(40,318);puff(im,x,min(y,300),r.uniform(9,17),.62*math.sin(math.pi*q))
    if up>.15:
        for i in range(80):
            q=(t*r.uniform(.55,.95)+r.uniform())%1;lane=r.uniform(.15,.85)
            if q<.68:x=lp(10,222,q/.68);yb=float(SURF[300,int(cl(x,0,299))]);y=yb-3-gap*lane-(1-ss(x,40,95))*r.uniform(0,60)
            else:g=(q-.68)/.32;x=222+34*g+8*math.sin(g*6+i);y=SURF[300,222]-3-gap*lane-170*g
            (puff(im,x,y,8+2*(i%4),.9*min(1,up*1.2)) if i%3==0 else dotv(im,x,y,2+i%2,VC[5]))
    return im
NZ=cache('c_nz.pkl',lambda:noise(H,W,2,5));SEALIN=cache('c_sin.pkl',lambda:bgd('06181e 0c2a32 164450 246470 3c8c94',6,(250,220,120)));SEALBG=cache('c_sbg.pkl',lambda:bgd('180e1e 26162e 38223e 543450 785064',4,(70,120,120)))
# ---------- macro: cut-away cartridge
CX0,CX1,CY0,CY1=44,256,120,360
def _grains():
    r=np.random.default_rng(7);P=[]
    for j in range(20):
        for i in range(17):P.append((CX0+6+i*13+(j%2)*6.5+r.uniform(-3,3),CY0+4+j*12.4+r.uniform(-3,3)))
    P=np.array(P);T_=__import__('scipy.spatial',fromlist=['x']).cKDTree(P);d,i=T_.query(np.stack([X_.ravel(),Y_.ravel()],1),k=2);d1=d[:,0].reshape(H,W);d2=d[:,1].reshape(H,W);id_=i[:,0].reshape(H,W);dx=X_-P[id_,0];dy=Y_-P[id_,1];b=d2-d1;tn=r.uniform(-.08,.08,len(P))[id_];v=.40-.030*(dx+dy*1.2)+tn+.07*noise(H,W,1.4,3);pore=noise(H,W,1.2,9)>1.25;edge=b<2.4;o=[]
    for pal in('0c0a10 18161e 2a2832 403e4a 5c5a68 84828e bcbac2','22083e 401470 6826a2 9244cc b872ea dcaaff f8e8ff'):
        q=ramp(np.clip(v,0,.99),hx(pal),.8);q[pore]=(q[pore]*.45).astype(np.uint8);q[edge]=(8,4,12);o.append(q)
    return o[0],o[1],id_,P[:,1],r.uniform(-14,14,len(P))
G0,G1,GID,GPY,GJ=cache('c_gr.pkl',_grains)
def _case():
    im=bgd('160d14 241722 3a2634 5a3c48 80585c',7,(90,60,130));n=noise(H,W,2,6)
    for x0,x1 in((CX0-22,CX0),(CX1,CX1+22)):
        k=(X_>=x0)&(X_<x1)&(Y_>84)&(Y_<396);u=(X_-x0)/22;im[k]=ramp(np.clip(.46+.34*np.exp(-((u-.3)/.2)**2)-.2*u+.05*n,0,.99),hx('2a1206 5a2e10 8e4e1c c07c30 e4a84c f6d082 fff2cc'),.8)[k];im[k&((X_<x0+1)|(X_>=x1-1))]=(18,8,8)
    for y0,y1 in((84,118),(362,396)):            # perforated plates
        k=(X_>=CX0)&(X_<CX1)&(Y_>=y0)&(Y_<y1);im[k]=ramp(np.clip(.62-.012*(Y_-y0)+.05*n,0,.99),hx('10161e 24323e 40586a 64849a 94b2c2 c8dee6 f6feff'),.8)[k];h_=k&(np.abs((X_-CX0)%18-9)<5);im[h_]=(20,12,26);im[k&(np.abs(np.abs((X_-CX0)%18-9)-5)<.8)]=(10,8,14);im[k&((Y_<y0+1)|(Y_>=y1-1))]=(10,8,14)
    return im
CASE=cache('c_case.pkl',_case)
def filterscene(t,f,thru):
    """f = how deep the used-up front has gone 0..1 ; thru = vapour gets out"""
    im=CASE.copy();y=CY0-16+f*(CY1-CY0+34);used=(GPY+GJ<y)[GID];k=(X_>=CX0)&(X_<CX1)&(Y_>=118)&(Y_<362);a=k&~used;im[a]=G0[a];b=k&used;im[b]=G1[b];fr=k&(np.abs((GPY+GJ)[GID]-y)<7)&(TILE<.5);im[fr]=np.clip(im[fr].astype(int)+70,0,255).astype(np.uint8)
    r=np.random.default_rng(12)
    for i in range(26):q=(t*r.uniform(.3,.5)+r.uniform())%1;puff(im,r.uniform(40,260)+5*math.sin(t*2+i),lp(18,106,q),r.uniform(8,15),.75*math.sin(math.pi*min(1,q*1.1)))
    for i in range(70):                          # molecules in the bed
        q=(t*r.uniform(.45,.75)+r.uniform())%1;col=r.integers(0,11);x=CX0+9+18*(col+.2)+7*math.sin(q*22+i);yy=lp(96,500,q)
        if yy<min(y+8,362) or thru>0 and yy<96+404*thru*1.15:dotv(im,cl(x,CX0+3,CX1-6),yy,2+i%2,VC[5])
        elif yy>362 and thru<=0 and i%2:x=int(x);yy=int(yy);im[yy:yy+5,x:x+1]=(170,226,240)
    if thru>0:
        for i in range(int(26*thru)):q=(t*r.uniform(.5,.8)+r.uniform())%1;puff(im,r.uniform(56,244),lp(392,500,q),r.uniform(9,17),.85*min(1,q*4))
    return im
# ---------- lungs
def _ghost():
    g=GHOST[0];l=(g['im']@np.array([.3,.59,.11]))/255.;im=bgd('0c0a1a 141230 1e1e48 2e3266',3,(150,300,130));k=g['m'];im[k]=ramp(np.clip(l*.85-.02,0,.99),hx('10143a 1a2456 28387a 3c56a0 5a80c4 88b0e0 c0dcf6'),.9)[k];o=(cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0)&~k;im[o]=(150,200,250);a=GHOST[1];im[cv2.dilate(a['m'].astype(np.uint8),np.ones((3,3)))>0]=(12,4,20);im[a['m']]=a['im'][a['m']];return im
LG=cache('c_lg.pkl',_ghost)
def lungscene(t,k):
    im=LG.copy();a=GHOST[1];R=[];r=np.random.default_rng(4);tr=[(150,196),(150,236),(150,262),(151,296)]
    for s,e in((-1,(118,346)),(-1,(108,316)),(-1,(126,376)),(1,(192,320)),(1,(200,356)),(1,(180,380))):R.append(bez(tr+[(150+s*14,312),((150+s*14+e[0])/2,(316+e[1])/2),e],40))
    ys,xs=np.nonzero(a['m'][280:392]);d=((X_-150)**2/80**2+(Y_-300)**2/100**2);q=a['m']&(np.abs(X_-150)>13)&(d+.10*NZ<1.7*k)&(TILE<.55);im[q]=(im[q]*.45+np.array(VC[3])*.55).astype(np.uint8)
    for i in range(90):
        q=(t*r.uniform(.8,1.3)+r.uniform())%1
        if q<k*1.1:P=R[i%6];p=P[int(q*39)];dotv(im,p[0]+r.uniform(-4,4),p[1]+r.uniform(-3,3),1+i%2,VC[5])
    return im
def _alv():
    n=noise(H,W,3,5);im=ramp(np.clip(.30+.10*noise(H,W,20,3)+.05*n+.0006*(300-Y_),0,.99),hx('2a1430 44224a 643866 8a5684 b27ea4 dcb0c8'),.9);w=236+16*np.sin(X_/47.)+5*np.sin(X_/15.)
    k=(Y_>w)&(Y_<w+22);im[k]=ramp(np.clip(.62-.02*(Y_-w)+.07*n,0,.99),hx('5a1a24 8c3438 bc5a54 e08a76 f6bca0 ffe6d0'),.8)[k];b=w+22;k=(Y_>b)&(Y_<b+150);im[k]=ramp(np.clip(.34+.08*noise(H,W,16,8)-.002*np.abs(Y_-b-75)+.04*n,0,.99),hx('2c0612 4c0c1c 74162a 9c2838 c4444a'),.9)[k];k=Y_>=b+150;im[k]=ramp(np.clip(.60-.014*(Y_-b-150)+.07*n,0,.99),hx('3a1020 6a2430 9c4244 cc6e60 eea688 ffdcc0'),.8)[k]
    for q in(w,w+11,b,b+150):im[np.abs(Y_-q)<1.1]=(34,8,20)
    for x in range(20,300,92):
        y=int(w[0,x])+11;cv2.ellipse(im,(x,y),(15,6),0,0,360,(50,14,60),-1);cv2.ellipse(im,(x-2,y-1),(11,4),0,0,360,(140,80,170),-1)
    return im,w
ALV,AW=cache('c_alv.pkl',_alv);RP=hx('3a0610 7a1420 b42a30 de4c44 f8907a ffd0b8')
def alvscene(t):
    im=ALV.copy();r=np.random.default_rng(6)
    for i in range(15):
        x=(r.uniform(0,360)+t*62)%360-30;y=AW[0,int(cl(x,0,299))]+22+r.uniform(24,126);M.blob(im,x,y,15,11,RP,(30,4,12),None,None,.3*math.sin(t+i)) if False else _b(im,x,y,12,RP,(30,4,12));cv2.ellipse(im,(int(x),int(y)),(5,4),0,0,360,(130,20,34),-1)
    for i in range(64):
        q=(t*r.uniform(.5,.85)+r.uniform())%1;x0=r.uniform(10,290);x=x0+8*math.sin(q*8+i)+(46*max(0,q-.55)*2);y=lp(80,400,q);dotv(im,x,y,2+i%3,VC[5])
        if i%3==0:puff(im,x,lp(60,225,q),14,.8*(1-q))
    return im
# ---------- side things
def fan(im,t,x,y,spin):
    I=Image.fromarray(im);d=ImageDraw.Draw(I);ol=(14,10,14);d.rectangle((x-3,y+36,x+3,452),fill=(96,110,120),outline=ol);d.line((x-1,y+38,x-1,450),fill=(200,212,216));d.ellipse((x-24,446,x+24,460),fill=(66,78,88),outline=ol);d.ellipse((x-22,446,x+18,454),fill=(120,136,146));im[:]=np.array(I)
    ex,ey=20,42;cv2.ellipse(im,(x,y),(ex+2,ey+2),0,0,360,ol,-1);cv2.ellipse(im,(x,y),(ex,ey),0,0,360,(40,52,62),-1)
    for j in range(4):
        a=t*spin*17+j*math.pi/2
        for w in np.linspace(-.32,.32,7):cv2.line(im,(x,y),(int(x+(ex-3)*math.cos(a+w)),int(y+(ey-4)*math.sin(a+w))),(236,130,60) if w<.1 else (190,84,34),2)
    for r_ in(.35,.62,.84):cv2.ellipse(im,(x,y),(int(ex*r_),int(ey*r_)),0,0,360,(150,168,176),1)
    for a in np.arange(0,math.pi*2,math.pi/8):cv2.line(im,(x,y),(int(x+ex*math.cos(a)),int(y+ey*math.sin(a))),(150,168,176),1)
    cv2.ellipse(im,(x,y),(ex,ey),0,0,360,(216,228,230),2);cv2.ellipse(im,(x,y),(5,7),0,0,360,(230,236,236),-1);cv2.ellipse(im,(x,y),(5,7),0,0,360,ol,1)
def fanscene(t,a,m,n):
    im=ROOM.copy();k=ss(t,m-.1,n+.5);shadow(im,96,452,56,8);shadow(im,160,456,80,8);shadow(im,248,452,60,8);md=MATED if t>n+.05 else MATE;q=md[int(max(0,t-n)*7)%12] if md is MATED else cyc(MATE,t,4);pv(im,STAND[int(t*5)%8],66,264,.95);pv(im,q,246,264,.95,tint=(VC[2],.18*k));bathp(im,t,84,298)
    r=np.random.default_rng(8);sp=ss(t,a+.05,a+.45)
    for i in range(78):                          # same cloud, new address
        b=(t*r.uniform(.20,.34)+r.uniform())%1;x0=lp(66,60,r.random())+r.uniform(-28,70);y=lp(318,96,b**.8)+6*math.sin(t*3+i);x=x0+40*b*r.uniform(-1,1)+k*(118+30*r.random())*min(1,b*2.4)+sp*14;puff(im,x,y,r.uniform(9,18),.80*min(1,b*6)*(1-b)**.5);(dotv(im,x+4,y,1+i%2) if i%2 else 0)
    for i in range(14):
        w=(t*1.7+i*.171)%1;x=int(lp(30,300,w));y=130+(i*47)%190+int(4*math.sin(x/18+i));L_=14+i%4*7
        if sp>.4:cv2.line(im,(x,y),(min(W-1,x+L_),y-1),(236,240,232),1)
    fan(im,t,int(lp(-40,40,ss(t,a-.05,a+.22))),206,1);return im
def moved(im,t,gone,pal,al=1.,lidk=None,hoodk=None,cl_=0.,sink=None,x=TX-68,y=TY+6,dy=0):
    shadow(im,x+76,y+166,82,8)
    if hoodk is not None:paste(im,HOOD,x,lp(-260,-34+dy,hoodk))
    if gone<1:
        bathp(im,t,x,y-int(330*gone*gone),pal,al)
        if cl_>0:cloud(im,t,cl_,cx=x+75,sink=sink,n=60)
        if lidk is not None:paste(im,LID,x,lp(-60,y-6,lidk))
        if sink is not None:
            for i in range(16):b=(t*1.5+i/16)%1;s=1 if i%2 else -1;xx=x+75+s*(70-16*b);dotv(im,xx,lp(y+30,222,b),2,VC[5])
    return im
HOODY=222
def plate(v,x0,y0,x1,y1,s,pal,u,side,t,seed=0):
    """named wall, slides in from a side; u 0..1"""
    if u<=0:return
    dx=int((1-u)*side*290);h,w=y1-y0,x1-x0;yy,xx=np.mgrid[0:h,0:w].astype(float);row=(yy//9).astype(int);fx=(xx+(row%2)*13)%26;fy=yy%9;r=np.random.default_rng(seed+3);c_=r.uniform(-.07,.07,(12,14))[row%12,((xx+(row%2)*13)//26).astype(int)%14];vv=.52+c_-.0012*xx+.12*(fy<2)-.16*((fx<1.4)|(fy<1))+.02*NZ[:h,:w];b=ramp(np.clip(vv,0,.99),pal,.8);b[0]=b[-1]=(14,8,14);b[:,0]=b[:,-1]=(14,8,14);b[1]=np.clip(b[1].astype(int)+60,0,255)
    if h>=22:
        I=Image.fromarray(b);d=ImageDraw.Draw(I);d.fontmode='1';f=VT(32);W_=int(d.textlength(s,font=f));z=(w-W_)//2;d.rectangle((z-6,h//2-10,z+W_+5,h//2+9),fill=(24,14,22));d.text((w//2,h//2),s,font=f,fill=(255,246,226),anchor='mm');b=np.array(I)
    X0=x0+dx;a,e=max(0,X0),min(VW,X0+w)
    if e>a:v[y0+4:y1+4,a:e]=(v[y0+4:y1+4,a:e]*.4).astype(np.uint8);v[y0:y1,a:e]=b[:,a-X0:e-X0]
PL=[('REMOVE IT',344,390,'2a0c10 5a1a1c 8e302a be4e3a e27a56 f8b48a ffe6cc'),('SWAP IT',302,338,'06281e 0e4a34 1c7450 36a072 64c896 a0e6be e0fcec'),('LID + EXTRACTION',266,296,'2a1206 5a2a0a 8e4a10 c0701a e69a30 f8c058 fff6cc'),('CHANGE THE WORK',236,260,'0c1236 1a2660 2e4490 4a6cba 74a0dc a8ccf2 eaf6ff'),('MASK',223,230,'0a1018 1c2c3c 3a566e 688ca2 aac4d0 e0eef2 ffffff')]
STBG=cache('c_st.pkl',lambda:bgd('120a18 1e1228 2e1c3c 462c54 6a4672',9,(150,160,110)))
def stack(t,T0):
    """T0: five landing times"""
    v=STBG[20:20+VH,15:15+VW].copy();d=FRONT[0];o=np.zeros((H,W,3),np.uint8);o[:VH,:VW]=v;put(o,d['im'],d['m'],135,150+int(round(1.5*math.sin(t*3))),.49);v[:]=o[:VH,:VW];v[231:]=STBG[251:251+VH-231,15:15+VW]
    # bath at the bottom
    o=np.zeros((H,W,3),np.uint8);o[:VH,:VW]=v;paste(o,TANK[:2],60,392);liquid(o,t,60,392,VIO);v[:]=o[:VH,:VW]
    r=np.random.default_rng(11);dn=[1.,.62,.40,.22,.12,0.];tops=[p[1] for p in PL];ld=[t>x for x in T0]
    for i in range(110):
        q=(t*r.uniform(.22,.40)+r.uniform())%1;u=r.random();x=r.uniform(70,204)+10*math.sin(q*9+i);y=lp(410,168,q);a=.8*min(1,q*8);ok=True
        for j,(s,y0,y1,p) in enumerate(PL):
            if ld[j] and y<y1 and u>dn[j+1]:ok=False
        if ok:
            if i%2:puff(v,x,y,r.uniform(7,13),a)
            else:dotv(v,x,y,2,VC[5])
    for j,(s,y0,y1,p) in enumerate(PL):plate(v,18,y0,252,y1,s,hx(p),ss(t,T0[j]-.16,T0[j]),1 if j%2 else -1,t,j)
    return v
def countscene(t):
    im=(ROOM*.40).astype(np.uint8);k=t-c['count'];bathp(im,t);cloud(im,t,.55,left=-.6,n=40);d=WORK[0];J=np.zeros_like(im);m=pv(J,d,HX,HY,.95);l=(J@np.array([.3,.59,.11]))/255.;im[cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0]=(140,190,250);im[m]=ramp(np.clip(l*.9-.04,0,.99),hx('10143a 1a2456 28387a 3c56a0 5a80c4 88b0e0 c0dcf6'),.9)[m]
    a=LUNGW[0];m2=pv(np.zeros_like(im),a,HX,HY,.95);im[cv2.dilate(m2.astype(np.uint8),np.ones((3,3)))>0]=(12,4,20);pv(im,a,HX,HY,.95)
    # the mask stays in colour
    x,y=FC;mm=m&(((X_-x-3)/12)**2+((Y_-y-1)/12)**2<1);im[mm]=J[mm]
    P=bez([(222,306),(226,250),(206,170),(174,136),(x+16,y+4)],40);L2=bez([(x+16,y+4),(x-2,y+4),(x-16,y+20),(x-26,y+48)],20);Q=np.concatenate([P,L2]);n=int(cl(k/1.3)*(len(Q)-1))
    for i in range(0,n,2):p=Q[(i+int(t*20)%2)%len(Q)].astype(int);im[p[1]-1:p[1]+2,p[0]-1:p[0]+2]=VC[1];im[p[1]:p[1]+1,p[0]:p[0]+1]=(255,240,200)
    if 0<n:p=Q[n].astype(int);cv2.circle(im,tuple(int(z) for z in p),6,VC[1],-1);cv2.circle(im,tuple(int(z) for z in p),4,VC[5],-1)
    on=t>c['one'];
    if on:
        u=ss(t,c['one'],c['one']+.12);h=int(26*u);xw=int(x+17);im[int(y)-h-1:int(y)+h+2,xw-4:xw+5]=(16,8,16);im[int(y)-h:int(y)+h+1,xw-3:xw+4]=(250,226,150) if int(t*6)%2 else (255,246,214)
    return im
def change(t,a):
    """short turns: they swap over beside a covered bath"""
    im=ROOM.copy();u=ss(t,a+.25,a+.95);I=Image.fromarray(im);d=ImageDraw.Draw(I);ox,oy=8,96;d.rectangle((ox,oy,ox+88,oy+84),fill=(238,228,204),outline=(20,10,10));d.rectangle((ox,oy,ox+88,oy+10),fill=(60,130,126),outline=(20,10,10))
    for i in range(3):
        for j in range(4):
            on=(i+j+(1 if u>.5 else 0))%2;x,y=ox+6+j*20,oy+16+i*22;d.rectangle((x,y,x+15,y+16),fill=(60,140,90) if on else (70,110,190),outline=(20,10,10));d.rectangle((x+2,y+2,x+13,y+4),fill=(160,220,170) if on else (170,200,250))
    im=np.array(I);b=abs(math.sin(u*math.pi*3))*5;shadow(im,lp(74,-70,u),452,60,8);shadow(im,lp(380,232,u),452,60,8);pv(im,STAND[int(t*5)%8],lp(66,-90,u),264-b,.95);pv(im,MATE[int(t*5)%6],lp(400,226,u),264-b,.95)
    moved(im,t,0,None,1.,1.,1.);return im
def lvl(t):
    hi=lp(0,.95,ss(t,c['cloud']-.3,c['cloud']+.9))
    if t<c['rid']+.25:return hi
    if t<c['swap']:return .95*(1-ss(t,c['rid']+.25,c['rid']+.7))
    if t<c['ifnot']:return lp(.95,.06,ss(t,c['swap']+.25,c['swap']+.8))
    if t<c['change']:return lp(.95,.5,ss(t,c['lid']+.2,c['lid']+.6))-.36*ss(t,c['suck']+.3,c['src']+.5)
    if t<c['dont']:return .10
    return lp(.95,0,ss(t,c['take']+.1,c['away']+.2))
def frame(t):
    if t<c['still']:                             # hook
        v=hookframe(t);LB(v,t,.05,c['by']-.05,'MASK ON','ALL DAY',None,VC[3]);LB(v,t,c['by'],c['still']-.03,"BY 4 O'CLOCK",'',None,VC[3])
    elif t<c['shop']:                            # face
        im=cv2.resize(ROOM[120:380,120:270],(W,H),interpolation=0);im=(im*.8).astype(np.uint8);d=HEAD[int(t*5)%8];pv(im,d,150,262+int(2*math.sin(t*2)));a=c['still'];z=keys(t,[(a,(160,250,1.12)),(c['how'],(166,262,1.2)),(c['shop'],(182,312,1.55))]);v=tiltv(im,*z,5*math.sin((t-a)*2.6)*(1-.6*ss(t,c['how'],c['how']+.4)));v=ghostv(v,1-.7*ss(t,c['how'],c['how']+.5),t);LB(v,t,a,c['how']-.03,'STILL DIZZY','',None,RED);LB(v,t,c['how'],c['shop']-.05,'HOW IS IT','GETTING IN?',None,VC[3])
    elif t<c['allday']:                          # open bath
        a=c['shop'];im=workscene(t,dip=300-22*math.cos((t-a)*2.6));v,p=view(im,*keys(t,[(a,(160,270,1.12)),(c['clean'],(196,300,1.42)),(c['allday'],(214,300,1.72))]));LB(v,t,a+.05,c['clean']-.03,'AN OPEN BATH','OF SOLVENT',p(200,318) if t<c['clean'] else None,VC[3]);LB(v,t,c['clean'],c['allday']-.05,'FOR CLEANING','METAL',None,VC[3])
    elif t<c['look']:                            # the invisible cloud
        a=c['allday'];k=ss(t,a+.1,c['cloud']+.6);im=workscene(t,cl_=k);o=im;v,p=view(o,*keys(t,[(a,(206,290,1.45)),(c['look'],(150,250,1.10))]));LB(v,t,a,c['cloud']-.03,'ALL DAY LONG','',None,VC[3]);LB(v,t,c['cloud'],c['look']-.04,'A CLOUD','YOU CAN\'T SEE',None,VC[3]);gauge(v,t,lvl(t),t0=c['cloud'])
    elif t<c['gap']:                             # edge of the mask
        a=c['look'];im=(cv2.resize(ROOM[200:340,30:110],(W,H),interpolation=0)*.6).astype(np.uint8);d=EDGE[0];pv(im,d,150,260);r=np.random.default_rng(3)
        for i in range(34):
            q=(t*r.uniform(.4,.7)+r.uniform())%1;x=lp(-20,108,q)+5*math.sin(i+t*4);y=lp(r.uniform(330,470),318+r.uniform(-34,40),q);puff(im,x,y,r.uniform(7,14),.75*math.sin(math.pi*q));dotv(im,x,y,2)
        v,p=view(im,*keys(t,[(a,(170,250,1.12)),(a+.5,(150,280,1.3)),(c['gap'],(128,306,1.75))]));LB(v,t,a,c['gap']-.04,'LOOK AT THE','EDGE OF THE MASK',None,VC[3]);gauge(v,t,lvl(t))
    elif t<c['filt']:
        a=c['gap'];up=.55*ss(t,a+.05,a+.4)+.45*ss(t,c['lifts']-.1,c['lifts']+.25);im=sealscene(t,up);v,p=view(im,*keys(t,[(a,(150,270,1.14)),(c['beard'],(146,300,1.26)),(c['filt'],(150,306,1.42))]));LB(v,t,a,c['beard']-.04,"THERE'S A GAP",'',p(124,318),VC[3],366);LB(v,t,c['beard'],c['filt']-.04,'HIS BEARD','LIFTS THE SEAL',p(70,322),VC[3],366);gauge(v,t,lvl(t))
    elif t<c['thru']-.12:
        a=c['filt'];f=.10+.92*ss(t,a+.1,c['fullc']+.45);th=ss(t,c['walks'],c['walks']+.45);im=filterscene(t,f,th);v,p=view(im,*keys(t,[(a,(150,214,1.12)),(c['fullc'],(150,250,1.12)),(c['walks'],(150,262,1.12)),(c['thru'],(150,310,1.25))]));LB(v,t,a,c['fullc']-.04,'THE FILTER','IS FILLING UP',None,VC[3]);LB(v,t,c['fullc'],c['walks']-.03,"ONCE IT'S FULL",'',None,RED);LB(v,t,c['walks'],c['thru']-.14,'VAPOUR WALKS','',None,RED);gauge(v,t,lvl(t))
    elif t<c['fresh']:
        a=c['thru']-.12;b=a+.42
        if t<b:v,p=view(lungscene(t,ss(t,a-.2,b)),*keys(t,[(a,(150,236,1.25)),(b,(150,290,1.35))]))
        else:v,p=view(alvscene(t),*keys(t,[(b,(150,240,1.14)),(c['fresh'],(150,262,1.3))]))
        LB(v,t,a,c['fresh']-.04,'STRAIGHT','THROUGH',None,RED);gauge(v,t,lvl(t))
    elif t<c['boss']:                            # out of the vapour first
        a=c['fresh'];im=YARD.copy();u=ss(t,a-.1,a+.75);d=FRESH[int((t-a)*5)%8];x=lp(40,176,u);r=np.random.default_rng(4)
        for i in range(16):
            w=(t*.8+i*.137)%1;xx=int(lp(300,-30,w));y=60+(i*53)%260+int(5*math.sin(xx/20+i));cv2.line(im,(max(0,xx),y),(max(0,xx+18+i%3*8),y-1),(250,255,252),1)
        pv(im,d,x,300,.92)
        for i in range(22):
            q=(t*r.uniform(.6,1.)+r.uniform())%1
            if r.random()>1.05*ss(t,a+.5,a+1.3):puff(im,x-20-90*q+r.uniform(-20,40),lp(300,150,q)+r.uniform(-50,60),r.uniform(5,10),.7*(1-q))
        v,p=view(im,*keys(t,[(a,(120,262,1.12)),(c['boss'],(168,232,1.26))]));LB(v,t,a,c['boss']-.05,'FIRST','FRESH AIR',None,GRN)
    elif t<c['but']:                             # the tempting answer
        a=c['boss'];b=c['buy'];im=ROOM.copy();flip(im,t);bathp(im,t,30,294);cloud(im,t,.95,cx=105,left=.1);d=BOSS[int(t*5)%6];x=int(lp(290,214,ss(t,a-.05,a+.3)));shadow(im,x+8,452,60,8);pv(im,d,x,264,.95);hx_,hy_=hand(d,.95,x,264,1);pv(im,MSK[0],hx_+4,hy_-26+2*math.sin(t*5),.62)
        for i in range(6):an=i*math.pi/3+t*2;cv2.line(im,(int(hx_+4+30*math.cos(an)),int(hy_-26+26*math.sin(an))),(int(hx_+4+37*math.cos(an)),int(hy_-26+32*math.sin(an))),(255,240,170),2)
        v,p=view(im,*keys(t,[(a,(170,250,1.12)),(b,(150,230,1.3)),(c['but'],(150,226,1.36))]));gauge(v,t,lvl(t));LB(v,t,a,b-.03,'THE BOSS SAYS','',None,GOLD)
        if t>b:q=card(v,t-b,'BUY HIM A','BETTER MASK',326);cross(v,t-c['but']+.36,*q)
    elif t<c['fan']:
        a=c['but'];im=countscene(t);x,y=FC;v,p=view(im,*keys(t,[(a,(206,296,1.55)),(a+.35,(206,290,1.5)),(c['one'],(142,170,1.55)),(c['face'],(142,160,1.7)),(c['face']+.35,(x+6,y+14,2.6)),(c['fan'],(x+6,y+14,2.75))]));LB(v,t,a+.02,c['one']-.03,'COUNT THE WALLS','TO HIS LUNGS',None,VC[3]);LB(v,t,c['one'],c['face']-.03,'ONE','',p(x+17,y+20),RED);LB(v,t,c['face'],c['fan']-.05,"AND IT'S ON",'HIS FACE',None,RED);gauge(v,t,lvl(t))
    elif t<c['back']:
        a=c['fan'];im=fanscene(t,a,c['moves'],c['nextm']);v,p=view(im,*keys(t,[(a,(130,262,1.12)),(c['moves'],(150,250,1.10)),(c['back'],(182,226,1.36))]));LB(v,t,a,c['moves']-.03,'A FAN?','',None,GOLD);LB(v,t,c['moves'],c['back']-.05,'JUST MOVES IT TO','THE NEXT MAN',None,RED);gauge(v,t,lvl(t))
    elif t<c['change']:                          # at the source
        im=ROOM.copy();x=TX-68
        if t<c['rid']:moved(im,t,0,None,cl_=.95);cam=(150,300,lp(1.2,1.32,ss(t,c['back'],c['rid'])))
        elif t<c['swap']:g=ss(t,c['rid']+.28,c['rid']+.62);moved(im,t,g,None,cl_=.95*(1-g));cam=(150,280,1.18)
        elif t<c['ifnot']:
            g=ss(t,c['swap']+.2,c['swap']+.6);moved(im,t,0,None if t<c['swap']+.3 else SAFE,cl_=.95*(1-g));cam=(152,300,1.5)
            if t>c['swap']+.3:                    # clean sparkle
                for i in range(9):q=(t*1.3+i/9)%1;xx,yy=104+(i*37)%110,322-int(26*q);s=int(3*math.sin(math.pi*q));cv2.line(im,(xx-s,yy),(xx+s,yy),(224,255,236),1);cv2.line(im,(xx,yy-s),(xx,yy+s),(224,255,236),1)
        else:
            lk=ss(t,c['lid']+.05,c['lid']+.32)**2;hk=ss(t,c['suck']-.16,c['suck']+.16);op=t<c['lid']+.3;moved(im,t,0,None,lidk=lk if t>c['lid'] else None,hoodk=hk if hk>0 else None,cl_=.95*(1-.45*lk) if hk<.9 else .75*(1-.55*ss(t,c['src'],c['change'])),sink=(x+75,206) if hk>.9 else None);cam=keys(t,[(c['ifnot'],(150,290,1.2)),(c['suck'],(152,270,1.18)),(c['src'],(156,262,1.2)),(c['change'],(156,286,1.55))])
        dx,dy=shake(t-c['lid']-.31,6);v,p=view(im,cam[0]+dx,cam[1]+dy,cam[2])
        LB(v,t,c['back'],c['rid']-.03,'GO BACK','TO THE BATH',None,VC[3]);LB(v,t,c['rid'],c['swap']-.03,'1. CAN YOU','GET RID OF IT?',None,GRN);LB(v,t,c['swap'],c['ifnot']-.05,'2. CAN YOU USE','SOMETHING SAFER?',None,GRN);LB(v,t,c['ifnot'],c['lid']-.02,'IF NOT','',None,GOLD);LB(v,t,c['lid'],c['suck']-.02,'3. PUT A LID','ON IT',None,GRN);LB(v,t,c['suck'],c['change']-.04,'SUCK FUMES AWAY','WHERE THEY START',None,GRN);gauge(v,t,lvl(t))
    elif t<c['last']:
        a=c['change'];im=change(t,a);v,p=view(im,*keys(t,[(a,(150,230,1.28)),(c['last'],(150,236,1.14))]));LB(v,t,a,c['last']-.04,'4. CHANGE THE','WAY THEY WORK',None,GRN);gauge(v,t,lvl(t))
    elif t<c['dont']:                            # five walls
        a=c['last'];T0=[a+.04+.10*i for i in range(4)]+[c['comes']+.12];v=stack(t,T0);h=min([t-x for x in T0 if t>=x] or [9]);dx,dy=[int(z) for z in shake(h,5)];v=np.roll(np.roll(v,dx,1),dy,0)
        LB(v,t,a+.05,c['wears']-.03,'5. THE MASK','COMES LAST',None,VC[3],26);LB(v,t,c['wears'],c['wall']-.03,'HE STILL','WEARS IT',None,GRN,26);LB(v,t,c['wall'],c['dont']-.05,"IT'S THE",'LAST WALL',None,RED,26)
        if t>c['wall'] and int(t*6)%2:v[221:223,16:254]=v[230:232,16:254]=(255,240,170)
    elif t<c['take']:                            # burying him in masks
        a=c['dont'];im=ROOM.copy();cloud(im,t,.95,cx=150,n=70);d=FRONT[0];pv(im,d,150,262+int(1.5*math.sin(t*3)))
        for i,(x,y,r_,s) in enumerate(((62,410,-14,.95),(236,402,16,1.),(150,440,4,1.1),(94,470,-30,1.1),(212,474,24,1.1),(40,350,30,.8),(262,338,-20,.8))):
            q=t-a-.05-.12*i
            if q>0:u=min(1,q/.22);yy=lp(-70,y,u*u)-(12*abs(math.sin((q-.22)*14))*math.exp(-9*(q-.22)) if q>.22 else 0);put(im,MSK[0]['im'],MSK[0]['m'],x,yy,s,r_+(1-u)*80)
        v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['take'],(150,262,1.22))]));v=ghostv(v,.4,t);LB(v,t,a,c['take']-.05,"DON'T DRESS",'THE MAN',None,RED,70);gauge(v,t,lvl(t))
    else:                                        # the bath goes, the room is steady
        a=c['take'];g=ss(t,a+.15,a+.85);im=ROOM.copy();flip(im,t);shadow(im,96,452,62,9);shadow(im,226+190*g,456,82*(1-g*.5)+1,8);x=TX+200*g;tk=np.zeros((H,W+240,3),np.uint8)
        if g<1:
            paste(im,TANK[:2],x,TY)
            if x<W-4:liquid(im,t,x,TY,CLR)
            cloud(im,t,.95*(1-g),cx=x+75)
        if g>.95:                                # clear air, sun dust
            for i in range(18):q=(t*.2+i*.137)%1;xx,yy=int(120+(i*61)%170),int(lp(340,90,q));im[yy:yy+1+i%2,xx:xx+1+i%2]=(255,232,170)
        pv(im,STAND[int(t*5)%8],HX+4,HY,.95);v,p=view(im,*keys(t,[(a,(196,280,1.35)),(a+.8,(150,262,1.12)),(DUR,(150,262,1.10))]));LB(v,t,a,DUR-.30,'TAKE THE POISON','AWAY',None,GRN);gauge(v,t,lvl(t),14,322)
        if t>DUR-.26:
            w=(t-DUR+.26)/.26;v=mosaic(v if w<.4 else hookframe(0.),1-abs(2*w-1))
    return cuts(v,t,C,CUTL)
CUTL=['still','shop','look','gap','filt',c['thru']-.12,c['thru']+.30,'fresh','boss','but','fan','back','swap','ifnot','change','last','dont','take']
if __name__=='__main__':main('lastwall',frame,DUR,sys.argv)
