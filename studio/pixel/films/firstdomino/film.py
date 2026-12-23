from world import *
sys.path.insert(0,ME);import facepe
C,DUR=cues('firstdomino',dict(heart=('heart thats',0,-.10),stop=('stopped',0,0),why=('so why',0,-.06),two=('its two',0,-.08),doc=('a young',0,-.08),pick=('picks up',0,-.05),cod=('cause of',0,-.08),ca=('cardiac arrest',0,-.1),done=('done',0,-.05),but=('but read',0,-.08),says=('it says',0,-.04),bec=('because he',0,-.05),think=('think of',0,-.08),last=('the last',0,-.05),saw=('the one',0,-.05),some=('but something',0,-.06),pushed=('pushed the',0,0),asks=('thats what',0,-.08),walk=('so walk',0,-.08),sep=('he died',2,-.05),whys=('why sepsis',0,-.05),pneu=('pneumonia',0,-.05),before=('and before',0,-.06),nothing=('nothing',0,-.05),first=('thats the',0,-.08),now=('now write',0,-.08),top=('top line',0,-.05),tsep=('sepsis',2,.02),below=('below it',0,-.05),tpneu=('pneumonia',1,0),each=('each line',0,-.05),low=('the lowest',0,-.05),started=('started it',0,-.05),old=('old age',0,-.06),nota=('thats not',0,-.02),short=('short forms',0,-.08),spell=('spell them',0,-.06),dubai=('in dubai',0,-.08),aform=('a form',0,-.08),back=('comes back',0,.02),family=('and his',0,-.08),dont=('and if',0,-.08),guess=('dont guess',0,-.06),refer=('refer it',0,-.08),dau=('his daughter',0,-.08),read=('read this',0,-.06),notthat=('not that',0,-.06),knows=('she knows',0,-.05),tell=('tell her',0,-.06)),tail=.85)
HER=pickle.load(open(ME+'a/qher.pkl','rb'));TH=pickle.load(open(ME+'a/thumb.pkl','rb'));FAC=pickle.load(open(ME+'a/face.pkl','rb'))
FC_=(0,.003,.02);GOLDC=(236,170,40)
def path(t,ks):
    """camera keys (time, pos, target, focal[, roll])"""
    q=lambda i:keys(t,[(k[0],tuple(k[i])) for k in ks]);p,g=q(1),q(2);f=keys(t,[(k[0],(k[3],k[4] if len(k)>4 else 0,0)) for k in ks]);return p,g,f[0],f[1]
def cam(t,ks,sh=(0,0),sway=1.):
    p,g,f,r=path(t,ks);p=np.array(p)+sway*np.array([.006*math.sin(t*.9),.004*math.sin(t*1.3+1),.005*math.cos(t*.7)]);return Cam(p,g,f,r,sh)
def base_(t,f=None,cl=1,fry=0.,rm=1,refl=0,fc=FC_,clk=(2,0,0)):
    S=Sc();desk(S,f,fc,fry,refl);lamp(S)
    if cl:clutter(S)
    if rm:room(S,t,clk)
    return S
def arrow(v,a,b,col,w=5):
    a,b=np.array(a,float),np.array(b,float);d=b-a;L=np.hypot(*d)+1e-6;d/=L;n=np.array([-d[1],d[0]]);m=b-d*w*2.2
    for ex,c in((3,(24,10,16)),(0,col)):cv2.line(v,tuple(a.astype(int)),tuple(m.astype(int)),c,w+ex);cv2.fillPoly(v,[np.array([m+n*(w*1.7+ex*.7)-d*ex*.4,b+d*ex*.8,m-n*(w*1.7+ex*.7)-d*ex*.4]).astype(np.int32)],c)
# ------------------------------------------------ 1. the pen strikes the line (also the last shot)
SK_=[(-3,(.0,.60,.20),(0,0,.005),392,-3),(0,(.0,.55,.17),(0,0,-.005),392,-2),(.45,(.0,.545,.165),(0,0,-.008),392,-2),(1.3,(.0,.50,.14),(0,0,-.02),392,-1)]
def strike(q,t):
    k=ss(q,.24,.40)*(q>.2);c=cam(q,SK_,shake(q-.40,7));f=form('Cardiac arrest',strike=int(20*k));S=base_(t,f,0,rm=0);S.cyl((.50,.045,-.18),.036,.045,'bteal',fl=GLOSS)
    v=shoot(S,c);x=lp(8,312,k);y=RA+34-(x-6)*.05;a=c(fpt(x,y,FC_));up=1-ss(q,.10,.24) if q<.24 else ss(q,.46,.75);wob=2.5*math.sin(t*5)*(up>.5);hx_=lp(0,34,up) if q<.24 else lp(0,26,up)
    if q<0:hx_+=60*(1-ss(q,-.55,-.10))
    hand(v,(a[0]+hx_,a[1]-hx_*1.5+wob),sc=lp(.94,1.04,up),rot=lp(0,-10,up))
    if .24<q<.62:
        g=np.random.default_rng(3)
        for i in range(16):b=g.uniform(-2.6,.2);r=(q-.24)*g.uniform(60,190);xx,yy=int(a[0]+r*math.cos(b)),int(a[1]+r*math.sin(b)+90*(q-.24)**2);v[max(0,yy):yy+2,max(0,xx):xx+2]=(226,34,52)
    return v
def s_heart(t):
    im=CH.copy();kd='beat' if t<C['stop'] else 'still';M_=heart(im,t,kd);dead=t>=C['stop'];panel_ecg(im,t,lambda T:'n' if T<C['stop'] else 'flat',dead);v,p=view(im,150,lp(238,228,ss(t,C['heart'],C['why'])),lp(1.14,1.34,ss(t,C['heart'],C['why'])));return edge(v,(200,30,48)) if dead and t<C['stop']+.25 else v
# ------------------------------------------------ 2. the office at two
def wide(t):
    S=base_(t,form(hd=0),clk=(2,0,int(t)%60));u=t>C['two']+.75;S.card((0,.12,-.66),(.46,.46),'paper',sp_('up',2 if t%1.9>1.8 else int(t*1.5)%2) if not u else sp_('sit',int(t*2)%3),fl=NOSH)
    c=cam(t,[(C['two'],(.36,.74,1.66),(.02,.56,-.6),330),(C['doc'],(.20,.60,1.34),(.0,.42,-.6),330)]);v=shoot(S,c);dust(v,c,t);return v
@functools.lru_cache(20)
def sp_(k,i):return sp(DOC[k][i])
FBG={}
def backdrop(t,x=.0,day=0):
    k=(int(t*4),x,day)
    if k not in FBG:
        FBG.clear();S=Sc();room(S,t,(2,0,0),day)
        if not day:lamp(S)
        L=NIGHT if not day else [[1.6,1.9,1.2,1.5,1.35,1.05,2.4,.3,0,.35]];FBG[k]=shoot(S,Cam((.1+x,.62,.9),(.05+x,.66,-1.7),300),L,AMB if not day else (.80,.80,.84),ns=1)
    return FBG[k].copy()
def docface(t,look=0,worry=0):
    v=backdrop(t);i=1 if t%2.3>2.18 else (2 if look else (3 if worry else 0));d=DOC['face'][i];y=int(1.5*math.sin(t*1.8));k=spr2(v,d['im'],d['m'],132,VH-250+y,1.02,0,(1.08,.96,.84));m=np.zeros((VH,VW),bool);m[:,:]=k
    rim=m&~np.roll(m,3,1);v[rim]=np.clip(v[rim]*.5+np.array([255,190,96])*.55,0,255).astype(np.uint8);return v
def pickup(t):
    a=C['pick'];q=t-a;got=.24;S=base_(t,form(hd=0),1);P0=np.array([.235,.010,.06]);R=Rm(0,0,90)
    if q<got-.05:
        R=Rm(0,-28,0)@Rm(0,0,90);S.add(1,P0,(.0075,.062,.0075),'dark',R=R,fl=GLOSS);S.add(1,P0-np.array([.055*math.cos(math.radians(28)),0,.055*math.sin(math.radians(28))])*1.25,(.0045,.010,.0045),'brass',R=R,fl=GLOSS)
    c=cam(t,[(a-.4,(.16,.42,.40),(.17,0,.04),400),(a+.9,(.10,.44,.34),(.12,0,.03),390)]);v=shoot(S,c);x,y=c(P0);dn=ss(q,-.30,got-.02);up=ss(q,got+.05,got+.7);hand(v,(int(lp(x+120,x-42,dn)-70*up),int(lp(y-150,y+20,dn)-60*up)),sc=1.12,rot=lp(-14,0,dn));return v
def writing(t):
    n=int(40*ss(t,C['ca'],C['ca']+.74)) if t>=C['ca'] else 0;dn=C['done'];c=cam(t,[(C['cod'],(.03,.50,.24),(0,0,-.05),400,2),(C['ca'],(.012,.50,.13),(.010,0,-.05),392,2),(dn,(.01,.485,.13),(.008,0,-.05),392,1),(C['but'],(0,.44,.14),(0,0,-.05),400,0)],shake(t-dn-.12,8));S=base_(t,form('Cardiac arrest' if n else '',n,hd=0),0,rm=int(t<C['ca']+.1));v=shoot(S,c)
    x=lp(14,300,n/40) if n else 14;w=t*34;a=c(fpt(x+3*math.sin(w),RA+20+11*math.sin(w*1.27),FC_));up=1-ss(t,C['ca']-.4,C['ca']) if t<C['ca'] else ss(t,dn-.25,dn);tap=ss(t,dn,dn+.12)
    hand(v,(int(a[0]+44*up-30*tap*0),int(a[1]-52*up+20*tap)),sc=1.05,rot=-6*up);return v
def loopar(v,c,t,k,cx=0,cy=0,rx=1,ry=1):
    """two arrows chasing each other in a ring"""
    sp0=t*3.2
    for h in(0,math.pi):
        a=np.linspace(sp0+h,sp0+h+2.35*k,26);P=np.stack([cx+rx*np.cos(a),cy+ry*np.sin(a)],1).astype(np.int32)
        cv2.polylines(v,[P],False,(40,6,14),9);cv2.polylines(v,[P],False,(226,34,52),5)
        if k>.5:d=P[-1]-P[-4];d=d/(np.hypot(*d)+1e-6);n=np.array([-d[1],d[0]]);b=P[-1];q=np.array([b+n*11,b+d*15,b-n*11]).astype(np.int32);cv2.fillPoly(v,[q],(226,34,52));cv2.polylines(v,[q],True,(40,6,14),2)
def readagain(t):
    a=t>=C['says'];b=t>=C['bec'];n=int(40*ss(t,C['says'],C['says']+.45));m=int(40*ss(t,C['bec'],C['bec']+.45));f=form('He died' if a else 'Cardiac arrest',n if a else 99,'he died' if b else '',m,hla=int(a and not b),hlb=int(b))
    c=cam(t,[(C['but'],(0,.52,.16),(0,0,-.01),400,0),(C['says'],(0,.485,.12),(0,0,-.03),392,-2),(C['bec'],(0,.480,.12),(.0,0,-.025),392,-2),(C['think'],(0,.50,.14),(0,0,-.02),392,2)],shake(t-C['says'],5));S=base_(t,f,0,rm=0);v=shoot(S,c)
    if t>=C['bec']+.12:x,y=c(fpt(250,(RA+RB_)/2+25,FC_));loopar(v,c,t,ss(t,C['bec']+.12,C['bec']+.5),x-6,y,44,62)
    return v
# ------------------------------------------------ 3. the small row
N_=11;RP=[(.17*math.sin(.35+i*.52)*(1-i*.02),0,-.40+i*.070) for i in range(N_)];RP=[np.array(p) for p in RP]
def rry(i):a,b=RP[max(0,i-1)],RP[min(N_-1,i+1)];d=b-a;return math.degrees(math.atan2(d[0],d[2]))
T0=C['last']+.02;TS=.088
def fall(i,t):
    if t<C['some']+.10:a=(t-T0-i*TS)/.26
    else:a=max(0,1-(t-C['some']-.10)*3.6-(N_-1-i)*.0) if t<C['pushed']+.12 else (t-C['pushed']-.12-i*TS)/.26
    a=cl(a);b=a*a;m=90 if i==N_-1 else 66;return m*b
def row(t):
    hw=(.030,.060,.0095);HB_=(.050,.092,.012);S=base_(t,form() if t<C['last']-.2 else form(),1)
    for i,p in enumerate(RP):
        up=ss(t,C['think']+.10+i*.065,C['think']+.42+i*.065);lf=-(1-up)*.20;last_=i==N_-1
        if up<=0:continue
        if last_:dom(S,p,fall(i,t),tx=face('heart',0),tb=rot180('heart'),h=HB_,ry=rry(i),lift=lf)
        else:dom(S,p,fall(i,t),tx=PIP[i],tb=PIP[i][::-1,::-1].copy() if 0 else None,h=hw,ry=rry(i),lift=lf)
    e=T0+(N_-1)*TS+.24;x9,_,z9=RP[-1];x0,_,z0=RP[0];s=C['some']
    K_=[(C['think']-.1,(0,.62,.26),(0,0,-.02),380),(C['think']+.45,(.08,.42,.70),(-.03,.02,.0),335),(C['last'],(.28,.24,.70),(-.085,.03,-.03),325),(T0+.5,(.26,.22,.70),(-.05,.03,.10),330),(e,(x9+.10,.30,z9+.36),(x9,.0,z9+.07),350),(s,(x9+.03,.30,z9+.26),(x9,.0,z9+.09),350),(s+.45,(x0+.26,.16,z0+.40),(x0,.05,z0+.02),340),(C['asks'],(x0+.20,.13,z0+.33),(x0,.05,z0+.03),340)]
    c=cam(t,K_,shake(t-e,8));v=shoot(S,c);dust(v,c,t)
    if s+.35<t<C['pushed']+.42:
        k=ss(t,s+.35,C['pushed']+.12);x,y=c((x0-.012,.085,z0-.012));o=16*(1-k)+ (0 if t<C['pushed']+.12 else 4*math.sin(t*9));arrow(v,(x-60-o,y-46-o),(x-10-o,y-8-o),(232,40,56),7);txt(v,(x-66-o,y-62-o),'?',VT(64),(24,10,16),'mm');txt(v,(x-68-o,y-64-o),'?',VT(64),(255,214,90),'mm')
    return v
def asks(t):
    g=1+int((t*3)%2);c=cam(t,[(C['asks'],(.0,.50,.20),(0,0,.0),392,2),(C['walk'],(.0,.41,.14),(0,0,.02),392,-1)]);S=base_(t,form(qm=1,hlb=g),0,rm=0);return shoot(S,c)
# ------------------------------------------------ 4. walking back along three tall slabs
PH,PS,PN=np.array([-.13,0,.20]),np.array([-.02,0,-.10]),np.array([.17,0,-.40])
def hud(v,t):
    a=C['walk']+.15
    if t<a or t>C['now']:return
    y=int(lp(-40,34,ss(t,a,a+.2)));w,h,x=172,36,14;n=0 if t<C['sep'] else 1 if t<C['pneu'] else 2;st_=t>=C['first'];v[max(0,y+3):y+h+3,x+3:x+w+3]=(6,6,10);v[max(0,y):y+h,x:x+w]=(14,20,38);v[max(0,y):max(0,y+2),x:x+w]=(255,206,80) if st_ else (226,60,74)
    if y<20:return
    txt(v,(x+8,y+3),'START' if st_ else 'WHY?',VT(32),(255,220,110) if st_ else (250,240,220))
    if st_ and (t*4)%2<1.2:cv2.rectangle(v,(x-2,y-2),(x+w+1,y+h+1),(255,206,80),1)
    for i in range(3):
        k=2-i;xx=x+88+i*28;on=k<=n;col=((255,206,80) if st_ and k==2 else (246,236,210)) if on else (52,60,88);j=0
        if (k==1 and 0<=t-C['sep']<.25) or (k==2 and 0<=t-C['pneu']<.25):j=-3
        cv2.rectangle(v,(xx,y+8+j),(xx+13,y+30+j),(6,6,12),-1);cv2.rectangle(v,(xx+1,y+9+j),(xx+12,y+29+j),col,-1);v[y+19+j,xx+3:xx+11]=(60,30,40)
        if i<2:cv2.line(v,(xx+17,y+19),(xx+24,y+19),(226,60,74) if k<=n else (52,60,88),2)
def slabs(t):
    a1=90*(1-ss(t,C['sep'],C['sep']+.42)**1.5);a2=90*(1-ss(t,C['pneu']-.10,C['pneu']+.24)**1.5);S=base_(t,None,0,refl=1);S.cyl((.62,.045,-.30),.036,.045,'bteal',fl=GLOSS)
    dom(S,PH,90,tx=face('heart',0),tb=rot180('heart'),ry=-18);dom(S,PS,a1,tx=face('sep',t),ry=-14);dom(S,PN,a2,tx=face('lung',t),ry=8 if t<C['now'] else 0)
    k=C;K_=[(k['walk'],(.20,.50,.98),(-.05,.0,.20),340),(k['sep']-.15,(.02,.40,.68),(-.08,.02,.18),340),(k['sep']+.55,(.02,.20,.38),(-.02,.155,-.10),340),(k['whys']-.05,(-.02,.20,.27),(-.02,.135,-.10),340),(k['whys']+.10,(.0,.21,.28),(-.015,.135,-.10),340),(k['pneu']-.05,(.30,.27,.10),(.17,.10,-.40),340),(k['pneu']+.30,(.215,.20,-.02),(.17,.155,-.40),340),(k['before']-.08,(.19,.20,-.055),(.17,.135,-.40),340),(k['before']+.55,(.44,.25,.14),(.315,.115,-.48),330),(k['first']-.02,(.47,.24,.10),(.33,.115,-.48),330),(k['first']+.42,(.235,.20,.10),(.17,.14,-.40),350),(k['now'],(.215,.19,.0),(.17,.145,-.40),350)]
    c=cam(t,K_,shake(t-k['sep']-.40,3));L=NIGHT if t<k['first'] else NIGHT+[[.10,.42,-.10,1.5*ss(t,k['first']+.1,k['first']+.4),1.05*ss(t,k['first']+.1,k['first']+.4),.30*ss(t,k['first']+.1,k['first']+.4),.30,.05,0,.2]];v=shoot(S,c,L);dust(v,c,t,60,3,(.1,.2,-.35),(.5,.22,.3))
    g=ss(t,k['before']+.25,k['before']+.5)*(1-ss(t,k['nothing']+.05,k['nothing']+.35))
    if g>0 and t<k['first']:                    # the place where one more could have stood
        p=np.array([.43,0,-.49]);q=[c(p+np.array(d)) for d in((-.08,0,0),(-.08,.29,0),(.08,.29,0),(.08,0,0))]
        for i in range(4):
            A,B_=np.array(q[i],float),np.array(q[(i+1)%4],float);n=int(np.hypot(*(B_-A))/3)
            for j in range(n):
                if (j+int(t*12))%4<2 and (j*37%16)/16<g:x,y=(A+(B_-A)*j/n).astype(int);v[max(0,y-1):y+1,max(0,x-1):x+1]=(255,214,110)
        x,y=(np.mean(q,0)).astype(int);txt(v,(int(x),int(y)),'?',VT(64),(255,214,110),'mm')
    return v
# ------------------------------------------------ 5. writing it right
WS,WP,WO=word('SEPSIS',(160,20,40)),word('PNEUMONIA',(18,70,120)),None
def tile(S,t,t0,tx,u,v_,rz=0,h=(.112,.030,.010),out=None):
    q=ss(t,t0-.34,t0)
    if t<t0-.34:return
    b=.030*math.exp(-(t-t0)*9)*abs(math.sin((t-t0)*22)) if t>t0 else 0;l=(1-q**2)*.55+b;p=fpt(u,v_,FC_)+np.array([.10*(1-q),l+.013,-.10*(1-q)]);S.box(p,h,'ivory',R=Rm(0,rz+60*(1-q),0)@Rm(-90+50*(1-q),0,0),t0=tx,bev=.004,fl=GLOSS)
def write(t):
    d=10*ss(t,C['each']+.05,C['each']+.75);lo=t>=C['low'];f=form(hd=0,due=int(d),hlb=(1+int((t*3.4)%2)) if lo else 0,hla=0);c=cam(t,[(C['now'],(.05,.62,.34),(0,0,.0),392,3),(C['top'],(.0,.55,.20),(0,0,-.005),392,1),(C['each'],(0,.52,.17),(0,0,.0),392,-1),(C['low'],(0,.47,.15),(0,0,.01),392,-1),(C['old'],(0,.38,.13),(0,0,.035),392,1)],shake(t-C['tsep'],7) if t<C['tpneu'] else shake(t-C['tpneu'],7))
    S=base_(t,f,0,rm=int(t<C['top']+.3));tile(S,t,C['tsep'],WS,176,RA+20,-1.5);tile(S,t,C['tpneu'],WP,176,RB_+22,1.2);v=shoot(S,c)
    if t<C['top']+.25:
        q=ss(t,C['now'],C['now']+.3);o=ss(t,C['top']-.1,C['top']+.22);a=c(fpt(60,RA+20,FC_));hand(v,(int(a[0]+120*(1-q)+190*o),int(a[1]-60*(1-q)-20+6*math.sin(t*9)-60*o)),sc=1.0,rot=-6)
    for z in(C['tsep'],C['tpneu']):
        q=t-z
        if 0<q<.30:
            a=c(fpt(150,RA+16 if z==C['tsep'] else RB_+18,FC_));g=np.random.default_rng(int(z*10))
            for i in range(26):b=g.uniform(0,6.28);r=60+q*g.uniform(120,330);x,y=int(a[0]+r*math.cos(b)*1.2),int(a[1]+r*math.sin(b)*.6);v[max(0,y):max(0,y)+2,max(0,x):max(0,x)+2]=(240,214,170)
    return v
def oldage(t):
    c=cam(t,[(C['old'],(.20,.42,.46),(.0,.0,.0),370,-5),(C['short'],(.12,.36,.40),(.0,.0,.0),370,-3)]);S=base_(t,form('Old age',int(40*ss(t,C['old'],C['old']+.35)),strike=int(20*ss(t,C['nota']+.1,C['nota']+.25))),1,fry=-6);v=shoot(S,c);b=card(v,t-C['old']-.10,'OLD AGE','',44) if 0 else None
    q=t-C['old']-.08;w,h=170,50
    if q>0:
        x,y=(VW-w)//2,64;hh=max(3,int(h*ss(q,0,.13)));y0=y+(h-hh)//2;v[y0+4:y0+hh+4,x+4:x+w+4]=(10,8,14);v[y0-2:y0+hh+2,x-2:x+w+2]=(18,16,24);v[y0:y0+hh,x:x+w]=CREAM[y0:y0+hh,x:x+w]
        if q>.12:txt(v,(VW//2,y+h//2),'OLD AGE',VT(48),(22,18,30),'mm')
        cross(v,t-C['nota']-.08,x,y,w,h)
    return v
LET=[word(ch,(18,70,120),58,86,64) for ch in 'PNEUMONIA'];DOT=word('.',(150,24,40),58,86,64)
def letters(t):
    S=base_(t,None,1,refl=1);sp1=C['spell']
    for i in range(9):
        x=-.176+i*.044;r=.0
        if i<4:a=0 if t>C['short']+.06*i+.2 else -90*(1-ss(t,C['short']+.06*i,C['short']+.06*i+.2));tx=LET[i]
        else:
            t1=sp1+.10+(i-4)*.10;
            if t<t1:
                if i==4 and t<sp1+.05:dom(S,(x,0,-.02),0,tx=DOT,h=(.0205,.030,.009))
                continue
            a=-90*(1-ss(t,t1,t1+.16));tx=LET[i]
        dom(S,(x,0,-.02+.004*math.sin(i*2)),a,tx=tx,h=(.0205,.030,.009))
    c=cam(t,[(C['short'],(-.12,.13,.26),(-.10,.030,-.02),330,-3),(sp1,(-.10,.13,.29),(-.09,.028,-.02),330,-2),(sp1+.55,(.02,.15,.47),(.0,.022,-.02),330,2),(C['dubai'],(.02,.14,.43),(.0,.022,-.02),330,1)]);v=shoot(S,c);dust(v,c,t);return v
# ------------------------------------------------ 6. it comes back
def window(t):
    S=base_(t,None,1);c=cam(t,[(C['dubai'],(.44,.72,-.35),(.50,.86,-1.7),300),(C['aform'],(.47,.80,-.70),(.50,.90,-1.7),300)]);v=shoot(S,c);return v
def stampobj(S,p,l):
    x,y,z=p;y+=l;R=Rm(0,-9,0);S.box((x,y+.006,z),(.072,.006,.024),'bred',R=R);S.box((x,y+.024,z),(.076,.012,.028),'shelf',R=R,bev=.004);S.cyl((x,y+.055,z),.012,.02,'shelf');S.ell((x,y+.090,z),(.020,.024,.020),'shelf',fl=GLOSS)
def returned(t):
    a=C['aform'];h=C['back'];q=ss(t,a-.02,a+.36);c=cam(t,[(a,(.10,.52,.36),(.0,.0,.03),370,4),(C['family'],(.04,.44,.27),(.0,.0,.03),370,1)],shake(t-h,11));f=form('Old age',99,stamp=int(t>=h));z=lp(-.75,FC_[2],q);S=base_(t,f,1,fry=lp(-70,-5,q),fc=(lp(.55,0,q),.003+.10*math.sin(math.pi*q),z));d=ss(t,h-.24,h)**2;u=ss(t,h+.14,h+.5);l=.42*(1-d)+.50*u
    if t>h-.24 and u<.98:stampobj(S,(.0,.006,FC_[2]+.02),l)
    v=shoot(S,c);return flash(v,t-h) if t-h<.05 else v
MAN=MR['man']
def family(t):
    S=Sc();S.box((0,-.05,0),(3,.05,3),'floor');S.box((0,1.9,-1.25),(3,2.0,.05),'wall');S.box((0,.42,-1.185),(3,.44,.012),'bteal');S.box((0,.88,-1.17),(3,.02,.02),'shelf');S.box((0,.05,-1.17),(3,.05,.02),'shelf')
    m=(t-C['family'])*170;S.card((-.05,1.72,-1.18),(.20,.20),'paper',clock(int(2+m//60),int(m%60)//3*3,0));S.card((.86,1.30,-1.185),(.40,.42),'wall',city(t),fl=UNLIT)
    for x in(.44,.86,1.28):S.box((x,1.30,-1.17),(.016,.44,.02),'shelf')
    for y in(.86,1.74):S.box((.86,y,-1.17),(.44,.02,.03),'shelf')
    S.box((-1.02,.98,-1.19),(.36,.98,.02),'shelf',bev=.01);S.box((-1.02,1.36,-1.165),(.20,.34,.004),'bmust');S.ell((-.74,.95,-1.14),(.03,.03,.03),'brass',fl=GLOSS)
    a=MAN[int(t*1.2)%2];S.card((-.33,.70,-.55),(.80*230/330,.80),'paper',sp__(int(t*1.2)%2),fl=0)
    c=cam(t,[(C['family'],(.22,1.12,1.45),(-.02,1.02,-.9),300),(C['dont'],(.12,1.10,1.25),(-.02,1.02,-.9),300)]);L=[[-.1,2.3,.3,1.35,1.05,.72,1.5,.2,0,.2],[1.2,1.6,-.6,.20,.30,.60,1.2,.2,0,.3]];v=shoot(S,c,L,(.40,.40,.62));d=HER['L'][1 if t%2.1>1.95 else 0];spr2(v,d[0],d[1]>0,206,322+int(1.4*math.sin(t*2)),.80,0,(.90,.80,.84));return v
@functools.lru_cache(4)
def sp__(i):return sp(MAN[i])
SG=word('REFER',(150,24,40),240,84,64)
def unknown(t):
    v=docface(t,0,1)
    q=t-C['guess']
    if q>0:b=card(v,q,'JUST','GUESS',40);cross(v,q-.26,*b)
    return v
def referred(t):
    a=C['refer'];q=ss(t,a+.02,a+.34);S=base_(t,None,1);tr=np.array([.0,0,-.10])
    S.box(tr+[0,.006,0],(.20,.006,.25),'shelf');[S.box(tr+[x,.03,0],(.008,.030,.25),'shelf',bev=.003) for x in(-.2,.2)];S.box(tr+[0,.03,-.25],(.20,.030,.008),'shelf',bev=.003);S.box(tr+[0,.115,-.262],(.155,.056,.008),'ivory',t0=SG,bev=.004)
    S.box((0,lp(.16,.018,q),lp(.52,-.09,q)),(FHX,.0012,FHZ),'paper',R=Rm(lp(24,0,q),lp(20,2,q),0),tm=form(qm=1));c=cam(t,[(a,(.12,.42,.62),(0,.05,-.10),350,-2),(C['dau'],(.08,.38,.52),(0,.05,-.12),350,0)],shake(t-a-.34,5));v=shoot(S,c);return v
# ------------------------------------------------ 7. her
_fk={}
def herface(t,up=0.):
    v=backdrop(t,.25,1);bl=t%2.4>2.28;d=FAC[0 if up else 1];k=(up>0,bl)
    if k not in _fk:_fk[k]=facepe.paint(d['im'],d['P'],d['face'],.08 if bl else (.92 if up else .55),.35,(0,0) if up else (0,-.3),1.,0.,.12 if up else 0.,0.,.2)
    y=int(1.6*math.sin(t*1.7));m=spr2(v,_fk[k],d['m'],140,250+y,1.0);rim=m&~np.roll(m,-4,1);v[rim]=np.clip(v[rim]*.6+np.array([255,240,200])*.45,0,255).astype(np.uint8);return v
FIN=None
def pagetop(v,t,q):
    """the sheet she is holding, seen from behind, light coming through"""
    y0=int(lp(480,352,q)+2*math.sin(t*1.7));P=np.array([(40,y0+6),(236,y0),(250,481),(24,481)],np.int32);cv2.fillPoly(v,[P+[4,5]],(30,40,44));cv2.fillPoly(v,[P],(240,230,206))
    for i in range(6):y=y0+18+i*15;w=(150,120,160,90,150,130)[i];v[y:y+2,60:60+w]=(214,200,172)
    cv2.polylines(v,[P],True,(40,28,30),1)
def herpage(t):
    S=Sc();room(S,t,(9,0,0),1);f=goodform();c=cam(t,[(C['read'],(.25,.62,.60),(.25,.52,-.2),330,-3),(C['notthat'],(.25,.60,.55),(.25,.52,-.2),330,-1)]);S.box((.25,.53,.10),(FHX,FHZ,.0012),'paper',R=Rm(-14,0,1.5*math.sin(t*1.3)),t0=f,fl=NOSH);v=shoot(S,c,[[1.6,1.9,1.2,1.25,1.12,.90,2.4,.3,0,.35]],(.72,.70,.72),ns=2)
    y=int(2*math.sin(t*1.5));a,m=TH['im'],TH['m'];h=cv2.flip(a,1),cv2.flip(m.astype(np.uint8),1);spr2(v,a,m>0,-4,404+y,.52,-38,(.86,.68,.56));spr2(v,h[0],h[1]>0,276,404+y,.52,38,(.80,.62,.50));return v
@functools.lru_cache(1)
def goodform():
    f=form('Sepsis',99,'Pneumonia',99,due=10);return f
END=C['tell']
def frame(t):
    c=C;L_=lambda *a,**k:LB(v,t,*a,**k)
    if t<c['heart']:v=strike(t,t)
    elif t<c['why']:v=s_heart(t)
    elif t<c['two']:v=strike(1.3+(t-c['why'])*.5,t)
    elif t<c['doc']:v=wide(t)
    elif t<c['pick']:v=docface(t,t>c['doc']+.35)
    elif t<c['cod']:v=pickup(t)
    elif t<c['but']:v=writing(t)
    elif t<c['think']:v=readagain(t)
    elif t<c['asks']:v=row(t)
    elif t<c['walk']:v=asks(t)
    elif t<c['now']:v=slabs(t)
    elif t<c['old']:v=write(t)
    elif t<c['short']:v=oldage(t)
    elif t<c['dubai']:v=letters(t)
    elif t<c['aform']:v=window(t)
    elif t<c['family']:v=returned(t)
    elif t<c['dont']:v=family(t)
    elif t<c['refer']:v=unknown(t)
    elif t<c['dau']:v=referred(t)
    elif t<c['read']:v=herface(t);pagetop(v,t,1)
    elif t<c['notthat']:v=herpage(t)
    elif t<END:v=herface(t,t>=c['knows']);pagetop(v,t,1-ss(t,c['knows'],c['knows']+.3))
    else:v=strike(t-DUR,t)
    hud(v,t)
    L_(.05,c['why']-.06,'EVERYONE WHO DIES','HAS A STOPPED HEART')if 0 else None
    L_(.12,c['why']-.08,'EVERY HEART','STOPS')
    L_(c['why'],c['two']-.08,"SO WHY CAN'T YOU",'WRITE THAT?',acc=GOLD)
    L_(c['two']+.05,c['doc']+.0,'TWO IN','THE MORNING',acc=BLU)
    L_(c['cod'],c['ca']+.0,'CAUSE OF DEATH?','',acc=GOLD)
    L_(c['done'],c['but']+.0,'DONE?','')
    L_(c['but']+.05,c['says']-.05,'READ IT','AGAIN',acc=GOLD)
    L_(c['says'],c['think']-.05,'HE DIED BECAUSE','HE DIED')
    L_(c['think']+.25,c['last']-.06,'THINK OF A ROW','OF DOMINOES',acc=GOLD)
    L_(c['last'],c['some']-.05,'THE LAST TO FALL','IS WHAT YOU SAW')
    L_(c['some']+.1,c['asks']-.05,'BUT WHAT PUSHED','THE FIRST?',acc=GOLD)
    L_(c['asks']+.05,c['walk']-.05,"THAT'S WHAT",'THE FORM ASKS',acc=GOLD)
    L_(c['walk']+.05,c['sep']-.05,'WALK BACK','ALONG THE ROW',acc=BLU)
    L_(c['sep'],c['whys']-.04,'HE DIED','OF SEPSIS')
    L_(c['whys'],c['pneu']-.05,'WHY SEPSIS?','',acc=GOLD)
    L_(c['pneu'],c['before']-.03,'PNEUMONIA','',acc=BLU)
    L_(c['before'],c['nothing']-.04,'AND BEFORE THAT?','',acc=GOLD)
    L_(c['nothing'],c['first']-.02,'NOTHING','')
    L_(c['first']+.04,c['now']-.04,'THE FIRST DOMINO','',acc=GOLD)
    L_(c['now']+.02,c['top']-.03,'NOW WRITE','',acc=BLU)
    L_(c['top'],c['below']-.04,'TOP LINE:','SEPSIS')
    L_(c['below'],c['each']-.04,'BELOW IT:','PNEUMONIA',acc=BLU)
    L_(c['each'],c['low']-.04,'EACH LINE BECAUSE','OF THE ONE UNDER')
    L_(c['low'],c['old']-.05,'THE LOWEST','STARTED IT ALL',acc=GOLD)
    L_(c['nota'],c['short']-.05,'NOT A DISEASE','')
    L_(c['short']+.03,c['spell']-.03,'SHORT FORMS?','',acc=GOLD)
    L_(c['spell'],c['dubai']-.05,'SPELL THEM OUT','',acc=GRN)
    L_(c['dubai']+.05,c['aform']-.04,'IN DUBAI...','',acc=GOLD)
    L_(c['aform']+.06,c['family']-.05,'A FORM LIKE THAT','COMES BACK')
    L_(c['family']+.05,c['dont']-.05,'AND HIS FAMILY','WAITS',acc=BLU)
    L_(c['dont']+.05,c['guess']-.04,"TRULY DON'T",'KNOW?',acc=GOLD)
    L_(c['guess'],c['refer']-.03,"DON'T GUESS",'')
    L_(c['refer']+.04,c['dau']-.03,'REFER IT','',acc=GRN)
    L_(c['dau']+.03,c['notthat']-.04,'HIS DAUGHTER','WILL READ THIS',acc=GRN)
    L_(c['notthat'],c['knows']-.04,'NOT THAT HIS','HEART STOPPED')
    L_(c['knows'],END-.05,'SHE KNOWS','',acc=GOLD)
    L_(END+.04,DUR-.04,'TELL HER WHY','',acc=GRN)
    return cuts(v,t,c,['heart','why','two','doc','pick','cod','but','asks','walk','now','old','short','dubai','aform','family','dont','refer','dau','read','notthat','tell'])
if __name__=='__main__':main('firstdomino',frame,DUR,sys.argv)
