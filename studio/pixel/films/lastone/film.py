"""One germ, four drugs: tuberculosis is a crowd, and one of them is already different."""
import sys;sys.path[:0]=['/home/claude/px/vid/lastone','/home/claude/px']
from scen import *
import kit;os.chdir('/home/claude/px')
C,DUR=cues('lastone',dict(why=('so why',0,-.06),swal=('swallowing',0,-.02),four=('four',0,-.02),lets=('lets try',0,-.08),one1=('one',1,-.02),hole=('this is a',0,-.08),lung=('lung',0,-.05),pack=('and its',0,-.10),goes=('in goes',0,-.06),drug1=('drug',0,-.05),fall=('they fall',0,-.05),cough=('his cough',0,-.08),fades=('fades',0,-.02),every=('everyone',0,-.08),look=('but look',0,-.06),corner=('corner',0,-.02),still=('one of',0,-.06),stand=('standing',0,-.04),copy=('when germs',0,-.08),small=('small',0,-.04),mist=('and one mistake',0,-.08),happ=('happens',0,-.04),block=('block',0,-.02),room=('now it has',0,-.08),two=('one becomes',0,-.06),two2=('two become',0,-.06),army=('now its an',0,-.06),touch=('and this drug',0,-.04),rew=('so rewind',0,-.06),send=('this time',0,-.08),in4=('send in',0,-.06),dodge=('the one that',0,-.08),dodges=('dodges',0,-.02),caught=('caught',0,-.04),sec=('second',0,-.02),past=('to get past',0,-.08),need=('would need',0,-.04),lucky=('lucky',0,-.04),once=('at once',0,-.04),unl=('thats incredibly',0,-.06),cal=('so its four',0,-.08),then=('then usually',0,-.08),two3=('two',3,-.02),four4=('for four',0,-.02),well=('and he',0,-.08),feels=('when he feels',0,-.04),oneg=('one germ',1,-.08),no=('no',0,-.04),crowd=('its a crowd',0,-.08),plan=('plan for',0,-.08),odd=('odd',0,-.04)),tail=1.0)
c=C;END=DUR-.36
def lb(v,t,a,b,s1,s2='',ptr=None,acc=RED,y=366):LB(v,t,a+.03,b-.04,s1,s2,ptr,acc,y)
def blink(t):return .1 if (t+.7)%2.7<.12 else 1.
# ------------------------------------------------ the crowd
def _slots():
    r=np.random.default_rng(3);S=[]
    for j in range(13):
        z=-1.66+j*.225
        for i in range(-7,8):
            x=i*.20+(.10 if j%2 else 0)
            if (x/1.36)**2+(z/1.95)**2<.86:S.append((x+r.normal(0,.016),z+r.normal(0,.016)))
    return S
SL=_slots();ODD=min(range(len(SL)),key=lambda i:math.hypot(SL[i][0]-.80,SL[i][1]+.72));OX_,OZ=SL[ODD];_q=np.random.default_rng(8);RND=_q.uniform(0,1,(len(SL),6))
def shp(i):return dict(h=.42+.05*(RND[i,0]-.5),ph=6*RND[i,1],bend=.032*(RND[i,2]-.5)*2,br=.07*(RND[i,3]-.5))
def sway(i,t):return 7*RND[i,4]+2.5*math.sin(t*2.2+6*RND[i,5]),360*RND[i,1]
def dying(i,q,t,m0=1.,m1=2.1):
    """q seconds since the drug got it: stiffens, falls, greys, melts away"""
    l0,d0=sway(i,t);dr=lp(-35,65,RND[i,5]);k=cl(q/.34);l=lp(l0,87,k**2.2);l-=7*math.sin(cl((q-.34)/.16)*math.pi) if q>.34 else 0
    m=ss(q,m0,m1);s=shp(i);s['br']-=.05*k;return germ(*SL[i],lean=l,dirn=dr if k>0 else d0,dead=cl(q/.42),y=-.06*m,r=.044*(1-.75*m),**s) if m<.98 else None
def deaths(a,b):
    zs=[s[1] for s in SL];lo,hi=min(zs),max(zs);return [a+(b-a)*((SL[i][1]-lo)/(hi-lo))+.10*RND[i,0] for i in range(len(SL))]
D1=deaths(c['fall']+.02,c['cough']-.22);D2=deaths(c['in4']+.62,c['in4']+1.36);D2[ODD]=c['caught']+.13
near=sorted((i for i in range(len(SL)) if i!=ODD),key=lambda i:math.hypot(SL[i][0]-OX_,SL[i][1]-OZ));KID=near[:3]
BORN={KID[0]:c['two']+.18,KID[1]:c['two2']+.16,KID[2]:c['two2']+.30}
for n_,i in enumerate(near[3:]):BORN[i]=c['army']-.10+.95*(n_/len(near))**.62
PAR={KID[0]:ODD,KID[1]:ODD,KID[2]:KID[0]}
for n_,i in enumerate(near[3:]):PAR[i]=min([ODD]+near[:3+n_],key=lambda j:math.hypot(SL[i][0]-SL[j][0],SL[i][1]-SL[j][1])) if n_ else KID[1]
def crowd(T):
    """everything standing in the room at story time T, before the rewind"""
    G=[];a=c['room']-.3
    for i in range(len(SL)):
        if i==ODD:l,d=sway(i,T);G.append(germ(*SL[i],lean=l*.4,dirn=d,kind=1,**shp(i)));continue
        if T<a:
            if T<D1[i]:l,d=sway(i,T);G.append(germ(*SL[i],lean=l,dirn=d,**shp(i)))
            else:
                g=dying(i,T-D1[i],T);G.append(g) if g else None
        elif T>BORN[i]:       # a daughter slides out of her mother and stands up
            q=ss(T,BORN[i],BORN[i]+.30);p=SL[PAR[i]];x,z=lp(p[0],SL[i][0],q),lp(p[1],SL[i][1],q);l,d=sway(i,T);s=shp(i);G.append(germ(x,z,lean=l+38*math.sin(math.pi*q),dirn=math.degrees(math.atan2(SL[i][1]-p[1],SL[i][0]-p[0])) if q<1 else d,kind=1,grow=lp(.55,1,q),**s))
    return G
def level(T):
    if T<c['room']-.3:return max(.085,sum(T<d+.1 for d in D1)/len(SL))
    return max(.085,(1+sum(T>b for b in BORN.values()))/len(SL))
def crowd2(t):
    G=[]
    for i in range(len(SL)):
        k=int(i==ODD)
        if t<D2[i]:l,d=sway(i,t);G.append(germ(*SL[i],lean=l*(.4 if k else 1),dirn=d,kind=k,**shp(i)))
        else:
            g=dying(i,t-D2[i],t,*((.45,1.1) if not k else (1.,2.1)))
            if g:g[7]=k;G.append(g)
    return G
def lev2(t):n=sum(t<d+.1 for d in D2);return n/len(SL) if n>1 else (.085 if n else 0.)
def melt(v,col,x,y,q,sc=.8):
    """a tablet drops in under the roof and breaks into rain"""
    if not 0<q<.62:return
    e=TAB[col+'f'];Y0=lp(-70,y,cl(q/.20)**1.6);k=ss(q,.24,.60);big(v,e,x,Y0,sc*(1-.35*k),25*q+(-30 if x<130 else 20),None,None,1-k)
    if q>.22:
        r=np.random.default_rng(int(x));dk,mid,hi=DC[col]
        for j in range(16):
            a=r.uniform(0,6.28);R=(q-.22)*r.uniform(70,200);X0,Y1=int(x+R*math.cos(a)),int(y+R*.6*math.sin(a)+240*(q-.22)**2);w=int(r.integers(2,5));cv2.circle(v,(X0,Y1),w+1,dk,-1);cv2.circle(v,(X0,Y1),w,mid,-1);cv2.circle(v,(X0-1,Y1-1),max(1,w//2),hi,-1)
def ring(v,p,r,t,col=(255,226,120)):
    r=int(r+2.5*math.sin(t*9));cv2.circle(v,(int(p[0]),int(p[1])),r+1,(20,8,20),5);cv2.circle(v,(int(p[0]),int(p[1])),r,col,2)
CORN=(.34,-.10,.16,34,-19,300)
# ------------------------------------------------ table
POS=dict(b=(-.78,-.62,.02),y=(.66,-.86,.27),w=(-.46,.38,.52),p=(.74,.24,.77))
def table(t,keep='bywp',t0=0.,gone=None,rodq=None,camk=0.):
    """t0: time the first tablet lands around; gone = seconds since three of them were flicked away"""
    sh=[0,0]
    for n in keep:
        z=shake(t-t0-POS[n][2]-.20,3.2);sh[0]+=z[0]*.004;sh[1]+=z[1]*.004
    T=Tb(x=.10*math.sin(t*.5)+sh[0],y=lp(2.05,1.75,camk)+sh[1],z=lp(2.75,2.40,camk),yaw=1.2*math.sin(t*.7));T.base()
    for n in sorted(keep,key=lambda n:POS[n][1]):
        x,z,d=POS[n];q=t-t0-d
        if q<=0:continue
        h,i=fall(q+(.10 if n=='b' and t0==0 else 0))
        if gone is not None and gone>0 and n!='b':u=gone-dict(y=.0,p=.05,w=.10)[n];u=max(0,u);x+=(7.5 if n!='w' else -6.5)*u*u*3+(1.2*u if n!='w' else -1.2*u);h+=1.1*u;i=int(u*26)%12
        if gone is not None and n=='b':u=ss(gone,.12,.45);x,z=lp(x,0.,u),lp(z,-.10,u);h+=.35*math.sin(math.pi*u)
        T.tab(n,x,z,h,i,1.)
    if rodq is not None and rodq>0:     # rolls out, then stands up to face them
        q=rodq;u=ss(q,0,.42);k=ss(q,.44,.62);x0=lp(2.0,.02,u);z0=lp(1.35,.86,u);a=math.radians(90*k);hop=.10*math.sin(math.pi*k);b=2*math.pi*(1-u)*2;L=.46;up=.5*k*math.sin(t*3)*.10
        T.rods([rod((x0-L/2*math.cos(a),.075+hop,z0+.07),(x0-L/2*math.cos(a)+L*math.cos(a)+up,.075+hop+L*math.sin(a),z0-.03),.072,0,0,.10,b,.02)])
    return T
def frame(t):
    t=float(t)
    if t<c['swal']-.12:                                                      # four tablets, one germ
        T=table(t,rodq=t-.40,camk=ss(t,.9,1.9));v=T.v;lb(v,t,.02,c['why'],"IT'S ONE GERM",'',None,JAD);LB(v,t,c['why']+.02,c['lets']-.06,'SO WHY 4','DIFFERENT DRUGS?',None,RED,34)
    elif t<c['lets']:                                                        # he swallows them
        a=c['swal']-.12;ts=[a+.14+i*.24 for i in range(4)];sh_=ts[3]+.27;op=ss(t,a-.05,a+.10)*(1-ss(t,sh_-.04,sh_+.06));gu=(t-sh_-.06)/.36
        im=face(t,mouth=.95*op,open=(blink(t)*.95,)*2,brow=(.25*op,)*2,gaze=(0,-1.6*op),gulp=gu,smile=.0);mx,my=mouthxy(t);u=ss(t,a,a+.14)*(1-.0);out=ss(t,sh_,sh_+.35);hx_,hy_=lp(mx+110,mx+46,u)+90*out,lp(my+150,my+50,u)+120*out;big(im,HND,hx_,hy_,.86,-6+4*math.sin(t*20)*(1-out),(9,10),HND['cc'])
        for i,n in enumerate('bywp'):
            q=(t-ts[i])/.22
            if q<=0:
                if i==min([j for j in range(4) if t<ts[j]]+[9]):big(im,TAB[n+'f'],hx_-4,hy_-5,.36,12*i)
            elif q<1:x=lp(hx_-4,mx,q);y=lp(hy_-5,my+5,q)-34*4*q*(1-q)*.7;big(im,TAB[n+'f'],x,y,lp(.36,.27,q),180*q)
        v,p=view(im,*keys(t,[(a,(150,292,1.22)),(c['lets'],(150,304,1.42))]));LB(v,t,c['why']+.02,c['lets']-.06,'SO WHY 4','DIFFERENT DRUGS?',None,RED,34)
    elif t<c['hole']:                                                        # three away, one stays
        a=c['lets'];T=table(t,t0=-9.,gone=t-a-.12,camk=1+.35*ss(t,a+.3,c['hole']));v=T.v;x,y,_=T.pj(0,.13,-.10);q=t-c['one1'];ring(v,(x,y),lp(120,62,ss(q,0,.15)),t) if q>0 else None;lb(v,t,a,c['hole'],"LET'S TRY IT",'WITH ONE',None,BLU_)
    elif t<c['pack']-.02:                                                    # the hole in his lung
        a=c['hole'];b=a+.52
        if t<b:im,_=chest(t,ss(t,a+.02,a+.30));v,p=view(im,*keys(t,[(a,(150,236,1.12)),(b,(118,318,1.9))]))
        else:
            r_=draw((0,.62,1.75,0,-30,240),crowd(t))[0];im=lungclose(t,r_);v,p=vw(im,*keys(t,[(b,(HX-20,HY+60,1.15)),(b+.35,(HX-4,HY+20,1.7)),(c['pack'],(HX,HY,4.2))]))
        lb(v,t,a+.02,c['pack'],'A HOLE','IN HIS LUNG',p(HX,HY+30) if b+.05<t<c['pack']-.2 else None)
    elif t<c['cough']:                                                       # packed; one drug; row after row
        a=c['pack'];k=cam(t,[(a,(0,.95,1.05,0,-48,235)),(a+.75,(0,.42,1.92,0,-20,240)),(c['goes'],(0,.36,1.92,0,-13,240)),(c['fall'],(-.05,.34,1.88,2,-15,245)),(c['cough'],(.05,.42,1.62,4,-20,250))]);v,z,K=draw(k,crowd(t));rain(v,z,K,t,'b',c['goes']+.42,c['cough'],n=130)
        melt(v,'b',135,118,t-c['goes']-.02,1.05);gauge(v,t,level(t),0 if t<c['fall'] else (1 if level(t)<.1 else 0),a+.1)
        lb(v,t,a+.02,c['goes'],'PACKED','WITH TB',None,JAD);lb(v,t,c['goes'],c['fall'],'ONE STRONG DRUG','GOES IN',None,BLU_);lb(v,t,c['fall'],c['cough'],'THEY FALL','ROW AFTER ROW',None,BLU_)
    elif t<c['every']:                                                       # the cough fades
        a=c['cough'];L=[a+.10,a+.36,a+.66];k=0
        for i,x in enumerate(L):k=max(k,(1-.32*i)*max(0,1-abs(t-x-.05)/.13))
        cam_=1-ss(t,a+.7,a+.95);im=face(t,0,int(5*k),mouth=.55*k,open=(lp(.95,.25,k)*(blink(t) if k<.1 else 1),)*2,brow=(-.3*k,)*2,smile=.8*(1-cam_));mx,my=mouthxy(t)
        for i,x in enumerate(L):
            q=t-x
            if 0<q<.34:
                for j in range(3-i):R=int(24+90*q+j*13);cv2.ellipse(im,(int(mx),int(my+8)),(R,int(R*.8)),0,25,155,(20,8,20),5);cv2.ellipse(im,(int(mx),int(my+8)),(R,int(R*.8)),0,25,155,(250,244,226),2)
        v,p=view(im,*keys(t,[(a,(150,268,1.16)),(c['every'],(150,262,1.26))]));gauge(v,t,.085,1);lb(v,t,a,c['every'],'HIS COUGH','FADES',None,GRN,68)
    elif t<c['look']:                                                        # everyone is pleased
        a=c['every'];im=face(t,-58*ss(t,a+.02,a+.20),0,smile=1.8,open=(blink(t)*.88,)*2,brow=(.2,.2));v,p=view(im,150,262,1.16);w=woman(t);e=lp(300,133,ss(t,a+.02,a+.20))
        xx=np.arange(VW)[None];yy=np.arange(VH)[:,None];d=xx-(e+(yy-240)*-.06);k=np.broadcast_to(d>0,(VH,VW));w=w[20:20+VH][:,np.clip(np.arange(VW)-int((e+270)/2)+150,0,W-1)];v[k]=w[k];v[np.broadcast_to(np.abs(d)<4,(VH,VW))]=(24,12,26);v[np.broadcast_to(np.abs(d)<2,(VH,VW))]=(250,240,220)
        gauge(v,t,.085,1);lb(v,t,a,c['look'],'EVERYONE','IS PLEASED',None,GRN)
    elif t<c['copy']:                                                        # the corner
        a=c['look'];k=cam(t,[(a,(-.10,.42,1.55,2,-16,245)),(c['corner'],(.20,.05,.55,22,-16,270)),(c['still'],CORN),(c['copy'],(.42,-.18,.00,33,-14,310))]);v,z,K=draw(k,crowd(t));rain(v,z,K,t,'b',0,99,n=110,shield=[(OX_,OZ,.17)],zr=(-1.8,.0));gauge(v,t,.085,1);x,y,_=K.pj((OX_,FY+.24,OZ))
        if t>c['corner']-.05:ring(v,(x,y),lp(150,66,ss(t,c['corner']-.05,c['corner']+.18)),t)
        lb(v,t,a,c['still'],'BUT LOOK','IN THE CORNER',None,AMB);lb(v,t,c['still'],c['copy'],'ONE IS','STILL STANDING',None,AMB)
    elif t<c['mist']:                                                        # copying, with one slip
        a=c['copy'];x=keys(t,[(a,(60,)),(c['small'],(BX(IBAD)-8,)),(c['small']+.22,(BX(IBAD)+26,)),(c['mist'],(BX(IBAD)+90,))])[0];im,bp=copying(t,x);v,p=view(im,*keys(t,[(a,(130,244,1.25)),(c['small']-.1,(176,246,1.32)),(c['small']+.35,(216,256,1.9)),(c['mist'],(222,260,2.05))]))
        if t>c['small']+.16:ring(v,p(*bp),lp(90,38,ss(t,c['small']+.16,c['small']+.32)),t)
        lb(v,t,a,c['small'],'GERMS COPY','THEMSELVES',None,JAD);lb(v,t,c['small'],c['mist'],'AND MAKE','SMALL MISTAKES',None,AMB)
    elif t<c['room']:                                                        # one mistake blocks this drug
        a=c['mist'];h,b=c['happ'],c['block']
        if t<h-.05:y=keys(t,[(a,(120,)),(a+.30,(222,)),(h-.28,(222,)),(h-.05,(60,))])[0];xy,ro,mu,hi=(150,y),.0,0.,0.
        else:
            mu=ss(t,h-.02,h+.16);q=t-b-.06;hi=cl(q/.40) if 0<q<.40 else 0
            if q<0:xy=(150,lp(40,206,ss(t,h+.02,b+.06)**1.5));ro=0.
            else:xy=(150+70*q+30*q*q,206-250*q+330*q*q);ro=2.6*q
        im=lock(t,xy,ro,mu,hi);sx,sy=shake(t-b-.06,5);v,p=view(im,150+sx,lp(262,276,ss(t,a,c['room']))+sy,lp(1.14,1.32,ss(t,a,c['room'])));lb(v,t,a,h+.0,'ONE MISTAKE','',None,AMB);lb(v,t,h,c['room'],'HAPPENS TO BLOCK','THIS DRUG')
    elif t<c['rew']:                                                         # the room to itself; 1, 2, 4, an army
        a=c['room'];k=cam(t,[(a,(-.35,.55,1.80,14,-22,235)),(c['two']-.35,(-.25,.42,1.55,18,-20,240)),(c['two']+.05,(.36,-.12,.10,30,-18,270)),(c['army'],(.30,-.05,.22,29,-19,265)),(c['army']+.85,(-.02,.42,1.90,2,-17,240)),(c['rew'],(.0,.34,1.86,0,-14,242))])
        v,z,K=draw(k,crowd(t));rain(v,z,K,t,'b',c['army']+.45,99,n=130,shield=[(s[0],s[1],.10) for s in SL]);gauge(v,t,level(t),1)
        n=1 if t<BORN[KID[0]]+.1 else 2 if t<BORN[KID[1]]+.1 else 4
        if c['two']-.05<t<c['army']-.05:q=t-[c['two']-.05,BORN[KID[0]]+.1,BORN[KID[1]]+.1][n//2];s=int(lp(44,30,ss(q,0,.12)));cv2.circle(v,(222,108),s+3,(20,8,20),-1);cv2.circle(v,(222,108),s,(250,164,60),-1);txt(v,(223,108),str(n),VT(48),(40,12,8),'mm')
        lb(v,t,a,c['two'],'NOW IT HAS','THE WHOLE ROOM',None,AMB);lb(v,t,c['two'],c['two2'],'ONE BECOMES 2','',None,AMB);lb(v,t,c['two2'],c['army'],'2 BECOME 4','',None,AMB);lb(v,t,c['army'],c['touch']-.05,"NOW IT'S",'AN ARMY')
        if t>c['touch']-.05:bx=card(v,t-c['touch']+.05,'ONE STRONG DRUG','IS ENOUGH',300);cross(v,t-c['touch']-.42,*bx) if t>c['touch']+.42 else None
    elif t<c['send']:                                                        # the film runs back
        a=c['rew'];u=ss(t,a,c['send']-.06);T=lp(c['rew'],c['room']-.25,u/.42) if u<.42 else lp(c['cough']+.3,c['fall']-.1,(u-.42)/.58);v,z,K=draw(cam(0,[(0,(0,.38,1.86,0,-15,242))]),crowd(T));g=(v@np.array([.34,.52,.14]))[...,None]*np.array([1.02,.92,.80]);v=dclip(v*.42+g*.58)
        o=int(t*150)%96;yy=(np.arange(VH)+o)%96;v[yy<3]=dclip(v[yy<3]*.6+90);r_=(yy>50)&(yy<60);v[r_]=np.roll(v[r_],5,1);gauge(v,t,level(T),1 if T>c['room']-.3 or level(T)<.1 else 0)
        for j in range(2):
            x=112+j*34+int(3*math.sin(t*20));p_=np.array([(x+26,196),(x,220),(x+26,244)],np.int32);cv2.fillPoly(v,[p_+3],(20,8,20));cv2.fillPoly(v,[p_],(250,244,226));cv2.polylines(v,[p_],True,(20,8,20),2)
        lb(v,t,a,c['send'],'REWIND','',None,NAV)
    elif t<c['past']:                                                        # four at once
        a=c['send'];f=c['in4'];k=cam(t,[(a,(0,.38,1.86,0,-15,242)),(c['dodge']-.1,(.05,.36,1.72,3,-16,245)),(c['dodges']+.10,CORN),(c['past'],(.40,-.16,.04,33,-15,310))]);v,z,K=draw(k,crowd2(t));close=t>c['dodge']+.2
        for j,q in enumerate('bywp'):
            s0=c['caught']-.35 if q=='y' and False else f+.28+.06*j
            if q=='b':rain(v,z,K,t,'b',s0,99,n=60,seed=1,shield=[(OX_,OZ,.19)])
            else:rain(v,z,K,t,q,s0,99,n=48,seed=2+j,avoid=[(OX_,OZ,.42)])
        for j,q in enumerate('bywp'):melt(v,q,48+j*58,[116,96,96,116][j],t-f-.05*j,.62)
        # the drop that gets it
        q=(t-c['caught']+.24)/.36
        if 0<q<1:
            x,y,d=K.pj((OX_,lp(.85,FY+.46,q**1.5),OZ+.02));w=int(K.f*.032/d);dk,mid,hi=DC['y'];cv2.line(v,(int(x),int(y)),(int(x),int(y-w*5)),dk,2*w+3);cv2.line(v,(int(x),int(y)),(int(x),int(y-w*5)),mid,2*w);cv2.circle(v,(int(x),int(y)),w+3,dk,-1);cv2.circle(v,(int(x),int(y)),w+1,mid,-1);cv2.circle(v,(int(x-w//3),int(y-w//3)),max(1,w//2),hi,-1)
        q=t-c['caught']-.12
        if 0<q<.45:
            x,y,d=K.pj((OX_,FY+.44,OZ))
            for j in range(12):an=j*.52;R=18+130*q;cv2.circle(v,(int(x+R*math.cos(an)),int(y+R*.7*math.sin(an))),max(1,int(5*(1-q/.45))),YEL_,-1)
        gauge(v,t,lev2(t),1 if lev2(t)<.1 else 0);x,y,_=K.pj((OX_,FY+.24,OZ))
        if c['dodges']<t<c['caught']+.1:ring(v,(x,y),64,t)
        lb(v,t,a,f,'THIS TIME','',None,NAV);lb(v,t,f,c['dodge'],'SEND IN FOUR','',None,PNK_);lb(v,t,c['dodge'],c['caught']-.05,'IT DODGES','THE FIRST',None,BLU_);lb(v,t,c['caught']-.05,c['past'],'CAUGHT BY','THE SECOND',None,YEL_)
    elif t<c['cal']:                                                         # four curtains, one coat
        a=c['past'];n,l,o,u_=c['need'],c['lucky'],c['once'],c['unl'];Zc=[.62,.10,-.42,-.94];z0=keys(t,[(a,(1.14,)),(a+.55,(1.08,)),(n+.05,(.36,)),(u_-.10,(.34,)),(u_+.16,(.15,)),(99,(.15,))])[0];hop=.05*abs(math.sin(t*9))*(1 if a+.55<t<n+.05 else 0);hit=u_+.14;q=t-hit
        if q<0:l_,d_=6*math.sin(t*3),0;g=germ(-.02,z0,lean=abs(l_),dirn=0 if l_>0 else 180,kind=1,y=hop,h=.46,ph=1.,bend=.02)
        else:k_=cl(q/.34);m=ss(q,.75,1.5);g=germ(-.02,z0,lean=87*k_**2.2,dirn=25,kind=1,h=.46,ph=1.,bend=.02,dead=cl(q/.42),r=.044*(1-.7*m),y=-.05*m)
        k=cam(t,[(a,(.62,.30,1.95,-19,-15,250)),(n,(.52,.24,1.72,-20,-16,255)),(u_,(.44,.16,1.40,-22,-17,262)),(c['cal'],(.40,.10,1.18,-24,-18,268))]);v,z,K=draw(k,[g])
        for j in(3,2,1,0):stripe(v,z,K,Zc[j],'bywp'[j]);rain(v,z,K,t,'bywp'[j],-9,99,n=84,zr=(Zc[j]-.05,Zc[j]+.05),xr=1.25,seed=30+j,shield=[(-.02,z0,.12)] if j==0 else ())
        # what it would need: four lucky mistakes together
        y=int(lp(-60,24,ss(t,a+.05,a+.2)));v[y+4:y+52,22:256]=(10,4,14);v[y-2:y+50,16:254]=(24,10,28);v[y-1:y+49,17:253]=(196,150,110);v[y+1:y+47,19:251]=(34,14,34)
        for j in range(4):
            x=48+j*58;col=DC['bywp'[j]][1];got=j==0;cv2.circle(v,(x,y+24),20,(10,4,14),-1);cv2.circle(v,(x,y+24),19,col,2)
            if got:cv2.circle(v,(x,y+24),13,(110,46,6),-1);cv2.circle(v,(x,y+24),12,(250,160,44),-1);cv2.circle(v,(x-4,y+20),4,(255,232,170),-1)
            elif t>l-.10+j*.05:
                w=ss(t,l-.10+j*.05,l+.05+j*.05);txt(v,(x+1,y+24),'?',VT(32),(250,232,204),'mm') if t<u_+.05+j*.07 else None
                if t>u_+.05+j*.07:e=8;[cv2.line(v,(x-e,y+24-e*s),(x+e,y+24+e*s),(20,6,14),7) for s in(1,-1)];[cv2.line(v,(x-e,y+24-e*s),(x+e,y+24+e*s),(236,60,70),4) for s in(1,-1)]
        lb(v,t,a,n,'TO GET PAST','THEM ALL',None,AMB);lb(v,t,n,o,'IT WOULD NEED','EVERY MISTAKE',None,AMB);lb(v,t,o,u_,'EVERY MISTAKE','AT ONCE',None,AMB);lb(v,t,u_,c['cal'],'INCREDIBLY','UNLIKELY')
    elif t<c['well']:                                                        # the months
        a,b=c['cal'],c['then'];run=lp(0,2,ss(t,a+.35,b-.05))+lp(0,4,ss(t,b+.55,c['well']-.05));im=months(t,0,a+.02,b,run);v,p=view(im,*keys(t,[(a,(150,226,1.14)),(b-.1,(150,222,1.20)),(b+.35,(150,244,1.13)),(c['well'],(150,246,1.16))]));lb(v,t,a,b,'4 DRUGS','FOR 2 MONTHS',None,NAV);lb(v,t,b,c['four4'],'THEN USUALLY 2','',None,AMB);lb(v,t,c['four4'],c['well'],'2 DRUGS','FOR 4 MONTHS',None,AMB)
    elif t<c['oneg']:                                                        # he feels well, and goes on
        a,b=c['well'],c['feels'];q=(t-a-.30)/.24;op=ss(t,a+.10,a+.26)*(1-ss(t,a+.52,a+.60));im=face(t,mouth=.8*op,smile=1.8*ss(t,a+.75,a+.95),open=(blink(t)*.95,)*2,gaze=(0,-1.4*op),brow=(.2,.2),gulp=(t-a-.60)/.34);mx,my=mouthxy(t);u=ss(t,a,a+.2);o_=ss(t,a+.55,a+.85);hx_,hy_=lp(mx+110,mx+46,u)+100*o_,lp(my+150,my+50,u)+130*o_;big(im,HND,hx_,hy_,.86,-6,(9,10),HND['cc'])
        if q<0:big(im,TAB['yf'],hx_-4,hy_-5,.36)
        elif q<1:big(im,TAB['yf'],lp(hx_-4,mx,q),lp(hy_-5,my+5,q)-24*4*q*(1-q),lp(.36,.27,q),180*q)
        v,p=view(im,*keys(t,[(a,(150,290,1.24)),(c['oneg'],(150,268,1.16))]));lb(v,t,a,b,"HE DOESN'T STOP",'',None,GRN,34);lb(v,t,b,c['oneg'],'WHEN HE','FEELS WELL',None,GRN,34)
    elif t<c['crowd']:                                                       # one germ?
        a=c['oneg'];T=table(t,t0=-9.,rodq=9.,camk=1+.5*ss(t,a,c['crowd']));v=T.v;x,y,_=T.pj(.02,.35,.86);bx=card(v,t-a-.02,'ONE','GERM?',330);cross(v,t-c['no']-.02,*bx) if t>c['no'] else None
    elif t<END:                                                              # it's a crowd
        a=c['crowd'];pl=c['plan'];G=[];x_,z_=SL[ODD]
        for i in range(len(SL)):l,d=sway(i,t);G.append(germ(*SL[i],lean=l*(.4 if i==ODD else 1),dirn=d,kind=int(i==ODD),**shp(i)))
        k=cam(t,[(a,(.05,-.02,1.75,0,-10,250)),(a+.60,(0,.62,1.80,2,-27,240)),(pl,(0,.60,1.76,3,-26,242)),(c['odd']+.15,(.36,.30,.30,24,-34,300)),(END,(.40,.24,.18,25,-33,310))]);v,z,K=draw(k,G);x,y,_=K.pj((x_,FY+.28,z_))
        if t>c['odd']-.22:ring(v,(x,y),lp(150,62,ss(t,c['odd']-.22,c['odd']+.05)),t)
        lb(v,t,a,pl,"IT'S A CROWD",'',None,JAD);lb(v,t,pl,END+.02,'PLAN FOR','THE ODD ONE OUT',None,AMB)
    else:
        q=t-END;T=table(-.01,keep='',camk=0.);v=T.v
    return cuts(v,t,C,[c['swal']-.12,'lets','hole','pack','cough','every','look','copy','mist','room','rew','send','past','cal','well','oneg','crowd',END])
if __name__=='__main__':main('lastone',frame,DUR,sys.argv)
