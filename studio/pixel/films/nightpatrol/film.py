"""You breathe in germs every night. A night patrol with lamps: cough, hair carpet, and a cell that eats. In a smoker the second lamp is out."""
import sys;sys.path[:0]=['/home/claude/px/vid/nightpatrol','/home/claude/px']
from props import *
import kit
C,DUR=cues('nightpatrol',dict(germs=('germs will',0,-.08),chest=('into your',0,-.05),why=('so why',0,-.08),ride=('ride down',0,-.08),drop=('in a tiny',0,-.05),patrol=('the night patrol',0,-.08),wait=('is waiting',0,0),first=('the first',0,-.08),cgh=('cough',0,-.05),throws=('it throws',0,-.05),big=('big stuff',0,-.02),out=('out',0,0),second=('the second',0,-.08),slime=('of slime',0,0),hairs=('riding on',0,-.08),sweep=('they sweep',0,-.08),alln=('all night',0,-.05),deep=('and in the',0,-.08),sacs=('air sacs',0,0),last=('the last',0,-.08),walks=('walks around',0,0),eats=('and eats',0,-.04),morn=('by morning',0,-.08),clean=('its clean',0,-.08),man=('but this',0,-.08),smoked=('has smoked',0,-.05),dam=('his hairs',0,-.08),slow=('and the carpet',0,-.06),same=('same drop',0,-.08),stays=('only now',0,-.06),mult=('and it multiplies',0,-.06),fill=('the air sacs',0,-.08),fever=('fever',0,-.08),wet=('a wet',0,-.08),pain=('a sharp',0,-.08),brin=('when he',0,-.03),says=('he says',0,-.08),caught=('i caught',0,-.08),maybe=('maybe',0,-.05),often=('but often',0,-.08),lived=('already lived',0,-.05),changed=('the patrol changed',0,-.08),treat=('so treat',0,-.08),fix=('then fix',0,-.08),quit=('help him',0,-.08),vac=('check his',0,-.05),ton=('tonight',1,-.08),back=('come back',0,-.05),well=('sleep well',0,-.10)),1.05)
c=C;LOOP=DUR-.40;LB=kit.LB;LAMP=(255,196,90);MNT=(70,240,170);RD=(255,74,88);AMB=(255,186,70);Tc=c['wait']
SACT=c['sacs']-.12;T1=c['eats']+.10;T2=c['eats']+.80
# ------------------------------------------------ score: germs in the lung, and the three lamps
def _cnt():
    o=[(-1,0)]
    for i in range(12):o.append((c['chest']+.10+i*.05,i+1))
    for i in range(5):o.append((c['out']-.02+i*.05,11-i))
    for i in range(5):o.append((c['sweep']+.45+i*.28,6-i))
    o+=[(T1+.28,1),(T2+.28,0)]
    for i in range(12):o.append((c['same']+.22+i*.03,i+1))
    n=12
    for i in range(7):n*=2;o.append((c['mult']+.30+i*.22,n))
    o+=[(c['treat']+.6+i*.10,int(1536*.55**(i+1))) for i in range(13)];o+=[(c['ton'],0)]
    o+=[(c['ton']+.75+i*.05,i+1) for i in range(12)]+[(c['well'],0)];return sorted(o)
CNT=_cnt()
def cnt(t):
    h=[(a,n) for a,n in CNT if a<=t];return h[-1][1],t-h[-1][0]
_gi=GERMS[4.6][1]
def hud(v,t,L=(1,1,1),blink=None):
    n,age=cnt(t);x,y,w,h=12,24,146,42;col=MNT if n==0 else AMB if n<=12 else RD;v[y+3:y+h+3,x+3:x+w+3]=(6,6,12);v[y-1:y+h+1,x-1:x+w+1]=(8,8,14);v[y:y+h,x:x+w]=(12,22,38);v[y:y+2,x:x+w]=col;txt(v,(x+7,y+7),'GERMS IN THE LUNG',SK,(156,190,220));M.spr(v,_gi,x+18,y+28);txt(v,(x+w-7,y+28),str(n),VT(32),(255,255,255) if age<.09 else col,'rm')
    x=164;w=94;v[y+3:y+h+3,x+3:x+w+3]=(6,6,12);v[y-1:y+h+1,x-1:x+w+1]=(8,8,14);v[y:y+h,x:x+w]=(12,22,38);v[y:y+2,x:x+w]=LAMP
    for i in range(3):
        o=L[i];xx=x+17+i*30
        if o:glow(v,xx,y+27,19,LAMP,.55)
        s=LANT[1 if o else 0][::1];s=cv2.resize(s,(24,36),interpolation=0);M.spr(v,s,xx,y+22)
        if blink==i and int(t*5)%3:cv2.rectangle(v,(xx-14,y+3),(xx+14,y+h-2),(255,240,200),1)
def lens(im,x,y,R,dropu,t,k='lens',ng=3,res=()):
    """a round window of lamp light on the throat"""
    if R<3:return
    gx,gy=thr(k,.46);S_=SEC[k]['im'];A=np.float32([[1,0,x-gx],[0,1,y-gy]]);a=cv2.warpAffine(S_,A,(W,H),flags=0,borderMode=cv2.BORDER_REPLICATE)
    for u,r in res:p=thr(k,u);germ(a,p[0]+x-gx,p[1]+y-gy-4,r,u*40,False)
    if dropu is not None:
        p=thr(k,dropu);q=(p[0]+x-gx,p[1]+y-gy-5);glow(a,*q,26,(150,220,255),.7);dropl(a,*q,9.5,t,ng,.22+.1*math.sin(t*9),thrdir(k,dropu))
    d=np.hypot(X-x,Y-y);im[d<R+7]=(18,10,14);m=(d<R+5.5)&(d>=R);im[m]=rp(np.clip(.62-.30*((X-x)*.5+(Y-y)*.8)/R,0,.99),'7a4418 b8762c eab04c ffe08c fff8d0')[m];m=d<R;im[m]=a[m]
def bedlit(im,x,y,r,amb=.16):return night(im,[(x,y,r)],amb)
def motes(v,t,n=16,col=(200,214,255)):
    r=np.random.default_rng(3)
    for i in range(n):
        x=int((r.uniform(0,VW)+t*r.uniform(-9,9))%VW);y=int((r.uniform(0,VH)-t*r.uniform(4,14))%VH)
        if (t*r.uniform(.3,1)+r.uniform())%1<.7:v[y,x]=col
LX,LY=214,262
def hook(t,q):
    """first sleeper, the window opens on his throat, one drop slides"""
    im=bed(t,0);im=bedlit(im,96,240,118);R=62*ss(q,.03,.26)*(1+.04*math.sin(max(0,q-.26)*24)*math.exp(-max(0,q-.26)*7));u=lp(.27,.74,ss(q,.26,1.75)*.9) if q>.22 else .02;lens(im,LX,LY,R,u if q>.05 else None,t);return im
# streaks of air for the cough
def blast(im,t,k,x0=104,x1=196):
    r=np.random.default_rng(int(t*30))
    for i in range(int(46*k)):
        x=r.uniform(x0,x1);y=r.uniform(0,H);L=r.uniform(22,80);cv2.line(im,(int(x),int(y)),(int(x+r.uniform(-3,3)),int(y+L)),(230,246,255) if i%3 else (150,206,244),1 if i%2 else 2)
MOUTH=[(300,291),(236,293),(170,298),(96,304),(52,292),(38,262),(48,226),(66,196),(104,130),(160,52),(230,-40)]
_ml=np.r_[0,np.cumsum(np.hypot(*np.diff(np.array(MOUTH,float),axis=0).T))];_ml/=_ml[-1]
def mouthp(u):a=np.array(MOUTH,float);return np.interp(u,_ml,a[:,0]),np.interp(u,_ml,a[:,1])
# ------------------------------------------------ guard 2
G2=[(40,.42,c['second']+.35),(150,.55,c['second']+.60),(96,.38,c['second']+.85),(214,.6,c['second']+1.05),(18,.5,c['second']+1.25)]
def close(t,z0,health=1.,speed=46.,falls=True):
    fl=speed*(t-z0);st=[];fr=[]
    for x,d,ts in(G2 if falls else ()):
        if t>=ts:st.append((x-speed*(0)-0+0,d,6.2,x*.1))
        elif t>ts-.75:fr.append((x,ts,d))
    im,yt=carpet(W,H,300,44,112,t,health,fl,st)
    for x,ts,d in fr:q=(ts-t)/.75;xx=x+speed*(ts-z0)-24*q;germ(im,xx,lp(lp(yt[int(cl(xx,0,W-1))],250,d),60,q**1.4),6.2,x*.1+q*3)
    return im
def airflow(im,t,n=14,y1=196,c_=(96,130,196)):
    for i in range(n):x=(i*53+t*80*(1+.4*(i%3)))%340-20;y=16+(i*41)%max(20,y1-20)+4*math.sin(t*2+i);cv2.line(im,(int(x),int(y)),(int(x)+7,int(y)),c_,1)
# ------------------------------------------------ guard 3
A1,A2=1.72,.98
def mang(t):return keys(t,[(c['last']-.5,(3.05,)),(c['last'],(2.95,)),(T1-.05,(2.12,)),(T1+.32,(2.05,)),(T2-.08,(1.38,)),(T2+.35,(1.32,)),(c['morn']+1.,(.9,))])[0]
def sacnight(t,day=0.):
    im=sacbase(t,day);a=mang(t);R=31;x,y=insac(a,33);al=a-1.05;lx,ly=insac(a-.36,62);g=[]
    for ga,ts in((A1,T1),(A2,T2)):
        p=insac(ga,10+2*math.sin(t*4+ga));b=cl((t-ts+.12)/.40)
        if b<1:g.append((ga,ts,p,b))
    act=[q for q in g if q[3]>0];tg,bi=(None,0)
    if act:p=act[0][2];tg=math.atan2(p[1]-y,p[0]-x);bi=act[0][3]
    ate=[((t-ts-.28)/1.3,ga+1.) for ga,ts in((A1,T1),(A2,T2)) if t>ts+.28];arm=math.atan2(ly-y,lx-x)
    macro(im,x,y,R,t,tg,bi,a,ate,arm=arm,walk=1.)
    for ga,ts,p,b in g:q=ss(b,.45,1);germ(im,lp(p[0],x,q*.6),lp(p[1],y,q*.6),6.2,ga*3+t*.8+b*4)
    if day<1:im=night(im,[(lx,ly+16,100)],.10+.9*(day>.6))
    lantern(im,lx,ly-6,1 if day<.5 else 0,.86,10*math.sin(t*4.6));
    if day<.5:glow(im,lx,ly+14,34,LAMP,.6)
    return im,(lx,ly)
# ------------------------------------------------ his air sacs
_gr=np.random.default_rng(31);GS=[];_k=0
while len(GS)<120:
    x,y=_gr.uniform(0,W),_gr.uniform(0,H)
    if SF[int(y),int(x)]<-9 and (len(GS)>=12 or (SJ[int(y),int(x)]==0 and y>250)):GS.append((x,y,_gr.uniform(0,6.28)))
NS=[(q[0],q[1],_gr.uniform(0,1),int(_gr.integers(3))) for q in [GS[i] for i in range(20,64)]]
def sacsick(t,pk_=0.,health=0.):
    im=sacbase(t);im=(im*np.array([.86,.76,.66])).astype(np.uint8);n=int(cl(cnt(t)[0],0,1500));n=min(120,n);
    if pk_>0:pus(im,t,pk_)
    x,y=insac(2.2,33);macro(im,x,y,31,t,None,0,2.2,(),MAD if pk_>.3 else None,walk=.35,arm=None)
    for i in range(n):
        gx,gy,a=GS[i];j=i-12 if i<24 else i-24 if i<48 else i-48
        if i>=12:
            nn=[q for q,m in((.30,24),(.52,48),(.74,96),(.96,192)) if m>i];b=c['mult']+nn[0];u=ss(t,b,b+.18);px_,py_,_=GS[j%12];gx,gy=lp(px_,gx,u),lp(py_,gy,u)
        germ(im,gx+2*math.sin(t*3+i),gy+2*math.cos(t*2.6+i*2),6.2 if i%3 else 4.6,a+.5*math.sin(t*2+i))
    if pk_>0:
        for i,(nx,ny,d,k) in enumerate(NS):
            u=ss(pk_,d*.6,d*.6+.35)
            if u>0:M.spr(im,NEU[k],nx+3*math.sin(t*2.2+i),lp(ny-60,ny,u)+3*math.cos(t*2+i))
    return im
def pains(v,x,y,t,k):
    r=np.random.default_rng(int(t*14))
    for i in range(7):
        a=i*.9+r.uniform(-.2,.2);P=[(x+q*math.cos(a+(.22 if j%2 else -.22)),y+q*math.sin(a+(.22 if j%2 else -.22))) for j,q in enumerate(np.linspace(20,20+34*k,5))];pl(v,P,(60,6,16),5);pl(v,P,(255,226,110),2)
def stamp(v,q,s,x,y,col=(200,130,20)):
    if q<0:return
    z=lp(1.7,1.,ss(q,0,.12));w,h=int(112*z),int(38*z);I=Image.new('RGBA',(150,70),(0,0,0,0));d=ImageDraw.Draw(I);d.fontmode='1';d.rectangle((19,16,130,54),fill=(255,214,110,255),outline=(20,14,20,255),width=2);d.rectangle((23,20,126,50),outline=(120,70,10,255));d.text((75,36),s,font=VT(32),fill=(60,30,8,255),anchor='mm');I=I.rotate(9,resample=0);a=np.array(I);a=cv2.resize(a,None,fx=z,fy=z,interpolation=0);M.spr(v,a,x,y)
def before(t):
    """two patrols, one above the other"""
    v=np.zeros((VH,VW,3),np.uint8);q=t-c['changed']+3
    for i,(h_,sp_,D,ys,y0) in enumerate(((1.,46,246,176,0),(0.,2.,234,112,246))):
        a,_=carpet(VW,D,ys,33,72,t,h_,sp_*q+20*i,[(x,.5,4.6,x) for x in((-60,30,-150,140,-20) if i==0 else (40,110,180,225,70))],seed=3+i);v[y0:y0+D]=a
    v[243:250]=(12,10,20);v[245:248]=LAMP;return v
def frame(t):
    t=float(t);L=(1,1,1);bl=None;hd=True
    if t<c['germs']:                                            # the window opens, the drop slides
        im=hook(t,t);v,p=view(im,*keys(t,[(0,(150,262,1.11)),(.30,(152,260,1.14)),(c['germs'],(196,262,1.62))]));LB(v,t,.12,c['germs']-.05,'TONIGHT','WHILE YOU SLEEP',None,BLU)
    elif t<c['chest']-.10:                                      # past the voice box
        a=c['germs'];b=c['chest']-.10;im=SEC['big']['im'].copy();u=lp(.50,.98,(t-a)/(b-a));x,y=thr('big',u);im=night(im,[(x,y,96)],.16);glow(im,x,y-5,34,(150,220,255),.6);dropl(im,x,y-7,13,t,3,.30,thrdir('big',u));v,p=view(im,*keys(t,[(a,(150,280,1.25)),(b,(196,290,1.72))]));LB(v,t,a+.04,c['why']-.05,'GERMS SLIDE','INTO YOUR LUNGS',None,RED)
    elif t<c['why']:                                            # into the lungs
        a=c['chest']-.10;b=c['why'];im=chest(t);u=(t-a)/(b-a);P=[rideat(lp(.05,.95,cl(u*1.05-.028*i))) for i in range(12)];x,y=P[0];im=night(im,[(x,y,110)],.26)
        for i,(gx,gy) in enumerate(P[1:]):germ(im,gx+4*math.sin(i*2.1+t*5),gy,3.4,i+t*3)
        glow(im,x,y,26,(150,220,255),.7);dropl(im,x,y,9.5,t,3,.2,1.5);v,p=view(im,*keys(t,[(a,(154,150,1.7)),(b,(136,268,1.35))]));LB(v,t,c['germs']+.04,b-.05,'GERMS SLIDE','INTO YOUR LUNGS',None,RED)
    elif t<c['ride']:                                           # still asleep
        a=c['why'];im=bedlit(bed(t,0,1),100,250,120,.2);v,p=view(im,*keys(t,[(a,(140,250,1.13)),(c['ride'],(112,254,1.42))]));LB(v,t,a+.04,c['ride']-.05,'WHY WILL YOU','WAKE UP HEALTHY?',None,GOLD)
    elif t<c['patrol']:                                         # ride down the windpipe
        a=c['ride'];b=c['patrol'];q=t-a;z=1.5*q+.35*q*q;bd=(26*math.sin(q*1.35),14*math.sin(q*1.0+1));im=tunnel(t,z,bd);x,y=150+22*math.sin(q*1.9),292+9*math.sin(q*3.1);r=lp(58,34,ss(q,0,1.2))*(1-.45*ss(t,b-.45,b));im=night(im,[(x,y-40,205)],.22);dropl(im,x,y,r,t,4,.10*math.sin(q*6),1.2)
        for i in range(16):                                    # air rushing past
            u=((i*.137+q*1.5)%1)**2;an=i*2.4;r0,r1=16+250*u,16+290*u+4;cv2.line(im,(int(150+r0*math.cos(an)),int(236+r0*math.sin(an))),(int(150+r1*math.cos(an)),int(236+r1*math.sin(an))),(170,196,240),1)
        v,p=view(im,*keys(t,[(a,(150,262,1.6)),(a+.35,(150,258,1.12)),(b-.35,(150,256,1.2)),(b,(150,240,2.4))]));LB(v,t,a+.04,c['drop']-.04,'RIDE DOWN','WITH ONE',None,BLU);LB(v,t,c['drop'],b-.05,'IN A TINY DROP','FROM YOUR THROAT',None,BLU)
    elif t<c['cgh']-.02:                                        # three lamps come on
        a=c['patrol'];f=c['first'];on=[t>a+.10+.24*i for i in range(3)];L=on;im=chest(t);im=night(im,[(x,y+20,70) for (x,y),o in zip(POSTS,on) if o],.12)
        for (x,y),o in zip(POSTS,on):lantern(im,x,y-6,o,1.15,4*math.sin(t*3+x));glow(im,x,y+18,30,LAMP,.5) if o else None
        v,p=view(im,*keys(t,[(a,(146,250,1.12)),(f,(146,246,1.18)),(c['cgh'],(158,128,2.7))]));LB(v,t,a+.04,f-.04,'THE NIGHT PATROL','IS WAITING',None,LAMP);LB(v,t,f,c['throws']-.04,'GUARD 1:','YOUR COUGH',None,LAMP);bl=0 if t>f else None
    elif t<c['big']-.04:                                        # cough
        a=c['cgh']-.02;z=c['throws']+.06;q=t-z;k=ss(q,-.16,.02)*(1-ss(q,.35,.6));fl=30*(t-a);im=corridor(t,1.,fl,squeeze=26*k,deep=0 if q<0 else 260*q);y=330+22*(t-a) if q<0 else 330+22*(z-a)-900*q*q-240*q;clump(im,150+3*math.sin(t*9)*(q<0),y,27,t,t*.6 if q<0 else q*7);dx,dy=shake(q,10)
        im=night(im,[(96,250,150),(150,y,90)],.30);
        if q>0:blast(im,t,1-ss(q,.4,.7),112,188)
        lantern(im,92,196,1,1.25,(8*math.sin(t*3) if q<0 else 34*math.exp(-q*2)*math.sin(q*16)));v,p=view(im,*[m+n for m,n in zip(keys(t,[(a,(150,300,1.5)),(z,(150,306,1.36)),(z+.12,(150,250,1.14)),(c['big'],(150,220,1.14))]),(dx,dy,0))]);LB(v,t,c['first'],c['throws']-.04,'GUARD 1:','YOUR COUGH',None,LAMP);LB(v,t,c['throws'],c['second']-.05,'IT THROWS THE','BIG STUFF OUT',None,LAMP);bl=0
    elif t<c['second']:                                         # out of the mouth
        a=c['big']-.04;q=t-a;o=1 if q<.60 else 0;im=SEC['cough' if o else 'shut']['im'].copy();u=q/.55
        if o:
            r=np.random.default_rng(int(t*30))
            for i in range(26):
                w=r.uniform(0,min(1,u*1.05));x,y=mouthp(w);n_=9 if w<.72 else 9+60*(w-.72);x+=r.uniform(-n_,n_);y+=r.uniform(-n_,n_);cv2.line(im,(int(x),int(y)),(int(x)+int(r.uniform(-5,5)),int(y)-6),(210,236,255),1)
        im=night(im,[(120,250,190)],.35)
        if u<1.05:x,y=mouthp(min(1,u));clump(im,x,y,lp(13,25,ss(u,.4,1)),t,q*12)
        dx,dy=shake(q,6);v,p=view(im,*[m+n for m,n in zip(keys(t,[(a,(150,250,1.14)),(a+.55,(128,214,1.18)),(c['second'],(140,236,1.3))]),(dx,dy,0))]);LB(v,t,c['throws'],c['second']-.05,'IT THROWS THE','BIG STUFF OUT',None,LAMP);bl=0
    elif t<c['sweep']:                                          # the carpet, close
        a=c['second'];h=c['hairs'];im=close(t,a);airflow(im,t);im=night(im,[(lp(60,190,ss(t,a,c['sweep'])),236,150)],.42);v,p=view(im,*keys(t,[(a,(150,212,1.12)),(h,(150,236,1.22)),(h+.35,(128,266,2.15)),(c['sweep'],(176,266,2.15))]));LB(v,t,a+.04,h-.05,'GUARD 2:','A CARPET OF SLIME',None,LAMP);LB(v,t,h,c['sweep']-.05,'RIDING ON','TINY HAIRS',None,(200,110,200));bl=1
    elif t<c['deep']:                                           # up and out
        a=c['sweep'];fl=62*(t-a);sL=[(250,.45,4.6,0),(330,.6,4.6,1),(395,.4,4.6,2)];sR=[(290,.5,4.6,1),(362,.5,4.6,2)];im=corridor(t,1.,fl,sL,sR,deep=-fl*.3);im=night(im,[(96,250,150),(204,160,120)],.45);cv2.line(im,(150,0),(150,152),(150,110,60),1);lantern(im,150,150,1,1.3,7*math.sin(t*2.6));glow(im,150,184,48,LAMP,.4)
        for i in range(3):
            y=int(330-((t*70+i*34)%102));pl(im,[(138,y+10),(150,y),(162,y+10)],(12,20,44),6);pl(im,[(138,y+10),(150,y),(162,y+10)],(150,240,220),3)
        v,p=view(im,*keys(t,[(a,(110,290,1.7)),(a+.5,(150,268,1.14)),(c['deep']-.2,(150,226,1.16)),(c['deep'],(150,220,1.3))]));LB(v,t,a+.04,c['alln']-.03,'THEY SWEEP IT','UP AND OUT',None,LAMP);LB(v,t,c['alln'],c['deep']-.05,'ALL NIGHT','',None,BLU);bl=1
    elif t<SACT:                                                # down to the last post
        a=c['deep'];im=chest(t);im=night(im,[(92,350,96)],.2);lantern(im,92,322,1,1.15,5*math.sin(t*3));glow(im,92,346,32,LAMP,.5);v,p=view(im,*keys(t,[(a,(150,250,1.14)),(SACT,(92,346,5.2))]));LB(v,t,a+.04,c['last']-.05,'IN THE DEEPEST','AIR SACS',None,BLU);bl=2
    elif t<c['clean']:                                          # the cell that walks and eats
        d=ss(t,c['morn'],c['clean']-.1);im,(lx,ly)=sacnight(t,d);x,y=insac(mang(t),40);b=c['last'];f=ss(t,b,b+.5);v,p=view(im,*keys(t,[(SACT,(150,236,2.0)),(SACT+.4,(150,246,1.16)),(b,(140,256,1.2)),(b+.5,(120,262,1.42)),(c['eats'],(140,284,1.62)),(T2+.3,(170,280,1.62)),(c['morn']+.05,(168,270,1.5)),(c['clean'],(150,248,1.12))]));LB(v,t,c['deep']+.04,b-.05,'IN THE DEEPEST','AIR SACS',None,BLU);LB(v,t,b,c['eats']-.05,'GUARD 3:','IT WALKS AROUND',None,LAMP);LB(v,t,c['eats'],c['morn']-.05,'AND EATS WHATEVER','GOT PAST',None,LAMP);LB(v,t,c['morn'],c['clean']-.05,'BY MORNING','',None,GOLD);bl=2 if t<c['morn'] else None
    elif t<c['man']:                                            # wakes up well
        a=c['clean'];o=ss(t,a+.08,a+.24);im=bed(t,0,1,dict(open=(o,o),smile=.8*ss(t,a+.2,a+.45)),day=1);v,p=view(im,*keys(t,[(a,(130,244,1.16)),(c['man'],(112,250,1.38))]));LB(v,t,a+.04,c['man']-.05,"IT'S CLEAN",'',None,GRN)
    elif t<c['dam']:                                            # the smoker
        a=c['man'];im=bed(t,1);cv2.rectangle(im,(150,402),(W,H),(70,44,38),-1);cv2.rectangle(im,(150,402),(W,410),(120,80,60),-1);cv2.rectangle(im,(148,400),(W+4,H+4),(16,10,16),2)
        for y in range(420,520,14):cv2.line(im,(152,y),(W,y+3),(56,34,32),1)
        P=ashtray(im,226,392,t,1,0,.92);im=night(im,[(100,240,112),(236,384,70)],.14);glow(im,*P,14+2*math.sin(t*5),(255,140,60),.8);smoke(im,P[0],P[1]-4,t,30,250);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['smoked'],(160,262,1.18)),(c['smoked']+.7,(206,346,1.75)),(c['dam'],(206,340,1.82))]));LB(v,t,a+.04,c['smoked']-.03,'BUT THIS MAN','',None,RED,76);LB(v,t,c['smoked'],c['dam']-.05,'HAS SMOKED FOR','30 YEARS',None,RED,76)
    elif t<c['slow']:                                           # his hairs
        a=c['dam'];im,_=carpet(W,H,300,44,112,t,0.,8+3*(t-a),[]);airflow(im,t,8,190,(90,84,84));smoke(im,60+20*math.sin(t),200,t,16,190,.8,(120,112,110),2.4);im=night(im,[(150,258,170)],.4);v,p=view(im,*keys(t,[(a,(150,240,1.2)),(c['slow'],(112,268,2.1))]));LB(v,t,a+.04,c['slow']-.05,'HIS HAIRS','ARE DAMAGED',p(100,296),RED);L=(1,1,1);bl=1
    elif t<c['same']:                                           # carpet slows, lamp dies
        a=c['slow'];of=c['slow']+.55;on=t<of and not(of-.28<t<of-.18);im=corridor(t,0.,4*(t-a),[(210,.5,4.6,0),(300,.6,4.6,1)],[(260,.5,4.6,1)]);im=night(im,[(150,200,170)] if on else [],.30 if on else .34);cv2.line(im,(150,0),(150,152),(150,110,60),1);lantern(im,150,150,on,1.3,5*math.sin(t*2));glow(im,150,184,44,LAMP,.4) if on else None;v,p=view(im,*keys(t,[(a,(150,250,1.2)),(c['same'],(150,238,1.34))]));LB(v,t,a+.04,c['same']-.05,'AND THE CARPET','HAS SLOWED',None,RED);L=(1,on,1);bl=1 if on else None
    elif t<c['stays']+.30:                                      # same drop
        a=c['same'];L=(1,0,1);q=t-a;im=tunnel(t,1.7*q+1,(20*math.sin(q*1.5),10),1);x,y=150+14*math.sin(q*2.4),288;im=night(im,[(x,y-40,190)],.28);dropl(im,x,y,lp(56,38,ss(q,0,.6)),t,4,.1*math.sin(q*6),1.2);v,p=view(im,*keys(t,[(a,(150,262,1.5)),(a+.3,(150,258,1.14)),(c['stays']+.3,(150,256,1.3))]));LB(v,t,a+.04,c['stays']-.03,'SAME DROP','',None,BLU);LB(v,t,c['stays'],c['mult']-.05,'ONLY NOW','IT STAYS',None,RED)
    elif t<c['mult']:                                           # it lands and does not move
        a=c['stays']+.30;L=(1,0,1);q=t-a;im,yt=carpet(W,H,300,44,112,t,0.,12+1.5*q,[]);y=lp(40,yt[150]-6,ss(q,0,.30)**1.5);k=ss(q,.30,.50);
        if k<1:dropl(im,150,y,34*(1-.55*k),t,4,.5*k,0.)
        if k>.15:
            for i in range(12):an=i*2.4;d=(14+7*(i%4))*k*1.5;x=150+d*math.cos(an)*1.8;germ(im,x,yt[int(x)]+16+.42*d*math.sin(an)+1.2*math.sin(t*4+i),6.2,an+.2*math.sin(t*3+i))
        im=night(im,[(150,236,150)],.34);v,p=view(im,*keys(t,[(a,(150,190,1.14)),(a+.35,(150,228,1.5)),(c['mult'],(150,236,1.9))]));LB(v,t,c['stays'],c['mult']-.05,'ONLY NOW','IT STAYS',None,RED)
    elif t<c['fever']:                                          # sacs: 12, 24, 48 ... and they fill
        a=c['mult'];b=c['fill'];k=ss(t,b,b+1.05)*.93;L=(1,0,1);im=sacsick(t,k);im=night(im,[(130,290,lp(130,190,ss(t,a,b)))],.34 if k<=0 else .55);v,p=view(im,*keys(t,[(a,(150,300,1.7)),(b,(150,262,1.24)),(c['fever'],(150,252,1.12))]));LB(v,t,a+.04,b-.05,'AND IT MULTIPLIES','',None,RED);LB(v,t,b,c['fever']-.05,'THE AIR SACS','FILL UP',None,RED)
        if int(t*6)%2==0:v=edge(v,(224,30,50))
    elif t<c['pain']:                                           # fever, wet cough
        a=c['fever'];w=c['wet'];L=(1,0,1)
        if t<w:
            im=oldface(t,int(2*math.sin(t*4)),worry=.9,open=(.62,.62),mouth=.15);g=im[...,0]>im[...,2]+40;im[g]=np.clip(im[g]*np.array([1.10,.92,.90]),0,255).astype(np.uint8);sweat(im,t,14);v,p=view(im,*keys(t,[(a,(150,232,1.2)),(w,(150,222,1.36))]));thermo(v,238,96,ss(t,a+.05,a+.45));LB(v,t,a+.04,w-.05,'FEVER','',None,RED)
        else:
            q=t-w;k=[z for z in(.14,.44) if q>=z];e=q-k[-1] if k else -1;o=math.exp(-max(0,e)*5) if e>=0 else .1;im=oldface(t,int(-4+10*o),worry=1.,open=(.5-.42*o,.5-.42*o),mouth=.15+.85*o);sweat(im,t,14);v,p=view(im,*[m+n for m,n in zip(keys(t,[(w,(150,268,1.4)),(c['pain'],(150,282,1.6))]),(*shake(e,7),0))]);r=np.random.default_rng(5);mx,my=p(150,318+int(-4+10*o))
            if e>=0:
                for i in range(30):an=r.uniform(.2,2.94);d=(30+r.uniform(60,240)*min(1,e*3.2));x,y=int(mx+d*math.cos(an)),int(my+d*math.sin(an)*.8+60*e*e);s_=int(r.integers(1,5));cv2.circle(v,(x,y),s_+1,(40,40,14),-1);cv2.circle(v,(x,y),s_,(222,214,130),-1)
            LB(v,t,w+.02,c['pain']-.05,'A WET COUGH','',None,RED,76)
    elif t<c['says']:                                           # it hurts when the lung moves
        a=c['pain'];b=c['brin'];L=(1,0,1);u=keys(t,[(a,(0.,)),(b,(0.,)),(c['says']-.25,(1.,)),(c['says'],(1.,))])[0];k=ss(t,b,b+.5)*(.6+.4*math.sin(t*22));im=chest(t,1,u,consol=1.3,red=.35+.5*max(0,k));v,p=view(im,*keys(t,[(a,(150,262,1.14)),(b,(130,290,1.3)),(c['says'],(112,316,1.62))]));LB(v,t,a+.04,b-.03,'A SHARP PAIN','',None,RED);LB(v,t,b,c['says']-.05,'WHEN HE','BREATHES IN',None,RED)
        if t>a+.12:pains(v,*p(64,322),t,.45+.7*max(0,k))
        if t>b and int(t*6)%2:v=edge(v,(224,30,50))
    elif t<c['often']:                                          # what he thinks
        a=c['says'];L=(1,0,1);q=t-c['caught'];m=.5*abs(math.sin(q*15)) if 0<q<.72 else 0;im=oldface(t,int(1.5*math.sin(t*2)),worry=.8,open=(.8,.8),mouth=round(m*5)/5,brow=(.2,.2));v,p=view(im,*keys(t,[(a,(150,236,1.12)),(c['often'],(150,244,1.26))]));LB(v,t,a+.02,c['caught']-.03,'HE SAYS:','',None,GOLD)
        if q>0:card(v,q,'"I CAUGHT IT','TODAY"',76);stamp(v,t-c['maybe'],'MAYBE',206,160)
    elif t<c['changed']:                                        # it was already there
        a=c['often'];b=c['lived'];L=(1,0,1);im=SEC['big']['im'].copy();N=int(lp(3,20,ss(t,a+.1,b+.5)))
        for i in range(N):u=.04+.44*((i*.382)%1);x,y=thr('big',u);germ(im,x+5*math.sin(i*1.7),y-3-4*(i%2)+1.2*math.sin(t*3+i),4.6,i+.3*math.sin(t*2+i))
        x,y=thr('big',.30);im=night(im,[(x,y,lp(70,110,ss(t,a,b)))],.24);v,p=view(im,*keys(t,[(a,(140,270,1.25)),(b,(92,276,1.9)),(c['changed'],(86,276,2.1))]));LB(v,t,a+.04,b-.04,'BUT OFTEN','THE GERM',None,GOLD);LB(v,t,b,c['changed']-.05,'ALREADY LIVED','IN HIS THROAT',None,GOLD)
    elif t<c['treat']:                                          # then and now
        a=c['changed'];L=(1,0,1);v=before(t);txt(v,(258,88),'BEFORE',VT(32),MNT,'rm',(8,10,20));txt(v,(258,268),'NOW',VT(32),(255,110,110),'rm',(8,10,20));LB(v,t,a+.04,c['treat']-.05,'THE PATROL','CHANGED',None,RED)
    elif t<c['fix']:                                            # treat it
        a=c['treat'];L=(1,0,1);im=xray(t,ss(t,a,a+.26));q=ss(t,a+.30,a+.55);v,p=view(im,*keys(t,[(a,(150,232,1.14)),(c['fix'],(136,236,1.4))]))
        if q>0:capsule_v(v,int(lp(330,196,q)),318-int(14*math.sin(math.pi*q)),.5-.9*(1-q)+.06*math.sin(t*3))
        LB(v,t,a+.04,c['fix']-.05,'TREAT THE','PNEUMONIA',None,GRN)
    elif t<c['quit']:                                           # hairs start to move again
        a=c['fix'];b=c['quit'];k=ss(t,a+.12,b-.25);z,_=carpet(W,H,300,44,112,t,0.,20,[]);h,_=carpet(W,H,300,44,112,t,.55+.4*k,20+40*(t-a),[]);im=z;w=(X+26*(BT-.5)+10*np.sin(Y/14))<lp(-30,340,k);im[w]=h[w];airflow(im,t);im=night(im,[(lp(0,250,k),226,170)],.40);cv2.line(im,(int(lp(0,250,k)),0),(int(lp(0,250,k)),98),(150,110,60),1);lantern(im,lp(0,250,k),96,1,1.35,10*math.sin(t*5));glow(im,lp(0,250,k),130,46,LAMP,.45);v,p=view(im,*keys(t,[(a,(150,236,1.14)),(b,(150,250,1.42))]));LB(v,t,a+.04,b-.05,'THEN FIX','THE PATROL',None,LAMP);L=(1,k>.45,1);bl=1
    elif t<c['vac']:                                            # cigarette out
        a=c['quit'];q=(t-a)/.50;im=desk();dx,dy=shake(t-a-.42,4);P=ashtray(im,150,256,t,1,cl(q),2.0);im=night(im,[(150,236,170)],.45);smoke(im,P[0],P[1],t,26,190,1-.75*ss(q,.6,1.1),wd=1.6)
        if .55<q<1.1:
            for i in range(9):an=i*.7;d=14+70*(q-.55);cv2.circle(im,(int(P[0]+d*math.cos(an)),int(P[1]+.5*d*math.sin(an))),2,(255,170,70),-1)
        v,p=view(im,*[m+n for m,n in zip(keys(t,[(a,(150,250,1.14)),(c['vac'],(150,250,1.34))]),(dx,dy,0))]);LB(v,t,a+.04,c['vac']-.05,'HELP HIM QUIT','',None,GRN)
    elif t<c['ton']:                                            # vaccines
        a=c['vac'];im=night(desk(),[(150,210,200)],.55);vcard(im,t,t-a,max(0,(t-a-.30)/.30));v,p=view(im,*keys(t,[(a,(150,236,1.12)),(c['ton'],(150,226,1.2))]));LB(v,t,a+.04,c['ton']-.05,'CHECK HIS','VACCINES',None,GRN)
    elif t<c['well']:                                           # his night
        a=c['ton'];of=a+.42;im=bed(t,1);im=night(im,[(100,240,lp(230,112,ss(t,of,of+.08)))],.75 if t<of else .14);R=58*ss(t,of+.10,of+.32);lens(im,LX,LY,R,lp(.27,.74,ss(t,of+.3,c['well'])),t);v,p=view(im,*keys(t,[(a,(150,258,1.12)),(of+.3,(158,260,1.18)),(c['well'],(186,262,1.5))]));LB(v,t,a+.04,c['well']-.05,'TONIGHT THE GERMS','COME BACK',None,RED)
    else:                                                       # and yours: first picture again
        a=c['well'];q=0 if t<LOOP else t-LOOP;im=bedlit(bed(t if t<LOOP else q,0),96,240,118);v,p=view(im,*keys(t,[(a,(130,256,1.24)),(LOOP,(150,262,1.11))]));LB(v,t,a+.04,LOOP-.02,'SLEEP WELL','',None,BLU)
    motes(v,t,10);hud(v,t,L,bl)
    return cuts(v,t,C,['germs',c['chest']-.10,'why','ride','patrol',c['cgh']-.02,c['big']-.04,'second','sweep','deep',SACT,'clean','man','dam','slow','same',c['stays']+.30,'mult','fever','wet','pain','says','often','changed','treat','fix','quit','vac','ton','well'])
_CAPS={}
def capsule_v(v,x,y,a):
    k=round(a,2)
    if k not in _CAPS:
        im=np.zeros((H,W,3),np.uint8);im[:]=(1,2,3);capsule(im,75,75,30,19,k);p=im[:150,:150].copy();q=(p!=(1,2,3)).any(-1);_CAPS[k]=np.dstack([p,q*255]).astype(np.uint8)
        if len(_CAPS)>40:_CAPS.pop(next(iter(_CAPS)))
    s=_CAPS[k];sh=s.copy();sh[...,:3]=(8,10,20);M.spr(v,sh,x+5,y+6);M.spr(v,s,x,y)
if __name__=='__main__':main('nightpatrol',frame,DUR,sys.argv)
