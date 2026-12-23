"""Fever gone, throat fine. The spleen behind his left ribs is still swollen."""
import sys;sys.path.insert(0,'/home/claude/px');sys.path.insert(0,'/home/claude/px/vid/elbowspleen')
from scen import *
from scen import _R
_l=lambda n:pickle.load(open(HERE+'a/'+n+'.pkl','rb'))
C,DUR=cues('elbowspleen',dict(throat=('his throat',0,-.04),one=('and one elbow',0,-.04),elbow=('one elbow',0,.04),could=('could put',0,-.05),oper=('operating',0,-.12),why=('why',0,-.06),he17=('hes 17',0,-.08),had=('and hes',0,-.05),virus=('the virus',0,-.08),hides=('hides',0,-.05),so=('so his',0,-.06),army=('an army',0,-.03),hunt=('to hunt',0,-.05),look=('now look',0,-.08),ribs=('left ribs',0,-.02),thats=('thats the',0,-.08),those=('those white',0,-.08),crowd=('crowd into',0,-.02),full=('and its full',0,-.05),swell=('so its',0,-.08),thin=('its thin',0,-.07),peek=('and its peeking',0,-.06),below=('below the',0,-.05),trap=('and heres',0,-.08),tfirst=('the throat',0,-.04),spl=('the spleen is',0,-.05),tear=('to tear',0,-.03),days=('days after',0,-.05),doc=('first saw',0,-.05),great=('just when',0,-.08),
  therm=('a thermometer',0,.26),cant=('cant clear',0,-.03),nocon=('no contact',0,-.08),nohea=('and no heavy',0,-.03),least=('for at least',0,-.05),month=('month and',0,-.05),until=('and not until',0,-.05),norm=('back to normal',0,-.02),belly=('belly pain',0,-.08),faint=('or he',0,-.04),hosp=('hospital',0,-.07),now=('now it',0,-.04),canth=('it can tear',0,-.08),tears=('tear without',0,-.02),without=('without any',0,-.04),yes=('so yes',0,-.07),go=('he can go',0,-.05),carry=('he can carry',0,-.06),orng=('the oranges',0,-.03)),tail=1.05)
c=C;LOOP=DUR-.30
JMP,CLO,STD,SWL,BIG,BST,JUG,SLP,WLK,MAT,PRP=[_l(n) for n in('jump','close','stand','swell','big','bust','jug','slump','walk','mates','props')]
RD=(236,60,70);GR=(24,160,110);OR=(250,140,34);PU=(150,70,190)
def add3(a,b):return [x+y for x,y in zip(a,b)]
def tick(v,x,y,q,s=1.):
    if q<0:return
    k=min(1,q/.14);r=int(22*s*(1.3-.3*k));cv2.circle(v,(x,y),r+3,(8,24,22),-1);cv2.circle(v,(x,y),r,(24,170,116),-1);cv2.circle(v,(x,y),r,(170,250,210),1);P=(np.array([(-10,1),(-3,8),(11,-8)])*s+[x,y]).round().astype(np.int32);n=2 if k<.5 else 3;cv2.polylines(v,[P[:n]],False,(8,60,44),7);cv2.polylines(v,[P[:n]],False,(250,255,246),4)
def pulse(v,x,y,t,col=(255,120,220),r=30,f=1.3):
    for i in(0,.5):p=(t*f+i)%1;cv2.circle(v,(int(x),int(y)),int(6+r*p),col if p<.6 else tuple(int(q*.7) for q in col),2 if p<.4 else 1)
def full(d,w_=300):
    if '_f' not in d:a=np.zeros((520,w_,3),np.uint8);m=np.zeros((520,w_),bool);x,y=d['o'];h,w=d['m'].shape;a[y:y+h,x:x+w]=d['im'];m[y:y+h,x:x+w]=d['m'];d['_f']=(a,m)
    return d['_f']
mat=lambda d:full(d,420)
# ---------------------------------------------------------------- the duel
YAW=[30]*14+[30-36*ss(i/18,0,1) for i in range(1,19)]
def duel(t):
    if t<.50:f=cl(t/.50*13.9,0,13)
    else:u=cl((t-.50)/(c['one']+.10-.50));f=13+18*(1-(1-u)**1.7)
    i=int(f);yaw=float(np.interp(f,range(32),YAW));im=pitch(260+(30-yaw)*9,1.5);shadow(im,150,462,70,9);d=JMP[i];rise=ss(t,0,.5)
    ball(im,150-(30-yaw)*.5+34,lp(74,50,ss(t,0,.45))+4*math.sin(t*1.5)*(t>.5),19,t*9 if t<.5 else 4.5+(t-.5)*.5)
    paste(im,d,-40,0);turf(im,min(t,.32)+(max(0,t-.32))*.05,120,452,22,4)
    if t<.6:
        for j in range(9):x=int(20+j*33);y=int(150+(j*83)%240);cv2.line(im,(x,y),(x,y+int(30*(1-rise))),(236,252,250),1)
    return im
def hook(t):
    if t<c['one']:
        im=duel(t);v,p=view(im,*add3(keys(t,[(0,(150,250,1.12)),(.5,(150,232,1.17)),(c['throat'],(152,230,1.13)),(c['one'],(152,232,1.24))]),(*shake(t-.50,3),0)))
        LB(v,t,.03,c['throat']-.06,'HIS FEVER','IS GONE',None,GR);LB(v,t,c['throat'],c['one']-.04,'HIS THROAT','IS FINE',None,GR)
        tick(v,236,392,t-.42) if t<c['throat'] else tick(v,236,392,t-c['throat']-.30)
        return v
    a=c['one'];u=cl((t-a)/(c['why']-a));im=pitch(260+36*9,1.5);k=ss(t,c['elbow']-.02,c['elbow']+.40);e=CLO['b'][int(cl(u*1.25,0,1)*7)]
    im=np.clip(im*(1-.42*k)+np.array([4,30,34])*.42*k,0,255).astype(np.uint8);paste(im,e);sx,sy=CLO['sp']
    if k>0:
        glass(im,e,k*1.2,own=True);pu=.5+.5*math.sin(t*9);anat(im,CLO['c'],CLO['s'],k*1.2,(.80,.92,.90),spk=((255,130,255),.28*pu*k));glow(im,sx,sy,86,(200,80,255),.62*k*(.7+.3*pu),e_mask(e))
        m=np.zeros((H,W),bool);x,y=e['o'];h,w=e['m'].shape;m[y:y+h,x:x+w]=e['m']&~e['own'];z=np.zeros_like(im);z[y:y+h,x:x+w]=e['im'];im[m]=z[m]
    lq=ss(t,c['oper'],c['oper']+.30);lamp(im,lq,142)
    v,p=view(im,*keys(t,[(a,(146,250,1.16)),(c['elbow']+.4,(138,262,1.30)),(c['oper'],(134,264,1.42)),(c['oper']+.3,(136,226,1.12)),(c['he17'],(136,226,1.18))]))
    if lq<.1 and k>.9:pulse(v,*p(sx,sy),t,(255,170,255),40)
    LB(v,t,a+.02,c['could']-.04,'ONE ELBOW','ON SATURDAY',None,OR);LB(v,t,c['could'],c['why']-.04,'COULD PUT HIM','IN THEATRE');LB(v,t,c['why'],c['he17']-.03,'WHY?','')
    return v
def e_mask(e):
    m=np.zeros((H,W),bool);x,y=e['o'];h,w=e['m'].shape;m[y:y+h,x:x+w]=e['own'];return m
# ---------------------------------------------------------------- him
def _soft(off):
    a=pitch(off);b=cv2.resize(cv2.resize(a,(W//5,H//5),interpolation=cv2.INTER_AREA),(W,H),interpolation=cv2.INTER_CUBIC);b=np.clip(b.astype(int)+(RIM[...,None]*16-8).astype(int),0,255).astype(np.uint8);return b//6*6
SFT=_soft(700);SFT2=_soft(150)
def him(t):
    a,h=c['he17'],c['had'];im=np.roll(SFT,-int((t-a)*8),1);d=BST[int(t*7)%8];paste(im,d,0,22);k=ss(t,h,h+.4)
    if k>0:
        m=np.zeros((H,W),bool);x,y=d['o'];y+=22;hh,w=d['m'].shape;hh=min(hh,H-y);m[y:y+hh,x:x+w]=d['m'][:hh];pu=.75+.25*math.sin(t*8);glow(im,150,196,54,(255,70,40),.85*k*pu,m);glow(im,160,112,50,(255,110,60),.55*k*pu,m)
    v,p=view(im,*keys(t,[(a,(150,290,1.12)),(h-.05,(150,280,1.18)),(h+.35,(158,190,1.75)),(c['virus'],(158,186,1.95))]));LB(v,t,a+.03,h-.05,"HE'S 17",'',None,OR);LB(v,t,h,c['virus']-.04,"HE'S HAD",'GLANDULAR FEVER')
    return v
# ---------------------------------------------------------------- virus, B cell, army
TP_=[(i*PI2/11+.25*math.sin(i*5),1.+.12*math.sin(i*3.1),i%5) for i in range(11)]
def army(t):
    a=c['virus'];im=RBG.copy();blood(im,t,22);bx,by=150+3*math.sin(t*1.7),218+3*math.cos(t*1.4);g=ss(t,c['hunt'],c['look']);s=1-.10*g+.02*math.sin(t*5);jit=2*g*math.sin(t*41)
    bl(im,CELLS['B'],bx+jit,by,s,8*math.sin(t*.6),k=None if g<.05 else (1-.30*g,)*3)
    q=ss(t,a+.10,c['hides']+.10);vx,vy=lp(10,bx+8,q),lp(40,by+8,q);vis=1-.55*g
    if q>=1 and g<.3:pu=.5+.5*math.sin(t*7);glow(im,bx+8,by+8,60,(190,255,90),.45*pu)
    bl(im,CELLS['v'],vx+jit,vy,lp(1.5,1.,q)*(1-.35*g),t*30%360,k=(vis,)*3)
    if t>c['so']:
        for i,(an,rr,j) in enumerate(TP_):
            u=ss(t,c['so']+.05*i,c['army']+.55+.045*i);R=lp(360,132-10*g,u)*rr;w=an+.5*(1-u)+.12*(t-c['so']);x,y=bx+math.cos(w)*R*.92,by+math.sin(w)*R*1.12;bl(im,CELLS['T'][j],x,y,1.+.04*math.sin(t*6+i),math.degrees(-w)+10*math.sin(t*3+i))
            if g>.2 and (int(t*9)+i*3)%7<2:ex,ey=bx+math.cos(w)*92,by+math.sin(w)*96;cv2.circle(im,(int(ex),int(ey)),5,(255,250,190),-1);cv2.circle(im,(int(ex),int(ey)),8,(255,190,70),1)
    v,p=view(im,*keys(t,[(a,(150,240,1.12)),(c['hides'],(150,250,1.14)),(c['so']-.1,(154,246,1.50)),(c['so']+.35,(150,250,1.12)),(c['hunt'],(150,250,1.12)),(c['look'],(150,238,1.32))]))
    LB(v,t,a+.03,c['so']-.05,'THE VIRUS HIDES','IN ONE CELL',p(vx,vy+10) if t>c['hides']+.1 else None,(120,200,40));LB(v,t,c['so'],c['hunt']-.05,'SO HIS BODY','BUILT AN ARMY',None,OR);LB(v,t,c['hunt'],c['look']-.04,'TO HUNT','IT DOWN',None,OR)
    return v
# ---------------------------------------------------------------- behind the left ribs
def look(t):
    a=c['look'];i=int(cl((t-a-.05)/(c['ribs']+.15-a),0,1)*11);d=STD[i];k=ss(t,a+.12,a+.50);im=pitch(560);im=im if k<=0 else np.where((RIM<k)[...,None],BGA,im);b=dict(d['b'],o=(0,0));paste(im,b);glass(im,b,k*1.1);sx,sy=180,280
    if k>0:
        paste(im,d['l'],al=k*.9,k=(.30,.46,.44));anat(im,d['c'],d['s'],k*1.1,(.92,.98,.96),spk=((255,150,255),.22*(.5+.5*math.sin(t*9))));ys,xs=np.nonzero(d['s']['m']);sx,sy=xs.mean(),ys.mean();glow(im,sx,sy,60,(200,80,255),.45*k)
    v,p=view(im,*keys(t,[(a,(150,250,1.12)),(a+.35,(150,250,1.14)),(c['ribs'],(170,262,1.62)),(c['thats'],(180,270,2.1))]));LB(v,t,a+.03,c['thats']-.04,'LOOK BEHIND','HIS LEFT RIBS',p(sx,sy) if t>c['ribs'] else None,PU);return v
SW=SWL['s'];LV=SWL['l'];_e=dict(SWL['b'],o=(0,0))
SWB=BGA.copy();glass(SWB,_e,1.1,q=.55);_m=LV['m'];SWB[_m]=np.clip(LV['im'][_m]*np.array([.34,.44,.42])+np.array([2,10,10]),0,255).astype(np.uint8)
def tipxy(i):ys,xs=np.nonzero(SW[i]['m']);return int(xs[ys>ys.max()-6].mean()),int(ys.max())
RIBE=[(105,232),(150,266),(172,252),(200,240),(236,238),(262,244)];RBY=np.interp(np.arange(W),*zip(*RIBE))+4
def ribline(im,k,col=(255,214,70)):
    for j in range(int(k*168)):
        if (j//7)%2==0:x=96+j;y=int(RBY[x]);im[y-1:y+2,x]=col;im[y+2,x]=(40,20,10)
def swl(t,f,br=1.,**k):
    im=SWB.copy();dy=int(round(2*br*math.sin(t*2.3)));i=int(round(cl(f)*17));q=anat(im,SWL['c'],SW[i],1.,(.96,.99,.96),dy=dy,**k);return im,q,i,dy
def shine(im,m,t,w=9,al=.8,sp=170):
    x=(X_+Y_*.8);p=(t*sp)%430+60;k=m&(np.abs(x-p)<w)&(RIM<al);im[k]=np.clip(im[k]*.35+np.array([255,240,255])*.68,0,255).astype(np.uint8)
def spleenA(t):
    im,q,i,dy=swl(t,0.,spk=((255,150,255),.16*(.5+.5*math.sin(t*9))));v,p=view(im,*keys(t,[(c['thats'],(170,240,1.15)),(c['those'],(190,214,1.55))]));LB(v,t,c['thats']+.02,c['those']-.04,"THAT'S",'THE SPLEEN',p(205,190),PU);pulse(v,*p(205,188),t,(230,170,255),46);return v
PTH=BIG['path'];_ps=np.r_[0,np.cumsum(np.hypot(*np.diff(PTH,axis=0).T))]
def onp(u):s=u*_ps[-1];return np.interp(s,_ps,PTH[:,0]),np.interp(s,_ps,PTH[:,1])
def rbc_c(im,x,y,r,a,sq,clip):
    x0,x1,y0,y1=max(0,int(x-14)),min(W,int(x+14)),max(0,int(y-14)),min(H,int(y+14))
    if x1<=x0 or y1<=y0:return
    s=im[y0:y1,x0:x1].copy();rbc(s,x-x0,y-y0,r,a,sq);k=clip[y0:y1,x0:x1];im[y0:y1,x0:x1][k]=s[k]
def big(t,win=0.,crowd_=0.,tr=0.,wob=1.,flow=True):
    im=BGV.copy();d=BIG['s'][int(t*9*wob)%10];a=BIG['a'];z=np.roll(np.roll(d['m'],12,0),8,1);im[z]=(im[z]*.55).astype(np.uint8);im[a['m']]=a['im'][a['m']];S=d['im'] if tr<=0 else torn(d,tr);im[d['m']]=S[d['m']];M_=d['m']
    if flow:
        for i in range(15):
            u=((t*.55+i/15.)%1);x,y=onp(u);o=(_R[i][1]-.5)*9;(rbc(im,x,y+o,5,t*3+i,.7) if i%3==0 else bl(im,CELLS['t'][i%5],x,y+o,.8))
    if win>0:
        cx,cy=168,232;r=66*win;D_=np.hypot(X_-cx,Y_-cy)+2.5*np.sin(np.arctan2(Y_-cy,X_-cx)*7);q=M_&(D_<r);im[q]=(70,6,26)
        for i in range(46):
            a_,b,e,f,g_,h=_R[i];x=cx-86+((a_*172+t*(14+18*b))%172);y=cy-80+e*160+3*math.sin(t*2+i);rbc_c(im,x,y,8+3*b,f*6+t*.4,.5+.4*g_,q)
        for i in range(int(16*crowd_)):
            a_,b,e,f,g_,h=_R[i+46];x=cx-60+a_*120+5*math.sin(t*2.2+i);y=cy-56+b*112+5*math.cos(t*2+i*2);bl(im,CELLS['t'][i%5],x,y,clip=q)
        e=M_&(D_>=r)&(D_<r+4);im[e]=(246,206,246);e=M_&(D_>=r-3)&(D_<r);im[e]=(60,6,40)
    return im,M_
TA=np.array([(96,150),(116,162),(126,178),(148,184),(160,200),(184,206),(198,222)],float);TB=np.array([(148,184),(158,170),(170,164)],float)
def pld(P):
    L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];D_=np.full((H,W),1e9);U=np.zeros((H,W))
    for i in range(len(P)-1):
        a,b=P[i],P[i+1];w=b-a;h=np.clip(((X_-a[0])*w[0]+(Y_-a[1])*w[1])/(w@w),0,1);d=np.hypot(X_-a[0]-h*w[0],Y_-a[1]-h*w[1]);k=d<D_;D_[k]=d[k];U[k]=((L[i]+h*np.hypot(*w))/L[-1])[k]
    return D_+.6*noise(H,W,3,4),U
_T1,_T2=pld(TA),pld(TB)
def torn(d,k):
    """a quiet split in the skin of the spleen"""
    im=d['im'].copy()
    for j,(D_,U) in enumerate((_T1,_T2)):
        kk=k if j==0 else cl((k-.55)/.45)
        if kk<=0:continue
        tp=np.sqrt(np.clip(np.minimum(U/.12+(.4 if j else 0),(kk-U)/.16),0,1));w=(4.2 if j==0 else 2.8)*tp;on=d['m']&(U<kk)
        q=on&(D_<w+2.4);im[q]=np.clip(im[q]*np.array([.7,.5,.62]),0,255).astype(np.uint8);q=on&(D_<w+1.1);im[q]=(238,186,226);q=on&(D_<w)&(w>.3);im[q]=(150,18,44);q=on&(D_<w*.6)&(w>.6);im[q]=(70,4,22)
    return im
def crowd(t):
    a,f=c['those'],c['full'];im,M_=big(t,ss(t,f-.55,f-.15),ss(t,f-.5,f+.5));v,p=view(im,*keys(t,[(a,(120,232,1.45)),(c['crowd']+.25,(140,240,1.16)),(f,(168,240,1.30)),(c['swell'],(168,240,1.46))]));LB(v,t,a+.03,f-.04,'WHITE CELLS','CROWD INTO IT',p(*onp(.7)) if t<f-.5 else None,OR);LB(v,t,f,c['swell']-.04,"IT'S FULL",'OF BLOOD');return v
def swell(t):
    a,b,e=c['swell'],c['thin'],c['peek']
    if t<b:
        g=ss(t,a+.06,b-.12);im,q,i,dy=swl(t,g);v,p=view(im,*keys(t,[(a,(186,232,1.30)),(b,(190,262,1.36))]))
        if .05<g<.98:
            for x,y,dx,dy_ in((150,300,-1,1),(222,352,0,1),(262,300,1,.6)):
                x0,y0=p(x,y);n=int(6+8*((t*3)%1));q1=(int(x0+dx*n*1.6),int(y0+dy_*n*1.6));cv2.arrowedLine(v,(x0,y0),q1,(20,10,30),6,tipLength=.5);cv2.arrowedLine(v,(x0,y0),q1,(255,226,120),2,tipLength=.5)
        LB(v,t,a+.02,b-.04,"SO IT'S",'SWOLLEN',None,PU);return v
    if t<e:
        im,M_=big(t,flow=False);r=M_&(cv2.erode(M_.astype(np.uint8),np.ones((3,3)),iterations=2)==0);shine(im,M_,t-b,9,.85,330);k=r&(RIM<.8);im[k]=np.clip(im[k]*.3+np.array([255,226,255])*.7,0,255).astype(np.uint8);v,p=view(im,*keys(t,[(b,(150,238,1.2)),(e,(172,250,1.62))]));LB(v,t,b+.02,e-.04,'ITS THIN SKIN','IS STRETCHED',p(214,206),PU);return v
    im,q,i,dy=swl(t,1.);tx,ty=tipxy(17);k=ss(t,e+.05,e+.45);pu=.5+.5*math.sin(t*9);low=q&(Y_>RBY[None]);z=low&(RIM<.34*k*(.5+.5*pu));im[z]=np.clip(im[z]*.5+np.array([255,150,255])*.55,0,255);ribline(im,k)
    v,p=view(im,*keys(t,[(e,(180,262,1.22)),(c['below'],(196,286,1.62)),(c['trap'],(200,290,1.78))]));LB(v,t,e+.02,c['trap']-.04,'PEEKING OUT','BELOW THE RIBS',p(tx,ty+dy-14),PU);return v
# ---------------------------------------------------------------- the trap
def trap(t):
    a=c['trap'];im=pitch(840+(t-a)*3);v,p=view(im,*keys(t,[(a,(150,268,1.14)),(c['great'],(154,262,1.24))]));th=ss(t,c['tfirst']-.35,c['spl']-.15);sp=ss(t,a+.25,c['spl']+.35);w=ss(t,c['tear'],c['tear']+.45);board(v,t,a+.02,th,sp,w)
    ph=(t-c['tfirst']-.5)*1.7;i=int(ph*14)%14 if ph>0 else 7;d=JUG[i];q=v.copy();cv2.ellipse(v,(226,446),(26,4),0,0,360,(16,70,50),-1);put(v,*full(d),226,374,.335)
    if ph>0:h=4*((ph-.25)%1)*(1-((ph-.25)%1));ball(v,226+(JUG[3]['ft'][0]-150)*.335+2,374+(JUG[3]['ft'][1]-260)*.335-6-64*h,7,t*8)
    if t>c['tfirst']+.55:tick(v,232,116,t-c['tfirst']-.55,.55)
    LB(v,t,a+.05,c['tfirst']-.04,"HERE'S THE TRAP",'',None,RD,300);LB(v,t,c['tfirst'],c['spl']-.04,'THROAT GETS','BETTER FIRST',None,GR,300);LB(v,t,c['spl'],c['days']-.04,'SPLEEN IS MOST','LIKELY TO TEAR',None,RD,300);LB(v,t,c['days'],c['great']-.04,'10 TO 21 DAYS','AFTER 1ST VISIT',None,RD,300);return v
def great(t):
    a=c['great'];ph=(t-a)*1.9;i=int(ph*14)%14;d=JUG[i];im=pitch(980);shadow(im,150,447,54,7);u=ph%1;sc=.68;h=4*((u-.25)%1)*(1-((u-.25)%1));JF=JUG[3]['ft'];bx,by=150+(JF[0]-150)*sc+4,290+(JF[1]-260)*sc-12-130*h
    put(im,*full(d),150,290,sc);ball(im,bx,by,12,t*8);x,y=150+(d['sp'][0]-150)*sc,290+(d['sp'][1]-260)*sc;pu=.5+.5*math.sin(t*10);glow(im,x,y,34,(190,60,255),.9)
    Z=SW[17];ys,xs=np.nonzero(Z['m']);b=(slice(ys.min(),ys.max()+1),slice(xs.min(),xs.max()+1));put(im,np.clip(Z['im'][b]*(1+.35*pu),0,255).astype(np.uint8),Z['m'][b],x,y,.18)
    v,p=view(im,*keys(t,[(a,(150,264,1.12)),(c['therm'],(152,262,1.17))]));pulse(v,*p(x,y),t,(236,150,255),26,2.);LB(v,t,a+.03,c['therm']-.04,'JUST WHEN HE','FEELS GREAT',None,GR,34);return v
# ---------------------------------------------------------------- the wrong answer
def therm(t):
    a,x=c['therm'],c['cant'];im=np.roll(SFT2,-int((t-a)*10),1);paste(im,BST[int(t*7)%8],0,150,k=(.92,.95,.98));u=ss(t,a,a+.24);thermo(im,lp(420,150,u),lp(80,128,u)+2*math.sin(t*5),-9+3*math.sin(t*2.3),t>a+.30);v,p=view(im,*add3(keys(t,[(a,(150,262,1.12)),(c['nocon'],(150,256,1.2))]),(*shake(t-x-.12,4),0)))
    b=card(v,t-a-.10,'FEVER GONE:','BACK TO SPORT',214);cross(v,t-x-.05,*b);LB(v,t,x,c['nocon']-.03,"CAN'T CLEAR HIM",'');return v
# ---------------------------------------------------------------- locker
def _two(d):
    n,l,st,_=cv2.connectedComponentsWithStats(d['m'].astype(np.uint8));o=[]
    for i in sorted(range(1,n),key=lambda i:-st[i][4])[:2]:x,y,w,h=st[i][:4];o.append((int(x),d['im'][y:y+h,x:x+w],l[y:y+h,x:x+w]==i))
    return [q[1:] for q in sorted(o,key=lambda q:q[0])]
BOOTS=_two(PRP['b'])
def locker(t):
    a,h,l=c['nocon'],c['nohea'],c['least'];im=ROOM.copy();B_,K_=PRP['b'],PRP['k'];u=cl((t-a-.12)/.42);bx,by=lp(-60,152,u),lp(220,282,u)-90*4*u*(1-u)*.8;bnc=6*math.exp(-max(0,t-a-.54)*9)*abs(math.sin((t-a-.54)*18)) if u>=1 else 0
    if t>a+.10:
        for (bi,bm),o in zip(BOOTS,(-36,36)):put(im,bi,bm,bx+o,by-bnc+(330-282)-bm.shape[0]*.40,.80,(1-u)*200)
    u=cl((t-h-.12)/.30)
    if t>h+.10:put(im,K_['im'],K_['m'],152,lp(-60,380,u*u) if u<1 else 380,.46,(1-u)*20)
    if t>l-.2:door(im,ss(t,l-.20,l+.12)**1.6)
    if t>l+.18:padlock(im,214,252,t-l-.18)
    v,p=view(im,*add3(add3(keys(t,[(a,(150,260,1.14)),(h,(150,280,1.24)),(h+.35,(150,330,1.36)),(l,(152,268,1.14)),(c['until'],(152,256,1.26))]),(*shake(t-l-.12,7),0)),(*shake(t-h-.42,5),0)))
    if t>l+.20:q=ss(t,l+.20,l+.34);page(v,72,int(lp(-170,118,q)),126,150,ss(t,l+.36,l+.52))
    LB(v,t,a+.03,h-.04,'NO CONTACT','SPORT',None,RD,34);LB(v,t,h,l-.04,'NO HEAVY','LIFTING',None,RD,34);LB(v,t,l,c['until']-.04,'FOR AT LEAST','A MONTH',None,OR);return v
def back(t):
    a,n=c['until'],c['norm'];g=1-ss(t,a+.25,n+.30);im,q,i,dy=swl(t,g);k=ss(t,n+.2,n+.4)
    if k>0:glow(im,205,190,60,(90,255,170),.5*k*(.8+.2*math.sin(t*9)))
    ribline(im,1,(255,214,70) if k<.5 else (110,240,170))
    v,p=view(im,*keys(t,[(a,(196,280,1.5)),(n+.3,(186,238,1.3)),(c['belly'],(186,236,1.34))]));LB(v,t,a+.02,n-.04,'AND NOT UNTIL','THAT SPLEEN',None,PU);LB(v,t,n,c['belly']-.04,'IS BACK','TO NORMAL',None,GR);tick(v,228,72,t-n-.28,1.1);return v
# ---------------------------------------------------------------- danger
def ill(t):
    a,f,h=c['belly'],c['faint'],c['hosp'];im=pitch(60);bench(im,385,34,276);i=int(cl((t-a-.02)/.45)*11);pale=ss(t,a,a+.6)*.30;A,m=full(SLP[i]);A=np.clip(A*(1-pale)+np.array([206,214,206])*pale,0,255).astype(np.uint8);fa=ss(t,f+.05,h+.1);put(im,A,m,140+8*fa,310+5*fa,.86,-13*fa+(1.4*math.sin(t*6) if t<f else 0))
    pu=.5+.5*math.sin(t*10);glow(im,164+12*fa,296+10*fa,40,(255,50,60),.75*(.6+.4*pu)*(1-ss(t,h,h+.2)))
    if t>=h-.05:
        u=1-(1-cl((t-h+.05)/.5))**3;x=int(lp(430,196,u));put(im,*AMB,x,398,1.25);l=int(t*3)%2;glow(im,x-2,320,46,(255,50,60) if l else (70,130,255),.85)
        if x<270:im[312:320,x-18:x+16]=(255,110,110) if l else (150,200,255)
    v,p=view(im,*keys(t,[(a,(150,276,1.12)),(f,(150,290,1.26)),(h,(152,290,1.26)),(h+.35,(158,288,1.12)),(c['canth'],(160,288,1.16))]));LB(v,t,a+.02,f-.04,'BELLY PAIN?','',None,RD,40);LB(v,t,f,h-.04,'OR HE FAINTS?','',None,RD,40);LB(v,t,h,c['canth']-.04,'HOSPITAL','NOW',None,RD,40)
    if t>f:edge(v,(226,34,54) if int(t*3)%2 else (150,20,38))
    return v
def tearS(t):
    a,s=c['canth'],c['tears'];k=ss(t,s,s+.42);im,M_=big(t*.9,tr=k,flow=False)
    if k>.35:
        for i in range(16):
            a_,b,e,f,g_,h=_R[i];p=(t*.8*(1+.4*e)+a_)%1;u=int(cl(b*k,0,1)*(len(TA)-1.01));q=TA[u]*(1-e)+TA[u+1]*e;x,y=q[0]+12*(f-.5)*p,q[1]+p*p*170
            if p<ss(t,s+.25,s+1.1)*1.05:cv2.circle(im,(int(x),int(y)),3+int(3*h),(40,2,14),-1);cv2.circle(im,(int(x),int(y)),2+int(3*h),(196,24,44),-1);im[int(y)-1,int(x)-1]=(255,170,160)
    v,p=view(im,*keys(t,[(a,(160,244,1.14)),(s,(156,214,1.30)),(c['yes'],(152,206,1.48))]));LB(v,t,a+.02,c['yes']-.04,'IT CAN TEAR','WITHOUT ANY KNOCK');return v
# ---------------------------------------------------------------- the oranges
def orng(t):
    a=c['yes'];s=(t-a)*46;im=pitch(400+s*.55,1.4);q=((t-a)*.78)%1;d=MAT[int(q*12)%12]
    mx=lp(296,196,ss(t,a,DUR));shadow(im,mx,404,34,5);put(im,*mat(d),mx,300-26*math.sin(q*math.pi),.52);up=ss(t,c['orng']+.15,LOOP);bh=math.sin(q*math.pi);ball(im,mx-6,lp(196-60*bh,60,up),lp(9,17,up),t*7)
    o=int(s*1.25);bench(im,424,-o-20,-o+210)
    w=WLK[int((t-a)*1.05*14)%14];x=lp(96,140,ss(t,a,c['orng']));shadow(im,x,466,56,8);put(im,*full(w),x,270,.86)
    v,p=view(im,*keys(t,[(a,(150,276,1.12)),(c['go'],(140,276,1.16)),(c['carry']-.05,(140,280,1.18)),(c['orng'],(166,226,1.62)),(c['orng']+.55,(166,228,1.60)),(LOOP,(160,232,1.12))]));LB(v,t,a+.03,c['go']-.04,'SO YES','',None,GR);LB(v,t,c['go'],c['carry']-.04,'HE CAN GO','ON SATURDAY',None,GR);LB(v,t,c['carry'],LOOP-.04,'HE CAN CARRY','THE ORANGES',None,OR);return v
SEQ=[('he17',hook),('virus',him),('look',army),('thats',look),('those',spleenA),('swell',crowd),('trap',swell),('great',trap),('therm',great),('nocon',therm),('until',locker),('belly',back),('canth',ill),('yes',tearS)]
CUT=['one','he17','virus','look','thats','those','swell','thin','peek','trap','great','therm','nocon','until','belly','canth','yes']
def frame(t):
    t=float(t)
    if t>=LOOP:w=(t-LOOP)/(DUR-LOOP);return mosaic(orng(t) if w<.5 else hook(0.0),1-abs(2*w-1))
    for k,f in SEQ:
        if t<c[k]:v=f(t);break
    else:v=orng(t)
    return cuts(v,t,C,CUT)
if __name__=='__main__':main('elbowspleen',frame,DUR,sys.argv)
