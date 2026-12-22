"""Two brothers, one positive TB test each. One cage holds, one falls open."""
import sys;sys.path.insert(0,'/home/claude/px/vid/twocages')
from kit import *
from props import *
C,DUR=cues('twocages',dict(why=('so why',0,-.06),both=('they both',0,-.08),tb=('tuberculosis',0,-.08),deep=('deep in',0,-.08),swal=('swallowed it',0,-.22),but=('but couldnt',0,-.05),build=('so the',0,-.05),cells=('out of',0,-.03),alive=('the germ',0,-.06),out=('it just',0,-.05),first=('thats the',0,-.08),well=('he feels',0,-.05),noc=('he doesnt',0,-.05),passc=('and he',0,-.06),second=('the second',0,-.08),ster=('steroids',0,-.05),guards=('his guards',0,-.08),fell=('cage fell',0,-.0),opened=('fell open',0,.05),hole=('now theres',0,-.08),cough=('he coughs',0,-.07),sweat=('he sweats',0,-.08),loose=('his clothes',0,-.08),ask1=('but the',0,-.08),met=('has your',0,-.05),yes=('and both',0,-.05),yes2=('yes',0,-.04),so=('so a',0,-.08),isnt=('isnt the',0,-.03),ask=('ask how',0,-.08),xr=('x ray',0,-.08),wrong=('if anything',0,-.08),test=('test what',0,-.08),wellone=('and the',1,-.08),clear=('once his',0,-.08),treat=('treat him',0,-.08),before=('before his',0,.30),two=('two cages',0,-.08),find=('find out',0,-.08)),1.05)
LOOP=DUR-.42;CAM0=(150,268,1.12);BY=277
def gsp(t,T=.62):return max(0,math.sin(2*math.pi*t/T))**.7
def blink(t,o=1.):return .06 if (t%2.1)>1.99 else o
CF=[0,1,2,3,4,5,6,7]
def coughi(q):
    """frame index and shake since the cough began"""
    if q<=0:return 0
    if q<.24:return int(cl(q/.24)*4)
    p=(q-.24)%.62;return 4 if p<.10 else 5 if p<.20 else 6 if p<.32 else 5 if p<.44 else 7
def spray(v,x,y,q,sg=1,n=20):
    r=np.random.default_rng(4)
    for i in range(n):
        d=q-r.uniform(0,.08);a=r.uniform(-.45,.40)
        if 0<d<.42:R=d*r.uniform(130,330);px,py=x+sg*math.cos(a)*R,y+math.sin(a)*R+60*d*d;cv2.circle(v,(int(px),int(py)),1+(i%4==0),(216,240,250) if i%3 else (150,206,232),-1)
def two(t,cq=None,A=0):
    """both brothers behind the counter. cq seconds since he began to cough"""
    im=room();paste(im,SA_[int(t*4)%6],74,BY)
    if cq is None or cq<0:paste(im,SB_[int(t*3+1)%4],228,BY)
    else:i=coughi(cq);paste(im,SBC[i],228-int(16*ss(cq,0,.25)),BY+(2 if i in(4,6) else 0))
    counter(im);return im
def papers(v,q,t,qa=0.,qb=.0,scale=1.):
    """both reports slap down; q = seconds after the first lands"""
    for who,x,d,rot in(('A',69,0,5),('B',201,.17,-5)):
        u=q-d+.16
        if u<=0:continue
        k=cl(u/.16);y=lp(150,374,k*k);sc=lp(1.7,1.,k);st=u>.40
        r=REP[(who,1 if st else 0)] if not(.40<u<.50) else report(who=who,stamp=.2);lay(v,r,x,y,lp(rot*7,rot,k),sc);puff(v,x,374,u-.16,58)
        if .40<u<.47:cv2.rectangle(v,(x-56,390),(x+56,428),(255,255,255),2)
def scale_(a,k):return np.clip(a.astype(float)*np.array(k),0,255).astype(np.uint8)
def halfroom(side,dy=0):r=ROOM;return np.roll(r,75 if side=='A' else -75,1)
def cagesplit(t,cq,**k):
    L=halfcage(t,'A',236);R=halfcage(t,'B',236,**k);a=AH.face(open=(blink(t),)*2,smile=.35);i=gsp(cq,.5) if cq>0 else 0;b=BH.face(open=(.12 if i>.2 else .8,)*2,mouth=round(.95*i,1),pain=.9,pale=.3)
    for im in(L,R):im[336:]=(im[336:]*.45).astype(np.uint8)
    paste(L,dict(m=AH.m),150,536+1.5*math.sin(t*3),a=a);paste(R,dict(m=BH.m),150+int(4*i*math.sin(t*45)),536+int(9*i),a=b);return L,R
def heads(t,cq):
    i=gsp(cq,.5);L=halfroom('A').copy();a=AH.face(open=(blink(t),)*2,gaze=(1.2*math.sin(t*1.6),0),smile=.35);paste(L,dict(m=AH.m),150,290+math.sin(t*3),a=a)
    R=halfroom('B').copy();j=int(5*i*math.sin(t*45));b=BH.face(open=(.12 if i>.2 else .75,)*2,mouth=round(.95*i,1),pain=1.,pale=.3);paste(R,dict(m=BH.m),150+j,290+int(12*i),a=b);return L,R
def glasses(t,q):
    """same air, same germ, two chests"""
    o=[]
    for w,bg,s in(('A',(6,24,30),1),('B',(32,14,8),-1)):
        im=ramp(np.clip(.42+.10*noise(H,W,24,8)+.2*np.exp(-(np.hypot(X-150-s*70,Y-70)/110)**2),0,.99),hx('03090e 06141c 0c2430 163846') if w=='A' else hx('0e0504 1c0c06 30160a 482410'),.9).astype(np.uint8);glassman(im,w,'S',150,300)
        mx,my=gp('S',(0,.728,0));mx+=65;my+=40;bx,by=gp('S',(0,.50,0));bx+=65;by+=40;r=np.random.default_rng(3)
        for i in range(13):
            u=(q*1.15-i*.085)
            if u<=0:continue
            u=min(u,1.25+.02*i);sx=150+s*(68+20*math.sin(i*2.1));sy=60+38*math.cos(i*1.7)
            if u<.45:k=ss(u,0,.45);x,y=lp(sx,mx,k),lp(sy,my,k)-18*math.sin(math.pi*k)
            elif u<.80:k=(u-.45)/.35;x,y=mx,lp(my,by-16,k)
            else:k=ss(u,.80,1.2);d=(-1 if i%2 else 1);x,y=lp(mx,mx+d*(22+13*r.uniform()),k),lp(by-16,by+10+34*r.uniform()-18*(i%3==0),k)
            x+=1.2*math.sin(t*5+i);rods(im,x,y,i*1.1+t,'s' if u>.4 else 'm',i%4,1,.55)
        o.append(im)
    return split(*o,t)
def gauges(v,t,a=1.,b=1.,al=1.):cagechip(v,t,'A',a,al=al);cagechip(v,t,'B',b,al=al)
def nightbg():
    n=noise(H,W,12,81);f=np.sin((X*.7+Y*.4)/15+2*n);d=((X-150)/150.)**4+((Y-235)/190.)**4;im=ramp(np.clip(.20+.06*n,0,.99),hx('060816 0c1026 161c3c 222a54'),.9).astype(np.uint8);k=d<1;v=.62+.10*f+.10*n-.25*np.exp(-(np.hypot((X-158)/85,(Y-215)/125))**4)-.10*(X-150)/150;im[k]=sh(v,hx('10142e 202850 343f74 505e98 7484b8 a0b0d6 ccd8f0'),RIM)[k];e=np.abs(d-1)<.035;im[e]=(8,8,20);wet=np.hypot((X-158)/108,(Y-210)/140)+.09*n<1;q=wet&k;im[q]=(im[q]*np.array([.70,.74,.86])).astype(np.uint8);return im
NBG=nightbg()
def night(t,q):
    f=BL.face(open=(.0 if q<.35 or (q%1.)>.9 else .85,)*2,gaze=(2.*math.sin(t*2),0),pain=.8,mouth=round(.35*gsp(t,.8),1),pale=.35);f=scale_(f,(.60,.68,1.0));im=NBG.copy();dx=int(3*math.sin(t*3.3));paste(im,dict(m=BL.m),150+dx,262,a=f);r=np.random.default_rng(6);hl=np.zeros((H,W),bool)
    for i in range(34):                                    # sweat beads that swell and run
        x=int(r.uniform(92,208));y0=r.uniform(120,330);g=r.uniform(.4,1.2);u=(q*g+r.uniform())%1.3;y=int(y0+max(0,u-.6)*90);R=int(1+2*min(1,u*1.6))
        if BL.m[min(H-1,max(0,y-2)),x] and im[y,x].sum()>90:cv2.circle(im,(x+dx,y),R+1,(28,40,84),-1);cv2.circle(im,(x+dx,y),R,(150,196,240),-1);im[y-1:y+1,x+dx-1]=(250,255,255);im[max(0,y-int(max(0,u-.6)*60)):y-R,x+dx]=np.minimum(255,im[max(0,y-int(max(0,u-.6)*60)):y-R,x+dx].astype(int)+36)
    k=(np.abs(X-Y*.55+20)<46)&(RIM<.13);im[k]=np.clip(im[k].astype(int)+np.array([40,56,90]),0,255).astype(np.uint8);return im
def moon(v,t):cv2.circle(v,(228,52),19,(10,12,30),-1);cv2.circle(v,(228,52),17,(244,238,206),-1);cv2.circle(v,(221,47),14,(22,28,60),-1)
_ed=[]
def outline(d):
    m=d['m'].astype(np.uint8);return (cv2.dilate(m,np.ones((3,3)))>0)&(m==0)
OLD=outline(LO[0])
def thinner(t,q):
    im=np.roll(ROOM,-60,1).copy();k=ss(q,.18,.62);d=LO[0] if k<.03 else LO[1+int(t*7)%7 if k>=1 else 1];paste(im,dict(m=d['m']),150,276,a=d['im'])
    if 0<k<1:g=RIM>k;m=LO[0]['m']&g[:,:];z=np.roll(LO[0]['im'],16,0);m=np.roll(m,16,0);im[m]=z[m]
    if k>.4:
        e=np.roll(OLD,16,0)&(((X+Y+int(t*14))%8)<5);im[e]=(255,240,190)
    return im
def boxed(v,x,y,s,col,q):
    if q<=0:return
    w=int(ImageDraw.Draw(Image.new('1',(1,1))).textlength(s,font=VT(32)))+14;k=ss(q,0,.12);x=int(lp(VW+10,x,k));v[y+3:y+33,x+3:min(VW,x+w+3)]=(6,6,10);v[y-1:y+31,x-1:min(VW,x+w+1)]=col;v[y:y+30,x:min(VW,x+w)]=(14,20,28)
    if x+w<VW:txt(v,(x+7,y),s,VT(32),col)
def steps(v,t,n,al=1.):
    """1 how he feels, 2 chest film, 3 what he coughs up"""
    y=int(lp(-60,24,al))
    if y<0:return
    for i in range(3):
        x=54+i*56;on=i<=n;c=((255,206,96) if i==n else (80,220,160)) if on else (70,84,98);v[y+3:y+45,x+3:x+51]=(6,6,10);v[y-1:y+43,x-1:x+49]=(8,8,14);v[y:y+42,x:x+48]=(14,26,36);cv2.rectangle(v,(x,y),(x+47,y+41),c,2);cx,cy=x+24,y+21
        if i==0:cv2.ellipse(v,(cx,cy-2),(15,10),0,0,360,c,-1);cv2.fillPoly(v,[np.array([(cx-9,cy+4),(cx-1,cy+7),(cx-11,cy+15)],np.int32)],c);[cv2.circle(v,(cx+d,cy-2),1,(14,26,36),2) for d in(-7,0,7)]
        elif i==1:
            cv2.line(v,(cx,cy-13),(cx,cy-3),c,3)
            for s in(-1,1):cv2.ellipse(v,(cx+s*8,cy+3),(6,11),s*-12,0,360,c,-1);cv2.line(v,(cx,cy-3),(cx+s*6,cy+1),c,2)
        else:cv2.rectangle(v,(cx-10,cy-8),(cx+10,cy+13),c,2);cv2.rectangle(v,(cx-13,cy-13),(cx+13,cy-8),c,-1);cv2.rectangle(v,(cx-8,cy+3),(cx+8,cy+11),c,-1)
        if i<n:
            for w,cc in((6,(8,20,22)),(3,(110,255,190))):cv2.line(v,(x+34,y+36),(x+39,y+42),cc,w);cv2.line(v,(x+39,y+42),(x+50,y+28),cc,w)
def tick(v,x,y,q,s=1.,c=(70,240,170)):
    P=[(x,y),(x+int(9*s),y+int(11*s)),(x+int(28*s),y-int(14*s))]
    if q<=0:return
    for w,cc in((int(9*s),(8,20,22)),(int(5*s),c)):
        cv2.line(v,P[0],P[1],cc,w)
        if q>.08:cv2.line(v,P[1],P[2],cc,w)
PY0=304;HP=[(132,PY0+132),(134,PY0+114),(134,PY0+72),(136,PY0+24),(140,PY0-22),(146,PY0-44)]
def gulp(t,q,SET,side):
    im=np.roll(ROOM,75 if side=='A' else -75,1).copy();k=ss(q,.12,.62)*(1-ss(q,.95,1.3)*.9);i=int(round(k*5));M_=(MPI if side=='B' else MPA)[i];a=M_.face(open=(blink(t),)*2,mouth=round(.8*k*(q<.9),1),smile=.3 if side=='A' else 0,pale=.25 if side=='B' else 0).copy();z=SET[i]['arm'];a[z]=SET[i]['im'][z];paste(im,SET[i],150,PY0,a=a)
    return im,k
def frame(t):
    c=C;t=float(t)
    if t<c['why'] or t>=LOOP:                                 # two reports slap down
        T=t if t<LOOP else 0.;L_=t>=LOOP
        im=two(t,None if L_ or t<.95 else t-.95);dx,dy=shake(T-.16,5);d2=shake(T-.33,5);v,p=view(im,*[a+b for a,b in zip(keys(T,[(0,CAM0),(.5,CAM0),(c['why'],(152,266,1.18))]),(dx+d2[0],dy+d2[1],0))])
        if not L_:
            papers(v,T-.14,t)
            if t>.95:
                x,y=p(276,190)
                for g0 in(1.19,1.81,2.43):spray(v,x,y,t-g0)
            LB(v,t,.08,.94,'TWO BROTHERS','',None,GOLD,30);LB(v,t,.96,c['why']-.03,'ONE POSITIVE','TEST EACH',None,RED,22)
        else:
            u=(t-LOOP)/.42                                     # reports whip up and away, ready to fall again
            for who,x,rot in(('A',69,5),('B',201,-5)):k=cl(u*1.3);lay(v,REP[(who,1)],x,lp(374,-160,k*k),rot*(1+5*k),1+.6*k)
    elif t<c['both']:                                         # calm face, coughing face
        a=c['why'];q=t-a;v=split(*heads(t,q+.1),t);u=ss(t,a,a+.2);LB(v,t,a+.02,c['both']-.05,'WHY IS ONLY ONE','OF THEM SICK?')
        for g in(.02,.52,1.02,1.52):spray(v,206,226,q-g)
        if int(t*5)%2==0:e=v[:,138:].copy();edge(v,(224,30,50));v[:,:136]=np.where((BM[:VH,:136]<.32)[...,None]&(np.arange(136)<13)[None,:,None],v[:,:136],v[:,:136])
    elif t<c['tb']:                                           # the same air
        a=c['both'];q=(t-a)/(c['tb']-a)*1.32;v=glasses(t,q)
        if q<.8:drop_v(v,135,int(40+6*math.sin(t*3)),20,t)
        LB(v,t,a+.05,c['tb']-.05,'THEY BREATHED IN','THE SAME GERM')
    elif t<c['deep']:                                         # down the windpipe
        a=c['tb'];q=t-a;im,(cx,cy)=tunnel(t,q*3.0);D=[]
        for i in range(12):
            z=((i*.41-q*1.05)%2.4)+.16;an=i*2.4;D.append((z,cx+math.cos(an)*78/z*.62,cy+math.sin(an)*78/z*.72,min(40,7/z),i))
        for z,x,y,r,i in sorted(D,reverse=True):
            if r>3 and z>.22:drop_(im,x,y,r,t,i,2)
        drop_(im,cx+10*math.sin(t*3),cy+6*math.cos(t*4),lp(34,74,ss(q,0,.8)),t,1,3);dx=3*math.sin(t*17);v,p=view(im,cx+dx,cy,keys(t,[(a,(1.12,)),(c['deep']-.12,(1.3,)),(c['deep'],(2.2,))])[0]);LB(v,t,a+.02,c['deep']-.04,'TUBERCULOSIS','',None,RED)
    elif t<c['build']:                                        # swallowed, not killed
        a=c['deep'];s=c['swal'];b=c['but'];g=.45*ss(t,a+.45,s)+.55*ss(t,s,s+.42);f=ss(t,b-.05,b+.25);fl=max(0,math.sin((t-b)*13))*.55*(t>b);v,p=view(sacscene(t,g if t<b else 1.,f,fl),*keys(t,[(a,(150,150,1.9)),(a+.45,(150,238,1.14)),(s,(150,262,1.24)),(b,(150,290,1.5)),(b+.3,(150,296,1.72)),(c['build'],(150,300,1.95))]));LB(v,t,a+.05,s-.12,'DEEP IN THE LUNG','',None,BLU);LB(v,t,s-.08,b-.04,'THEIR CELLS','SWALLOWED IT',None,BLU,22);LB(v,t,b,c['build']-.04,"BUT COULDN'T",'KILL IT',None,RED,22)
    elif t<c['first']:                                        # the cage
        a=c['build'];al=c['alive'];o=c['out'];b=lp(.10,1.,ss(t,a,al-.35));pu=ss(t,o,o+.2);im=bigcage(t,build=b,push=pu);v,p=view(im,*keys(t,[(a,(150,235,1.7)),(a+.35,(150,238,1.12)),(al-.3,(150,240,1.16)),(al+.2,(150,238,1.60)),(o,(150,236,1.68)),(o+.25,(150,246,1.30)),(c['first'],(150,246,1.36))]))
        q=t-(al-.35)
        if 0<q<.30:
            x,y=p(150,235);cv2.circle(v,(x,y),int(150+90*q),(255,232,170),3);v[:]=np.clip(v.astype(int)+int(60*(1-q/.3)),0,255)
        LB(v,t,a+.05,c['cells']-.03,'THE BODY BUILDS','A CAGE',None,GRN);LB(v,t,c['cells'],al-.04,'OUT OF','LIVING CELLS',None,GRN);LB(v,t,al,o-.04,'THE GERM','IS ALIVE IN THERE');LB(v,t,o,c['first']-.05,"IT JUST CAN'T",'GET OUT',None,GRN)
    elif t<c['second']:                                       # the first brother
        a=c['first'];w=c['well'];n=c['noc'];x_=c['passc']
        if t<w:                                                # inside his chest, one closed cage
            im=ramp(np.clip(.34+.10*noise(H,W,26,3)+.22*np.exp(-(np.hypot(X-150,Y-220)/130)**2),0,.99),hx('030a10 061820 0c2a34 14404c'),.9).astype(np.uint8);glassman(im,'A','L',150,260);q=ss(t,a,a+.45);cx,cy=gp('L',(-.060,.545,0));v,p=view(im,*keys(t,[(a,(cx,cy+8,3.2)),(a+.55,(150,236,1.16)),(w,(150,236,1.2))]));x,y=p(cx,cy+0);r=int(lp(46,19,q));mini(v,x,y,r,t);LB(v,t,a+.05,w-.04,'THE FIRST','BROTHER',None,GRN)
        else:
            im=np.roll(ROOM,75,1).copy();f=AL.face(open=(blink(t),)*2,smile=.75,gaze=(1.5*math.sin(t*1.3),0));y=262+1.5*math.sin(t*3);paste(im,dict(m=AL.m),150,y,a=f);v,p=view(im,*keys(t,[(w,(150,250,1.5)),(w+.25,(150,246,1.12)),(x_,(150,240,1.18)),(c['second'],(150,250,1.34))]));LB(v,t,w,n-.03,'HE FEELS WELL','',None,GRN);LB(v,t,n,x_-.03,"HE DOESN'T COUGH",'',None,GRN);LB(v,t,x_,c['second']-.05,"HE CAN'T",'PASS IT ON',None,GRN)
            if t>x_:                                           # clean breath, no germs in it
                q=t-x_;r=np.random.default_rng(4);mx,my=p(150,308)
                for i in range(26):
                    u=(q*1.5-r.uniform(0,.7));s=r.uniform(-1,1)
                    if 0<u<1:rr=int(3+9*u);k=(int(mx+s*u*76),int(my+26*u+u*24*r.uniform()));cv2.circle(v,k,rr,(210,244,250),1)
        gauges(v,t,1.,1.)
    elif t<c['guards']:                                       # the second brother, steroids every day
        a=c['second'];s=c['ster'];q=t-a-.12;im,k=gulp(t,q,PI,'B');v,p=view(im,*keys(t,[(a,(150,250,1.4)),(a+.3,(150,250,1.12)),(c['guards']-.15,(150,226,1.24)),(c['guards'],(150,214,2.4))]))
        if q<.70:x,y=p(*HP[int(round(k*5))]);tablet(v,x,y,8,.3,.6)
        for i in range(16):                                    # one more every day
            u=(t-s-.05*i)
            if u>0:tablet(v,16+(i*61)%244,-14+430*u*(.8+.05*(i%5)),11+(i%3)*2,i+u*3,i+u*7)
        gauges(v,t,1,1);LB(v,t,a+.05,s-.04,'THE SECOND ONE','TAKES STEROIDS' if 0 else '',None,GOLD);LB(v,t,s,c['guards']-.05,'TAKES STEROIDS','EVERY DAY',None,GOLD)
    elif t<c['hole']:                                         # same cage twice; his gives way
        a=c['guards'];f=c['opened'];g=1-ss(t,a+.1,c['fell']-.02);o=ss(t,f-.10,f+.28);sp_=t-f if t>f else None;L,R=cagesplit(t,t-f-.1,guard=g,open=o,spill=sp_);dx=int(shake(t-f,6)[0]);R=np.roll(R,dx,1);v=split(L,R,t);gauges(v,t,1.,1-.95*ss(t,a+.3,f+.1));LB(v,t,a+.05,c['fell']-.10,'HIS GUARDS','GOT WEAK',None,GOLD,72);LB(v,t,c['fell']-.06,c['hole']-.05,'THE CAGE','FELL OPEN',None,RED,72)
        if 0<t-f<.07:v[:,138:]=np.clip(v[:,138:].astype(int)+90,0,255)
    elif t<c['cough']:                                        # the hole at the top of his lung
        a=c['hole'];im=ramp(np.clip(.34+.10*noise(H,W,26,3)+.22*np.exp(-(np.hypot(X-150,Y-220)/130)**2),0,.99),hx('0c0406 1a0a08 30140c 4a2210'),.9).astype(np.uint8);glassman(im,'B','L',150,260);cx,cy=gp('L',(-.062,.566,0));z=keys(t,[(a,(1.16,)),(a+.35,(1.3,)),(a+.95,(2.7,)),(c['cough'],(3.0,))])[0];w=ss(t,a+.25,a+.95);v,p=view(im,lp(150,cx+12,w),lp(236,cy+14,w),z);x,y=p(cx,cy);cav(v,x,y,15*z*ss(t,a+.2,a+.7),t)
        for i in range(9):                                     # germs drain into the airway and up
            u=(t-a-.7-i*.09)
            if u>0:P=[(cx,cy),(cx+16,cy+16),(cx+34,cy+34),(150,cy+22),(150,cy-60)];k=min(3.99,u*3.4);j=int(k);f=k-j;q=p(lp(P[j][0],P[j+1][0],f),lp(P[j][1],P[j+1][1],f));rods(v,*q,i+t*2,'m',i,1,.5)
        gauges(v,t,1,.05);LB(v,t,a+.05,c['cough']-.05,'A HOLE NEAR THE','TOP OF HIS LUNG')
    elif t<c['sweat']:                                        # weeks of coughing
        a=c['cough'];q=t-a;i=gsp(q+.06,.36);im=np.roll(ROOM,-75,1).copy();b=BL.face(open=(.10,.10) if i>.15 else (.7,.7),mouth=round(i,1),pain=1.,pale=.3);paste(im,dict(m=BL.m),150+int(5*i*math.sin(t*47)),256+int(16*i),a=b);v,p=view(im,*keys(t,[(a,(150,246,1.12)),(c['sweat'],(150,256,1.3))]));x,y=p(150,322)
        for g in(.02,.38,.74):spray2(v,x,y,q-g)
        gauges(v,t,1,.05);LB(v,t,a+.05,c['sweat']-.05,'HE COUGHS','FOR WEEKS')
    elif t<c['loose']:
        a=c['sweat'];v,p=view(night(t,t-a),*keys(t,[(a,(150,240,1.12)),(c['loose'],(150,228,1.32))]));gauges(v,t,1,.05);LB(v,t,a+.05,c['loose']-.05,'HE SWEATS','AT NIGHT',None,BLU)
    elif t<c['ask1']:
        a=c['loose'];v,p=view(thinner(t,t-a),*keys(t,[(a,(150,218,1.20)),(c['ask1'],(150,214,1.25))]));LB(v,t,a+.05,c['ask1']-.05,'HIS CLOTHES','HANG LOOSE',None,GOLD)
    elif t<c['so']:                                           # what the test really asks
        a=c['ask1'];y_=c['yes2'];im=CNT.copy();dx,dy=shake(t-y_,5);v,p=view(np.roll(CNT,60,0),150+dx,260+dy,1.12);z=1+.03*math.sin(t*2);k=ss(t,a,a+.2)
        for who,x,rot in(('A',67,3),('B',203,-3)):
            yy=0 if t<y_ else min(1,(t-y_)/.05);sig=(who,int(t>c['met']),int(t>=y_));r=REP2(*sig);lay(v,r,x+(-1 if who=='A' else 1)*int(150*(1-k)),222+3*math.sin(t*2+rot),rot+1.2*math.sin(t*1.7+rot),1.+(.10*(1-(t-y_)/.12) if 0<=t-y_<.12 else 0));puff(v,x,282,t-y_,50)
        if t>c['met']:                                        # this germ
            q=t-c['met'];r=lp(8,48,ss(q,0,.16))+4*math.exp(-q*6)*math.sin(q*30)+1.2*math.sin(t*4);drop_v(v,135,int(72+3*math.sin(t*2.3)),r,t)
            for j in range(2):u=(q*.9+j*.5)%1;cv2.circle(v,(135,72),int(52+36*u),(255,120,150) if u<.5 else (150,60,80),1)
        LB(v,t,a+.05,c['met']-.05,'THE TEST ASKS','ONE QUESTION',None,BLU);LB(v,t,c['met'],c['yes']-.05,'HAS YOUR BODY','MET THIS GERM?',None,BLU);LB(v,t,c['yes'],c['so']-.05,'BOTH OF THEM','SAY YES',None,GRN)
        if 0<=t-y_<.06:v[:]=np.clip(v.astype(int)+70,0,255)
    elif t<c['ask']:                                          # the tempting mistake
        a=c['so'];v,p=view(two(t,t-a),*keys(t,[(a,(150,262,1.14)),(c['ask'],(170,256,1.24))]));z=card(v,t-a-.02,'POSITIVE MEANS','TB DISEASE',300);cross(v,t-c['isnt'],*z)
        if t>c['isnt'] and int(t*6)%2:edge(v,(224,30,50))
        x,y=p(276,190)
        for g in(.26,.88):spray(v,x,y,t-a-g)
    elif t<c['xr']:                                           # 1. ask
        a=c['ask'];q=t-a;im=np.roll(ROOM,-75,1).copy();im[430:]=(im[430:]*.6).astype(np.uint8);b=BH.face(open=(blink(t),)*2,mouth=.5 if int(t*8)%2 else .1,pain=.7,pale=.3);paste(im,dict(m=BH.m),114,300,a=b);v,p=view(im,*keys(t,[(a,(143,262,1.12)),(c['xr'],(142,262,1.16))]));steps(v,t,0,ss(t,a-.05,a+.1))
        for i,s in enumerate(('COUGH','SWEATS','THINNER')):boxed(v,148,128+i*44,s,(255,206,96),q-.14-.16*i)
        LB(v,t,a+.03,c['xr']-.05,'ASK HOW','HE FEELS',None,GOLD)
    elif t<c['wrong']:                                        # 2. film
        a=c['xr'];v,p=view(xray(t,'B',ss(t,a+.02,a+.34)),*keys(t,[(a,(150,250,1.12)),(a+.4,(150,240,1.14)),(c['wrong'],(120,214,1.55))]));steps(v,t,1);LB(v,t,a+.03,c['wrong']-.05,'X-RAY','HIS CHEST',None,CY)
    elif t<c['test']:
        a=c['wrong'];v,p=view(xray(t,'B',1.),*keys(t,[(a,(120,214,1.55)),(a+.35,(100,206,2.3)),(c['test'],(98,204,2.5))]));steps(v,t,1);x,y=p(*CXY);r=int(58+3*math.sin(t*10));cv2.circle(v,(x,y),r,(20,4,10),5);cv2.circle(v,(x,y),r,(255,96,84),3);LB(v,t,a+.03,c['test']-.05,'IF ANYTHING','LOOKS WRONG')
    elif t<c['wellone']:                                      # 3. sputum
        a=c['test'];m=a+.50
        if t<m:v,p=view(pot(t,ss(t,a+.02,a+.2)),*keys(t,[(a,(150,270,1.14)),(m-.1,(150,276,1.3)),(m,(150,330,2.6))]))
        else:v,p=view(field(t,ss(t,m,m+.25)),*keys(t,[(m,(150,240,1.5)),(m+.25,(150,250,1.12)),(c['wellone'],(150,250,1.2))]))
        steps(v,t,2);LB(v,t,a+.03,c['wellone']-.05,'TEST WHAT','HE COUGHS UP',None,GOLD)
    elif t<c['clear']:                                        # and the well one?
        a=c['wellone'];im=two(t,None);v,p=view(im,*keys(t,[(a,(150,262,1.14)),(a+.35,(100,230,1.7)),(c['clear'],(96,226,1.8))]));gauges(v,t,1,.05);LB(v,t,a+.03,c['clear']-.05,'AND THE','WELL ONE?',None,GRN)
    elif t<c['treat']:
        a=c['clear'];v,p=view(xray(t,'A',ss(t,a+.02,a+.34)),*keys(t,[(a,(150,250,1.12)),(c['treat'],(150,236,1.26))]));tick(v,104,206,t-a-.72,1.9);LB(v,t,a+.03,c['treat']-.05,'ONCE HIS X-RAY','IS CLEAR',None,GRN)
    elif t<c['before']:
        a=c['treat'];q=(t-a+.10)*1.25;im,k=gulp(t,min(q,.7),PIA,'A');v,p=view(im,*keys(t,[(a,(150,262,1.12)),(c['before'],(150,236,1.26))]));x,y=p(*HP[int(round(k*5))])
        if q<.70:tablet(v,x,y,9,.3,.6,'8a3a10 c8641c f09a38 ffcc80 fff0d0',(40,16,8))
        LB(v,t,a+.02,c['before']-.04,'TREAT HIM TOO','',None,GRN)
    elif t<c['two']:                                          # germs go dark behind closed bars
        a=c['before'];im=bigcage(t,dead=ss(t,a+.1,c['two']-.15));r=np.random.default_rng(3)
        v,p=view(im,*keys(t,[(a,(150,240,1.8)),(a+.4,(150,240,1.32)),(c['two'],(150,240,1.42))]));gauges(v,t,1,.05);LB(v,t,a+.02,c['two']-.05,'BEFORE HIS','CAGE OPENS',None,GRN)
    elif t<c['find']:
        a=c['two'];L,R=cagesplit(t,t-a,guard=0,open=1,spill=.25+(t-a)*1.0);v=split(L,R,t);gauges(v,t,1,.05);LB(v,t,a+.03,c['find']-.04,'TWO CAGES','',None,GOLD,72)
    else:                                                     # back where we started
        a=c['find'];im=two(t,t-a if t<LOOP-.35 else None);v,p=view(im,*keys(t,[(a,(150,262,1.3)),(a+.4,(150,266,1.14)),(LOOP,CAM0)]));papers(v,3.,t);x,y=p(276,190)
        for g in(.24,.86):spray(v,x,y,t-a-g)
        LB(v,t,a+.02,LOOP-.05,'FIND OUT WHICH','ONE IS OPEN',None,RED,22)
    return cuts(v,t,C,['why','both','tb','deep','build','first','well','second','guards','hole','cough','sweat','loose','ask1','so','ask','xr','test','wellone','clear','treat','before','two','find',C['test']+.50])
def spray2(v,x,y,q,n=34):
    """droplets fly at the viewer"""
    r=np.random.default_rng(9)
    for i in range(n):
        a=r.uniform(-.4,3.5);d=q-r.uniform(0,.06)
        if 0<d<.36:R=d*r.uniform(200,560);cv2.circle(v,(int(x+math.cos(a)*R),int(y+math.sin(a)*R*.9)),int(1+d*9*r.uniform(.3,1)),(208,236,248) if i%3 else (150,206,232),-1)
def drop_v(v,x,y,r,t):
    b=np.zeros((H,W,3),np.uint8);b[20:500,15:285]=v;drop_(b,x+15,y+20,r,t,2,3);v[:]=b[20:500,15:285]
def mini(v,x,y,r,t):
    """tiny closed cage in the lung"""
    cv2.circle(v,(x,y),r+3,(14,8,20),-1);cv2.circle(v,(x,y),r,(94,210,216),-1)
    n=max(8,int(r*.7))
    for i in range(n):
        a=2*math.pi*i/n+t*.3;cv2.circle(v,(int(x+math.cos(a)*r*.82),int(y+math.sin(a)*r*.82)),max(2,int(r*.20)),(30,90,150),-1);cv2.circle(v,(int(x+math.cos(a)*r*.82)-1,int(y+math.sin(a)*r*.82)-1),max(1,int(r*.10)),(150,226,246),-1)
    cv2.circle(v,(x,y),int(r*.62),(60,20,70),-1);cv2.circle(v,(x,y),int(r*.56),(230,206,140),-1)
    for i in range(3):rods(v,x+(i-1)*r*.24,y+(i%2)*r*.2-r*.08,i*1.1+.2*math.sin(t*3),'s',i,1,.3)
import functools
@functools.lru_cache(16)
def REP2(who,q,yes):return report(120,190,who,0,'MET THE|GERM?' if q else '',yes)
if __name__=='__main__':main('twocages',frame,DUR,sys.argv)
