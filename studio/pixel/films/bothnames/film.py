"""Two teams, one relay, one empty box: every test has her name on it."""
import sys;sys.path.insert(0,'/home/claude/px/vid/bothnames');sys.path.insert(1,'/home/claude/px/vid/bothnames/mb')
from props import *
import kit,facep,people as PP
C,DUR=cues('bothnames',dict(every=('and every',0,-.05),who=('who did',0,-.08),relay=('making a',0,-.10),two=('and it has',0,-.04),teams=('two teams',0,-.04),hers=('on hers',0,-.08),egg=('an egg',0,-.08),rel=('released',0,.06),tube=('a tube',0,-.08),womb=('and the womb',0,-.06),his=('on his',0,-.08),made=('sperm have',0,-.06),mk=('be made',0,-.02),pipes=('travel through',0,-.08),swim=('and swim',0,-.08),drop=('drop the',0,-.08),baton=('baton anywhere',0,.10),nob=('and nobody',0,-.06),shes=('shes had',0,-.08),scans=('scans',0,-.08),adv=('and advice',0,-.06),hes=('hes in',0,-.08),fine=('feeling fine',0,-.04),proves=('that proves',0,-.04),many=('many men',0,-.08),nosym=('have no',0,-.05),samp=('a simple',0,-.04),show=('can show',0,-.10),few=('too few',0,-.02),none=('or none',0,-.04),even=('even then',0,-.08),coll=('collect sperm',0,-.05),place=('and place',0,-.08),one=('one inside',0,.0),inside=('inside an',0,-.02),so=('so is',0,-.08),him=('is it him',0,-.08),know=('nobody knows',0,-.08),until=('until you',0,-.05),both=('both after',0,-.05),year=('after one',0,-.08),test=('test them',0,-.08),six=('after six',0,-.08),older=('if shes',0,-.04),soon=('sooner if',0,-.08),known=('known problem',0,-.05),ppl=('two people',0,-.08),call=('call both',0,-.08),names=('names',0,-.03)),tail=1.25)
c=C;LOOP=DUR-.42
RO,ME,WO,RW,AU,NU,MA,OV=[ld(n) for n in('rooms','man','wom','row','aunt','nurse','male','ovu')];GL=ld('gland')
_s=lambda n:pickle.load(open('/home/claude/px/vid/stucktraveller/a/'+n+'.pkl','rb'))
AN=_s('anat');CW=_s('cutw');TU=_s('tun');PS=_s('props')['scan'];FA=pickle.load(open('/home/claude/px/vid/bothnames/wf/a/faceA.pkl','rb'))[0];MB=PP.Man('bust')
R0=np.random.default_rng(11).random((120,4));GOLDY=(255,206,70)
def motes(im,t,n=24,col=(150,180,250)):
    for i in range(n):a,b,e,f=R0[(i*7+3)%120];x=int((a*W+t*10*(1+e))%W);y=int(b*510+5*math.sin(t+f*6));im[y,x:x+1+(i%4==0)]=col
def paste(im,a,m,k=1.):im[m]=a[m] if k==1 else (a[m]*k).astype(np.uint8)
def shad(im,m,dx=5,dy=8,k=.5):s=np.roll(np.roll(m,dy,0),dx,1)&~m;im[s]=(im[s]*k).astype(np.uint8)
def ring(im,x,y,r,col,th=2):
    if r>0:cv2.circle(im,(int(x),int(y)),int(r),OL,th+2);cv2.circle(im,(int(x),int(y)),int(r),col,th)
def dust(im,t):
    for i in range(20):a,b,e,f=R0[(i*5+1)%120];x=int((a*W+t*6*(1+e))%W);y=int((b*380-t*5*(1+f))%380);im[y,x]=(255,240,200)
# ---------------------------------------------------------------- the clinic
def clinic(t,cam='M',sh=0):
    im=RO[cam].copy()
    if sh:im=np.roll(im,sh,1)
    if cam=='W':
        x,y=RO['Wc'][:2];x=int(x+sh);y=int(y);A=t*.4+1.2
        for a,L,w in((A/12+5,9,3),(A,13,2)):cv2.line(im,(x,y),(int(x+math.sin(a)*L),int(y-math.cos(a)*L)),(30,30,54),w)
        cv2.circle(im,(x,y),2,(220,60,70),-1)
    dust(im,t);return im
def shade(im,d,dx=0,dy=0):x,y=d['o'];h,w=d['m'].shape;cx=int(x+w/2+dx+6);yy=int(y+h+dy-7);k=((X-cx)/(w*.52))**2+((Y-yy)/10.)**2<1;k&=BM<.62;im[k]=(im[k]*.55).astype(np.uint8)
def man_(t,k='idle',blink=True):
    if k=='idle':
        if blink and (t*.37)%1>.955:return ME['manM'][4]
        return ME['manM'][(0,1,2,3)[int(t*7)%4]] if (t*.5)%1<.62 else ME['manM'][0]
def desk(im,y0=452):
    k=Y>=y0;v=.52+.10*np.sin(Y*.9+2.2*np.sin(X/26.)+X*.01)+.05*_nz-.004*(Y-y0);im[k]=ramp(np.clip(v,0,.99),hx('1e0c14 3c1a22 5c2c2e 80443a a4604a c48464 e0ac88'),.8)[k];im[(Y>=y0)&(Y<y0+3)]=(238,190,150);im[(Y>=y0-2)&(Y<y0)]=OL
_nz=noise(H,W,2,5)
NP_=12
def pile(im,t,ts,slide=None):
    """the folders land one on another; later the whole tower slides off"""
    q=t-ts;top=470
    for i in range(NP_):
        a=-.05 if i<6 else .02+.105*(i-5);y1=464-i*31;x=150+((i*37)%17)-8;rot=((i*7)%5-2)*.55
        if q<a-.10:continue
        k=cl((q-a+.10)/.10);y=lp(y1-190,y1,k*k);hit=q-a
        if i<6 and q<.12:y=y1-150*(1-cl((q+.10)/.17))**1.
        for j in range(i+1,NP_):
            b=q-(.02+.105*(j-5))
            if j>=6 and 0<=b<.14:y+=2.2*math.sin(b/.14*math.pi)
        if slide is not None and t>slide:
            z=t-slide-.012*(NP_-1-i);z=max(0,z);x-=z*z*(1500+70*i);rot+=z*z*(-20-4*i);y+=z*z*30*i*.5
        if x>-170 and y<560:slab(im,x,y,'SALMA','her',tabx=24+(i*53)%112,rot=rot)
def hook(t,ts=0.,slide=None,who=True):
    im=clinic(t);d=man_(t);shade(im,d);stick(im,d);desk(im);pile(im,t,ts,slide);return im
# ---------------------------------------------------------------- her side
_AC={}
def org(vw):
    if vw not in _AC:
        im=LANE.copy();b=AN[vw+'_b'];im[b['m']]=(b['im'][b['m']]*np.array([.52,.58,.92])).astype(np.uint8);d=AN[vw][0];shad(im,d['m']);paste(im,d['im'],d['m']);_AC[vw]=im
    im=_AC[vw].copy();return im
def ovary(t):
    im=lanes(t);m=OV['bm'];im[m]=(OV['b'][m]*np.array([.52,.56,.80])).astype(np.uint8);r=c['rel'];q=t-r
    if q<0:g=ss(t,c['egg'],r-.05);i=int(round(g*3))+(1 if t>r-.10 else 0)
    else:i=5
    f=OV['f'][min(i,5)];shad(im,f['m']);paste(im,f['im'],f['m']);motes(im,t);fx,fy=OV['fol']
    if q<0:
        put(im,COR[0],COR[1],fx+1.0*math.sin(t*30)*g,fy+3,.26+.16*g,al=.45);ring(im,fx,fy,30+5*math.sin(t*9),PK)
    else:
        k=1-math.exp(-q*4.2);P=bez([(fx,fy),(fx+4,fy-46),(fx+54,fy-34),(fx+70,fy+34)],24);x,y=P[int(min(23,k*24))]
        for j in range(14):
            a=j/14*6.283+.3;L=8+72*(1-math.exp(-q*6))*(.5+R0[j][0]);
            if q<.5:cv2.circle(im,(int(fx+math.cos(a)*L),int(fy-6+math.sin(a)*L*.8)),2 if q<.3 else 1,(200,236,255),-1)
        glow(im,x,y,46,(255,150,205),.8);put(im,COR[0],COR[1],x,y,.46+.12*k,rot=q*120)
    return im
def tunnel(t):
    q=t-c['tube'];im=TU[int(t*17)%20].copy();glow(im,150+8*math.sin(t*2),262,110,(255,220,190),.75);ang=t*70
    put(im,COR[0],COR[1],150+10*math.sin(t*3.3),268+7*math.sin(t*4.1),1.35-.62*cl(q/1.4),rot=ang)
    for i in range(16):a,b,e,f=R0[i];z=(t*.9*(1+a)+b)%1;an=f*6.283;r_=20+230*z*z;x,y=int(150+math.cos(an)*r_),int(262+math.sin(an)*r_*1.3);cv2.circle(im,(x,y),1+int(2*z),(255,206,200),-1)
    return im
CWm=CW['im'][...,3]>0;_CC=cv2.distanceTransform((~CW['cav']).astype(np.uint8),cv2.DIST_L2,3);BODY=CWm&(X<110)
_P=np.concatenate([CW['tube'][::-1],[(78,216),(66,222),(60,236)]]);_L=np.r_[0,np.cumsum(np.hypot(*np.diff(_P,axis=0).T))];_L/=_L[-1];road=lambda u:(float(np.interp(u,_L,_P[:,0])),float(np.interp(u,_L,_P[:,1])))
def womb(t):
    im=lanes(t);q=t-c['womb'];shad(im,CWm);paste(im,CW['im'][...,:3],CWm);motes(im,t);p=ss(t,c['womb']+.15,c['womb']+.95)
    w=(2+9*p+1.4*math.sin(t*7))*np.clip((338-Y)/34.,0,1);k=BODY&(_CC>0)&(_CC<w);v=.72-.05*_CC+.10*np.sin(X*1.7+Y*.6)+.07*np.sin(Y*1.9-X*.4);im[k]=ramp(np.clip(v,0,.99),hx('a02a58 d84c7c f47ca0 ffaec4 ffdce4 fff6f4'),.8)[k];e=BODY&(np.abs(_CC-w)<.7);im[e]=(110,20,60)
    glow(im,60,214,60+8*math.sin(t*6),(255,170,200),.45*p);x,y=road(cl(q/1.25));put(im,COR[0],COR[1],x,y,.33,rot=t*140);glow(im,x,y,20,(255,220,150),.4);return im
# ---------------------------------------------------------------- his side
_MB=LANE.copy();_MB[MA['bm']]=(MA['b'][MA['bm']]*np.array([.50,.58,.92])).astype(np.uint8);shad(_MB,MA['m']);paste(_MB,MA['im'],MA['m'])
def pipes(t,u=None,ringon=False):
    im=_MB.copy();motes(im,t)
    if u is not None:
        for P in(MA['pL'],MA['pR']):
            n=int(cl(u)*(len(P)-1))
            if n>1:
                q=[np.round(P[:n+1]).astype(np.int32)];cv2.polylines(im,q,False,(20,110,90),6);cv2.polylines(im,q,False,(150,255,220),4);cv2.polylines(im,q,False,(240,255,250),1)
            for j in range(5):
                m=n-j*9
                if m>2:d=P[m]-P[m-2];sperm(im,*P[m],math.atan2(d[1],d[0]),3.4-.25*j,t*24+j,1)
            glow(im,*P[n],30,TL,.75)
    if ringon:
        for x,y in((MA['pL'][30],MA['pR'][30]) if 0 else ((118,375),(188,375))):ring(im,x,y,30+3*math.sin(t*9),TL)
    return im
def gland(t,needle=0.):
    im=lanes(t);shad(im,GL[1]);paste(im,GL[0],GL[1]);motes(im,t);return im
def tubule(t):
    im=TUB.copy();q=t-c['made']-.34
    for i in range(26):
        a=i/26*6.283+.12*math.sin(t*1.7+i);o=(t*.55+R0[i][0])%1;d=54-46*o*o if i%2 else 50-6*math.sin(t*3+i);x,y=150+math.cos(a)*d,236+math.sin(a)*d*.98
        sperm(im,x,y,a+math.pi*(0 if i%2==0 else 1)+(.0 if i%2 else 0)+.25*math.sin(t*5+i),3.6 if i%2 else 3.2,t*20+i*1.3,1)
    glow(im,150,236,40,TL,.35);return im
def swim(t):
    im=lanes(t*4.);q=t-c['swim'];glow(im,214,60,150,(255,216,130),.55)
    N=30
    for i in sorted(range(N),key=lambda i:R0[i+40][2]):
        a,b,z,f=R0[i+40];s=4+8*z;v=70+90*z;D=-1.05+.16*math.sin(t*1.6+f*6);s0=(b*640+t*v*2.0)%760-120;x=40+a*230-60+s0*.36;y=560-s0*.86;sperm(im,x,y,D,s,t*(20+6*f)+f*6,1 if i%3 else 0,.72+.28*z)
    return im
# ---------------------------------------------------------------- the dropped baton
def dropped(t):
    td=c['baton'];q=t-td;n=t-c['nob'];off=int(8-cl((n-.12)/.62)*8) if n>0 else 8;lamp=1-ss(t,c['nob']+.1,c['nob']+.7);im=stadium(t,14.+min(0,(t-td))*7,1-.72*(1-lamp),lamp);arch(im,t,1.12,off,HY+14)
    if q<0:x=lp(212,166,ss(t,c['drop'],td));y=lp(150,350,cl((t-c['drop'])/(td-c['drop']))**2);a=-60+560*(t-c['drop']);L=100
    else:b=abs(math.cos(min(q,1.1)*8.2))*math.exp(-q*4.2) if q<1.1 else 0;b=abs(math.sin(q*8.5))*math.exp(-q*3.6);y=350-90*b;a=-60+560*(td-c['drop'])+150*(1-math.exp(-q*3));x=166-54*(1-math.exp(-q*2.4));L=100
    sh=1-cl((350-y)/200);k=((X-x-6)/(56*(.5+.5*sh)))**2+((Y-374)/(12*(.5+.5*sh)))**2<1;im[k]=(im[k]*(.72-.32*sh)).astype(np.uint8);baton(im,x,y,L,14,a,TEAP,lamp*.9+.05,.25)
    if 0<=q<.25:
        for i in range(10):an=math.pi+i/9*math.pi;r1=20+260*q;cv2.line(im,(int(x+math.cos(an)*r1),int(364+math.sin(an)*r1*.45)),(int(x+math.cos(an)*(r1+16)),int(364+math.sin(an)*(r1+16)*.45)),(255,255,255),2)
    return im
def race(t):
    q=t-c['relay'];run=max(0,t-c['relay']-.35);z=run*run*3.2 if run<1.2 else 4.6+7.7*(run-1.2);im=stadium(t,z,1.,1.,ss(t,c['two'],c['teams']+.12),ss(t,c['two']+.1,c['teams']+.22));arch(im,t,.50+.055*z**.6,8,HY+4)
    k=.5+.5*math.sin(t*16);jy=6*abs(math.sin(t*9))
    for s,p,sd in((-1,MAGP,0.),(1,TEAP,1.6)):
        y=lp(520,322,ss(q,0,.28))-10*ss(t,c['two'],c['two']+.3)-5*abs(math.sin(t*10+sd));x=150+s*(60-2*z*.5);k_=((X-x-4)/26.)**2+((Y-392)/9.)**2<1;im[k_]=(im[k_]*.55).astype(np.uint8);baton(im,x,y,104,15,-90-s*13+4*math.sin(t*10+sd),p,1.,.32)
    if run>.3:
        for i in range(12):a,b,e,f=R0[(i*3)%120];u=(t*2.2*(1+a)+b)%1;an=(f-.5)*2.6;x0=150+math.sin(an)*(30+300*u);y0=HY+20+300*u*u;cv2.line(im,(int(x0),int(y0)),(int(x0+math.sin(an)*26*u),int(y0+30*u)),(190,210,255),1)
    return im
# ---------------------------------------------------------------- she has been checked
def btubes(t):
    im=clinic(t);im=(im*.45).astype(np.uint8);desk(im,364);q=t-c['shes']
    cv2.rectangle(im,(24,286),(276,376),OL,-1);k=(X>=27)&(X<274)&(Y>=289)&(Y<374);im[k]=ramp(np.clip(.7-.004*(Y-289)-.001*X+.04*_nz,0,.99),hx('3a4470 6472a4 98a6cc c8d2e8 f2f6fc'),.8)[k];im[(Y>=304)&(Y<307)&(X>27)&(X<274)]=(60,70,110)
    for i in range(3):
        a=.02+i*.17;y=lp(-140,212,ss(q,a-.10,a+.06))+3*math.sin(max(0,q-a)*40)*math.exp(-max(0,q-a)*12);x=72+i*78;w=19
        k=(np.abs(X-x)<w+2)&(Y>y-92)&(Y<y+92);im[k]=OL;k=(np.abs(X-x)<w)&(Y>y-58)&(Y<y+90);u=(X-x)/w;v=.72-.30*u-.5*u*u+.55*np.exp(-((u+.55)/.12)**2);im[k]=ramp(np.clip(v,0,.99),hx('6a8ab8 9cbcdc c8e0f0 eef8ff ffffff'),.8)[k]
        lv=y+90-118*ss(q,a+.02,a+.40);k2=k&(Y>lv);im[k2]=ramp(np.clip(v*.86,0,.99),hx('3a0410 6c0a1c a01828 cc3038 ee6a60 ffb0a0'),.8)[k2]
        k=(np.abs(X-x)<w+1)&(Y>y-90)&(Y<y-52);im[k]=ramp(np.clip(v,0,.99),hx('4a1048 7e2068 b43c8c dc6cb0 f8b0d6 ffe6f4'),.8)[k];k=(np.abs(X-x)<w-1)&(Y>y-20)&(Y<y+34);im[k]=CRM;
        for j in range(4):im[int(max(0,y-8+j*10)):int(max(0,y-5+j*10)),int(x-12):int(x+12-(j%2)*7)]=(120,60,110)
    # rack front edge over the tube ends
    k=(X>=27)&(X<274)&(Y>=312)&(Y<374);im[k]=ramp(np.clip(.62-.005*(Y-312)+.04*_nz,0,.99),hx('2a3460 505e94 8492bc b8c4de e8eef8'),.8)[k];im[(Y>=310)&(Y<312)&(X>24)&(X<277)]=OL;txt(im,(150,343),'SALMA',VT(48),(240,120,180),'mm',OL);return im
def scan(t):
    im=np.zeros((H,W,3),np.uint8);im[:]=(12,16,34);s=PS[int(t*9)%6];q=cv2.resize(s[60:420],(280,336),interpolation=0);im[88:424,10:290]=q;a=-.8+1.6*((t*1.1)%1);d=np.arctan2(X-150,Y-96);k=(d>a-.10)&(d<a)&(im.sum(-1)>90);im[k]=np.clip(im[k].astype(int)+[60,20,50],0,255);cv2.rectangle(im,(6,84),(294,428),(90,104,150),3);cv2.rectangle(im,(3,81),(297,431),OL,2);return im
def bubble(im,x,y,w,h,q,sd,j):
    k=ss(q,0,.12);w,h=int(w*k),int(h*k)
    if w<8:return
    I,d=ID_(im);tx=x-sd*w//4;P=[(tx-6,y+h//2-2),(tx+7,y+h//2-2),(tx-sd*12,y+h//2+15)];d.polygon([(a,b+2) for a,b in P],fill=OL);d.rounded_rectangle((x-w//2-2,y-h//2-2,x+w//2+2,y+h//2+2),10,fill=OL);d.rounded_rectangle((x-w//2,y-h//2,x+w//2,y+h//2),9,fill=CRM);d.polygon(P,fill=CRM);im[:]=np.array(I)
    if k>.9:
        n=int(q*16)
        for i in range(3):
            L=(w-22,w-34,w-26)[(i+j)%3];L=int(L*cl((n-i*2)/4));cv2.line(im,(x-w//2+11,y-10+i*10),(x-w//2+11+L,y-10+i*10),((214,70,130),(80,110,200),(40,150,120))[j],3)
def aunts(t):
    im=clinic(t);q=t-c['adv'];d=WO['M'][2 if (t*1.7)%1>.88 else int(t*3)%2];shade(im,d,0,0);stick(im,d)
    for i,(dx,t0) in enumerate(((-88,.02),(None,0),(86,.16))):
        if dx is None:continue
        g=AU[i][int(t*9+i*2)%4];x=dx+(-1 if dx<0 else 1)*140*(1-ss(q,t0,t0+.18));shade(im,g,x);stick(im,g,x,2*math.sin(t*9+i))
    for j,(x,y,t0,sd) in enumerate(((88,104,.22,1),(214,106,.40,-1),(150,58,.60,1))):
        if q>t0:bubble(im,x,y+int(2*math.sin(t*5+j)),88,42,q-t0,sd,j)
    return im
# ---------------------------------------------------------------- him
def row(t):
    im=stadium(t,3.+t*.15,1.,1.,0,0);q=t-c['many'];P=[(34,392,.86),(92,404,.92),(208,404,.92),(268,392,.86),(150,424,1.06)]
    for j,(x,y,s) in enumerate(P):
        i=(0,3,4,5,1)[j];d=RW[i][(0,1,2,1)[int(t*2.6+j)%4]];h,w=d['m'].shape;yy=lp(y+200,y,ss(q,.03*j-.05,.03*j+.12));k=((X-x)/(38*s))**2+((Y-yy)/(9*s))**2<1;im[k]=(255,190,60) if int(t*4)%2 or 1 else im[k];k=((X-x)/(33*s))**2+((Y-yy)/(6.5*s))**2<1;im[k]=(150,90,20);put(im,d['im'],d['m'],x,yy-h*s/2+4*s,s)
    return im
def twochips(v,t,t0):
    for j,(a,b,col,dt) in enumerate((('SPERM','PROBLEM',(255,190,60),.0),('SYMPTOMS','NONE',(90,236,170),max(0,c['nosym']-t0)))):
        q=ss(t,t0+dt,t0+dt+.14);x=int(lp(-260,14,q));y=28+j*36
        if q<=0:continue
        x1=x+242;xa=max(0,x)
        if x1<4:continue
        v[y-2:y+32,max(0,x-2):x1+2]=OL;v[y:y+30,xa:x1]=(22,26,52);v[y:y+30,xa:max(xa,x+4)]=col
        if q>.98:txt(v,(x+12,y+15),a,VT(32),(200,208,240),'lm');txt(v,(x1-9,y+15),b,VT(32),col,'rm')
def pot(t):
    im=(clinic(t)*.6).astype(np.uint8);desk(im,392);q=t-c['samp'];y=lp(60,392,cl(q/.16)**2);y+=-10*abs(math.sin(max(0,q-.16)*22))*math.exp(-max(0,q-.16)*12);x=150
    k=((X-x-8)/78)**2+((Y-400)/12)**2<1;im[k]=(im[k]*.55).astype(np.uint8);hw=58-.05*(y-Y)*.6
    k=(np.abs(X-x)<hw+3)&(Y>y-128)&(Y<y+3);im[k]=OL;u=(X-x)/hw;v=.66-.24*u-.35*u*u+.5*np.exp(-((u+.66)/.08)**2)+.02*_nz;k=(np.abs(X-x)<hw)&(Y>y-126)&(Y<y);im[k]=ramp(np.clip(v,0,.99),hx('7a94bc a4bcd8 cce0ee ecf6fc ffffff'),.8)[k];k2=k&(Y>y-34);im[k2]=ramp(np.clip(v-.08,0,.99),hx('8a94a4 b0b8c0 d2d6d6 ececE6 ffffff'),.8)[k2]
    k=(np.abs(X-x)<67)&(Y>y-158)&(Y<y-122);im[k]=OL;k=(np.abs(X-x)<65)&(Y>y-156)&(Y<y-124);u=(X-x)/65;im[k]=ramp(np.clip(.70-.28*u-.3*u*u+.14*(np.sin(X*1.1)>0),0,.99),hx('04342a 0c5a48 1c866a 38ae8c 66d0ae a4ead0 e4fff4'),.8)[k]
    y0=int(y-98);cv2.rectangle(im,(104,y0),(196,y0+54),OL,-1);cv2.rectangle(im,(106,y0+2),(194,y0+52),CRM,-1);cv2.rectangle(im,(106,y0+2),(194,y0+10),(38,174,140),-1);txt(im,(150,y0+31),'OMAR',VT(48),(30,60,60),'mm');return im
def scope(t):
    """what the microscope shows: many, too few, none"""
    im=np.zeros((H,W,3),np.uint8);r=np.hypot(X-150,Y-250);v=.80-.0016*r+.03*_nz+.05*noise_;f=ramp(np.clip(v,0,.99),hx('1a3a6a 2c5c98 4a86c4 7ab0e0 aed4f2 d8eefc'),.9);k=r<114;im[:]=(8,10,24);im[k]=f[k]
    kf=1-ss(t,c['few']-.05,c['few']+.18);kn=1-ss(t,c['none']-.02,c['none']+.16)
    for i in range(34):
        a,b,e,g=R0[(i*3+7)%120];al=kf if i>=3 else kn
        if al<.02:continue
        if i<3:sperm(im,150+(-46,52,8)[i]+14*math.sin(t*1.1+i*2),250+(-38,-6,54)[i]+12*math.cos(t*1.3+i),(.6,3.6,-.9)[i]+.3*math.sin(t*2+i),5.2,t*22+i*2,0,.40);continue
        s0=t*(16+22*e);an=a*6.283+.5*math.sin(t*1.3+g*6);x=150+((b*2-1)*104+math.cos(a*6.283)*s0+113)%226-113;y=250+((g*2-1)*104+math.sin(a*6.283)*s0+113)%226-113
        if math.hypot(x-150,y-250)<106 and R0[i][1]<=al+.0001 or (al>.98 and math.hypot(x-150,y-250)<106):sperm(im,x,y,a*6.283+.2*math.sin(t*3+i),4.6,t*22+i*2,0,.40)
    for i in range(9):a,b,e,g=R0[i+60];x,y=150+(a-.5)*170,250+(b-.5)*170;cv2.circle(im,(int(x),int(y)),2,(120,160,200),1)
    k=(r>=114);k2=k&(r<130);im[k]=(im[k]*0+np.array([10,12,28])).astype(np.uint8);im[k2]=ramp(np.clip(.5-.3*((X-150)+(Y-250))/200,0,.99),hx('1a1e38 343c64 5c6894 949ec4 d0d8ee'),.8)[k2];im[np.abs(r-114)<1.2]=OL;im[(np.abs(X-150)<114)&(np.abs(Y-250)<.6)&(np.abs(X-150)>94)]=(20,40,80);return im
noise_=noise(H,W,30,4)
def count(v,t):
    n=1-.86*ss(t,c['few']-.02,c['few']+.20)-.14*ss(t,c['none'],c['none']+.16);col=(90,236,170) if n>.5 else (255,190,60) if n>.02 else (255,84,96);x,y,w,h=14,28,242,46;v[y-2:y+h+2,x-2:x+w+2]=OL;v[y:y+h,x:x+w]=(22,26,52);v[y:y+2,x:x+w]=col;txt(v,(x+9,y+8),'SPERM COUNT',SK,(180,190,230))
    for i in range(14):on=i<n*14-.01;v[y+22:y+38,x+9+i*11:x+18+i*11]=col if on else (40,46,76)
    s='MANY' if n>.7 else 'FEW' if n>.05 else 'NONE';txt(v,(x+w-8,y+29),s,VT(32),col,'rm')
def glass(im,x0,y0,x1,y1,w0,w1,fill=None,hold=False):
    """a drawn glass tube from its wide end (x0) to its tip (x1)"""
    d=np.array([x1-x0,y1-y0],float);L=np.hypot(*d);u=d/L;n=np.array([-u[1],u[0]]);s=(X-x0)*u[0]+(Y-y0)*u[1];w=(X-x0)*n[0]+(Y-y0)*n[1];hw=np.where(s<L*.45,w0,lp(w0,w1,np.clip((s-L*.45)/(L*.55),0,1)**.8));k=(s>0)&(s<L);q=np.abs(w)/hw
    o=k&(q<1+1.5/hw);im[o]=(24,34,84);g=k&(q<1);v=.62-.30*q+.4*np.exp(-((w/hw+.5)/.16)**2);c_=ramp(np.clip(v,0,.99),hx('5a86c8 8cb6e6 bcdcf8 e6f6ff ffffff'),.8);kk=g&(BM<.62);im[kk]=c_[kk];im[g&(q>.78)]=(226,244,255)
    return u
def collect(t):
    im=gland(t);q=t-c['even'];k=ss(t,c['even']+.25,c['coll']-.02);tip=(lp(310,176,k),lp(150,236,k));u=(-.90,.44);st=(tip[0]-u[0]*230,tip[1]-u[1]*230);glass(im,*st,*tip,11,2.6);
    if t>c['coll']:
        for i in range(9):
            p=(t*.85+i/9)%1;x=lp(tip[0]-26,tip[0],cl(p*4)) if p<.25 else lp(tip[0],st[0],(p-.25)/.75*.9);y=lp(tip[1]+20,tip[1],cl(p*4)) if p<.25 else lp(tip[1],st[1],(p-.25)/.75*.9);sperm(im,x,y,math.atan2(-u[1],-u[0]),3.2,t*24+i*2,1)
        ring(im,tip[0]-4,tip[1]+3,20+5*math.sin(t*9),TL)
    return im
def icsi(t):
    q=t-c['place'];im=ramp(np.clip(.60-.0012*np.hypot(X-150,Y-240)+.05*noise_+.03*_nz,0,.99),hx('16306a 24508e 3c78b8 64a2d8 98c8ee c8e6fa'),.9);x0,y0=138,246;done=t>c['inside']+.40
    if done:glow(im,x0,y0,190,(255,226,130),.85*ss(t,c['inside']+.40,c['inside']+.6))
    glass(im,-40,y0+4,54,y0,30,20);put(im,EGG[0],EGG[1],x0,y0,1.02+.012*math.sin(t*5),rot=-12)
    a=ss(t,c['place']+.05,c['one']);b=ss(t,c['one'],c['inside']+.02);o=ss(t,c['inside']+.34,c['inside']+.6);tx=lp(lp(330,226,a),146,b);tx=lp(tx,330,o)
    if 0<b<1 and tx>160:
        g=np.exp(-((Y-y0)/22.)**2)*np.clip((X-150)/80,0,1);k=(np.hypot(X-x0,Y-y0)<87)&(np.hypot(X-x0,Y-y0)>87-26*b*(1-b)*g*3)&(X>x0);im[k]=(120,166,214)
    glass(im,tx+230,y0-34,tx,y0,12,3.4);rl=ss(t,c['inside']+.02,c['inside']+.30);dx,dy=.989,-.146
    sx=lp(tx+34,128,rl) if rl<1 else 128;sy=y0-(sx-tx)*.146 if sx>tx else y0
    if rl<=0:sx,sy=tx+34*1.,y0-34*.148
    sperm(im,sx,sy,math.pi-.1*(1-rl),6.2,t*18*(1-.7*rl),1)
    if done:
        for i in range(12):an=i/12*6.283+t*.5;r1=96+10*math.sin(t*6+i);cv2.line(im,(int(x0+math.cos(an)*r1),int(y0+math.sin(an)*r1)),(int(x0+math.cos(an)*(r1+14)),int(y0+math.sin(an)*(r1+14))),(255,244,170),3)
    return im
# ---------------------------------------------------------------- her, him, both
_FC={}
def faces(t,la,lb,worry=.5):
    """split portrait, la / lb: light on each of them"""
    im=np.zeros((H,W,3),np.uint8);bl=(t*.41)%1>.95
    k1=('w',bl)
    if k1 not in _FC:a=facep.paint(FA['im'],FA['P'],FA['face'],.1 if bl else .92,.45,(0,0));z=np.zeros((H,W,3),np.uint8);z[:]=ramp(np.clip(.55-.0010*Y+.05*noise_,0,.99),MAGP,.9);put(z,a,FA['m'],80,292,.80);_FC[k1]=z
    k2=('m',bl)
    if k2 not in _FC:z=ramp(np.clip(.55-.0010*Y+.05*noise_,0,.99),TEAP,.9).astype(np.uint8);put(z,MB.face(open=(.06,.06) if bl else (.95,.95),brow=.35),MB.m,226,300,.86);_FC[k2]=z
    e=X<150+.10*(260-Y);im=np.where(e[...,None],_FC[k1],_FC[k2]).astype(np.uint8)
    for s,l in((e,la),(~e,lb)):
        if l<1:k=s;im[k]=(im[k]*np.array([.20+.80*l,.20+.80*l,.34+.66*l])).astype(np.uint8)
    dd=np.abs(X-150-.10*(260-Y));im[dd<4]=OL;im[dd<2]=(255,255,255);return im
WALL=None
def wall():
    global WALL
    if WALL is None:WALL=ramp(np.clip(.60+.07*noise(H,W,14,3)+.035*_nz-.0007*Y,0,.99),hx('5a340a 805010 a66e1a c48c2c daa742 eabd5e f4cf80 fae0a6'),.9).astype(np.uint8);WALL[Y>=430]=(214,204,186);WALL[Y>=446]=ramp(np.clip(.55+.05*_nz,0,.99),COB,.9)[Y>=446];WALL[np.abs(Y-430)<1]=OL
    return WALL.copy()
def calx(im,x,y,*a):
    if abs(x-150)<8:return calendar(im,x,y,*a)
    b=im.copy();calendar(b,150,y,*a);m=(b!=im).any(-1);d=int(round(x-150));k=np.zeros((H,W),bool);q=np.zeros_like(im)
    if d>=W or d<=-W:return
    if d>0:k[:,d:]=m[:,:-d];q[:,d:]=b[:,:-d]
    else:k[:,:d]=m[:,-d:];q[:,:d]=b[:,-d:]
    im[k]=q[k]
def cal(t):
    im=wall();dust(im,t)
    if t<c['six']:
        q=cl((t-c['year']-.08)/.42);n=1+min(11,int(q*11.99));fl=min(1,((q*12)%1)*2.2) if q<1 else 0;gone=ss(t,c['test'],c['test']+.18);x=150-250*gone
        if gone<1:calx(im,x,222+4*math.sin(t*3),str(n),'MONTHS' if n>1 else 'MONTH',fl if q<1 else 0)
        if t>c['test']-.02:
            a=ss(t,c['test'],c['test']+.20);b=ss(t,c['test']+.10,c['test']+.30);tk=cl((t-c['test']-.42)/.16)
            folder(im,lp(-90,96,a),lp(230,212,a),'SALMA','her',1.0,-7*(1-.4*a)+1.2*math.sin(t*4),tick=tk);folder(im,lp(390,206,b),lp(250,238,b),'OMAR','his',1.0,8*(1-.4*b)-1.2*math.sin(t*4),tick=cl(tk*1.0-.0))
    else:
        s=ss(t,c['soon'],c['soon']+.18);q=cl((t-c['six']-.06)/.34);n=12-min(6,int(q*6.99));o_=ss(t,c['older'],c['older']+.25);x=lp(lp(400,150,ss(t,c['six']-.02,c['six']+.12)),104,o_*(1-s));hit=t-c['known']
        calx(im,x,222-70*0+4*math.sin(t*3),str(n) if s<1 else '6','MONTHS',min(1,((q*7)%1)*2.2) if 0<q<1 else 0,(96,72,190))
        if o_>0 and s<1:d=WO['M'][2 if (t*.6)%1>.94 else int(t*3)%2];stick(im,d,lp(260,74,o_)+230*s,58)
        if s>0:
            im=(im*(1-.45*s)).astype(np.uint8);y=lp(-120,226,ss(t,c['soon']+.02,c['soon']+.20));folder(im,98,y-24,'SALMA','her',1.08,-6);folder(im,200,y,'OMAR','his',1.08,5)
            if hit>-.08:k=cl((hit+.08)/.10);S_=np.zeros((60,226,3),np.uint8);S_[:]=OL;S_[3:57,3:223]=(222,44,64);S_[6:54,6:220]=(250,236,226);S_[9:51,9:217]=(222,44,64);txt(S_,(113,30),'KNOWN PROBLEM',VT(32),(255,250,240),'mm');put(im,S_,np.ones((60,226),bool),150,272,2.2-1.2*k,-7)
    return im
def couple(t,up=False,tk=False):
    sh=49;im=clinic(t,'W',sh);i=int(t*2.4)%2;a=WO['W'][i];b=ME['manW'][(0,1,2,3)[int(t*7)%4] if (t*.5)%1<.6 else 0]
    shade(im,a,sh-98);stick(im,a,sh-98);shade(im,b,sh);stick(im,b,sh);return im
def pair(t,k):
    """both, close, looking up"""
    im=clinic(t,'M',73);w=WO['M'][int(t*3)%2] if k<.15 else WO['U'][min(2,int(k*2.99))];m=ME['manM'][0] if k<.15 else ME['manU'][min(2,int(k*2.99))]
    shade(im,w,-66);stick(im,w,-66);shade(im,m,64);stick(im,m,64);return im
def nurse(t):
    im=clinic(t);q=t-c['call'];i=min(3,int(ss(q,.0,.25)*3.99));
    if q>.27:i=3+int(t*9)%3
    d=NU[i];dx=40*(1-ss(q,0,.15))+4;shade(im,d,dx);stick(im,d,dx);
    for (tx,ty),n in zip(d['tabs'],('SALMA','OMAR')):pass
    return im
def callout(v,x,y,s,col,q):
    k=ss(q,0,.12);w=int(100*k);h=int(40*k)
    if w<6:return
    v[y-h//2-3:y+h//2+3,x-w//2-3:x+w//2+3]=OL;v[y-h//2:y+h//2,x-w//2:x+w//2]=CRM;v[y+h//2-4:y+h//2,x-w//2:x+w//2]=col
    if k>.95:txt(v,(x,y-1),s,VT(48),col if 0 else (40,20,50),'mm')
# ----------------------------------------------------------------
CUTL=['relay','hers','egg','tube','womb','his','made','pipes','swim','drop','shes','scans','adv','hes','many','samp','show','even','place','so','year','six','ppl','call']
MKC=c['made']+.42;BACK=c['names']+.36
def frame(t):
    sx=sy=0;P=None
    if t<c['relay'] or t>=LOOP:
        T0=LOOP if t>=LOOP else 0.;q=t-T0;im=hook(t,T0,c['who']+.14 if t<LOOP else None);sx,sy=shake(q-.06,8) if q<1.0 else (0,0)
        for j in range(6,NP_):
            a=q-(.02+.105*(j-5))
            if 0<a<.10:sy+=2.5*math.sin(a*60)
        s=ss(t,c['who']+.1,c['who']+.75) if t<LOOP else 0;v,P=view(im,150+sx,lp(256,222,s)+sy,lp(1.12,1.42,s)+.03*cl(q/3))
        if t<LOOP:
            LB(v,t,.10,c['every']+.10,'A YEAR OF TRYING','',None,PK,30);LB(v,t,c['every']+.12,c['who']-.02,'EVERY TEST HAS','HER NAME ON IT',None,PK,30);LB(v,t,c['who'],c['relay']-.05,'WHO DID THEY','FORGET?',None,TL,362)
    elif t<c['hers']:
        im=race(t);v,P=view(im,150,lp(280,262,ss(t,c['relay'],c['hers'])),lp(1.12,1.2,ss(t,c['relay'],c['hers'])));LB(v,t,c['relay']+.10,c['two']-.02,'MAKING A BABY','IS A RELAY RACE',None,GOLD,374);LB(v,t,c['two'],c['hers']-.04,'IT HAS','TWO TEAMS',None,GOLD,374)
        if t>c['two']+.2:
            for x,s,cc in((52,'HERS',PK),(222,'HIS',TL)):txt(v,(x,214),s,VT(48),cc,'mm',OL)
    elif t<c['egg']:
        im=org('med');motes(im,t);q=t-c['hers'];glow(im,150+75,262,40,PK,.5);v,P=view(im,lp(150,190,ss(q,0,.8)),250,lp(1.12,1.5,ss(q,.1,.8)));LB(v,t,c['hers']+.08,c['egg']-.03,'HER TEAM','',None,PK)
    elif t<c['tube']:
        im=ovary(t);q=t-c['egg'];v,P=view(im,lp(132,160,ss(t,c['rel'],c['tube'])),lp(258,268,q),lp(1.7,1.55,ss(t,c['rel'],c['tube'])));LB(v,t,c['egg']+.08,c['tube']-.04,'AN EGG HAS','TO BE RELEASED',None,PK)
    elif t<c['womb']:
        im=tunnel(t);v,P=view(im,150,262,1.15+.12*(t-c['tube']));LB(v,t,c['tube']+.06,c['womb']-.04,'A TUBE HAS','TO BE OPEN',None,PK)
    elif t<c['his']:
        im=womb(t);k=ss(t,c['womb']+.2,c['womb']+1.1);v,P=view(im,lp(170,110,k),lp(262,262,k),lp(1.2,1.7,k));LB(v,t,c['womb']+.08,c['his']-.04,'THE WOMB HAS','TO BE READY',None,PK)
    elif t<c['made']:
        im=pipes(t,None,True);q=t-c['his'];v,P=view(im,150,lp(260,355,ss(q,.1,.7)),lp(1.12,1.45,ss(q,.1,.7)));LB(v,t,c['his']+.08,c['made']-.03,'HIS TEAM','',None,TL,366)
    elif t<MKC:
        im=gland(t);q=t-c['made'];glow(im,150,300,60,TL,.35);v,P=view(im,150,lp(270,292,ss(q,0,.42)),lp(1.25,2.6,ss(q,.02,.44)));LB(v,t,c['made']+.06,c['pipes']-.04,'SPERM HAVE','TO BE MADE',None,TL)
    elif t<c['pipes']:
        im=tubule(t);q=t-MKC;v,P=view(im,150,240,lp(1.25,1.75,ss(q,0,1.1)));LB(v,t,c['made']+.06,c['pipes']-.04,'SPERM HAVE','TO BE MADE',None,TL)
    elif t<c['swim']:
        q=(t-c['pipes'])/(c['swim']-c['pipes']);im=pipes(t,ss(q,.02,.98)*.98+.01);v,P=view(im,150,lp(300,208,ss(q,.1,.8)),lp(1.35,1.18,ss(q,.1,.8)));LB(v,t,c['pipes']+.08,c['swim']-.04,'TWO LONG','THIN PIPES',None,TL)
    elif t<c['drop']:
        im=swim(t);v,P=view(im,150,255,1.14);LB(v,t,c['swim']+.06,c['drop']-.03,'THEN SWIM','THE REST',None,TL)
    elif t<c['shes']:
        im=dropped(t);sx,sy=shake(t-c['baton'],7);v,P=view(im,150+sx,275+sy,1.13+.05*ss(t,c['drop'],c['shes']));LB(v,t,c['drop']+.05,c['nob']-.03,'DROP THE BATON','ANYWHERE',None,RED,366);LB(v,t,c['nob'],c['shes']-.05,'NOBODY FINISHES','',None,RED,366)
    elif t<c['hes']:
        if t<c['scans']:im=btubes(t);v,P=view(im,150,262,1.13);LB(v,t,c['shes']+.08,c['scans']-.03,'BLOOD TESTS','',None,PK)
        elif t<c['adv']:im=scan(t);v,P=view(im,150,262,1.12);LB(v,t,c['scans']+.05,c['adv']-.03,'SCANS','',None,PK)
        else:im=aunts(t);v,P=view(im,150,226,1.12+.05*(t-c['adv']));LB(v,t,c['adv']+.08,c['hes']-.05,'ADVICE FROM','EVERY AUNT',None,PK)
        if t<c['adv'] :board(v,t,c['shes'],(t>c['shes']+.45)+(t>c['scans']+.25),0)
    elif t<c['many']:
        im=clinic(t);d=ME['manT'][0 if (t*.6)%1<.55 else 1] if t<c['fine'] else man_(t);shade(im,d);stick(im,d);q=t-c['hes'];pr=t-c['proves'];v,P=view(im,lp(170,152,ss(q,0,.8)),lp(226,212,ss(q,0,.8)),lp(1.12,1.32,ss(q,0,1.2)));board(v,t,c['hes']-.3,3,0,blink=True)
        LB(v,t,c['hes']+.08,c['fine']-.03,"HE'S IN THE",'WAITING ROOM',None,TL)
        if t>c['fine']:
            b=card(v,t-c['fine'],'"I FEEL FINE"','',262) if 0 else card(v,t-c['fine'],'HE FEELS FINE',"SO HE'S FINE",262)
            if pr>0:cross(v,pr-.05,*b)
        LB(v,t,c['proves']+.05,c['many']-.04,'THAT PROVES','NOTHING',None,RED)
    elif t<c['samp']:
        im=row(t);v,P=view(im,150,268,1.12+.05*(t-c['many'])/2);twochips(v,t,c['many']+.05);LB(v,t,c['many']+.12,c['samp']-.04,'MANY MEN HAVE','NO SYMPTOMS',None,GOLD,374)
    elif t<c['even']:
        if t<c['show']:im=pot(t);sx,sy=shake(t-c['samp']-.16,5);v,P=view(im,150+sx,280+sy,1.15);LB(v,t,c['samp']+.06,c['few']-.12,'A SIMPLE SAMPLE','CAN SHOW',None,TL,30)
        else:
            im=scope(t);v,P=view(im,150,262,1.12)
            count(v,t);LB(v,t,c['few'],c['none']-.02,'TOO FEW','',None,GOLD);LB(v,t,c['none'],c['even']-.05,'OR NONE','',None,RED)
    elif t<c['place']:
        im=collect(t);q=t-c['even'];v,P=view(im,lp(150,172,ss(q,.1,1.2)),lp(270,262,ss(q,.1,1.2)),lp(1.15,1.7,ss(q,.1,1.4)));LB(v,t,c['even']+.08,c['coll']-.05,'A SPECIALIST','CAN OFTEN',None,TL,30);LB(v,t,c['coll'],c['place']-.04,'COLLECT SPERM','DIRECTLY',None,TL,30)
    elif t<c['so']:
        im=icsi(t);v,P=view(im,150,250,lp(1.15,1.32,ss(t,c['place'],c['inside'])));LB(v,t,c['place']+.07,c['so']-.05,'PLACE ONE','INSIDE AN EGG',None,GOLD)
    elif t<c['year']:
        L=ss(t,c['until']+.05,c['until']+.35);K=1-ss(t,c['know'],c['know']+.2);la=max(L,K*(1 if t<c['him'] else .25));lb=max(L,K*(1 if t>c['him'] else .25));im=faces(t,la,lb);v,P=view(im,150,262,1.12+.05*(t-c['so'])/3)
        if t<c['know']+.1:
            if t<c['him']:b=card(v,t-c['so']-.02,'IT MUST BE','HER',266);cross(v,t-c['so']-.28,*b)
            else:b=card(v,t-c['him']-.02,'IT MUST BE','HIM',266);cross(v,t-c['him']-.32,*b)
        LB(v,t,c['know']+.1,c['until']-.03,'NOBODY KNOWS','',None,RED);LB(v,t,c['until']+.02,c['year']-.05,'UNTIL YOU LOOK','AT BOTH',None,GOLD)
        board(v,t,c['know'],3,int(t>c['both']+.02),blink=True)
    elif t<c['ppl']:
        im=cal(t);sx,sy=shake(t-c['known'],6);v,P=view(im,150+sx,258+sy,1.12+(.07*ss(t,c['six'],c['soon']) if t<c['soon'] else 0)+.03*ss(t,c['year'],c['test']))
        LB(v,t,c['year']+.08,c['test']-.03,'AFTER ONE YEAR','OF TRYING',None,PK);LB(v,t,c['test']+.02,c['six']-.04,'TEST THEM','TOGETHER',None,TL)
        LB(v,t,c['six']+.08,c['older']-.02,'AFTER 6 MONTHS','',None,PK);LB(v,t,c['older'],c['soon']-.04,"IF SHE'S",'35 OR OLDER',None,PK);LB(v,t,c['soon']+.05,c['ppl']-.05,"SOONER IF THERE'S",'A KNOWN PROBLEM',None,RED)
    elif t<c['call']:
        im=couple(t);q=t-c['ppl'];v,P=view(im,152,lp(256,262,q),lp(1.35,1.5,ss(q,0,1.)));LB(v,t,c['ppl']+.06,c['call']-.04,'TWO PEOPLE','ARE WAITING',None,GOLD)
    elif t<BACK:
        im=nurse(t);q=t-c['call'];v,P=view(im,142,lp(226,216,q),1.22);callout(v,68,66,'SALMA',PK,q-.16);callout(v,68,116,'OMAR',TL,q-.34);LB(v,t,c['call']+.05,LOOP-.05,'CALL','BOTH NAMES',None,GOLD)
    else:
        im=pair(t,ss(t,BACK,BACK+.3));v,P=view(im,150,224,1.13+.05*(t-BACK));board(v,t,BACK-.3,3,1);LB(v,t,c['call']+.05,LOOP-.05,'CALL','BOTH NAMES',None,GOLD)
    return cuts(v,t,C,CUTL+[MKC,BACK])
if __name__=='__main__':main('bothnames',frame,DUR,sys.argv)
