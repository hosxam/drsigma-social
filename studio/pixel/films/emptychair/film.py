import sys;sys.path.insert(0,'/home/claude/px/vid/emptychair')
from air import *
import kit;_b=kit._b
C,DUR=cues('emptychair',dict(touched=('he touched',0,-.08),met=('and he',0,-.05),so=('so how',0,-.06),back=('go back',0,-.10),girl=('a little',0,-.08),fever=('with a',0,-.05),red=('red eyes',0,-.05),cough=('and a',0,-.02),every=('every cough',0,-.06),big=('the big',0,-.06),tiny=('but the',0,-.08),float=('so they',0,-.05),home=('and when',0,-.08),stayed=('they stayed',0,-.05),now=('now he',0,-.08),breath=('and he breathes',0,-.05),all=('all it',0,-.06),without=('without the',0,-.08),nine=('more than',0,-.05),touch=('you dont',0,-.04),closed=('in a',0,-.06),two=('for up',0,-.05),sus=('so if',0,.16),move=('move before',0,-.05),mask=('a mask',0,-.08),iso=('an airborne',0,-.08),shut=('with a door',0,-.05),n95=('an n95',0,-.08),nobody=('and nobody',0,-.08),until=('until its',0,-.05),chair=('the chair',0,-.08),air=('the air',0,-.05)),tail=1.0)
c=C;VI=(150,80,250);TEAL=(20,150,138)
RM,RW,ME,GI,WK,LA,IO,TE,KD,ST_,SEC,LIN,VR=[ld(n) for n in('roomM','roomW','men','girlM','walk','lapse','iso','ten','kid','staff','sec','lining','virus')]
def spr(v,q,x,y,al=None):
    a,m=q[0],q[1];h,w=m.shape;x0,y0=int(round(x-w/2)),int(round(y-h/2));ya,yb,xa,xb=max(0,y0),min(v.shape[0],y0+h),max(0,x0),min(v.shape[1],x0+w)
    if ya>=yb or xa>=xb:return
    s=(slice(ya-y0,yb-y0),slice(xa-x0,xb-x0));D=(slice(ya,yb),slice(xa,xb));k=m[s]
    if al is not None:k=k&(BY8[D]<(al if np.isscalar(al) else al[s]))
    v[D][k]=a[s][k]
def mid(t,who=(),g=1.,p=None,mins=45,hz=(.30,.66),bk=1.,on=None,behind=True):
    """the waiting room, close"""
    im=RM['im'].copy();zb=RM['z'].copy();clock(im,MD,mins)
    for d,T in who:stick(im,zb,d,MD,T)
    haze(im,RM,zb,t,hz[0],hz[1]*g);p=pos(t) if p is None else p
    if g>0:specks(im,zb,MD,p,t,g,on=on)
    if bk>0:bokeh(im,t,bk*g)
    return im,zb
def wide(t,who=(),g=1.,dr=0,mins=0,R_=RW,on=None,sun=SUN,door=True):
    im=R_['im'].copy();zb=R_['z'].copy();clock(im,WD,mins)
    if door:
        i=min(6,max(0,int(round(dr*6))));stick(im,zb,RW['doors'][i],WD)
    for d,T in who:stick(im,zb,d,WD,T)
    haze(im,R_,zb,t,.30,.66*g);specks(im,zb,WD,pos(t),t,g,on=on,sun=sun);return im
def roomair(v,t,t0,mins,left=1.,x=64,y=34):
    """the score : how long this air has been standing here"""
    if t<t0:return
    y=int(lp(-56,y,ss(t,t0,t0+.15)));w,h=142,44
    if y<4:return
    v[y+3:y+h+3,x+3:x+w+3]=(6,6,12);v[y-1:y+h+1,x-1:x+w+1]=(10,8,18);v[y:y+h,x:x+w]=(24,16,44);v[y:y+2,x:x+w]=VI
    cx,cy=x+22,y+23;cv2.circle(v,(cx,cy),16,(10,8,18),-1);cv2.circle(v,(cx,cy),15,(236,230,244),-1);a=mins/120*360
    if a>1:cv2.ellipse(v,(cx,cy),(13,13),-90,0,a,(150,80,250),-1)
    an=math.radians(a-90);cv2.line(v,(cx,cy),(int(cx+12*math.cos(an)),int(cy+12*math.sin(an))),(30,20,50),2);cv2.circle(v,(cx,cy),2,(30,20,50),-1)
    txt(v,(x+44,y+9),'ROOM AIR',SK,(190,160,240));s='2 HOURS' if mins>=119.5 else '%d MIN'%int(mins) if mins<60 else '1H %02d'%int(mins-60);txt(v,(x+44,y+29),s,VT(32),(250,240,255),'lm')
RMP=proj(MD,np.array([-.38,.27,.30]))    # where his nose is when he sits
def drops_burst(t,ts,n,seed,mouth,cam=MD):
    """big drops : throw, fall, splash. returns list of (x,y,r,state)"""
    o=[];r=np.random.default_rng(seed)
    for i in range(n):
        a=math.radians(r.uniform(-34,26));s=r.uniform(.9,2.5);vz=r.uniform(-.45,.55);R=r.uniform(1.8,4.2);q=t-ts-r.uniform(0,.12);G_=4.6
        if q<=0:continue
        vx,vy=s*math.cos(a),s*math.sin(a);T=(vy+math.sqrt(vy*vy+2*G_*(mouth[1]-FL)))/G_;f=min(q,T);X=np.array([mouth[0]+vx*f*.78,mouth[1]+vy*f-.5*G_*f*f,mouth[2]+vz*f]);o.append((proj(cam,X),R,q-T,(vx,vy-G_*f)))
    return o
def jet(t,shots,mouth,n=900):
    """tiny specks : each belongs to one cough, rides the jet, then joins the room air"""
    P=pos(t);on=np.zeros(NP);r=np.random.default_rng(77);sh=r.integers(0,len(shots),NP);a=np.radians(r.normal(-2,17,NP));v=r.uniform(.5,2.6,NP);w=r.normal(0,.22,NP);dl=r.uniform(0,.22,NP)
    q=t-np.array(shots)[sh]-dl;k=q>0;e=(1-np.exp(-np.clip(q,0,9)*2.6))/2.6;J=np.stack([mouth[0]+v*np.cos(a)*e*1.25,mouth[1]+v*np.sin(a)*e+.05*e,mouth[2]+w*v*e],1)+(P-P0-DR*t)*np.clip(q,0,1)[:,None]*.5
    s=np.clip(q/3.2,0,1)[:,None];s=s*s*(3-2*s);on[k]=np.clip(q[k]*9,0,1);return J*(1-s)+P*s,on
MTH=np.array([-.50,-.035,.30])
SHOTS=[c['every']+.12,c['every']+.74,c['big']+.15]
def cidx(t,s,n=5,d=.42):
    q=(t-s)/d;return int(q*n) if 0<=q<1 else None
KB=cv2.resize(cv2.resize(RM['im'][60:460],(38,65),interpolation=cv2.INTER_AREA),(W,H),interpolation=1);KB=ramp(np.clip(KB@np.array([.3,.59,.11])/255*1.25,0,.99),hx('0e1430 18244a 223a62 2e5676 4a7c86 8a9c86 dcb478 ffdc94'),.9)
def kidface(t,f,g=1.,burst=None,fever=0.):
    im=KB.copy();bokeh(im,t,.8,8,12);q=KD[f];dy=int(round(1.6*math.sin(t*3.1)));m=np.roll(q['m'],dy,0);a=np.roll(q['im'],dy,0);im[m]=a[m]
    if fever>0:
        gl=np.clip(.45*fever*(1+.25*math.sin(t*9))*np.exp(-(((X_-150)/120)**2+((Y_-300)/95)**2)),0,1);k=m&(BY8<gl);im[k]=(im[k]*.62+np.array([240,60,60])*.38).astype(np.uint8)
    im=np.ascontiguousarray(im);return im
def shine(im,ms,t):
    """wet red eyes : small glints that slide"""
    for sx in(112,188):
        p=(t*.9+sx*.01)%1;y=int(226+3*math.sin(t*3));cv2.line(im,(sx-9,y+8),(sx+7,y+9),(255,226,226),1)
def facespray(im,t,ts):
    q=t-ts
    if q<0 or q>1.6:return
    r=np.random.default_rng(3);L=np.zeros((H,W,3))
    for i in range(170):
        a=r.uniform(0,6.283);s=r.uniform(60,340);e=(1-math.exp(-q*3.2))/1.4;x=150+math.cos(a)*s*e*.9;y=322+math.sin(a)*s*e+160*q*q*(i%15==0);z=1+q*1.6*r.uniform(.3,1)
        if not(4<x<W-5 and 4<y<H-5):continue
        if i%15==0:spr(im,VR['drops'],x,y,VR['drops'][2]);continue
        y,x=int(y),int(x);b=1.2*(1-q/1.8);L[y-1:y+2,x]+=VIO*b;L[y,x-1:x+2]+=VIO*b;L[y,x]+=HOT*b
        if i%3==0:L[y-2:y+3,x-2:x+3]+=PNK*.4*b
    im[:]=scr(im,L)
def rewind(v,t,k):
    """tape running backwards"""
    r=np.random.default_rng(int(t*30))
    for i in range(4):
        y=int((t*-340+i*130)%VH);h=int(r.integers(8,26));s=int(r.integers(-22,22)*k);v[y:y+h]=np.roll(v[y:y+h],s,1);v[y:y+2]=np.clip(v[y:y+2].astype(int)+90,0,255)
    v[::3]=(v[::3]*.80).astype(np.uint8)
    for i in range(2):
        x=26+i*20;p=np.array([(x+18,40),(x,52),(x+18,64)]);cv2.fillPoly(v,[p+3],(10,8,16));cv2.fillPoly(v,[p],(250,240,226))
def macro(t):
    """inside the light, at the scale of the drops"""
    a=c['tiny'];im=MAC.copy();s=((X_*.8+Y_*.62+t*4)/46)%1;k=(s<.52)&(BY8<.30+.12*np.sin(t*.8+Y_/70));im[k]=np.clip(im[k]*.80+np.array([255,196,120])*.20,0,255).astype(np.uint8)
    L=np.zeros((H,W,3));r=np.random.default_rng(12)
    for i in range(130):
        x=(r.uniform(0,W)+t*r.uniform(-6,14)+6*math.sin(t*1.1+i))%(W-8)+4;y=(r.uniform(0,H)+t*r.uniform(-9,6)+5*math.sin(t*.9+i*2))%(H-8)+4;y,x=int(y),int(x);b=.35+.5*(math.sin(t*3+i)*.5+.5);L[y,x]+=HOT*b;L[y,x-1:x+2]+=VIO*b*.7;L[y-1:y+2,x]+=VIO*b*.7
    im=scr(im,L);bokeh(im,t,1.2,3,10)
    # tiny ones hang : a thin coat of water with virus inside
    for i,(x,y,z) in enumerate(TINY):
        px_=x+9*math.sin(t*.9+i*1.9);py=y+8*math.sin(t*1.2+i*2.7)-3*(t-a);w=.35+math.exp(-((t-a-.55-(y/520)*.35)/.2)**2);px_+=(1 if x>120 else -1)*10*w*(z=='mid')
        spr(im,VR[z][int(t*7+i*3)%12],px_,py)
        if z=='big':spr(im,(GLS[0],GLS[1]),px_,py,GLS[2])
        else:spr(im,VR['dropm' if z=='mid' else 'drops'][:2],px_,py,(VR['dropm' if z=='mid' else 'drops'][2]-.45)*1.1)
    # heavy ones drop straight through
    for j,(x,t0,k) in enumerate(((78,.02,'drop'),(236,.30,'dropm'),(40,.55,'dropm'),(206,.95,'drop'))):
        q=t-a-t0
        if 0<q<1.4:
            y=-60+120*q+760*q*q
            if y<H+60:
                for g_ in range(1,4):spr(im,VR[k][:2],x,y-g_*(9+34*q),.20/g_)
                spr(im,VR[k][:2],x,y,.55+.45*VR[k][2]);[spr(im,VR['sm'][(u*5+int(t*9))%12],x+dx,y+dy) for u,(dx,dy) in enumerate(((-12,4),(9,-9),(6,16)) if k=='drop' else ((-3,2),))]
    return im
_n=108;_y,_x=np.mgrid[0:_n,0:_n]-_n/2+.5;_q=np.hypot(_x,_y)/52;_g=np.clip((_q-.62)/.36,0,1);GLS=[ramp(np.clip(.30+.6*_q**3+.1*(_x+_y)/75,0,.99),hx('3a68b8 5e98d8 96c8f0 d4f0ff ffffff'),.8),_q<1,_g*.95]
_s=np.hypot((_x+22)/15,(_y+27)/8)<1;GLS[0][_s]=(255,255,255);GLS[2]=np.where(_s,1.,GLS[2]);_e=(_q>.965)&(_q<1);GLS[0][_e]=(190,226,255);GLS[2]=np.where(_e,1.,GLS[2])
TINY=[(150,236,'big'),(62,120,'mid'),(246,96,'mid'),(250,330,'mid'),(52,372,'mid'),(120,70,'sm'),(196,150,'sm'),(98,300,'sm'),(214,410,'sm'),(150,372,'sm'),(30,226,'sm'),(276,220,'sm')]
MAC=bgd('100c26 1c1640 2c2460 40387e 5c5496',31,(80,60,150))
# ---- breathing in
_pl=np.r_[0,np.cumsum(np.linalg.norm(np.diff(SEC['path'],axis=0),axis=1))]
def along(u):u=np.clip(u,0,1)*_pl[-1];return np.stack([np.interp(u,_pl,SEC['path'][:,0]),np.interp(u,_pl,SEC['path'][:,1])],-1)
def inhale(t,ts):
    im=SEC['im'].copy();L=np.zeros((H,W,3));r=np.random.default_rng(6);q=t-ts
    for i in range(210):       # room air outside the face, drawn to the nostril
        x0,y0=r.uniform(196,296),r.uniform(40,470);k=np.clip(q*1.1-r.uniform(0,1.5),0,1)**1.6;x=x0+(262-x0)*k+3*math.sin(t*2+i);y=y0+(222-y0)*k+4*math.sin(t*1.7+i*2);yi,xi=int(cl(y,3,H-4)),int(cl(x,3,W-4))
        if SEC['m'][yi,xi] or k>=1:continue
        b=.45+.5*(math.sin(t*4+i)*.5+.5);L[yi,xi]+=HOT*b;L[yi,xi-1:xi+2]+=VIO*b*.8;L[yi-1:yi+2,xi]+=VIO*b*.8
    n=150;u=(q*1.15-r.uniform(0,1.1,n));ok=(u>0)&(u<1);P=along(u)+r.normal(0,2.3,(n,2))
    for (x,y),k in zip(P,ok):
        if not k:continue
        x,y=int(x),int(y)
        if 3<x<W-4 and 3<y<H-4:L[y,x]+=HOT*1.1;L[y,x-1:x+2]+=PNK*.8;L[y-1:y+2,x]+=PNK*.8;L[y-2:y+3,x-2:x+3]+=VIO*.28
    im=scr(im,L)
    for i,d in enumerate((0,.10,.22)):
        u=q*1.05-.04-d
        if 0<u<1:x,y=along(u);spr(im,VR['sm'][int(t*12+i*4)%12],x+2*math.sin(t*9+i),y)
    return im,along(cl(q*1.05-.08))
CIL=[(x,k) for k in range(2) for x in range(2,300,4)]
def lining(t,ts):
    q=t-ts;im=LIN['im'].copy();top=lambda x:276+4*math.sin(x*.05+1)
    LD=[(150,.10,'big'),(72,.24,'mid'),(236,.30,'mid'),(32,.42,'mid'),(196,.48,'mid'),(278,.55,'mid'),(112,.58,'mid')]
    for x,d,z in LD:      # cells take it in and light up
        k=q-d-.18
        if k>0:
            i=LIN['lab'][300,int(x)]
            for j in(-1,0,1):
                w=(LIN['lab']==i+j);R=k*150-abs(j)*16;s=w&(Y_<276+R)&(BY8<.62);im[s]=(im[s]*.45+np.array([170,80,255])*.55).astype(np.uint8)
    im=np.ascontiguousarray(im)
    for x,k in CIL:
        a=math.sin(t*9-x*.06+k)*5;y=top(x);p=[(x,int(y)),(int(x+a*.4),int(y-9)),(int(x+a),int(y-17-k*2))];cv2.polylines(im,[np.array(p,np.int32)],False,(120,40,80),2);cv2.polylines(im,[np.array(p,np.int32)],False,(255,190,206) if k else (232,140,170),1)
    L=np.zeros((H,W,3));r=np.random.default_rng(2)
    for i in range(110):
        x=int((r.uniform(0,W)+t*r.uniform(-30,10))%(W-8))+4;y=int((r.uniform(0,270)+t*r.uniform(10,46))%262)+3;b=.4+.4*math.sin(t*3+i);L[y,x]+=HOT*b;L[y,x-1:x+2]+=VIO*b;L[y-1:y+2,x]+=VIO*b
    im=scr(im,L)
    for i,(x,d,z) in enumerate(LD):
        k=ss(q,d-.35,d+.18);h=34 if z=='big' else 15;spr(im,VR[z][int(t*(9 if k<1 else 1)+i)%12],x+14*(1-k)*math.sin(q*8+i),lp(-50,top(x)-h+6,k))
    return im
# ---- ten people
TBG=bgd('0c0a22 16123a 221c54 32286e',14,(150,220,120))
def ten(t):
    im=TBG.copy();p=pos(t);w0=c['nine']+.08
    for j,y in enumerate((226,374)):cv2.ellipse(im,(150,y),(122,13),0,0,360,(8,6,20),-1);cv2.ellipse(im,(150,y-1),(120,11),0,0,360,(58,44,110),-1);cv2.ellipse(im,(150,y-1),(120,11),0,0,360,(120,96,190),1)
    order=[2,6,0,8,4,5,1,7,9,3];L=np.zeros((H,W,3))
    for i,d in enumerate(TE):
        x=60+(i%5)*45;y=172+148*(i//5);k=order.index(i);q=t-w0-k*.105;last=k==9;a=d['im'];by=0
        if q>0 and (not last or (q>.25 and math.sin(t*23)>.35)):
            pal=hx('1a0838 3a1470 5e28a8 8a48dc b67cf8 dcb4ff f8ecff');v=np.clip(d['v']/255.*.95+.10,0,.99);a=pal[np.clip((v*7+BY8[:116,:60]*.8).astype(int),0,6)]
            if q<.16:a=255-(255-a)//3
            by=-3*math.sin(math.pi*cl(q/.2));gl=np.exp(-(((X_-x)/22)**2+((Y_-y)/50)**2));L+=gl[...,None]*VIO*(.42+.5*math.exp(-q*6))
        elif not last or q<=0:a=(a*.82).astype(np.uint8)
        d2=(a,d['m']);spr(im,d2,x,y+by+(.8*math.sin(t*2.4+i)))
    im=scr(im,L)
    fk=ss(t,c['without'],c['without']+.8);specks(im,np.full((H,W),-99.),MD,p,t,.9*fk,lit=np.random.default_rng(1).random(NP)<.4);return im
# ---- isolation room
EXH=np.array([.82,1.47,-1.19])
def flowpts():
    g=[(-1.55,-.35,-.10),(-1.0,-.30,-.18),(-.52,-.25,-.20),(-.1,-.05,-.25),(.30,.35,-.45),(.65,.95,-.85),(.82,1.42,-1.17)];return [np.array(g)+np.array([0,dy,dz])*w for dy,dz,w in((0,0,1),(.45,.12,1),(-.38,.18,1))]
def isolate(t):
    da=1-ss(t,c['shut']+.10,c['shut']+.42);im=IO['room']['im'].copy();zb=IO['room']['z'].copy();stick(im,zb,IO['door'][int(round(da*6))],IS,raw=True);
    r=np.random.default_rng(5);n=260;u=(t*.42+r.uniform(0,1,n))%1;m0=np.array([.62,.10,-.05])+r.normal(0,.10,(n,3));e=EXH+r.normal(0,.09,(n,3))*[1,1,0];b=np.array([.75,.75,-.5])+r.normal(0,.30,(n,3));u=u[:,None];p=m0*(1-u)**2+2*u*(1-u)*b+e*u*u
    q=proj(IS,p);L=np.zeros((H,W,3))
    for (x,y,_),k in zip(q,u[:,0]):
        x,y=int(x),int(y)
        if 3<x<W-4 and 3<y<H-4:b_=min(1,k*8)*min(1,(1-k)*8);im[y-1:y+2,x-1:x+2]=(im[y-1:y+2,x-1:x+2]*(1-.45*b_)+np.array([130,60,220])*.45*b_).astype(np.uint8);L[y,x]+=HOT*b_*.8
    im=scr(im,L)
    for j,P in enumerate(flowpts()):   # inward arrows
        if da<.05 and j>0:continue
        Q=proj(IS,P)[:,:2];B_=bez([tuple(x) for x in Q],60)
        for k in range(4):
            u=((t*.55+k/4+j*.12)%1)*.86+.02;a,b=B_[int(u*58)],B_[min(59,int(u*58)+5)];d=b-a;d/=np.linalg.norm(d)+1e-6;nr=np.array([-d[1],d[0]]);tip=b+d*5
            for co,th in(((8,60,90),7),((60,214,240),3)):cv2.line(im,tuple(np.int32(a)),tuple(np.int32(b)),co,th)
            T_=np.array([tip+d*3,b+nr*7,b-nr*7],np.int32);cv2.fillPoly(im,[T_],(60,214,240));cv2.polylines(im,[T_],True,(8,60,90),1)
    im=np.ascontiguousarray(im);i=int(t*3)%4;stick(im,zb,IO['g'][i],IS,raw=True);stick(im,zb,IO['n'][i],IS,raw=True);return im
SBG=cv2.resize(cv2.resize(IO['room']['im'][40:420],(30,52),interpolation=cv2.INTER_AREA),(W,H),interpolation=1);SBG=ramp(np.clip(SBG@np.array([.3,.59,.11])/255*.86,0,.99),hx('0a2030 103448 1a5060 2c707c 549498 8cbcba c4dedA'),.9)
def staff(t):
    a=c['n95'];l=a+.34;on=t>=l;im=SBG.copy();k='on' if on else 'off'
    if on and l+.55<t<l+.68:k='onb'
    dy=int(round(1.4*math.sin(t*2.6)));f,m=ST_[k];M_=np.float32([[1,0,0],[0,1,dy]]);m_=np.roll(m,dy,0);a_=np.roll(f,dy,0);im[m_]=a_[m_]
    if not on:
        q=ss(t,a+.02,l);f,_=ST_['on'];mk=ST_['mk'];s=lp(1.9,1.,q);put(im,f,mk,150+lp(120,0,q),260+lp(170,0,q)+dy,s,lp(-28,0,q))
    im=np.ascontiguousarray(im);ed=np.roll(cv2.dilate(ST_['mk'].astype(np.uint8),np.ones((3,3)),iterations=2)>0,dy,0)&~np.roll(ST_['mk'],dy,0)
    if on:
        w=(np.arctan2(Y_-280-dy,X_-156)/6.283+t*.9)%1;k=ed&((w<.35)|(t<l+.5));im[k]=(80,240,170)
    L=np.zeros((H,W,3));r=np.random.default_rng(8)       # specks come at her and slide round the mask
    for i in range(170):
        u=(t*r.uniform(.25,.5)+r.uniform())%1;an=r.uniform(0,6.283);R=lp(230,72 if on else 60,u**.8)+(26*u if on else 0)*math.sin(i);an2=an+(u**3)*1.6;x=int(156+math.cos(an2)*R);y=int(280+math.sin(an2)*R)
        if 4<x<W-5 and 4<y<H-5:b=min(1,u*6)*min(1,(1-u)*7);L[y,x]+=HOT*b;L[y,x-1:x+2]+=PNK*b*.8;L[y-1:y+2,x]+=PNK*b*.8;L[y-2:y+3,x-2:x+3]+=VIO*b*.35
    return scr(im,L)
# ---- the old room, door shut
def _door():
    im=ramp(np.clip(.42+.05*noise(H,W,20,8)+.04*noise(H,W,1.5,9)-.0006*(X_-60),0,.99),hx('10203a 1a3050 284868 3a6484 5a86a2 86aabc bccfd6'),.8);d=(X_>34)&(X_<266);v=.50+.07*np.sin(X_*1.1+5*noise(H,W,(40),3)+Y_*.02)+.05*noise(H,W,1.2,4)-.12*(X_>200)*((X_-200)/66);wd=ramp(np.clip(v,0,.99),hx('2c140c 4a2214 6a341c 8a4a28 aa643a c68452 e2aa78'),.8);im[d]=wd[d]
    fr=((X_>22)&(X_<=34))|((X_>=266)&(X_<278));im[fr]=ramp(np.clip(.62-.2*(X_>200)+.03*noise(H,W,2,5),0,.99),hx('4a4650 7a7480 aaa4ac d2ccd0 f2eef0'),.7)[fr]
    for x in(34,266,22,278):im[:,x-1:x+1]=(18,12,22)
    g=(X_>62)&(X_<238)&(Y_>66)&(Y_<336);b=(X_>54)&(X_<246)&(Y_>58)&(Y_<344)&~g;im[b]=ramp(np.clip(.55+.3*((X_<62)|(Y_<66))-.25*((X_>238)|(Y_>336)),0,.99),hx('3a4456 5c687c 8a96a8 bcc6d2 eef4f8'),.6)[b];im[(X_>53)&(X_<247)&(Y_>57)&(Y_<345)&~b&~g]=(14,10,20)
    return im,g
DRI,DRG=_door()
def oldroom(t):
    a,u=c['nobody'],c['until'];k=ss(t,u+.05,c['chair']-.30);mins=lp(50,120,k);on=np.clip((1.02-k*1.05-CO)*6,0,1);r,_=mid(t,(),1-.85*k,mins=mins,hz=(.30,.66*(1-k)),bk=0,on=on);im=DRI.copy();src=np.roll(r,(42,8),(0,1));im[DRG]=(src[DRG]*.93).astype(np.uint8)
    s=((X_+Y_*.6)%150);gl=DRG&(((s>40)&(s<58))|((s>64)&(s<69)))&(BY8<.32);im[gl]=np.clip(im[gl].astype(int)+70,0,255);im=np.ascontiguousarray(im)
    f=ss(t,a+.02,a+.22);an=9*math.exp(-max(0,t-a-.2)*2.2)*math.sin((t-a)*11);S_=SIGN;put(im,S_[0],S_[1],150+an*.8,lp(-60,152,f),1.,an);return im,mins,k
def _sign():
    s=np.zeros((130,190,3),np.uint8);m=np.zeros((130,190),bool);cv2.line(s,(95,2),(30,42),(230,220,200),2);cv2.line(s,(95,2),(160,42),(230,220,200),2);m|=s.any(-1);s[40:124,8:182]=(24,10,16);m[40:124,8:182]=True;b=ramp(np.clip(.62-.18*(Y_[:80,:170]/80)+.04*noise(80,170,2,3),0,.99),hx('7a0c1c a81828 cc2836 e44648 f4766c'),.7);s[42:122,10:180]=b;s[46:118,14:176][[0,1,-1,-2]]=(255,236,226);s[46:118,14:16]=(255,236,226);s[46:118,174:176]=(255,236,226);txt(s,(95,66),'DO NOT',VT(32),(255,250,244),'mm');txt(s,(95,96),'ENTER',VT(32),(255,250,244),'mm');return s,m
SIGN=_sign()
def waitchip(v,t,t0):
    x,y,w,h=48,34,174,44;y=int(lp(-56,y,ss(t,t0,t0+.15)))
    if t<t0 or y<4:return
    v[y+3:y+h+3,x+3:x+w+3]=(6,6,12);v[y:y+h,x:x+w]=(16,28,36);v[y:y+2,x:x+w]=GOLD;f=int(t*3)%2;hx0,hy=x+20,y+23
    P=np.array([(-9,-14),(9,-14),(1,0),(9,14),(-9,14),(-1,0)])+[hx0,hy];cv2.fillPoly(v,[P],(210,230,236));cv2.polylines(v,[P],True,(240,190,70),2);k=((t-t0)*.35)%1;cv2.fillPoly(v,[np.array([(-7+int(4*k),-10+int(8*k)),(7-int(4*k),-10+int(8*k)),(0,0)])+[hx0,hy]],(236,170,60));cv2.fillPoly(v,[np.array([(-7,13),(7,13),(0,13-int(9*k))])+[hx0,hy]],(236,170,60))
    txt(v,(x+42,y+9),'LAB RESULT',SK,(170,200,206));txt(v,(x+42,y+29),'WAITING'+'.'*(int(t*4)%4 if f>=0 else 0),VT(32),(255,220,130),'lm')
def frame(t):
    t=float(t)
    if t<c['back']:
        q=cl((t+.21)/.56);i=int(round(q*12));sit=t>.36
        if t<c['touched']+.1:d=ME['drop'][i] if not sit else ME['sit'][int(1.5+1.5*math.sin(t*2.6))]
        elif t<c['met']-.05:d=ME['sit'][int(1.5+1.5*math.sin(t*2.6))]
        elif t<c['so']:d=ME['look'][min(2,int((t-c['met']+.05)/.09))]
        else:d=ME['look'][2 if t<c['so']+.9 else 1]
        g=.12+.88*ss(t,.26,.42);p=push(pos(t),(-.55,-.2,.3),t-.28,.34);p=p if t<c['so'] else push(p,(-.42,.28,.3),(t-c['so'])*.6,-.16,.5)
        im,_=mid(t,((d,None),),g,p);
        if .28<t<.62:R=(t-.28)*620;k=np.abs(np.hypot(X_-150,(Y_-330)*1.1)-R)<5;k&=BY8<.55*(1-(t-.28)/.34);im[k]=(214,160,255)
        sx,sy=shake(t-.30,5);v,p=view(im,*[a+b for a,b in zip(keys(t,[(0,(122,262,1.14)),(.30,(120,268,1.20)),(c['touched']-.1,(122,262,1.28)),(c['touched']+.35,(142,318,1.95)),(c['met']-.02,(146,320,2.0)),(c['met']+.35,(184,300,1.40)),(c['so']-.05,(180,292,1.40)),(c['so']+.75,(130,204,1.80)),(c['back'],(128,200,2.0))]),(sx,sy,0))])
        LB(v,t,.05,c['touched']-.08,'THE ROOM','WAS EMPTY',None,VI);LB(v,t,c['touched'],c['met']-.05,'HE TOUCHED','NOTHING',None,VI);LB(v,t,c['met'],c['so']-.05,'HE MET','NOBODY',None,VI);LB(v,t,c['so'],c['back']-.04,'SO HOW DID HE','CATCH MEASLES?',None,RED)
    elif t<c['girl']:
        q=t-c['back'];who=[]
        if q<.32:who=[(ME['drop'][int(12*(1-q/.32))],None)]
        elif q<.62:who=[(ME['back'][int(q*22)%8],((q-.32)*3.6,0,0))]
        k=ss(t,c['back']+.1,c['girl']-.22);im,_=mid(c['back']-q*4,who,1-.75*k,mins=lp(45,0,k),bk=0);v,p=view(im,*keys(t,[(c['back'],(150,250,1.14)),(c['back']+.35,(160,230,1.2)),(c['back']+.75,(196,96,2.2)),(c['girl'],(196,92,2.5))]));rewind(v,t,1.);LB(v,t,c['back']+.04,c['girl']-.05,'GO BACK','45 MINUTES',None,GOLD,300)
    elif t<c['fever']:
        im,_=mid(t,((GI['mom'][int(t*2.4)%4],None),(GI['sit'][int(t*7)%6],None)),0,mins=0,hz=(.32,0.),bk=0);v,p=view(im,*keys(t,[(c['girl'],(150,268,1.14)),(c['fever'],(122,280,1.5))]));LB(v,t,c['girl']+.02,c['fever']-.05,'A LITTLE GIRL','SAT THERE',p(114,300),RED)
    elif t<c['every']:
        a=c['cough']+.14;i=cidx(t,a,5,.55);f=[3,4,5,6,7][i] if i is not None else (2 if (t*.62)%1>.95 else 1 if (t*.62)%1>.92 else 0)
        im=kidface(t,f,fever=ss(t,c['fever']+.1,c['fever']+.5));facespray(im,t,a+.12);sx,sy=shake(t-a-.1,6);v,p=view(im,*[u+w for u,w in zip(keys(t,[(c['fever'],(150,250,1.16)),(c['red']-.05,(150,244,1.22)),(c['red']+.25,(150,222,2.15)),(c['cough']-.12,(150,222,2.25)),(c['cough']+.10,(150,270,1.25)),(c['every'],(150,274,1.3))]),(sx,sy,0))])
        LB(v,t,c['fever']+.02,c['red']-.05,'A FEVER','',None,RED);LB(v,t,c['red'],c['cough']-.05,'RED EYES','',None,RED);LB(v,t,c['cough'],c['every']-.03,'AND A COUGH','',None,RED)
    elif t<c['tiny']:
        f=GI['sit'][int(t*5)%6]
        for s in SHOTS+[c['big']+.95]:
            i=cidx(t,s-.10)
            if i is not None:f=GI['cough'][i]
        J,on=jet(t,SHOTS+[c['big']+.95],MTH);im,zb=mid(t,((GI['mom'][int(t*2.4)%4],None),(f,None)),1.,J,0,(.32,0.),0,on);BD=[]
        for j,s in enumerate(SHOTS+[c['big']+.95]):BD+=drops_burst(t,s,15,20+j,MTH)
        for (x,y,z),R,dn,(vx,vy) in BD:
            if dn<0:
                x2,y2=x-vx*3.4,y+vy*3.4;cv2.line(im,(int(x),int(y)),(int(x2),int(y2)),(96,160,226),max(1,int(R*.7)));_b(im,x,y,R,hx('1a3a80 3a74c4 74b4f0 c0e4ff ffffff'),(14,20,56))
            else:
                k=cl(dn/.16);cv2.ellipse(im,(int(x),int(y)),(int(2+R*1.7*k),int(1+R*.65*k)),0,0,360,(26,30,74),-1);cv2.ellipse(im,(int(x),int(y)),(int(2+R*1.7*k),int(1+R*.65*k)),0,0,360,(84,124,196),1)
                if dn<.2:
                    for s_ in(-1,1):im[int(cl(y-8*math.sin(k*3),1,H-2)),int(cl(x+s_*9*k,1,W-2))]=(200,230,255)
        sx,sy=(0,0)
        for s in SHOTS:u=shake(t-s,3.5);sx+=u[0];sy+=u[1]
        v,p=view(im,*[u+w for u,w in zip(keys(t,[(c['every'],(128,262,1.30)),(c['every']+.9,(146,272,1.42)),(c['big'],(152,290,1.34)),(c['big']+.7,(180,372,1.55)),(c['tiny'],(184,330,1.45))]),(sx,sy,0))])
        LB(v,t,c['every']+.02,c['big']-.05,'EVERY COUGH','THROWS OUT DROPS',None,VI);LB(v,t,c['big'],c['tiny']-.05,'THE BIG ONES','FALL TO THE FLOOR',None,BLU,40)
    elif t<c['home']:
        im=macro(t);v,p=view(im,*keys(t,[(c['tiny'],(150,262,1.14)),(c['float'],(150,250,1.34)),(c['home'],(150,240,1.62))]));LB(v,t,c['tiny']+.02,c['float']-.05,'THE TINY ONES ARE','TOO LIGHT TO FALL',None,VI);LB(v,t,c['float'],c['home']-.05,'SO THEY FLOAT','',None,VI)
    elif t<c['now']:
        a=c['home'];k=(t-a+.05)/1.22;who=[];dr=ss(t,a-.05,a+.35)*(1-ss(t,a+1.18,a+1.46))
        if k<1:
            z=lp(.10,-2.05,k);x=lp(-.42,-.02,ss(k,0,.62));i=int(t*11)%8;who=[(WK['mu'][i],(x+.12,0,z-.12)),(WK['gu'][(i+2)%8],(x-.20,0,z+.10))]
        J,on=jet(t,SHOTS,MTH);P=pos(t);w=push(P,(x if k<1 else 0,-.2,z if k<1 else -1.5),.3,.12,.35) if k<1 else P;im=wide(t,who,1.,dr,0);v,p=view(im,*keys(t,[(a,(166,270,1.22)),(a+.9,(192,262,1.34)),(c['stayed'],(160,262,1.20)),(c['now'],(118,270,1.6))]))
        roomair(v,t,c['stayed']-.12,lp(0,3,ss(t,c['stayed'],c['now'])));LB(v,t,a+.02,c['stayed']-.05,'SHE WENT HOME','',None,RED);LB(v,t,c['stayed'],c['now']-.05,'THE DROPS STAYED','',None,VI)
    elif t<c['breath']:
        a=c['now'];i=int(cl((t-a-.12)/.55)*12);d=ME['drop'][i] if t<a+.67 else ME['sit'][2];im,_=mid(t,((d,None),),1.,push(pos(t),(-.55,-.2,.3),t-a-.5,.3));sx,sy=shake(t-a-.55,4);v,p=view(im,*[u+w for u,w in zip(keys(t,[(a,(128,250,1.2)),(c['breath'],(130,212,1.95))]),(sx,sy,0))]);roomair(v,t,a-9,lp(3,45,ss(t,a-.05,a+.5)));LB(v,t,a+.02,c['breath']-.05,'NOW HE','SITS DOWN',None,VI)
    elif t<c['all']+.10:
        a=c['breath'];im,h=inhale(t,a-.18);v,p=view(im,*keys(t,[(a,(206,226,1.45)),(a+.45,(216,232,1.75)),(a+.85,(160,300,1.7)),(c['all']+.1,(152,420,1.9))]));LB(v,t,a+.02,c['all']+.04,'HE BREATHES IN','',None,VI,40)
    elif t<c['without']:
        a=c['all']+.10;im=lining(t,a);v,p=view(im,*keys(t,[(a,(150,210,1.18)),(c['without'],(150,262,1.75))]));LB(v,t,a+.02,c['without']-.04,"THAT'S ALL",'IT TAKES',None,RED)
    elif t<c['touch']:
        a=c['without'];im=ten(t);v,p=view(im,*keys(t,[(a,(150,250,1.17)),(c['nine'],(150,258,1.10)),(c['touch'],(150,262,1.15))]));LB(v,t,a+.02,c['nine']-.05,'NO VACCINE, NO','PAST MEASLES',None,GOLD);LB(v,t,c['nine'],c['touch']-.03,'MORE THAN 9 IN 10','CATCH IT',None,VI)
    elif t<c['closed']:
        a=c['touch'];im,_=mid(t,((ME['sit'][int(1.5+1.5*math.sin(t*2.6))],None),),1.);v,p=view(im,*keys(t,[(a,(126,250,1.2)),(c['closed'],(128,236,1.36))]));B=card(v,t-a-.02,'YOU HAVE TO','TOUCH SOMEONE',262);cross(v,t-a-.50,*B)
    elif t<c['sus']:
        a=c['closed'];k=ss(t,a+.15,c['two']+.75);k=lp(k,cl((t-a-.15)/(c['two']+.6-a)),.6);i=min(9,int(k*9.99));R_=LA[i];on=np.clip((1.18-k*.70-CO)*5,0,1);im=wide(t*1.6,(),1-.35*k,0,120*k,R_,on,R_['sun'],False);v,p=view(im,*keys(t,[(a,(150,262,1.14)),(c['sus'],(136,262,1.32))]));roomair(v,t,a-9,120*k);LB(v,t,a+.02,c['two']-.05,'IN A CLOSED ROOM','',None,VI);LB(v,t,c['two'],c['sus']-.05,'UP TO','2 HOURS',None,VI)
    elif t<c['mask']:
        a=c['sus'];s=a+.75;i=cidx(t,s,5,.5);f=[3,4,5,6,7][i] if i is not None else (1 if (t*.7)%1>.93 else 0);im=kidface(t,f,fever=.6);facespray(im,t,s+.1);v,p=view(im,*keys(t,[(a,(150,240,1.24)),(c['mask'],(150,252,1.36))]));waitchip(v,t,c['move']-.05);LB(v,t,a+.02,c['move']-.05,'SUSPECT MEASLES?','',None,RED);LB(v,t,c['move'],c['mask']-.05,"DON'T WAIT",'FOR THE LAB',None,GOLD)
    elif t<c['iso']:
        a=c['mask'];l=a+.32;f=0 if t<l else 9 if l+.35<t<l+.47 else 8;im=kidface(t,f,fever=.5)
        if t<l:
            q=ss(t,a-.02,l);K=KD[8];put(im,K['im'],K['mk'],150+lp(190,0,q),260+lp(120,0,q),lp(1.8,1.,q),lp(-30,0,q))
        k=t-l
        if 0<=k<.3:cv2.ellipse(im,(150,308),(int(74+90*k),int(46+70*k)),0,0,360,(200,250,255),2)
        sx,sy=shake(k,4);v,p=view(im,*[u+w for u,w in zip(keys(t,[(a,(150,262,1.4)),(c['iso'],(150,254,1.26))]),(sx,sy,0))]);LB(v,t,a+.02,c['iso']-.05,'A MASK','ON THE CHILD',None,TEAL)
    elif t<c['n95']:
        a=c['iso'];im=isolate(t);s=c['shut']+.40;sx,sy=shake(t-s,4);v,p=view(im,*[u+w for u,w in zip(keys(t,[(a,(180,268,1.12)),(c['shut']-.05,(172,272,1.18)),(c['shut']+.30,(118,290,1.62)),(c['n95'],(124,286,1.55))]),(sx,sy,0))]);LB(v,t,a+.02,c['shut']-.05,'AIRBORNE','ISOLATION ROOM',None,TEAL);LB(v,t,c['shut'],c['n95']-.05,'DOOR SHUT','',None,TEAL)
    elif t<c['nobody']:
        a=c['n95'];im=staff(t);sx,sy=shake(t-a-.34,4);v,p=view(im,*[u+w for u,w in zip(keys(t,[(a,(150,250,1.14)),(a+.5,(154,268,1.30)),(c['nobody'],(154,266,1.38))]),(sx,sy,0))]);LB(v,t,a+.02,c['nobody']-.05,'AN N95','FOR THE STAFF',None,TEAL)
    elif t<c['chair']:
        a=c['nobody'];im,mins,k=oldroom(t);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['chair'],(150,240,1.30))]));roomair(v,t,c['until']-.05,mins,x=114,y=300);LB(v,t,a+.02,c['until']-.05,'NOBODY SITS','IN THE OLD ROOM',None,RED);LB(v,t,c['until'],c['chair']-.05,'UNTIL ITS AIR','HAS CLEARED',None,TEAL)
    else:
        a=c['air'];e=DUR-.34;who=[]
        if t>=e:who=[(ME['drop'][int(min(4,(t-e)/.34*4.5))],None)]
        elif t>e-.62:q=(e-t)/.62;who=[(ME['back'][int(-t*13)%8],(q*1.5,0,0))]
        g=.30+.70*ss(t,a-.02,a+.30);g*=1-.80*ss(t,DUR-.35,DUR);im,_=mid(t,who,g,push(pos(t),(-.55,-.3,.3),t-a,.22),bk=1.);v,p=view(im,*keys(t,[(c['chair'],(130,330,1.75)),(a-.05,(136,322,1.62)),(a+.55,(150,262,1.16)),(DUR,(150,262,1.14))]));LB(v,t,c['chair']+.02,a-.05,'THE CHAIR','WAS EMPTY',None,VI,40);LB(v,t,a,DUR-.12,"THE AIR WASN'T",'',None,VI)
    return cuts(v,t,C,['back','girl','fever','every','tiny','home','now','breath',c['all']+.10,'without','touch','closed','sus','iso','n95','nobody','chair'])
if __name__=='__main__':main('emptychair',frame,DUR,sys.argv)
