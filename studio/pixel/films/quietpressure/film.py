import sys;sys.path.insert(0,'/home/claude/px');sys.path.insert(0,'/home/claude/px/vid/quietpressure')
from scen import *
C,DUR=cues('quietpressure',dict(sleeps=('he sleeps',0,-.04),plays=('he plays',0,-.04),fri=('on fridays',0,-.02),so=('so what',0,-.06),brk=('breaking inside',0,-.04),follow=('follow his',0,-.06),into=('into a small',0,-.02),every=('every heartbeat',0,-.08),wall=('on this wall',0,0.),hard=('too hard',0,0.),about=('about a hundred',0,-.06),sow=('so the wall',0,-.06),skin=('your skin',0,-.10),tight=('tight shoe',0,-.12),thick=('it gets thick',0,-.07),chan=('the channel',0,-.05),and_=('and that pushes',0,-.06),up=('up again',0,-.04),
  now=('now go',0,-.08),kid=('in the kidney',0,-.08),filt=('the filters',0,-.06),scar=('scar',0,-.02),eye=('in the eye',0,-.08),stiff=('stiff arteries',0,-.06),press=('press on',0,-.03),heart=('the heart has',0,-.08),own=('so its own',0,-.03),grows=('grows thick',0,-.04),brain=('and in the brain',0,-.06),ves=('a vessel',0,-.06),burst=('burst',0,.02),none=('he feels none',0,-.08),nos=('no symptoms',0,-.04),first=('the first symptom',0,-.06),dam=('the damage',0,-.03),
  one=('one high',0,-.08),isnt=('isnt proof',0,-.02),some=('some people',0,-.08),run=('only run',0,-.02),unless=('so unless',0,-.06),check=('check again',0,-.08),real=('if its real',0,-.08),urine=('test his',0,-.06),blood=('his blood',1,-.07),hrt=('his heart',0,-.08),eyes=('and his eyes',0,-.04),treat=('then treat',0,-.08),still=('while he',0,-.04),end=('he feels perfect',0,-.08),meas=('measure him',0,-.06)),tail=1.05)
c=C;D2=DUR-.0
# ---------- his pressure, 0..1 (.5 = the line)
_K=[(0,.60),(c['every'],.60),(c['about'],.62),(c['sow'],.64),(c['thick'],.65),(c['chan'],.68),(c['and_'],.71),(c['and_']+.25,.72),(c['up']+.35,.80),(c['now'],.80),(c['kid'],.82),(c['eye'],.84),(c['heart'],.86),(c['brain'],.88),(c['none'],.90),(c['treat'],.86),(c['treat']+.5,.84),(c['still']+.7,.44),(DUR+1,.42)];PR=lambda t:float(np.interp(t,[a for a,_ in _K],[b for _,b in _K]))
def hz(t):K=[(0,1.05),(c['about'],1.05),(c['about']+.35,1.8),(c['sow']-.35,4.2),(c['sow']-.05,1.05),(c['treat'],1.05),(DUR+1,.95)];return float(np.interp(t,[a for a,_ in K],[b for _,b in K]))
_T=np.arange(0,DUR+2,.01);_B=np.cumsum([hz(x) for x in _T])*.01;_B-=np.interp(c['every']+.18,_T,_B)-20;PHB=lambda t:float(np.interp(t,_T,_B))
def thickk(t):return float(np.interp(t,[c['thick']+.05,c['thick']+.75,c['chan']+.1,c['chan']+.80,c['and_']+.2,c['up']+.4],[.0,.42,.48,.84,.86,1.]))
def flow(t):return PHB(t)*95+150*np.interp(t,_T,_T)*.4
def art(t,k,push=1.,hot=1.):
    p=PHB(t)%1;im,h=vessel(t,k,p,flow(t),push,hot);return im,h,p
def paceman(d,im,x,y,sc=1.,**k):return put(im,d['im'],d['m'],x,y,sc,**k)
def fp(d,n,x,y,sc=1.):p=d['pts'][n];h,w=d['m'].shape;return x+(p[0]-w/2)*sc,y+(p[1]-h/2)*sc
HT_=.30
def bxy(q,co):
    """ball centre for q seconds from the hit"""
    if q<0:u=-q/.30;return co[0]+20*u,co[1]-78*u
    return co[0]+330*q-0*q,co[1]-300*q+210*q*q
def header(t,S,hit=HT_,xr=0.,crack=0.,cuffg=0.):
    """close on him: ball meets forehead. t local"""
    i=int(np.argmin(np.abs(np.array([0,.06,.12,.18,.24,.30,.36,.45,.55,.65,.75,.85])-t))) if t<.88 else 12+int((t-.85)*5)%4
    d=S[i];dy=int(-26*math.sin(math.pi*cl((t+.05)/.72)));x,y=140+50*(1-ss(t,-.02,.28)),290+dy;im=np.roll(COURT_,0,1).copy();s=np.roll(np.roll(d['m'],0,0),0,1)
    if xr>0:
        im=np.clip(im*(1-.72*xr)+np.array([4,20,46])*.8*xr,0,255).astype(np.uint8)
    if xr>.5:z,cp=xray(d,t,crack);put(im,z,d['m'],x,y);
    else:paceman(d,im,x,y)
    f=fp(HEAD[5],'fore',140,290-26*math.sin(math.pi*.35/.72));co=(f[0]+17,f[1]-19);q=t-hit;bx,by=bxy(q,co)
    if q<0:
        for j in(3,2,1):X1,Y1=bxy(q-.022*j,co);cv2.circle(im,(int(X1),int(Y1)),22-3*j,(255,214,170),1)
    if by>-60 and bx<360:ball(im,bx,by,.86*(1+.0*abs(q)),t*1.6)
    if 0<=q<.20:
        for j in range(9):a=-2.4+j*.42;r0,r1=26+130*q,40+190*q;cv2.line(im,(int(co[0]-14+math.cos(a)*r0),int(co[1]+14+math.sin(a)*r0)),(int(co[0]-14+math.cos(a)*r1),int(co[1]+14+math.sin(a)*r1)),(255,244,190),3)
        r=np.random.default_rng(3)
        for j in range(16):a=r.uniform(-3.1,.6);R=30+r.uniform(120,320)*q;cv2.circle(im,(int(co[0]-14+math.cos(a)*R),int(co[1]+10+math.sin(a)*R+200*q*q)),1,(230,246,255),-1)
    return im,(x,y,d),co
COURT_=pitch(0)
def cal(v,t,t0):
    u=ss(t,t0,t0+.16)
    if u<=0:return
    J=np.pad(v,((90,0),(0,0),(0,0)));y=int(lp(-80,30,u))+90;x=184;J[y+4:y+72,x+4:x+74]=(10,8,18);J[y-2:y+70,x-2:x+72]=(18,16,24);J[y:y+68,x:x+70]=CREAM[60:128,x:x+70];J[y:y+20,x:x+70]=(206,52,60);J[y:y+3,x:x+70]=(250,120,110)
    for a in(14,52):J[y-6:y+7,x+a:x+a+5]=(200,206,216);J[y-6:y+7,x+a]=(255,255,255)
    txt(J,(x+36,y+44),'FRI',VT(48),(22,18,30),'mm');v[:]=J[90:]
def smallwin(v,im,cx,cy,sz,x,y,r,col,on=1.,shk=0.):
    """round window with a live piece of another scene; x,y on screen"""
    r=int(r*on)
    if r<6:return
    x,y=int(x+shk),int(y);x0,y0=int(cl(cx-sz/2,0,W-sz)),int(cl(cy-sz/2,0,H-sz));a=cv2.resize(im[y0:y0+sz,x0:x0+sz],(2*r,2*r),interpolation=cv2.INTER_AREA);D=np.hypot(XV-x,YV-y);v[(np.hypot(XV-x-3,YV-y-4)<r+5)]=(v[(np.hypot(XV-x-3,YV-y-4)<r+5)]*.4).astype(np.uint8);v[D<r+5]=(14,12,22);v[D<r+3.4]=col;v[D<r+1]=(14,12,22);k=D<r-.5;ys,xs=np.nonzero(k);v[ys,xs]=a[np.clip(ys-y+r,0,2*r-1),np.clip(xs-x+r,0,2*r-1)]
def caliper(v,p,x,h,col=(255,226,110)):
    for s in(-1,1):
        yb=CY+wob(np.array(x)*1.)+s*h;x_,y_=p(x,yb);e=int(y_-s*3);b=int(y_-s*3-s*15)
        P=np.array([(x_,e),(x_-8,e-s*9),(x_-3,e-s*9),(x_-3,b),(x_+3,b),(x_+3,e-s*9),(x_+8,e-s*9)],np.int32);cv2.fillPoly(v,[P],col);cv2.polylines(v,[P],True,(30,14,10),1)
def warm(a):return np.clip(a*np.array([1.05,.78,.80])+np.array([4,0,4]),0,255).astype(np.uint8)
_tr=np.random.default_rng(12);TC=[(_tr.uniform(0,6.28),_tr.uniform(.30,.80),_tr.uniform(0,1),_tr.integers(8)) for _ in range(30)]
def ride(t,a,b):
    q=(t-a)/(b-a);im=warm(TUN[int(cl(q)*(len(TUN)-22))+0]).copy();o=[]
    for an,r,f,j in TC:z=(f-(t-a)*.55)%1;o.append((z,an+.5*(t-a),r,j))
    for z,an,r,j in sorted(o,reverse=True):
        s=.26/(z+.10);R=r*36/(z+.13);x,y=150+math.cos(an)*R,250+math.sin(an)*R
        if -30<x<330 and -30<y<550:M.spr(im,rs(RB[0][int(j+t*5)%8],min(4.2,s*1.15)),x,y)
    return im
SB=asset('brain_side')
_sb=[np.array(bez(q,18)) for q in([(140,205),(128,176),(120,150),(96,128),(66,118)],[(128,176),(140,146),(150,112),(140,70),(120,46)],[(128,176),(160,150),(190,118),(212,96)],[(130,180),(170,170),(205,150),(226,132)],[(120,150),(112,112),(92,84),(80,60)])]
def headbrain(t,a):
    """glass head from the side with the brain and its arteries"""
    im=BGH.copy();sc=1.12;put(im,GHD,GHM,150,250,1.);A_=SB['im'].copy()
    for P in _sb:vline(A_,P,2.6,1.4)
    for i,P in enumerate(_sb):
        for j in range(3):x,y=P[int(((t*1.3+j/3+i*.2)%1)*(len(P)-1))];cv2.circle(A_,(int(x),int(y)),1,(255,230,200),-1)
    put(im,A_,SB['m'],BHX,BHY,BSCL);return im
_hs=asset('headm_l');BGH=bgd('060a18 0a1630 12264c 1c3c70 2a5a96',4,(150,230,140))
GHD=np.pad(glassim(dict(im=_hs['im'],m=_hs['m']),.62),((0,0),(0,0),(0,0)));GHM=_hs['m'];BSCL=_hs['view']['s']/SB['view']['s'];_o=apix(_hs,(0,.835,0.));BHX,BHY=150+float(_o[0])-GHM.shape[1]/2,250+float(_o[1])-GHM.shape[0]/2
CARD=dict(a='NO SYMPTOMS,',b='NO PROBLEM')
def four(t,flash_=0.):
    im=pitch(0);b=.5+.5*math.sin(t*2.6);d=HALF[int(t*3)%4];shadow(im,150,505,110,12);paceman(d,im,150,322,.86);return im,d
WIN=[('kid',(52,302)),('eye',(52,128)),('heart',(218,302)),('brain',(218,128))]
def frame(t):
    t=float(t)
    if t<c['sleeps']:                       # the header, and the crack nobody feels
        xr=1. if .34<t<.80 else 0.;im,(x,y,d),co=header(t,HEAD,HT_,xr,ss(t,.38,.52));dx,dy=shake(t-HT_,7);v,p=view(im,*[a+b for a,b in zip(keys(t,[(0,(158,262,1.12)),(.32,(164,250,1.16)),(.52,(178,246,1.42)),(.80,(176,250,1.34)),(c['sleeps'],(166,250,1.18))]),(dx,dy,0))])
        if xr and int(t*20)%3==0:edge(v,(224,30,50))
        LB(v,t,.03,c['sleeps']-.05,'NOTHING HURTS','',None,GRN,28)
    elif t<c['plays']:
        a=c['sleeps'];im=sleep(t);v,p=view(im,*keys(t,[(a,(150,236,1.12)),(c['plays'],(150,214,1.26))]));LB(v,t,a+.05,c['plays']-.05,'HE SLEEPS WELL','',None,GRN)
    elif t<c['so']:                         # Friday football
        a=c['plays'];s=(t-a)*430;im=pitch(s,s*.10);i=int((t-a)*19)%12;d=RUN[i];shadow(im,146,432,56,8);bb=abs(math.sin((t-a)*7.2));ball(im,232+16*math.sin((t-a)*7.2),412-24*bb,.40,(t-a)*2.6);shadow(im,232+16*math.sin((t-a)*7.2),430,16-4*bb,4,.6);paceman(d,im,134,292,.82)
        r=np.random.default_rng(4)
        for j in range(14):x=int((1-((t-a)*r.uniform(1.6,3)+r.random())%1)*400-50);y=int(r.uniform(370,500));cv2.line(im,(x,y),(x+int(r.uniform(16,44)),y),(255,206,150),1)
        v,p=view(im,*keys(t,[(a,(158,272,1.12)),(c['so'],(150,268,1.20))]));cal(v,t,c['fri']);LB(v,t,a+.05,c['so']-.05,'FOOTBALL','ON FRIDAYS',None,GRN)
    elif t<c['every']:                      # look inside, follow the blood
        a,b,f,i_=c['so'],c['brk'],c['follow'],c['into']
        if t<i_+.06:
            sw=lp(500,150,ss(t,a+.10,a+.55));im=glassman(t,True,1.,True,ss(t,b,b+.35)*(1-ss(t,f,f+.2)),sweep=sw if t<a+.6 else None);z=keys(t,[(a,(150,236,1.12)),(b,(150,228,1.16)),(f,(150,222,1.22)),(f+.35,(186,216,2.2)),(i_+.06,(247,268,6.5))]);dx,dy=shake(t-b,4);v,p=view(im,z[0]+dx,z[1]+dy,z[2])
            if b<t<f and int(t*7)%2:edge(v,(224,30,50))
            LB(v,t,a+.05,b-.04,'SO WHAT IS','SLOWLY BREAKING',None,RED);LB(v,t,b,f-.05,'INSIDE HIM?','',None,RED);LB(v,t,f,i_+.02,'FOLLOW','HIS BLOOD')
        else:v,p=view(ride(t,i_+.06,c['every']),150+6*math.sin(t*4),254,1.14);LB(v,t,i_+.1,c['every']-.05,'INTO A SMALL','ARTERY')
    elif t<c['skin']:                       # every beat knocks the wall
        a,w,h_,ab,s=c['every'],c['wall'],c['hard'],c['about'],c['sow'];im,h,pz=art(t,0.);kn=max(0,1-pz*3.2);z=keys(t,[(a,(150,250,1.12)),(w-.1,(150,250,1.14)),(w+.25,(150,300,1.60)),(ab-.1,(150,300,1.72)),(ab+.25,(150,250,1.12)),(s,(150,250,1.14)),(c['skin'],(150,290,1.5))]);v,p=view(im,z[0]+1.5*kn*math.sin(t*60),z[1]+2.6*kn*math.cos(t*47),z[2]);gauge(v,PR(t),t,26,.035*kn)
        LB(v,t,a+.05,w-.04,'EVERY HEARTBEAT','PUSHES',None);LB(v,t,w,ab-.05,'ON THIS WALL','TOO HARD',p(150,CY+72) if t<h_ else None);LB(v,t,ab,s-.04,'ABOUT 100,000','TIMES A DAY',None,GOLD);LB(v,t,s,c['skin']-.04,'SO THE WALL...','')
        if ab<t<s:
            q=ss(t,ab+.1,s-.15);n=int(100000*q)//10*10;box(v,60,78,150,36,(255,190,70));txt(v,(135,97),f'{n:,}',VT(32),(255,226,150),'mm')
    elif t<c['thick']:                      # like skin in a tight shoe
        a,g=c['skin'],c['tight'];pu=.5+.5*math.sin((t-a)*13);k=ss(t,g+.05,c['thick']-.02)
        im=BEN.copy();s=np.roll(np.roll(SHOE['m'],10,0),12,1)&~SHOE['m'];im[s]=(im[s]*.55).astype(np.uint8);put(im,SHOE['im'],SHOE['m'],140+2*pu,250,1.);v,p=view(im,*keys(t,[(a,(150,282,1.12)),(g,(184,292,1.18)),(c['thick'],(186,296,1.24))]));m=ss(t,g-.22,g+.02)
        if m>0:
            hx_,hy=p(268,330);sk=shoe_in(SKI[int(round(k*6))].copy(),pu);R=int(112*m);cx,cy=int(lp(hx_,135,m)),int(lp(hy,176,m));cv2.line(v,(hx_,hy),(cx,cy),(246,241,226),2);cv2.circle(v,(hx_,hy),14,(246,241,226),2);sm=cv2.resize(sk[130:390,40:300],(224,224),interpolation=0);D=np.hypot(XV-cx,YV-cy);v[D<R+7]=(12,12,22);v[D<R+5]=(196,206,220);v[(D<R+5)&(XV+YV<cx+cy-60)]=(246,250,255);v[D<R+1]=(12,12,22);z=D<R-1;ys,xs=np.nonzero(z);v[ys,xs]=sm[np.clip(ys-cy+112,0,223),np.clip(xs-cx+112,0,223)]
        LB(v,t,a+.05,c['thick']-.04,'LIKE SKIN IN','A TIGHT SHOE',None,GOLD)
    elif t<c['now']:                        # thick, narrow, pressure up again
        a,n,u,q=c['thick'],c['chan'],c['and_'],c['up'];k=thickk(t);im,h,pz=art(t,k,1.15,1.);kn=max(0,1-pz*3.2);z=keys(t,[(a,(150,322,1.75)),(n-.15,(150,318,1.70)),(n+.2,(150,250,1.30)),(u,(150,250,1.42)),(u+.3,(150,250,1.14)),(c['now'],(150,250,1.24))]);v,p=view(im,z[0]+1.8*kn*math.sin(t*60),z[1]+3.0*kn*math.cos(t*47),z[2]);gauge(v,PR(t),t,26,.04*kn)
        if t<n:
            for x in(96,204):
                yb=CY+h+16+0*k;x_,y0=p(x,CY+h+14);_,y1=p(x,CY+h+14+26+41*k);cv2.line(v,(x_,y0),(x_,y1),(24,10,14),5);cv2.line(v,(x_,y0),(x_,y1),(255,226,110),2)
                for yy in(y0,y1):cv2.line(v,(x_-7,yy),(x_+7,yy),(24,10,14),5);cv2.line(v,(x_-6,yy),(x_+6,yy),(255,226,110),2)
        elif t<u:
            for x in(88,212):caliper(v,p,x,h)
        LB(v,t,a+.05,n-.04,'IT GETS THICK','');LB(v,t,n,u-.05,'THE CHANNEL','GETS NARROW',None);LB(v,t,u,c['now']-.05,'AND THE PRESSURE','GOES UP AGAIN',None)
        if t>q-.05 and int(t*7)%2:edge(v,(224,30,50))
    elif t<c['kid']:                        # downstream: the whole tree, four places light up
        a=c['now'];im=np.roll(glassman(t,True,1.,False),52,0);im[:52]=NIGHT[:52];z=keys(t,[(a,(247,300,5.)),(a+.32,(150,244,1.12)),(c['kid']-.20,(150,244,1.14)),(c['kid'],(178,300,2.2))]);v,p=view(im,*z)
        for i,n in enumerate(('kid','eye','heart','brain')):
            q=t-a-.30-.10*i
            if q>0:x,y=p(OP[n][0],OP[n][1]+52);r=int(12+10*max(0,1-q*4)+2*math.sin(t*9+i));cv2.circle(v,(x,y),r+1,(20,6,14),3);cv2.circle(v,(x,y),r,(255,226,110),2)
        gauge(v,PR(t),t);LB(v,t,a+.05,c['kid']-.05,'NOW GO','DOWNSTREAM')
    elif t<c['eye']:                        # kidney
        a,f,s=c['kid'],c['filt'],c['scar']
        if t<f:
            q=(t-a)/(f-a);z=lp(1.02,2.3,q**2.2);w=int(VW/z);h=int(VH/z);cx,cy=lp(230,196,q),lp(262,150,q);x0,y0=int(cl(cx-w/2,0,460-w)),int(cl(cy-h/2,0,520-h));v=cv2.resize(KID[y0:y0+h,x0:x0+w],(VW,VH),interpolation=0)
        else:k=ss(t,f+.18,c['eye']-.20);im=filt(t,k);v,p=view(im,*keys(t,[(f,(150,232,1.75)),(s,(150,232,1.62)),(c['eye'],(150,228,1.50))]))
        gauge(v,PR(t),t);LB(v,t,a+.05,f-.03,'IN THE KIDNEY','');LB(v,t,f,c['eye']-.05,'THE FILTERS','SCAR')
    elif t<c['heart']:                      # eye
        a,s,pr=c['eye'],c['stiff'],c['press']
        if t<s:
            v,p=view(EC.fundus(t,.35+.65*ss(t,a,a+.22)),*keys(t,[(a,(150,250,1.10)),(s-.18,(150,250,1.14)),(s,(120,180,3.4))]))
        else:k=ss(t,s+.15,pr+.45);im=crossing(t,k);v,p=view(im,*keys(t,[(s,(150,250,1.14)),(pr,(158,240,1.30)),(c['heart'],(162,240,1.52))]))
        gauge(v,PR(t),t);LB(v,t,a+.05,s-.03,'IN THE EYE','');LB(v,t,s,pr-.03,'STIFF ARTERIES','',p(214,176) if s<=t else None);LB(v,t,pr,c['heart']-.05,'PRESS ON','THE VEINS',p(128,228) if t>pr else None)
    elif t<c['brain']:                      # heart: whole, then cut across
        a,o,g=c['heart'],c['own'],c['grows'];f=1.55;pz=((t-a)*f)%1;sq=math.sin(math.pi*cl(pz/.5))**1.2;k=.86*ss(t,o-.05,g+.42);u=ss(t,a+.42,a+.72)
        if u<=0:im=CH.copy();heart(im,t,'beat');sc=1+.035*sq;v,p=view(im,150,246,1.12*sc)
        else:
            im=cutheart(t,k,sq);im=np.roll(im,60,0);
            A_,m_=HB[int(pz*24)%24];put(im,A_,m_,166,int(lp(250,168,u)),lp(1.,.34,u));cy=int(lp(250,130,u));n=int(lp(300,214,u))
            if u>.9:
                P=[(104,170),(224,152),(236,162),(116,182)];q=[np.array(P,np.int32)];J=im.copy();cv2.fillPoly(J,q,(255,236,170));k_=TL<.45;im[k_]=J[k_];cv2.polylines(im,q,True,(255,240,190),1);cv2.line(im,(106,180),(44,272),(255,240,190),1);cv2.line(im,(234,162),(278,290),(255,240,190),1)
            v,p=view(im,*keys(t,[(a+.42,(150,262,1.12)),(o,(152,262,1.12)),(c['brain'],(156,266,1.17))]))
        if t>o+.1:
            for an in(.25,1.75,-1.3):
                ri=(64-34*k)*(1-(.20+.10*k)*sq);x0,y0=HX+math.cos(an)*(ri+3),HY+60+math.sin(an)*(ri+3);x1,y1=HX+math.cos(an)*100,HY+60+math.sin(an)*100;A0,A1=p(x0,y0),p(x1,y1);cv2.line(v,A0,A1,(24,10,14),5);cv2.line(v,A0,A1,(255,226,110),2)
                for q in(A0,A1):cv2.circle(v,q,4,(24,10,14),-1);cv2.circle(v,q,3,(255,226,110),-1)
        gauge(v,PR(t),t,26,.03*sq);LB(v,t,a+.05,o-.03,'THE HEART HAS','TO PUSH HARDER');LB(v,t,o,c['brain']-.05,'ITS OWN WALL','GROWS THICK')
    elif t<c['none']:                       # brain
        a,s,b=c['brain'],c['ves'],c['burst'];q=t-b
        if t<s:im=headbrain(t,a);v,p=view(im,*keys(t,[(a,(150,250,1.10)),(a+.42,(150,240,1.16)),(s,(BHX+10,BHY-6,3.4))]))
        else:
            k=ss(t,s+.05,b-.04);im=brainv(t,k,q,PHB(t));dx,dy=shake(q,8);z=keys(t,[(s,(166,250,1.30)),(b,(176,250,1.66)),(c['none'],(176,250,1.16))]);v,p=view(im,z[0]+dx,z[1]+dy,z[2]);flash(v,q)
            if q>.1 and int(t*8)%2:edge(v,(224,30,50))
        gauge(v,PR(t),t);LB(v,t,a+.05,s-.03,'IN THE BRAIN','');LB(v,t,s,c['none']-.05,'A VESSEL','CAN BURST')
    elif t<c['one']:                        # he feels none of it
        a,n,f,dm=c['none'],c['nos'],c['first'],c['dam'];im,d=four(t);v,p=view(im,*keys(t,[(a,(150,262,1.12)),(c['one'],(150,262,1.12))]));u0=ss(t,dm,dm+.12);al=u0*(int(t*9)%2)
        for i,(k,(x,y)) in enumerate(WIN):
            on=ss(t,a+.05+.07*i,a+.22+.07*i);q=d['pts'][{'kid':'kidR','eye':'eyeR','heart':'heart','brain':'brain'}[k]];X1,Y1=p(150+(q[0]-150)*.86,322+(q[1]-260)*.86)
            if on>.9:cv2.line(v,(X1,Y1),(x,y),(18,16,24),4);cv2.line(v,(X1,Y1),(x,y),(246,241,226),1);cv2.circle(v,(X1,Y1),4,(18,16,24),-1);cv2.circle(v,(X1,Y1),3,(255,90,90),-1)
            if k=='kid':s=(filt(t,1.),150,236,200)
            elif k=='eye':s=(crossing(t,1.),158,250,170)
            elif k=='heart':s=(cutheart(t,.86,max(0,math.sin(t*8))),172,248,216)
            else:s=(brainv(t,1.,1.2 if t>f else -1,PHB(t)),190,250,190)
            smallwin(v,*s,x,y,44+3*u0,(255,60,70) if al else (246,241,226),on,2*math.sin(t*50+i)*u0*(t<dm+.4))
        if al:edge(v,(224,30,50))
        LB(v,t,a+.05,n-.05,'HE FEELS','NONE OF IT',None,GRN)
        if n<=t<f:x=card(v,t-n,CARD['a'],CARD['b'],362);cross(v,t-f+.34,*x)
        LB(v,t,f,c['one']-.05,'THE FIRST SYMPTOM','CAN BE THE DAMAGE')
    elif t<c['some']:                       # one high reading
        a=c['one'];im=CLIN.copy();v,p=view(im,120,250,1.3);v=(v*.62).astype(np.uint8);q=t-a;va=lp(.12,.70,ss(q,.05,.40))+.05*math.exp(-max(0,q-.4)*5)*math.sin(q*26)*(q>.35);dx,dy=shake(q-.38,4);dial(v,135+dx,190+dy,int(104+6*ss(q,.3,1.4)),va,t)
        for i in range(3):
            x=66+i*46;box(v,x,318,38,30,(255,90,90) if i==0 else (90,110,130));txt(v,(x+20,334),'1' if i==0 else '?',VT(32),(255,150,140) if i==0 else (150,170,190) if int(t*4+i)%2 else (90,110,130),'mm')
        LB(v,t,a+.05,c['some']-.05,'ONE HIGH READING',"ISN'T PROOF",None,GOLD)
    elif t<c['unless']:                     # the doctor walks in, the needle jumps
        a,r=c['some'],c['run'];im=CLIN.copy();u=ss(t,r-.22,r+.10);hi=ss(t,r+.05,r+.35)
        if u>0:q=DOC[int(t*2)%2];x=lp(370,240,u);put(im,q['im'],q['m'],x,236+2*math.sin(t*14)*(u<1),.98);stetho(im,q,x,236,.98)
        seat(im,MAN2[(int(t*3)%4)+(0 if hi>.3 else 4)],t,'HIGH' if hi>.5 else 'OK',(255,120,110) if hi>.5 else (120,240,170),x=160,y=282);v,p=view(im,*keys(t,[(a,(150,266,1.12)),(c['unless'],(152,264,1.15))]));dial(v,46,84,40,lp(.36,.68,hi),t,False);LB(v,t,a+.05,r-.03,'SOME PEOPLE','',None,GOLD,296);LB(v,t,r,c['unless']-.05,'ONLY RUN HIGH','NEAR A DOCTOR',None,GOLD,296)
    elif t<c['check']:                      # the exception
        a=c['unless'];im=CLIN.copy();v,p=view(im,120,250,1.3);v=(v*.5).astype(np.uint8);q=t-a;va=lp(.60,.95,ss(q,.10,.55));dx,dy=1.6*math.sin(t*60)*(q>.5),0;dial(v,135+dx,196,110,va,t)
        if q>.5 and int(t*8)%2:edge(v,(224,30,50))
        LB(v,t,a+.05,c['check']-.05,"UNLESS IT'S",'VERY HIGH')
    elif t<c['urine']:                      # his own kitchen
        a,r=c['check'],c['real'];im=HOME.copy();q=ss(t,a+.25,a+.6);seat(im,TABLE[int(t*3)%4],t,'HIGH' if q>.5 else '...',(255,120,110));v,p=view(im,*keys(t,[(a,(150,262,1.12)),(r,(150,262,1.14)),(c['urine'],(150,264,1.16))]));dial(v,224,84,38,lp(.20,.68,q),t,False)
        if t>=r-.02:
            for i in range(3):
                u=ss(t,r+.05+.10*i,r+.17+.10*i)
                if u>0:
                    x=14+i*27;h=int(46*u);v[90-h:92,x-2:x+22]=(18,16,24);v[92-h:90,x:x+20]=(226,52,64);v[92-h:94-h,x:x+20]=(255,160,150)
            v[90:93,8:94]=(246,241,226);v[66:68,8:94]=(246,241,226)
        LB(v,t,a+.05,r-.05,'CHECK AGAIN','AT HOME',None,GRN);LB(v,t,r,c['urine']-.04,"IF IT'S",'REAL')
    elif t<c['treat']:                      # four tests
        k=[c['urine'],c['blood'],c['hrt'],c['eyes'],c['treat']];i=sum(t>=x for x in k[1:4]);q=t-k[i];a,b=k[i],k[i+1]
        if i==0:im=BEN.copy();liquidcup(im,t,q);v,p=view(im,*keys(t,[(a,(150,262,1.14)),(b,(150,258,1.34))]))
        elif i==1:im=BEN.copy();btube(im,t,q);v,p=view(im,*keys(t,[(a,(150,262,1.14)),(b,(150,258,1.34))]))
        elif i==2:v,p=view(ecgpaper(t,q),150,236,1.12)
        else:im,e=eyetest(t,q);v,p=view(im,*keys(t,[(a,(150,262,1.14)),(b,(156,256,1.32))]))
        for j in range(4):
            x=70+j*36;on=j<=i;cv2.circle(v,(x,40),12,(14,14,24),-1);cv2.circle(v,(x,40),10,(30,190,130) if on else (60,70,90),-1)
            if on:cv2.line(v,(x-5,40),(x-1,44),(255,255,255),2);cv2.line(v,(x-1,44),(x+6,35),(255,255,255),2)
        for j,s in enumerate(('TEST HIS URINE','HIS BLOOD','HIS HEART','AND HIS EYES')):LB(v,t,k[j]+.02,k[j+1]-.03,s,'',None,GRN)
    elif t<c['end']:                        # treat it while he feels fine
        a,s=c['treat'],c['still']
        if t<s:im=pills(t,t-a);v,p=view(im,*keys(t,[(a,(150,232,1.12)),(s,(150,220,1.30))]));gauge(v,PR(t),t)
        else:
            k=1-.0*ss(t,s,c['end']);im,h,pz=art(t,k,lp(1.,.25,ss(t,s+.1,s+.7)),lp(1.,.2,ss(t,s+.1,s+.7)));v,p=view(im,*keys(t,[(s,(150,250,1.26)),(c['end'],(150,250,1.12))]));gauge(v,PR(t),t);im2=pitch(0);d=HALF[int(t*3)%4];paceman(d,im2,150,300,1.);smallwin(v,im2,150,150,150,212,300,48,(120,240,170),ss(t,s+.08,s+.25))
        LB(v,t,a+.05,s-.04,'THEN TREAT IT','',None,GRN);LB(v,t,s,c['end']-.05,'WHILE HE STILL','FEELS FINE',None,GRN)
    else:                                   # cuff on, ball in the air, round again
        a,m=c['end'],c['meas'];e=DUR-.16;hb=m+.10
        if t<hb-.32:tl=1.0+(t-a);im,_,co=header(tl,HEADC,-9)
        else:
            tl=t-hb+HT_
            if t>hb+.85:tl=max(0.,.26-.26*(t-hb-.85)/(DUR-hb-.85))+0.;im,_,co=header(tl,HEADC,9.);
            else:im,_,co=header(tl,HEADC,HT_)
        if t>hb+.85:
            q=t-DUR;u=-q/(DUR-hb-.85);bx,by=lp(co[0]+20,co[0]+120,u),lp(co[1]-78,co[1]-300,u);ball(im,bx,by,.86,(q)*1.6)
        dx,dy=shake(t-hb,7);v,p=view(im,*[i+j for i,j in zip(keys(t,[(a,(158,284,1.16)),(m,(150,286,1.20)),(hb+.75,(152,286,1.18)),(DUR-.05,(158,262,1.12)),(DUR,(158,262,1.12))]),(dx,dy,0))])
        if t>=m:
            d=HEADC[12];X1,Y1=p(*fp(d,'cufR',140,290));
            for i in range(2):r=int(14+((t*1.5+i*.5)%1)*26);(cv2.circle(v,(X1,Y1),r,(255,240,190),2) if t<DUR-.2 else None)
        gauge(v,PR(t),t,int(lp(26,-60,ss(t,a+.45,a+.75)))) if t<a+.74 else None
        LB(v,t,a+.05,m-.05,'HE FEELS PERFECT','',None,GRN);LB(v,t,m,DUR-.10,'MEASURE HIM','ANYWAY',None,GRN)
    return cuts(v,t,C,['sleeps','plays','so',c['into']+.06,'every','skin','thick','now','kid','filt','eye','stiff','heart','brain','ves','none','one','some','unless','check','urine','blood','hrt','eyes','treat','still','end',DUR])
import eyec as EC
if __name__=='__main__':main('quietpressure',frame,DUR,sys.argv)
