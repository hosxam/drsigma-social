import sys;sys.path.insert(0,'/home/claude/px');sys.path.insert(0,'/home/claude/px/vid/plumankle')
from mic import *
C,DUR=cues('plumankle',dict(twice=('and twice',0,-.05),doc=('the doctor',0,-.06),four=('four spots',0,-.04),cancel=('and cancels',0,-.06),care=('is that',0,-.06),go=('go back',0,-.12),lands=('he lands',0,-.08),side=('side of',0,-.05),rolls=('and it',0,-.05),out=('on the outside',0,-.10),strap=('a strap',0,-.08),pull=('gets pulled',0,-.02),tear=('and some',0,-.05),lig=('thats a',0,-.10),small=('small blood',0,-.12),so=('so blood',0,-.05),plum=('thats your',0,-.12),tells=('it tells',0,-.10),dont=('it doesnt',0,-.06),bone=('bone answers',0,-.12),press=('press the',0,-.12),tip=('tip of',0,-.05),each=('each ankle',0,-.04),two=('two spots',0,-.14),one=('one on',0,-.12),does=('does the',0,-.10),steps=('and can',0,-.10),hurts=('bone hurts',0,-.10),cant=('or he',0,-.05),both=('he does',0,-.10),feel=('and he can',0,-.05),brk=('then a',0,-.12),nopic=('so no',0,-.12),nocast=('no cast',0,-.08),brace=('a brace',0,-.14),move=('and get',0,-.06),purple=('purple is',0,-.12),let=('let him',0,-.14)),tail=1.0)
c=C;C['xr']=c['cant']+.72;C['m1']=c['four']+.36;C['zin']=c['strap']-.02;C['loop']=DUR-.62
CK=['doc','m1','cancel','care','go','lands','rolls','out','zin','small','plum','tells','bone','press','each','two','one','does','steps','hurts','both','brk','nopic','brace','purple','let','loop']
TL=(20,150,138);PUP=(150,52,176);HOT=(236,70,58)
SKN=LD('skin');BN=LD('bone');SOK=LD('sock');PRS=LD('press');BRA=LD('brace');ROL=LD('roll');LGF=LD('lig');TRN=LD('turn');JMP=LD('jump');WKB=LD('walkb');WKR=LD('walkr')
RM=room();PIT=pitch();TUR=turf();INK=ink();INK2=ink((150,260,120));COR=corridor();FRM=form();PLM=plum(44);BLF=blades(190,455,540,26,64,3,[(40,140,70),(84,180,84),(24,96,60),(130,214,110)]);BLB=blades(260,350,440,20,60,4,[(30,112,62),(60,154,74),(20,84,56)])
XFL=xfilm(BN['L'],None,SKN['L'][0]['m']);RND=RM.copy()
SPT=dict(latb=(.2608,-.8075,-.0314),latt=(.273,-.8295,-.0173),medb=(.221,-.8029,-.0184),medt=(.2186,-.8249,.0147),mt5=(.278,-.8655,.065),nav=(.203,-.8495,.0555))
def _pj():
    U=1/.10805035
    def rot(y,p):y,p=np.radians([y,p]);return np.array([[1,0,0],[0,np.cos(p),-np.sin(p)],[0,np.sin(p),np.cos(p)]])@np.array([[np.cos(y),0,np.sin(y)],[0,1,0],[-np.sin(y),0,np.cos(y)]])
    cam=dict(L=(rot(-76,5),np.array([.245,-.752,.016])*U),M=(rot(72,5),np.array([.232,-.752,.020])*U));o={}
    for k,p in SPT.items():R,q=cam['L' if k in('latb','latt','mt5') else 'M'];a=R@(np.array(p)*U-q)*140;o[k]=(150+a[0],260-a[1])
    return o
XY=_pj()
# parts of the bone that count: part ids 100 tib,101 fib,104 navicular,113 mt5
def _marks():
    o={};
    for k,s,pid,side in(('latb','L',101,1),('medb','M',100,-1)):
        m=BN[s]['part']==pid;tipk='latt' if s=='L' else 'medt';y1=int(XY[tipk][1]);g=np.zeros((H,W),bool)
        for y in range(y1-74,y1-3):
            q=np.flatnonzero(m[y])
            if len(q):e=q[-1] if side>0 else q[0];a,b=sorted((e,e-side*9));g[y,a:b+1]=m[y,a:b+1]
        o[k]=g
        x,y=XY[tipk];o[tipk]=m&(np.hypot(X_-x,(Y_-y)*1.05)<15)
    x,y=XY['mt5'];o['mt5']=(BN['L']['part']==113)&(np.hypot(X_-x-1,Y_-y)<14);x,y=XY['nav'];o['nav']=(BN['M']['part']==104)&(np.hypot(X_-x-2,Y_-y)<15);return o
MRK=_marks()
def view_(im,k):return view(im,*k)
def mark(im,k,t,on=1.,col=(255,206,60),mask=None):
    """glowing patch on the bone"""
    if on<=0:return
    m=MRK[k] if mask is None else MRK[k]&mask;u=.5+.5*math.sin(t*10);hi=np.array(col)*(.80+.20*u);g=(im[m].astype(float).mean(-1,keepdims=True)/200);im[m]=np.clip(hi*(.55+.55*g),0,255).astype(np.uint8);e=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m
    if mask is not None:e&=mask
    im[e]=(255,250,214) if u>.4 else (90,30,20);r=cv2.dilate(m.astype(np.uint8),np.ones((9,9)))>0;r&=~m&~e&(DM<.35+.3*u)
    if mask is not None:r&=mask
    im[r]=col
def dim(im,k=.45):return (im*k).astype(np.uint8)
def hist(im,d,off=(10,12)):
    sh=np.roll(np.roll(d['m'],off[1],1),4,0)&~d['m']&(Y_<CY_);im[sh]=(im[sh]*.72).astype(np.uint8)
def rm(t,hr=None):
    im=RM.copy();clock(im,252,118,5+30/60+t/3600 if hr is None else hr);r=np.random.default_rng(8)
    for i in range(20):x=(r.uniform(0,W)+t*r.uniform(-4,4))%W;y=(r.uniform(0,340)+t*r.uniform(2,7))%340;im[int(y),int(x)]=(255,255,236)
    return im
def ank(t,d,bg=None,hr=None):im=rm(t,hr) if bg is None else bg;hist(im,d);shadow(im,170,437,120,7,.55);paste(im,d,0,0);return im
def through(t,d,s,bg=None,al=.62):
    """skin frame with the bones showing through it (never over the doctor's hand)"""
    im=ank(t,d,bg);b=BN[s];k=b['m']&(d['part']==9);im[k]=np.clip(im[k]*(1-al)+b['im'][k]*al*1.10,0,255).astype(np.uint8);e=(cv2.dilate(b['m'].astype(np.uint8),np.ones((3,3)))>0)&~b['m']&(d['part']==9);im[e]=(im[e]*.6).astype(np.uint8);return im,d['part']==9
def pfr(k,q,hold=9.):
    """press frame: q seconds after the finger starts to move"""
    d=PRS[k];i=0 if q<.05 else 1 if q<.10 else 2 if q<.15 else 3 if (q-.15)%.42<.24 else 2
    if q>hold:i=1
    return d[i]
def gauge(v,t,n,t0=-9,y=24,hot=False):
    yy=int(lp(-40,y,ss(t,t0,t0+.15)));w,h=150,30;x=14
    if yy<0:return
    v[yy+3:yy+h+3,x+3:x+w+3]=(6,8,12);v[yy:yy+h,x:x+w]=(12,30,34);v[yy:yy+2,x:x+w]=(255,206,60);txt(v,(x+8,yy+16),'SPOTS',VT(32),(226,244,236),'lm')
    for i in range(4):
        a=(x+82+i*18,yy+16);on=i<n;cv2.circle(v,a,7,(4,10,12),-1);cv2.circle(v,a,6,(255,206,60) if on else (44,72,74),-1)
        if on:v[a[1]-3:a[1]-1,a[0]-3:a[0]-1]=(255,248,214)
def stepch(v,t,n,done,y=28,x=150):
    w,h=106,64;v[y+4:y+h+4,x+4:x+w+4]=(10,8,14);v[y:y+h,x:x+w]=(12,30,34);v[y:y+3,x:x+w]=(70,226,160) if done else (255,206,60);txt(v,(x+w//2,y+18),'STEPS',VT(32),(226,244,236),'mm')
    for i in range(4):
        a=x+10+i*23;v[y+34:y+56,a:a+19]=(44,196,132) if i<n else (36,62,64);txt(v,(a+10,y+45),str(i+1),VT(32),(255,255,255) if i<n else (90,122,122),'mm')
def tick(v,x,y,k,s=1.):
    P=[(x,y),(x+6*s,y+7*s),(x+19*s,y-10*s)];a=cl(k*2);b=cl(k*2-1);Q=[P[0],(lp(P[0][0],P[1][0],a),lp(P[0][1],P[1][1],a))]+([(lp(P[1][0],P[2][0],b),lp(P[1][1],P[2][1],b))] if b>0 else []);q=np.array(Q).astype(np.int32)
    for w,c_ in((9,(6,30,24)),(6,(44,204,130)),(2,(190,255,214))):cv2.polylines(v,[q],False,c_,w)
def row(v,t,t0,s,y,good=None,x=14):
    if t<t0:return
    k=ss(t,t0,t0+.14);w,h=242,42;xx=int(lp(-w-10,x,k));a,b=max(0,xx),min(VW,xx+w)
    if b<=a:return
    v[y+4:y+h+4,a+(4 if a else 0):min(VW,b+4)]=(8,8,14);col=(44,196,132) if good else (232,58,58);v[y:y+h,a:b]=CREAM[y:y+h,a:b];v[y:y+h,a:min(b,max(a,xx+8))]=col
    if k>.98:
        txt(v,(xx+16,y+h//2),s,VT(32),(22,18,30),'lm')
        if good:tick(v,xx+w-28,y+h//2+1,ss(t,t0+.16,t0+.36))
        else:
            if t>t0+.14:cx,cy=xx+w-22,y+h//2;q=.5+.5*math.sin(t*12);cv2.circle(v,(cx,cy),10,(90,8,20),-1);cv2.circle(v,(cx,cy),8,(244,64,60) if q>.4 else (190,30,44),-1);v[cy-5:cy+2,cx-1:cx+2]=(255,255,255);v[cy+4:cy+6,cx-1:cx+2]=(255,255,255)
def walker(t,t0,fr,per,x=156,back=True):
    """he walks to the left; the corridor slides past, feet stay on the floor"""
    p=((t-t0)/per)%1;n=len(fr);d=fr[int(p*n)%n];sp=140/per;o=int(-(t-t0)*sp)%CWD;im=COR[:,(np.arange(W)+o)%CWD].copy();lo=max(d['L'][1],d['R'][1]);hx_=130;shadow(im,x+2,FLY+1,52,7,.6);paste(im,d,x-hx_,FLY-lo);return im
def twist(im,sc):return im
def film_drop(v,t,t0,x=60,y1=112):
    k=ss(t,t0,t0+.18);y=int(lp(-210,y1,k)+3*math.exp(-max(0,t-t0-.18)*10)*math.sin((t-t0)*60));h,w=XFL.shape[:2];s=max(0,-y);yy=max(0,y)
    if y+h>0:
        v[yy+6:y+h+6,x+6:x+w+6]=(v[yy+6:y+h+6,x+6:x+w+6]*.4).astype(np.uint8);v[yy:y+h,x:x+w]=XFL[s:]
# ---------------------------------------------------------------- the film
def frame(t):
    U=lambda a,b:ss(t,a,b)
    if t<c['doc']:
        i=0 if t<.05 else min(7,int(np.interp(t,[.05,.40],[1,7.99])));d=SOK['on'][i];pul=t>.45 and (t-.45)%.62<.2;im=ank(t,SKN['L'][5 if pul else 6] if i==7 else d)
        if t>.40:glow(im,196,352,66+8*math.sin(t*10),(226,60,190),.34,SKN['L'][6]['m'])
        sx,sy=shake(t-.36,5) if t>.36 else (0,0);cx,cy,z=keys(t,[(0,(150,300,1.13)),(.12,(150,300,1.13)),(.55,(168,338,1.50)),(c['twice'],(168,340,1.52)),(c['doc'],(170,340,1.66))]);v,p=view(im,cx+sx,cy+sy,z)
        LB(v,t,.36,c['twice'],'HIS ANKLE','IS PURPLE',None,PUP,34);LB(v,t,c['twice']+.01,c['doc'],'AND TWICE','ITS SIZE',None,PUP,34)
    elif t<c['cancel']:
        a=c['doc'];q1=c['doc']+.42;q2=c['four']-.02;q3=c['m1']+.02;q4=c['m1']+.34
        if t<c['m1']:k,q=('latb',t-q1) if t<q2 else ('mt5',t-q2);cam=keys(t,[(a,(158,318,1.2)),(c['m1'],(166,340,1.42))])
        else:k,q=('medb',t-q3) if t<q4 else ('nav',t-q4);cam=keys(t,[(c['m1'],(142,332,1.35)),(c['cancel'],(140,340,1.45))])
        d=pfr(k,q);im=ank(t,d);n=sum(t>x+.12 for x in(q1,q2,q3,q4));v,p=view(im,*cam)
        if q>.12:
            x,y=p(*XY[k]);r=int(8+60*(q-.12));cv2.circle(v,(x,y),r,(255,226,120),2) if q<.36 else 0
        gauge(v,t,n,a+.05);LB(v,t,a+.02,c['cancel'],'THE DOCTOR','PRESSES 4 SPOTS',None,TL,64)
    elif t<c['care']:
        q=t-c['cancel'];im=np.zeros((H,W,3),np.uint8);fy=lp(-190,78,ss(q,-.05,.14)) if q<.62 else lp(78,340,cl((q-.62)/.20)**2);op=1-ss(q,.86,.98);g=FRM.copy()
        if q>.34:stamp(g,86,96,'CANCEL' if 0 else 'CANCELLED',cl((q-.34)/.09)) if 0 else None
        drawer(im,op,g if q<.86 else None,fy);sx,sy=shake(q-.98,8) if q>.98 else shake(q-.42,5) if q>.42 else (0,0);v,p=view(im,150+sx,262+sy,1.14)
        if .32<q<.86:
            yy=p(0,fy+130)[1]
            if yy<322:stamp(v,135,yy,'CANCELLED',cl((q-.32)/.1))
        LB(v,t,c['cancel']+.05,c['care']-.02,'AND CANCELS','THE X-RAY',None,RED,376)
    elif t<c['go']:
        pul=(t-c['care'])%.5<.18;im=ank(t,SKN['L'][5 if pul else 6]);glow(im,196,352,70,(226,60,190),.34,SKN['L'][6]['m']);v,p=view(im,*keys(t,[(c['care'],(172,344,1.5)),(c['go'],(182,350,2.0))]));LB(v,t,c['care']+.02,c['go'],'IS THAT','CARELESS?',None,RED,34)
    elif t<c['lands']:
        q=(t-c['go'])/(c['lands']-c['go']);hr=5.5-ss(q,.02,.96);i=6-int(round(6*ss(q,.05,.5)))
        d=SKN['L'][i] if q<.55 else SOK['thin'][int(np.interp(q,[.55,.88],[3.99,0]))];im=ank(t,d,None,hr);v,p=view(im,*keys(t,[(c['go'],(156,300,1.12)),(c['lands'],(150,280,1.12))]));o=int(t*420)%VH
        for a,h_ in((o,16),((o+190)%VH,7),((o+330)%VH,26)):s=slice(a,min(VH,a+h_));v[s]=np.roll(v[s],int(8*math.sin(a*.1+t*30)),1);v[s][:, ::1]=np.clip(v[s].astype(int)+26,0,255)
        v[::4]=(v[::4]*.80).astype(np.uint8)
        for j in range(2):x=196+j*24-int(t*30)%5;cv2.fillPoly(v,[np.array([(x+20,30),(x,44),(x+20,58)],np.int32)],(255,255,255));cv2.polylines(v,[np.array([(x+20,30),(x,44),(x+20,58)],np.int32)],True,(20,16,30),1)
        LB(v,t,c['go']+.03,c['lands']-.02,'ONE HOUR','EARLIER',None,GOLD,34)
    elif t<c['rolls']:
        a=c['lands'];hit=c['side']+.02;p_=cl((t-a)/(hit-a));u=np.interp(t,[a,a+.18,hit-.10,hit,hit+.14,c['rolls']-.1],[1,1.3,2.4,3,3.3,4]);US=[0,.33,.66,1,1.33,1.66,2,2.5,3,3.33,3.66,4];i=int(np.argmin(np.abs(np.array(US)-u)));d=JMP[i];im=PIT.copy();gy=458;h=40*(1-p_**1.9);x=lp(196,160,p_)
        r=np.random.default_rng(3)
        bx,by=lp(120,-60,cl((t-a)/.6)),lp(120,190,cl((t-a)/.6)**2)
        shadow(im,x,gy+2,36-10*h/40,7,.5);fx,fy=d['L'];paste(im,d,x-fx,gy-h-fy)
        if bx>-20:
            cv2.circle(im,(int(bx),int(by)),15,(20,16,30),-1);cv2.circle(im,(int(bx),int(by)),13,(236,240,246),-1);w=t*9
            for j in range(5):cv2.circle(im,(int(bx+8*math.cos(w+j*1.257)),int(by+8*math.sin(w+j*1.257))),3,(40,40,70),-1)
            cv2.circle(im,(int(bx-4),int(by-5)),2,(255,255,255),-1)
        q=t-hit
        if q>0:
            for j in range(34):
                an=r.uniform(-math.pi,0);sp=r.uniform(30,130);X=x+math.cos(an)*sp*(1-math.exp(-3*q));Y=gy+math.sin(an)*sp*.6*(1-math.exp(-3*q))+90*q*q;R=r.uniform(1,4)*max(0,1-q/.8)
                if R>.6:cv2.circle(im,(int(X),int(Y)),int(R),[(98,190,92),(40,120,64),(120,84,52)][j%3],-1)
            glow(im,x+3,gy-20,26+6*math.sin(t*16),(255,60,50),1.) if q>.1 else 0
        sx,sy=shake(q,11) if q>0 else (0,0);cx,cy,z=keys(t,[(a,(160,258,1.12)),(hit-.05,(158,268,1.13)),(c['rolls'],(158,372,1.60))]);v,p=view(im,cx+sx,cy+sy,z)
        LB(v,t,a+.10,c['rolls']-.02,'HE LANDS ON THE','SIDE OF HIS FOOT',None,RED,30)
    elif t<c['out']:
        a=c['rolls'];u=np.interp(t,[a,a+.16,a+.62,a+.72,c['out']],[0,1,8,7.4,8]);d=ROL[int(round(u))];im=TUR.copy();paste(im,BLB,0,0);oy=492-d['ys'];shadow(im,150,482,96,12,.7);ox=2.2*u;paste(im,d,ox,oy);paste(im,BLF,0,6)
        q=t-a-.5;r=np.random.default_rng(4)
        if q>0:
            for j in range(26):
                an=r.uniform(-math.pi,0);sp=r.uniform(30,120);X=205+math.cos(an)*sp*(1-math.exp(-3*q));Y=478+math.sin(an)*sp*(1-math.exp(-3*q))+130*q*q;R=r.uniform(1,4)*max(0,1-q/.9)
                if R>.6:cv2.circle(im,(int(X),int(Y)),int(R),[(98,190,92),(40,120,64),(120,84,52)][j%3],-1)
        sx,sy=shake(q,6) if q>0 else (0,0);v,p=view(im,*[m+n for m,n in zip(keys(t,[(a,(150,330,1.14)),(c['out'],(154,366,1.26))]),(sx,sy,0))])
        k=U(a+.2,a+.6)              # arrow: sole turns inwards
        if k>0:
            x0,y0=p(88,330);P=[(x0+34*math.cos(w),y0+34*math.sin(w)) for w in np.linspace(2.6,2.6+2.3*k,14)];g=np.array(P).astype(np.int32)
            for w,cc in((9,(30,10,20)),(5,(255,206,60))):cv2.polylines(v,[g],False,cc,w)
            e,f=np.array(P[-1]),np.array(P[-3]);dd=(e-f)/(np.linalg.norm(e-f)+1e-6);n=np.array([-dd[1],dd[0]]);tr=np.array([e+dd*13,e+n*10,e-n*10]).astype(np.int32);cv2.fillPoly(v,[tr],(255,206,60));cv2.polylines(v,[tr],True,(30,10,20),2)
        LB(v,t,a+.03,c['out']-.02,'AND IT ROLLS','INWARDS',None,RED,30)
    elif t<c['small']:
        if t<c['zin']:
            d=TRN[int(round(np.interp(t,[c['out'],c['zin']-.2],[1,8])))];im=glass(INK.copy(),d['sm'],d['nz'],d);v,p=view(im,*keys(t,[(c['out'],(150,262,1.12)),(c['zin'],(172,300,2.1))]));LB(v,t,c['out']+.03,c['zin'],'ON THE OUTSIDE','',None,TL,34)
        else:
            u=np.interp(t,[c['pull']-.25,c['tear']-.02,c['tear']+.7,c['lig']],[0,6.5,8,8]);d=LGF[int(round(u))];(P,Q),(P2,Q2)=d['pts'];te=U(c['tear']+.04,c['tear']+.80);te=cl((t-c['tear']-.05)/.72);im=INK2.copy();r=np.random.default_rng(3)
            for i in range(30):x,y=(r.uniform(0,W)+t*r.uniform(3,9))%W,r.uniform(0,H);im[int(y),int(x)]=(120,200,196)
            paste(im,d,0,0);strap(im,P2,Q2,28,36,0,t,u/8,False,8,False);strap(im,P,Q,52,62,te,t,min(1,u/7),red=te)
            if te>0:
                for j in range(16):
                    b=r.uniform(0,.8);q=t-c['tear']-.1-b;mx,my=(np.array(P)*.52+np.array(Q)*.48);an,sp=r.uniform(0,6.28),r.uniform(14,50)
                    if 0<q<1.4:M.spr(im,RB[0][j%8],mx+math.cos(an)*sp*(1-math.exp(-2*q)),my+math.sin(an)*sp*(1-math.exp(-2*q))+12*q)
            sx,sy=(1.4*math.sin(t*50)*(1-te),1.1*math.cos(t*43)*(1-te)) if t>c['pull'] and te<1 else (0,0);v,p=view(im,*[m+n for m,n in zip(keys(t,[(c['zin'],(150,230,1.14)),(c['pull'],(152,232,1.24)),(c['tear'],(148,222,1.5)),(c['lig'],(146,224,1.7)),(c['small'],(146,226,1.62))]),(sx,sy,0))])
            if c['pull']<t<c['tear']+.1:
                for (x,y),s in((P,1),(Q,-1)):
                    dd=(np.array(P)-np.array(Q));dd=dd/np.linalg.norm(dd)*s;a=np.array(p(x,y))+dd*(16+5*math.sin(t*14));n=np.array([-dd[1],dd[0]]);tr=np.array([a+dd*17,a+n*11,a-n*11]).astype(np.int32);cv2.fillPoly(v,[tr],(255,150,50));cv2.polylines(v,[tr],True,(30,10,20),2)
            m=p(*(np.array(P)*.5+np.array(Q)*.5))
            LB(v,t,c['zin']+.04,c['pull']-.02,'A STRAP BETWEEN','THE BONES',m,TL,366);LB(v,t,c['pull'],c['tear']-.01,'GETS PULLED','',None,GOLD,366);LB(v,t,c['tear'],c['lig']-.02,'SOME OF IT','TEARS',None,RED,366);LB(v,t,c['lig'],c['small']-.02,"THAT'S","A LIGAMENT",p(*(np.array(P)*.42+np.array(Q)*.58+[4,16])),TL,366)
    elif t<c['plum']:
        tb=c['small']+.86;f=ss(t,c['so']+.05,c['plum']-.05);im=under(t,tb,f,1.1);sx,sy=shake(t-tb,6) if t>tb else (0,0);v,p=view(im,*[m+n for m,n in zip(keys(t,[(c['small'],(150,268,1.75)),(tb,(150,268,1.75)),(c['so']+.3,(150,238,1.2)),(c['plum'],(150,218,1.12))]),(sx,sy,0))])
        LB(v,t,c['small']+.04,c['so']-.02,'SMALL BLOOD','VESSELS TEAR TOO',None,RED,366);LB(v,t,c['so'],c['plum']-.02,'BLOOD AND FLUID','UNDER THE SKIN',p(210,262),RED,366)
    elif t<c['tells']:
        q=t-c['plum'];i=int(round(np.interp(q,[0,.42],[1,6])));im=ank(t,SKN['L'][i]);k=cl(q/.34);x=lp(-60,58,k);b=392-abs(math.sin(min(q,.8)*8.5))*46*math.exp(-q*4.2);shadow(im,x+4,440,42,6,.6);r=PLM;A=cv2.getRotationMatrix2D((59,64),-300*(1-ss(q,0,.42)),1);dd=dict(im=cv2.warpAffine(r['im'],A,(118,118),flags=0),m=cv2.warpAffine(r['m'].astype(np.uint8),A,(118,118),flags=0)>0);paste(im,dd,x-59+16,b-62);v,p=view(im,*keys(t,[(c['plum'],(150,330,1.2)),(c['tells'],(134,346,1.26))]));LB(v,t,c['plum']+.04,c['tells']-.02,"THAT'S",'YOUR PLUM',None,PUP,34)
    elif t<c['bone']:
        q=(t-c['tells'])/(c['bone']-c['tells']);f=1-.85*U(c['dont'],c['dont']+.5);d=TRN[int(round(lp(2,11,q)))];im=glass(INK.copy(),d['sm'],d['nz'],d,d['pu'].astype(float)/255*f,t);v,p=view(im,*keys(t,[(c['tells'],(160,300,1.5)),(c['dont'],(160,296,1.36)),(c['bone'],(150,290,1.3))]));LB(v,t,c['tells']+.03,c['dont']-.02,'SOMETHING','LEAKED',None,PUP,34)
        if t>=c['dont']:
            b=card(v,t-c['dont'],'IT LOOKS','BROKEN',36);w=t-c['dont']-.86
            if w>0:cross(v,w,*b)
    elif t<c['press']:
        q=t-c['bone'];d=TRN[int(round(np.interp(q,[0,1.3],[11,3])))];im=INK.copy();glow(im,150,290,170,(60,150,150),.7);im=glass(im,d['sm'],d['nz'],d);R=q*230;s=np.abs(np.hypot(X_-160,Y_-300)-R%260)<9;w=d['m']&s&(DM<.8);im[w]=(255,226,120);v,p=view(im,*keys(t,[(c['bone'],(150,290,1.3)),(c['press'],(158,300,1.6))]));LB(v,t,c['bone']+.03,c['press']-.02,'BONE ANSWERS','ANOTHER QUESTION',None,GOLD,34)
    elif t<c['does']:
        T=[(c['press'],'latb'),(c['tip']-.02,'latt'),(c['each'],'medb'),(c['each']+.52,'medt'),(c['two'],'mt5'),(c['one'],'nav')];k0,k=[x for x in T if x[0]<=t][-1];s='L' if k in('latb','latt','mt5') else 'M';dl=.22 if k in('latb','mt5') else .05;q=t-k0-dl;d=pfr(k,q);im,sk=through(t,d,s)
        for kk in dict(latt=['latb'],medt=['medb']).get(k,[]):mark(im,kk,t,1,(255,206,60),sk)
        mark(im,k,t,1 if q>-.12 else 0,(255,206,60),sk)
        if k in('latb','latt'):cam=keys(t,[(c['press'],(166,318,1.35)),(c['press']+.5,(186,318,1.75)),(c['each'],(186,334,1.9))])
        elif k in('medb','medt'):cam=keys(t,[(c['each'],(122,316,1.7)),(c['two'],(122,330,1.9))])
        elif k=='mt5':cam=keys(t,[(c['two'],(150,344,1.4)),(c['one'],(134,372,1.8))])
        else:cam=keys(t,[(c['one'],(150,344,1.4)),(c['does'],(166,368,1.8))])
        v,p=view(im,*cam);n=1 if s=='L' and k!='mt5' else 2 if k in('medb','medt') else 3 if k=='mt5' else 4;gauge(v,t,n if q>.1 or k in('latt','medt') else n-1)
        LB(v,t,c['press']+.05,c['each']-.02,'BACK EDGE + TIP','OUTER ANKLE BONE',None,GOLD,64);LB(v,t,c['each'],c['two']-.02,'BACK EDGE + TIP','INNER ANKLE BONE',None,GOLD,64);LB(v,t,c['two']+.02,c['one']-.02,'5TH METATARSAL','BASE, OUTER SIDE',None,GOLD,64);LB(v,t,c['one']+.02,c['does']-.02,'NAVICULAR','INNER SIDE',None,GOLD,64)
    elif t<c['steps']:
        hot=(255,206,60);O=[]
        for s,ks,cam in(('L',('latb','latt','mt5'),(152,362,1.14)),('M',('medb','medt','nav'),(142,356,1.30))):
            d=dict(SKN[s][6 if s=='L' else 1]);d['part']=np.where(d['m'],9,-1);im,sk=through(t,d,s)
            for j,k in enumerate(ks):mark(im,k,t+j*.1,1,hot,sk)
            vv,p=view(im,*cam);s0=int(cl(p(0,XY['latt' if s=='L' else 'medt'][1])[1]-(172 if s=='L' else 118),0,240));O.append(vv[s0:s0+240])
        v=np.concatenate(O,0);v[238:242]=(18,16,24);v[239:241]=(246,241,226);gauge(v,t,4);LB(v,t,c['does']+.03,c['steps']-.02,'DOES THE BONE','ITSELF HURT?',None,RED,64)
    elif t<c['hurts']:
        im=walker(t,c['steps'],WKB,.68);n=int(min(4,(t-c['steps']-.10)/.32+1));v,p=view(im,*keys(t,[(c['steps'],(166,276,1.13)),(c['hurts'],(168,284,1.18))]));stepch(v,t,max(0,n),n>=4,104,156);LB(v,t,c['steps']+.03,c['hurts']-.02,'CAN HE TAKE','FOUR STEPS?',None,TL,28)
    elif t<c['both']:
        d=dict(SKN['L'][6]);d['part']=np.where(d['m'],9,-1);im,sk=through(t,d,'L');
        for k in('latb','latt','mt5'):mark(im,k,t,1,HOT,sk)
        glow(im,*XY['latt'],40+8*math.sin(t*14),(255,40,40),.8);im=dim(im,.82);v,p=view(im,*keys(t,[(c['hurts'],(168,336,1.4)),(c['both'],(168,340,1.5))]));row(v,t,c['hurts']+.02,'BONE HURTS',30);row(v,t,c['cant'],"OR CAN'T WALK",80)
        if t>c['xr']-.12:
            film_drop(v,t,c['xr']-.12,60,136);LB(v,t,c['xr'],c['both'],'X-RAY','',None,RED,376)
    elif t<c['brk']:
        im=walker(t,c['steps'],WKB,.68);v,p=view(im,*keys(t,[(c['both'],(152,300,1.16)),(c['brk'],(152,350,1.46))]));row(v,t,c['both']+.05,'NO BONE PAIN',28,True);row(v,t,c['both']+.42,'WALKS 4 STEPS',76,True);row(v,t,c['feel'],'FEELS HIS FOOT',124,True)
    elif t<c['nopic']:
        q=(t-c['brk'])/(c['nopic']-c['brk']);d=TRN[int(round(lp(4,13,q)))];im=INK.copy();glow(im,150,290,190,(70,170,150),.8);im=glass(im,d['sm'],d['nz'],d);R=q*330;w=d['m']&(np.abs(Y_-520+R*1.6)<9)&(DM<.8);im[w]=(150,255,206);v,p=view(im,*keys(t,[(c['brk'],(150,280,1.2)),(c['nopic'],(154,296,1.42))]));tick(v,206,300,U(c['brk']+.5,c['brk']+.8),2.2);LB(v,t,c['brk']+.03,c['nopic']-.02,'A BREAK IS','VERY UNLIKELY',None,TL,34)
    elif t<c['brace']:
        if t<c['nocast']:
            q=t-c['nopic'];im=ank(t,SKN['L'][4]);v,p=view(im,*keys(t,[(c['nopic'],(160,320,1.24)),(c['nocast'],(160,322,1.28))]));h,w=XFL.shape[:2];f=ss(q,.42,.72)
            if f<1:
                a=cv2.resize(XFL,(max(3,int(w*(1-f))),h),interpolation=0);x=135-a.shape[1]//2;y=150-int(30*f);v[y+6:y+h+6,x+6:x+a.shape[1]+6]=(v[y+6:y+h+6,x+6:x+a.shape[1]+6]*.5).astype(np.uint8);v[y:y+h,x:x+a.shape[1]]=(a*(1-.45*f)).astype(np.uint8)
                if q>.10:
                    if f<.5:cross(v,q-.10,x+8,y+20,max(4,a.shape[1]-16),h-40)
            LB(v,t,c['nopic']+.03,c['nocast']-.02,'SO NO PICTURE','',None,TL,34)
        else:
            q=t-c['nocast'];im=ank(t,SKN['L'][4]);cs=BRA['cast'];f=max(0,q-.34);k=cs['m']&(Y_>62)
            cr=150+12*np.sin(Y_*.13)+6*np.sin(Y_*.41)+(Y_-300)*-.22
            if f<=0:
                im[k]=cs['im'][k]
                if q>.18:e=k&(np.abs(X_-cr)<1.6)&(Y_<62+(q-.18)/.14*400);im[e]=(40,44,64)
            else:
                for sgn in(-1,1):
                    m=k&((X_<cr) if sgn<0 else (X_>=cr));a=dict(im=cs['im'],m=m);A=cv2.getRotationMatrix2D((150,440),-sgn*70*f,1);A[0,2]+=sgn*230*f;A[1,2]+=420*f*f;mm=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0)>0;ii=cv2.warpAffine(cs['im'],A,(W,H),flags=0);im[mm]=ii[mm]
                r=np.random.default_rng(2)
                for j in range(40):
                    an=r.uniform(-3.1,0);sp=r.uniform(40,170);X=lp(110,190,r.random())+math.cos(an)*sp*f;Y=r.uniform(90,420)+math.sin(an)*sp*f+260*f*f;R=int(r.uniform(1,4))
                    if 0<Y<H:cv2.circle(im,(int(X),int(Y)),R,(236,240,246),-1)
            sx,sy=shake(f,6) if f>0 else (0,0);v,p=view(im,160+sx,316+sy,1.24);LB(v,t,c['nocast']+.01,c['brace']-.02,'NO CAST','',None,TL,34)
    elif t<c['purple']:
        q=t-c['brace'];B=BRA['mv'];w=ss(q,.10,.50);mv=t-c['move'];i=0 if mv<0 else int(mv*11)%10;d=B[i]
        im=ank(t,SKN['L'][3]) if w<1 else ank(t,d)
        if w<1:
            yy=lp(450,175,w);k=d['m']&(Y_>yy);im[k]=d['im'][k];e=k&(Y_<yy+3)&(X_>10);im[e]=(255,255,255)
        v,p=view(im,*keys(t,[(c['brace'],(160,318,1.22)),(c['move'],(166,328,1.36)),(c['purple'],(158,330,1.28))]))
        if mv>.05:
            x0,y0=36,190;a0=t*5
            for o in(0,math.pi):
                P=[(x0+21*math.cos(z_),y0+21*math.sin(z_)) for z_ in np.linspace(a0+o,a0+o+2.1,12)];g=np.array(P).astype(np.int32)
                for ww,cc in((8,(20,30,40)),(5,(255,206,60))):cv2.polylines(v,[g],False,cc,ww)
                e,f=np.array(P[-1]),np.array(P[-3]);dd=(e-f)/np.linalg.norm(e-f);n=np.array([-dd[1],dd[0]]);tr=np.array([e+dd*11,e+n*9,e-n*9]).astype(np.int32);cv2.fillPoly(v,[tr],(255,206,60));cv2.polylines(v,[tr],True,(20,30,40),1)
        LB(v,t,c['brace']+.03,c['move']-.02,'A BRACE FOR','A WEEK OR SO',None,TL,34);LB(v,t,c['move'],c['purple']-.02,'GET IT MOVING','EARLY',None,GOLD,34)
    elif t<c['let']:
        q=t-c['purple'];im=ank(t,SKN['L'][6 if (q%.6)>.2 else 5]);v,p=view(im,*keys(t,[(c['purple'],(184,350,2.1)),(c['let'],(170,336,1.45))]));LB(v,t,c['purple']+.03,c['let']-.02,'PURPLE IS','JUST A COLOUR',None,PUP,34)
    elif t<c['loop']:
        im=walker(t,c['let'],WKR,.86);v,p=view(im,*keys(t,[(c['let'],(150,330,1.40)),(c['loop'],(150,272,1.12))]));LB(v,t,c['let']+.03,c['loop'],'LET HIM WALK','',None,TL,34)
    else:
        i=int(np.interp(t,[c['loop']+.12,DUR-.10],[7.99,0]));im=ank(t,SOK['on'][i]);v,p=view(im,*keys(t,[(c['loop'],(166,336,1.4)),(DUR-.06,(150,300,1.13))]))
    return cuts(v,t,C,CK)
if __name__=='__main__':main('plumankle',frame,DUR,sys.argv)
