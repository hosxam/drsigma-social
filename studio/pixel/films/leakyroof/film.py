import sys;sys.path.insert(0,'/home/claude/px/vid/leakyroof')
from scen import *
C,DUR=cues('leakyroof',dict(sun=('on sunday',0,-.06),why=('so why',0,-.06),nos=('no sneezing',0,-.08),nst=('no sore',0,-.05),clear=('just clear',0,-.08),one=('from one',0,-.04),bend=('he bends',0,-.08),fast=('and it drips',0,-.04),salt=('he says it',0,-.08),
    up=('follow it',0,-.08),roof=('to the roof',0,.0),thin=('the bone is',0,-.05),brain=('right above',0,-.06),floa=('floating',0,-.12),sheet=('one tough',0,-.08),fell=('when he fell',0,-.08),crack=('the bone cracked',0,-.10),snap=('cracked',0,.0),tore=('sheet tore',0,.0),tor2=('tore',0,.0),run=('so the fluid',0,-.08),out=('is running',0,-.05),
    hole=('and a hole',0,-.08),germ=('can let',0,-.04),men=('thats how',0,-.08),later=('can start',0,.0),dont=('so dont',0,-.08),no=('tissue',0,.12),catch=('catch some',0,-.08),look=('look for',0,-.08),eyes=('two black',0,-.10),ear=('a bruise',0,-.10),drum=('blood behind',0,-.12),ct=('then a',0,-.08),hour=('within the',0,-.08),call=('and call',0,-.08),his=('his nose isnt',0,-.08),skull=('his skull',0,-.08),last=('leaking',0,.0)),tail=1.05)
LOOP=DUR-.62;HIT=.36
def frm(t,a,b):return ss(t,a,b)
def blink(t):p=(t*.31+.3)%1;return .05 if p>.965 else 1.
def hook(q):
    """q=0 is the first frame: the drop has just let go; it lands at HIT"""
    im=STEP.copy();nx,ny=150,146;top=270
    k=np.hypot((X_-156)/118,(Y_-360)/15)<1;shade(im,k,.75,(40,20,40))
    b=0
    if q>=HIT:b=2.2*math.exp(-(q-HIT)*9)*math.sin((q-HIT)*40)
    d=HELM['big'];pasta(im,d['im'],d['m'],135,110,146,310+b,1.,0,None)
    f=PROF.face(open=(0.,0.));br=1.2*math.sin(q*1.7);pasta(im,f,PROF.m,325,234,nx,ny-7+br,.96,-34)
    y0=ny+4;fall=top-y0
    per=.95;p=(q-HIT+per*10)%per     # time since a landing
    tf=.40;s=per-p                    # time to next landing
    if s<tf:u=1-s/tf;drop(im,nx+2,lp(y0+4,top,u*u*.85+u*.15),6.2,.9)
    else:g=p/(per-tf);drop(im,nx+2,y0+1+br+3*g,2.2+3.8*g,.2+.5*g)
    if q>=HIT-.01 or q<0:splash(im,nx+2,top,p,1.25,int((q-HIT)/per+20))
    # water already collected on the shell runs down the crack
    if q>HIT:
        for j in range(3):
            u=((q-HIT)*.9+j*.33)%1;x=lp(152,176,u)+3*math.sin(u*9);y=lp(276,352,u*u);drop(im,x,y,2.6,.2)
    return im
def front(t,sp,ax,ay,x,y,sc=1.,rot=0.,bg=None,**kw):
    im=(CLOSE if bg is None else bg).copy();pasta(im,sp.face(**kw),sp.m,ax,ay,x,y,sc,rot);return im
def nost(sp,ax,ay,x,y,sc,X0=9.4,Y0=756.,Z0=122.):
    """canvas position of his left nostril"""
    a=np.array([X0,Y0,Z0])/1000;d=(a-sp.c)@NR[id(sp)].T;px=d[0]*sp.s+sp.w/2;py=sp.h/2-d[1]*sp.s;return x+(px-ax)*sc,y+(py-ay)*sc
NR={id(o):LDP(n)['view']['R'] for n,o in(('bust',BUST),('face',FACE),('nose',NOSE),('prof',PROF),('q34',Q34),('ear',EAR))}
def tickbox(v,t,t0,x,y,a,b):
    """small cream card with a red cross"""
    if t<t0:return
    w,h=int(max(VT(32).getlength(a),VT(32).getlength(b)))+16,(58 if b else 32);k=ss(t,t0,t0+.13);y=int(lp(-70,y,k));
    if y<2:return
    v[y+3:y+h+3,x+3:x+w+3]=(10,8,14);v[y-2:y+h+2,x-2:x+w+2]=(18,16,24);v[y:y+h,x:x+w]=CREAM[y:y+h,x:x+w];txt(v,(x+w//2,y+16),a,VT(32),(22,18,30),'mm')
    if b:txt(v,(x+w//2,y+42),b,VT(32),(22,18,30),'mm')
    cross(v,t-t0-.30,x,y,w,h)
def tube_fill(im,o,x,y,lv,t,sc=1.):
    """the clear pot in the gloved hand; pasted with its mouth centre at x,y. lv 0..1"""
    d=HND['pot'];a=d['im'].copy();(mx,my),(bx,by),_,_=d['pts'];pid=d['pid'];h,w=pid.shape;yy,xx=np.mgrid[0:h,0:w];tb=pid==1;L=(a@np.array([.3,.59,.11]))/255.
    top=by+4-(by-my-24)*lv+1.2*np.sin(xx*.5+t*9);wa=tb&(yy>top);g=tb&~wa;sh=np.abs(xx-mx)/25.
    c=np.clip(np.array([206,226,236])*(.55+.5*L[...,None]),0,255);a[g]=c[g];b=BT[:h,:w];i=np.clip(((.62-.22*sh**2-.12*(xx-mx)/25+.05*np.sin(yy*.4-t*6))*6+(b-.5)*.8).astype(int),1,5);a[wa]=CLR[i][wa];e=wa&(np.abs(yy-top)<1.6);a[e]=(232,252,255);hl=tb&(np.abs(xx-mx+16)<1.6)&(yy>my+20);a[hl]=(250,255,255)
    for j in range(1,5):
        yy_=int(lp(by-4,my+30,j/5));k=tb&(np.abs(yy-yy_)<1)&(xx>mx+8);a[k]=(60,80,110)
    pasta(im,a,d['m'],mx,my,x,y,sc)
def board(t,q):
    """three clue cards, still covered"""
    im=PLUM.copy()
    for i in range(3):
        y=66+i*98;k=ss(q,.04+i*.12,.26+i*.12);x=int(lp(330,52,k));w,h=196,90
        if x>=W:continue
        x1=min(W,x+w);im[y+5:y+h+5,x+5:min(W,x1+5)]=(14,8,24);im[y:y+h,x:x1]=CRB[i][:h, :x1-x]
        cv2.rectangle(im,(x,y),(x+w,y+h),(18,14,28),2)
    u=ss(q,.45,1.15);mx,my=lp(80,206,u)+4*math.sin(t*3),lp(116,306,u)
    cv2.line(im,(int(mx+26),int(my+26)),(int(mx+62),int(my+66)),(30,14,18),13);cv2.line(im,(int(mx+26),int(my+26)),(int(mx+61),int(my+65)),(176,84,44),9);cv2.line(im,(int(mx+24),int(my+25)),(int(mx+58),int(my+61)),(240,160,96),2)
    R=36;yy,xx=np.mgrid[0:H,0:W];d=np.hypot(xx-mx,yy-my);g=d<R;s=im.copy();sx=np.clip((mx+(xx-mx)/1.45).astype(int),0,W-1);sy=np.clip((my+(yy-my)/1.45).astype(int),0,H-1);im[g]=np.clip(s[sy[g],sx[g]].astype(int)+18,0,255).astype(np.uint8);k=(d>=R)&(d<R+6);im[k]=ramp(np.clip(.6-.35*((xx-mx)+(yy-my))/60,0,.99),hx('3a2a14 6e5020 a88034 dcb45c fae6a4'),.8)[k];im[(np.abs(d-R-6)<1)|(np.abs(d-R)<.8)]=(24,14,14);return im
def _cards():
    o=[];f=FACE.face(rac=1.);a=f.copy();a[~FACE.m]=(90,140,150);c=a[150:250,52:248]
    e=earpic(0.,1.)[150:250,60:256];d=eardrum(0.)[162:262,52:248]
    for q in(c,e,d):
        q=q.copy();g=(q@np.array([.3,.59,.11]))[...,None]*np.array([.42,.40,.62]);k=BT[:100,:196]<.62;q[k]=np.clip(g*.55+14,0,255).astype(np.uint8)[k];q[~k]=np.clip(g*.8+10,0,255).astype(np.uint8)[~k];txt(q,(98,52),'?',VT(48),(250,236,200),'mm',(20,12,30));o.append(q)
    return o
_EP=None
def earpic(t,k=1.):
    """bruise over the bone behind the ear"""
    global _EP
    if _EP is None:
        a=EAR.im.copy();m=EAR.m;yy,xx=np.mgrid[0:EAR.h,0:EAR.w]
        g=np.hypot((xx-158-.25*(yy-240))/30.,(yy-246)/47.)+.10*noise(EAR.h,EAR.w,7,4)/noise(EAR.h,EAR.w,7,4).std()*.6;sk=m&(a[...,0].astype(int)>a[...,2]+30);L=(a@np.array([.3,.59,.11]))[...,None]/255.
        gd=g+.30*(BT[:EAR.h,:EAR.w]-.5);tn=np.where((gd<.62)[...,None],np.array([92,54,112]),np.where((gd<.98)[...,None],np.array([132,72,110]),np.array([176,132,84])));q=np.clip(L*tn*1.75+np.array([8,4,14]),0,255);_EP=(a,np.clip(a*.15+q*.85,0,255).astype(np.uint8),sk,np.clip(1.45-g,0,1)*1.6)
    a,q,sk,al=_EP;b=a.copy();z=sk&(BT[:EAR.h,:EAR.w]<np.minimum(al*k,.95));b[z]=q[z];im=CLOSE.copy();pasta(im,b,EAR.m,150,260,150,250);return im
CRB=_cards()
def saltlens(v,t,q,x,y):
    R=int(56*ss(q,0,.2));
    if R<4:return
    yy,xx=np.mgrid[0:VH,0:VW];d=np.hypot(xx-x,yy-y);k=d<R;ys,xs=np.nonzero(k);fluid(v,ys,xs,np.clip((d[k]/R-.7)*3,0,1),t,5)
    r=np.random.default_rng(5)
    for i in range(12):
        a=r.uniform(0,6.3);rr=(R-13)*r.random()**.6;px=x+rr*math.cos(a+t*.3);py=y+rr*math.sin(a+t*.3)+2*math.sin(t*2+i);s=r.uniform(4,7);an=t*.8+i;b=cv2.boxPoints(((px,py),(s*2,s*2),math.degrees(an))).astype(np.int32)
        if rr<R-12:cv2.fillPoly(v,[b],(246,250,255));cv2.fillPoly(v,[np.array([b[0],b[1],((b[1]+b[2])/2).astype(int)])],(190,214,236));cv2.polylines(v,[b],True,(24,50,96),1)
    cv2.circle(v,(x,y),R,(16,20,40),4);cv2.circle(v,(x,y),R,(236,240,246),2)
def tissue(im,x,y,t):
    P=[]
    for i in range(90):a=lp(-3.35,.20,i/89);R=72+6*abs(math.sin(a*4.5+.4))+4*math.sin(a*2.3+1)+1.5*math.sin(t*3+a*3);P.append((x+R*math.cos(a)*.95,y+R*math.sin(a)*.92))
    P.append((x+15,y+22));P.append((x-15,y+22));k=np.zeros((H,W),np.uint8);cv2.fillPoly(k,[np.array(P,np.int32)],1);k=k>0;th=np.arctan2(Y_-y-10,X_-x);v=.78+.13*np.sin(th*9+.8+noise(H,W,14,6)*1.6)-.08*((X_-x)/70)+.02*noise(H,W,1.,3);o=cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0;im[o]=(60,72,104);im[k]=ramp(np.clip(v,0,.99),hx('7a8cb0 a4b4ce c8d4e4 e4ecf4 f8fbfe ffffff'),.9)[k]
    d=HND['fist'];pasta(im,d['im'],d['m'],98,92,x,y+34)
def flight(q):
    """slow replay of the fall: 0..1"""
    im=np.roll(ROAD,-int(q*46),1);k=np.hypot((X_-lp(150,190,q))/100,(Y_-416)/9)<1;shade(im,k,.75,(8,10,24))
    pasta(im,BIK['im'],BIK['m'],165,120,lp(104,92,q),lp(330,322,q),.88,lp(-14,-46,q))
    e=q**1.6;x,y,a=lp(112,146,q),lp(196,344,e),lp(12,-36,q)
    for j in(2,1):
        q2=max(0,q-.07*j);K=im.copy();pasta(K,FLY['im'],FLY['m'],150,150,lp(112,146,q2),lp(196,344,q2**1.6),1.05,lp(12,-36,q2));m=DM<.28-.08*j;im[m]=K[m]
    pasta(im,FLY['im'],FLY['m'],150,150,x,y,1.05,a)
    for i in range(10):
        r=np.random.default_rng(i);px=lp(112,30+i*21,q)+r.uniform(-9,9);py=404-abs(math.sin(q*3+i))*30*q-r.uniform(0,8);cv2.circle(im,(int(px),int(py)),2,(210,206,200),-1)
    return im
def frame(t):
    c=C;A=[]
    if t<c['sun'] or t>=LOOP:
        q=t if t<c['sun'] else t-DUR;im=hook(q);z=lp(1.14,1.22,cl(t/2)) if q>=0 else 1.14;v,p=view(im,150,238,z);
        if q>=0:LB(v,t,.42,c['sun']-.02,'HE FELL OFF HIS','BIKE ON FRIDAY',None,RED,388)
    elif t<c['why']:
        u=ss(t,c['sun'],c['why']);f=dict(open=(blink(t),)*2,brow=.2,gaze=(0,-1.5));im=front(t,BUST,190,168,150,196+math.sin(t*1.7),1.05,**f);nx,ny=nost(BUST,190,168,150,196+math.sin(t*1.7),1.05);dripper(im,nx,ny,t,.8,240,3.4,.5);v,p=view(im,152,lp(232,226,u),lp(1.12,1.45,u));LB(v,t,c['sun']+.05,c['why']-.03,'NOW HIS NOSE','IS RUNNING',None,BLU)
    elif t<c['nos']:
        u=ss(t,c['why'],c['nos']);o=blink(t);im=front(t,FACE,150,260,150,206+math.sin(t*1.7),1.0,open=(o,o),pain=.35,gaze=(0,-2));nx,ny=nost(FACE,150,260,150,206+math.sin(t*1.7),1.);dripper(im,nx,ny,t,.7,260,4.4,.45);v,p=view(im,154,lp(226,236,u),lp(1.2,1.42,u));LB(v,t,c['why']+.03,c['nos']-.03,"SO WHY ISN'T",'IT A COLD?',None,RED)
    elif t<c['clear']:
        im=front(t,BUST,190,168,150,214+math.sin(t*1.7),1.0,open=(blink(t),)*2,brow=.3*math.sin(t*2));nx,ny=nost(BUST,190,168,150,214+math.sin(t*1.7),1.);dripper(im,nx,ny,t,.8,240,3.2,.5);v,p=view(im,150,lp(232,240,cl((t-c['nos'])/1.8)),1.14);tickbox(v,t,c['nos']+.06,26,306,'SNEEZING','');tickbox(v,t,c['nst']+.06,92,366,'SORE THROAT','')
    elif t<c['bend']:
        u=ss(t,c['clear'],c['clear']+1.2);im=front(t,NOSE,150,260,150,260+math.sin(t*1.7)*.8,1.,open=(1.,1.));y0=260+math.sin(t*1.7)*.8;nx,ny=nost(NOSE,150,260,150,y0,1.,9.2,755.,121.);mx,_=nost(NOSE,150,260,150,y0,1.,-9.2,755.,121.)
        # a thin wet track, one side only
        for j in range(26):
            yy=int(ny+2+j);xx=int(nx+1.2*math.sin(j*.4));im[yy,xx-2:xx+3]=np.clip(im[yy,xx-2:xx+3]*.75+np.array([40,66,80]),0,255).astype(np.uint8);im[yy,xx-1]=(222,242,250)
        dripper(im,nx,ny,t-c['clear']+.3,.72,280,7.,.55);v,p=view(im,lp(150,154,u),lp(196,236,u),lp(1.12,1.5,u))
        if t>c['one']:
            q=t-c['one'];a,b=p(nx,ny-7);cv2.circle(v,(a,b),int(19+2*math.sin(t*9)),(20,40,90),4);cv2.circle(v,(a,b),int(19+2*math.sin(t*9)),(120,220,255),2)
        LB(v,t,c['clear']+.02,c['one']-.02,'JUST CLEAR','WATER',None,BLU);LB(v,t,c['one'],c['bend']-.03,'FROM ONE SIDE','ONLY',None,BLU)
    elif t<c['salt']:
        q=t-c['bend'];i=min(2,int(q*7)) if q<.43 else 2-int(abs(math.sin(q*2.2))*1.2);d=TIE[i];im=WIDE.copy();k=np.hypot((X_-128)/118,(Y_-452)/11)<1;shade(im,k,.72,(50,20,40));sx,sy=116,330;pasta(im,d['im'],d['m'],165,180,sx,sy,1.16)
        nx,ny=sx+(TNX[i][0]-165)*1.16,sy+(TNX[i][1]-180)*1.16;fs=t>c['fast'];per=.26 if fs else .62;gy=452
        dripper(im,nx,ny,t,per,gy-ny,3.0,.25 if fs else .4,sp=1,sc=.85)
        if fs:
            for j in range(3):p_=(t*2.4+j/3)%1;drop(im,nx+1,ny+5+(gy-ny)*p_*p_,2.8,.7)
            k=np.hypot((X_-nx)/(10+16*cl(t-c['fast'])),(Y_-gy)/3.4)<1;im[k]=ramp(np.clip(.6+.2*np.sin(X_*.5+t*9),0,.99),CLR[1:],.8)[k]
        u=ss(t,c['fast']-.1,c['fast']+.5);v,p=view(im,lp(150,196,u),lp(300,340,u),lp(1.12,1.5,u));LB(v,t,c['bend']+.04,c['fast']-.03,'HE BENDS DOWN','TO TIE HIS SHOE',None,GOLD,40);LB(v,t,c['fast'],c['salt']-.03,'IT DRIPS','FASTER',None,RED,40)
    elif t<c['up']:
        q=t-c['salt'];im=front(t,NOSE,150,260,150,216,1.12,open=(1.,1.),mouth=.12+.10*math.sin(t*9)*(q>.3));nx,ny=nost(NOSE,150,260,150,216,1.12,9.2,755.,121.);u=cl(q/.55);yy=lp(ny,ny+46,u*u);
        for j in range(int(yy-ny)):xx=int(nx-6*(j/46)+1.2*math.sin(j*.4));im[int(ny+j),xx-2:xx+3]=(np.array([150,196,220]) if j%5 else np.array([230,246,252]))
        drop(im,nx-6*u,yy,6.5,.4);v,p=view(im,150,lp(228,238,cl(q/1.2)),1.28);a,b=p(nx-6,ny+46);
        if q>.45:cv2.line(v,(a,b),(196,96),(16,20,40),4);cv2.line(v,(a,b),(196,96),(236,240,246),2);saltlens(v,t,q-.45,196,88)
        LB(v,t,c['salt']+.04,c['up']-.03,'IT TASTES','SALTY',None,BLU,384)
    elif t<c['fell']:
        S=SN;F=S['fp'];k=ss(t,c['up']+.15,c['roof']+.75);i=int((1-k)*(len(F)-1));x,y=F[i];gx,gy=S['P'](.0645,.8082);th=.9*ss(t,c['thin'],c['thin']+.25)*(1-ss(t,c['brain'],c['brain']+.3));bx=.8*ss(t,c['floa']+.05,c['floa']+.5)*(1-ss(t,c['sheet']-.1,c['sheet']+.2));dh=ss(t,c['sheet'],c['sheet']+.35)
        im=sect(S,t,0,0,dh,th,bx,0,0,7)
        if t<c['thin']:       # dots of light lead the way up
            for j in range(9):
                u=(t*.8+j/9)%1;a,b=F[int((1-u)*(len(F)-1))];cv2.circle(im,(int(a),int(b)),4,(12,30,70),-1);cv2.circle(im,(int(a),int(b)),3,(160,230,255),-1)
        w=ss(t,c['brain']-.05,c['brain']+.9);w2=ss(t,c['sheet']-.05,c['sheet']+.6);cx,cy,z=lp(x,lp(gx,150,w),k),lp(y,lp(gy+6,176,w),k),lp(lp(1.7,2.25,k),1.02,w);cx,cy,z=lp(cx,166,w2),lp(cy,206,w2),lp(z,1.42,w2)
        v,p=cam(im,cx,cy,z);g=p(gx,gy);LB(v,t,c['up']+.03,c['thin']-.03,'FOLLOW IT UP','THE NOSE',None,BLU);LB(v,t,c['thin'],c['brain']-.03,'THE ROOF BONE','IS THIN',g,GOLD);LB(v,t,c['brain'],c['floa']-.03,'RIGHT ABOVE IT','SITS THE BRAIN',None,RED);LB(v,t,c['floa'],c['sheet']-.03,'FLOATING IN','CLEAR FLUID',None,BLU);LB(v,t,c['sheet'],c['fell']-.03,'ONE TOUGH SHEET','KEEPS IT IN',p(*S['P'](.0600,.8094)),GOLD)
    elif t<c['crack']:
        q=cl((t-c['fell'])/(c['crack']-c['fell']-.10));im=flight(q);s=shake(t-(c['crack']-.12),5);v,p=view(im,160+s[0],lp(262,286,q)+s[1],1.14);LB(v,t,c['fell']+.02,c['crack']-.02,'WHEN HE FELL','',None,RED,384)
    elif t<c['run']+.75:
        a=ss(t,c['snap']-.02,c['snap']+.16);d=ss(t,c['tor2']-.12,c['tor2']+.22);o=ss(t,c['tor2']+.10,c['tor2']+.62);qk=max(0,1-(t-c['snap'])/.3) if t>c['snap'] else 0;im=macro(t,a,d,o,0,0,0,0,qk*.8)
        u=ss(t,c['crack'],c['snap']+.1);w=ss(t,c['run']-.1,c['run']+.6);v,p=cam(im,150,lp(lp(258,284,u),326,w),lp(lp(1.25,1.8,u),1.2,w));LB(v,t,c['crack'],c['tore']-.03,'THE BONE','CRACKED',None,RED,384);LB(v,t,c['tore'],c['run']-.02,'THE SHEET','TORE',None,GOLD,384);LB(v,t,c['run']+.02,c['run']+.75,'SO THE FLUID','AROUND HIS BRAIN',None,BLU,384)
    elif t<c['hole']:
        t0=c['run']+.75;k=ss(t,t0+.0,t0+.75);im=sect(SN,t,max(.03,k),1.,0,0,0,0,1. if k>.98 else 0,9);u=ss(t,t0,t0+1.2);fx,fy=SN['fp'][int(k*(len(SN['fp'])-1))];v,p=cam(im,lp(200,262,u),lp(232,340,u),lp(1.5,1.12,u));LB(v,t,t0+.03,c['hole']-.03,'IS RUNNING OUT','OF HIS NOSE',None,RED,384)
    elif t<c['men']:
        g=ss(t,c['germ']-.05,c['germ']+.3);im=macro(t+.0,1.,1.,1.,g,0,1.);u=ss(t,c['germ']-.1,c['germ']+.5);v,p=cam(im,150,lp(344,300,u),lp(1.15,1.42,u));LB(v,t,c['hole']+.02,c['germ']-.03,'A HOLE THAT','LETS WATER OUT',None,BLU,384);LB(v,t,c['germ'],c['men']-.03,'CAN LET','GERMS IN',None,(150,80,210),384)
    elif t<c['dont']:
        q=ss(t,c['men']+.1,c['dont']-.1);im=sect(SO_,t,1.,1.,0,0,0,.95*q,1.,7);r=np.random.default_rng(9);ys,xs=SO_['ys'],SO_['xs'];near=np.flatnonzero((SO_['ed']<.6)&(SO_['dg']<.02+.17*q));
        if len(near):
            for j,i in enumerate(r.choice(near,int(6+26*q))):germ(im,xs[i]+1.5*math.sin(t*3+j),ys[i]+1.5*math.cos(t*2.6+j),2.4,t+j)
        v,p=cam(im,176,lp(176,184,q),lp(1.25,.98,q));LB(v,t,c['men']+.03,c['dont']-.03,'MENINGITIS','CAN START LATER',None,RED,384)
    elif t<c['catch']:
        q=t-c['dont'];im=front(t,BUST,190,168,150,212+math.sin(t*1.7),1.,open=(blink(t),)*2,brow=.4,gaze=(1.,-2));nx,ny=nost(BUST,190,168,150,212+math.sin(t*1.7),1.);dripper(im,nx,ny,t,.6,200,3.6,.45);w=ss(t,c['no']+.05,c['no']+.4);tissue(im,lp(330,206,ss(q,.0,.40))+140*w,lp(352,322,ss(q,0,.4)),t);v,p=view(im,152,238,1.13);b=card(v,q-.12,'HE HAS A','RUNNY NOSE',64) if q>.12 else None
        if b:cross(v,t-c['no']+.02,*b)
    elif t<c['look']:
        q=t-c['catch'];y0=196;im=front(t,NOSE,150,260,150,y0,1.,open=(.9,.9));nx,ny=nost(NOSE,150,260,150,y0,1.,9.2,755.,121.);k=ss(q,0,.28);px=lp(330,nx+1,k);tube_fill(im,None,px,ny+96,.10+.50*cl(q/1.2),t,1.12)
        if k>.9:
            for j in range(3):p_=(t*2.1+j/3)%1;dy=100*p_*p_;drop(im,nx+1,ny+4+dy,5.,.6)
        else:drop(im,nx,ny+3,5.,.4)
        v,p=view(im,lp(150,160,k),lp(232,250,k),1.2);LB(v,t,c['catch']+.02,c['look']-.03,'CATCH SOME','FOR THE LAB',None,GRN,384)
    elif t<c['eyes']:
        im=board(t,t-c['look']);v,p=view(im,150,232,1.11);LB(v,t,c['look']+.02,c['eyes']-.02,'LOOK FOR THE','OTHER CLUES',None,GOLD,384)
    elif t<c['ear']:
        q=t-c['eyes'];im=front(t,FACE,150,260,150,232+math.sin(t*1.7),1.12,open=(.85*blink(t+.4),)*2,pain=.2,rac=round(ss(q,.0,.3),1));v,p=view(im,150,lp(206,196,ss(q,0,1)),lp(1.12,1.32,ss(q,0,1)));LB(v,t,c['eyes']+.02,c['ear']-.03,'TWO','BLACK EYES',None,(150,80,190))
    elif t<c['drum']:
        q=t-c['ear'];im=earpic(t,ss(q,.05,.45));v,p=view(im,lp(150,168,ss(q,0,1.3)),lp(240,232,ss(q,0,1.3)),lp(1.12,1.38,ss(q,0,1.3)));LB(v,t,c['ear']+.02,c['drum']-.03,'A BRUISE','BEHIND THE EAR',p(166,250) if q>.3 else None,(150,80,190))
    elif t<c['ct']:
        q=t-c['drum'];im=eardrum(t,.25+.75*ss(q,.1,.6));v,p=view(im,150,214,lp(1.12,1.30,ss(q,0,1.2)));LB(v,t,c['drum']+.02,c['ct']-.03,'BLOOD BEHIND','THE EARDRUM',None,RED,374)
    elif t<c['hour']:
        q=t-c['ct'];im=gantry(t,ss(q,.05,1.2));v,p=view(im,152,232,1.12);LB(v,t,c['ct']+.02,c['hour']-.03,'CT SCAN','OF HIS HEAD',None,BLU)
    elif t<c['call']:
        q=t-c['hour'];im=CTN.copy();gx,gy=SN['P'](.0645,.8092);y=int(lp(0,SN['h'],cl(q/.35)));a,b=int(gx),int(gy);cv2.line(im,(a,b-6),(a+2,b),(8,12,18),3);cv2.line(im,(a+2,b),(a-1,b+7),(8,12,18),3);im[y:]=(5,7,12)
        if y<SN['h']-1:im[max(0,y-3):y]=(130,236,255)
        u=ss(q,.2,1.);v,p=cam(im,lp(200,gx+10,u),lp(270,gy+44,u),lp(1.1,1.75,u))
        if q>.38:g=p(gx,gy);R=int(20+2.5*math.sin(t*9));cv2.circle(v,g,R,(40,16,10),4);cv2.circle(v,g,R,(255,196,70),2)
        clockf(v,222,66,int(34*ss(q,.05,.25))+3,2*math.pi*cl(q/.95));LB(v,t,c['hour']+.02,c['call']-.03,'WITHIN','THE HOUR',None,RED)
    elif t<c['his']:
        q=t-c['call'];w=ss(q,0,.22);im=phone(t,q,1. if q>.95 else 0.);s=1.6*math.sin(t*46) if .2<q<.9 else 0;v,p=view(im,152+s,lp(150,232,w),1.14);LB(v,t,c['call']+.02,c['his']-.03,'CALL THE','NEUROSURGEON',None,GRN,390)
    elif t<c['skull']:
        u=ss(t,c['his'],c['skull']);o=blink(t+1.1);im=front(t,FACE,150,260,150,206+math.sin(t*1.7),1.,open=(o,o),gaze=(0,0),brow=.2);nx,ny=nost(FACE,150,260,150,206+math.sin(t*1.7),1.);dripper(im,nx,ny,t,.7,260,4.4,.45);v,p=view(im,152,228,lp(1.32,1.14,u));LB(v,t,c['his']+.02,c['skull']-.03,'HIS NOSE',"ISN'T RUNNING",None,BLU)
    else:
        q=t-c['skull'];im=profin(t,ss(q,.05,.5));v,p=cam(im,lp(196,184,ss(q,0,1)),lp(196,190,ss(q,0,1.2)),lp(1.25,1.02,ss(q,0,1.2)));LB(v,t,c['skull']+.02,LOOP-.02,'HIS SKULL','IS LEAKING',None,RED,384)
    if c['tore']<t<c['his'] and not c['dont']<t<c['dont']+0:lamp(v,t,c['tore']+.05 if t<c['dont'] else 0,c['call']+.95)
    return cuts(v,t,C,['sun','why','nos','clear','bend','salt','up','fell','crack','hole','men','dont','catch','look','eyes','ear','drum','ct','hour','call','his','skull'][:]+[LOOP,c['run']+.75])
TNX=LDP('tnose')
_PB=None
def profin(t,k):
    """his profile, with the true section showing through"""
    global _PB
    S=SO_
    if _PB is None:
        b=cv2.resize(CLOSE,(S['w'],S['h']),interpolation=0);_PB=b
    im=_PB.copy();f=PROF.face(open=(0.,0.));m=PROF.m;o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;im[o]=(16,12,24);im[m]=f[m]
    if k>0:
        s=sect(S,t,1.,1.,0,0,0,0,1.,9);r=np.hypot((S['Z']-.030)/.120,(S['Y']-.815)/.098)+.02*np.sin(np.arctan2(S['Y']-.815,S['Z']-.030)*9);g=(r<k)&(S['sk']|S['bone']|S['fluid']);im[g]=s[g];e=(np.abs(r-k)<.016)&(m|S['sk']);im[e]=(255,226,190);e=(np.abs(r-k-.022)<.010)&(m|S['sk']);im[e]=(70,20,30)
        x,y=S['fp'][-1];dripper(im,x,y,t,.5,340,4.2,.35)
    return im
if __name__=='__main__':main('leakyroof',frame,DUR,sys.argv)
