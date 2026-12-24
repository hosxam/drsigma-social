"""Soap bubbles: a tiny girl grunts to hold her own lungs open."""
import sys;sys.path[:0]=['/home/claude/px/vid/soapbubbles','/home/claude/px']
from foam import *
import kit
from foam import _l
BB=_l('baby');LN=_l('lung');TH_=_l('thr')
C,DUR=cues('soapbubbles',dict(came=('she came',0,-.08),grunts=('and she grunts',0,-.10),what=('what is she',0,-.08),her=('her lungs are',0,-.10),every=('and every bubble',0,-.08),tug=('that water',0,-.06),snap=('snap',0,-.02),fin=('a finished',0,-.10),makes=('it makes a',0,-.08),surf=('surfactant',0,-.04),breaks=('the soap',0,-.06),stay=('and the bubbles',0,-.04),but=('but lungs',0,-.10),w34=('34',0,-.06),before=('she came',1,-.06),out=('so each time',0,-.10),coll=('bubbles collapse',0,-.04),inn=('and each breath',0,-.08),peel=('peel',0,-.04),bril=('and she does',0,-.04),half=('she half',0,-.10),against=('and breathes',0,-.02),keeps=('that keeps',0,-.10),sound=('and it',0,-.08),cry=('she isnt',0,-.30),crying=('crying',0,-.12),hold=('shes holding',0,-.08),take=('so take',0,-.06),gentle=('gentle',0,-.08),cpap=('called',1,-.06),needs=('and when',0,-.10),surf2=('surfactant',1,-.06),into=('into the',0,-.05),quest=('every grunt',0,-.10),can=('can somebody',0,-.08)),tail=1.12)
c=C;LOOP=DUR-.42;AQ=(50,150,230);CH=(224,52,74);GD=(236,170,30);GR=(24,170,130)
CUTS=['grunts','her','every','fin','makes','but','out','bril','half','keeps','sound','hold','take','cpap','needs','quest',LOOP]
def at(P,k):k=cl(k)*(len(P)-1);i=int(k);j=min(i+1,len(P)-1);return np.array(P[i])*(1-k+i)+np.array(P[j])*(k-i)
def hud(v,t,n,t0=-9,gold=0.,hold=False):
    """nine little bubbles: how many are open"""
    y=int(lp(-52,28,ss(t,t0,t0+.18)))
    if y<0:return
    x,w,h=14,242,48;v[y+3:y+h+3,x+3:x+w+3]=(2,8,10);v[y-1:y+h+1,x-1:x+w+1]=(4,14,20);v[y:y+h,x:x+w]=(8,38,48);col=(255,92,112) if n<3.5 else((255,206,84) if n<7 else(96,232,190));v[y:y+2,x:x+w]=col
    txt(v,(x+8,y+15),'OPEN BUBBLES',VT(32),(222,250,244),'lm');txt(v,(x+w-8,y+15),'%d/9'%int(round(n)),VT(32),col,'rm')
    for i in range(9):
        cx,cy=x+19+i*25,y+36;k=cl(n-i);r=int(round(lp(2,8,k)));cv2.circle(v,(cx,cy),r+1,(2,14,20),-1)
        if k>.5:cv2.circle(v,(cx,cy),r,(255,200,60) if gold>i/9 and gold>0 else (110,226,206),-1);cv2.circle(v,(cx,cy),max(1,r-2),(40,150,150),-1);v[cy-r//2-1:cy-r//2+1,cx-r//2-1:cx-r//2+1]=255
        else:cv2.circle(v,(cx,cy),r,(150,40,76),-1)
def ringq(v,x,y,q,mx=120,n=3,col=(255,232,150),d=.75):
    """the grunt as rings of sound"""
    for i in range(n):
        z=q-i*.10
        if 0<z<d:
            k=z/d;r=10+mx*k**.75;L=[np.array([(x+math.cos(a)*r*(1+.045*math.sin(a*14+t_[0]*20)),y+math.sin(a)*r*(1+.045*math.sin(a*14+t_[0]*20))) for a in np.linspace(0,6.283,64)]).round().astype(np.int32)]
            cv2.polylines(v,L,True,(40,16,50),5 if k<.6 else 3);cv2.polylines(v,L,True,col if i%2==0 else (255,250,230),3 if k<.6 else 1)
t_=[0.]
# ---------- breathing clock of the baby. phase 0..1: in, hold, grunt out
GT=[.30,1.55]                                     # moments of each grunt
def ph_w(t,g,per):                                # breath phase from the time since the grunt started
    q=((t-g)/per)%1.;return q
def frame_g(t,g,per=1.25):
    """baby frame 0..9 : the grunt starts at time g, then every per seconds"""
    q=((t-g)/per)%1.;SEQ=[4,5,5,6,6,7,7,8,9,0,0,1,2,3,3];return SEQ[int(q*len(SEQ))]
def glassbox(v,t):
    """incubator hood: clear walls, light sliding over them, porthole"""
    k=(np.abs((XF+YF*.55+9*math.sin(t*.5))%230-40)<13)|(np.abs((XF+YF*.55+9*math.sin(t*.5))%230-62)<3);k&=(BMK<.24);v[k]=u8(v[k]*.55+np.array([190,225,255])*.45)
    q=np.maximum(np.abs(XF-150)-124,np.maximum(36-YF,-999));
    e=(q>=0)&(q<7);v[e]=u8(v[e]*.42+np.array([170,214,240])*.52);e=(q>=1)&(q<2.4);v[e]=(240,250,255);e=(q>=6.4)&(q<7.6);v[e]=(26,44,90);e=(q>7.6)&(BMK<.45);v[e]=u8(v[e]*.55)
SCR=np.clip(1-((XF-150)**2/(2*165**2)+(YF-230)**2/(2*250**2)),0,1);VIG=(SCR[...,None]*.55+.45).astype(np.float32)
def ward(t,key,blend=None):
    im=BB[key]['im'].copy();im=u8(im*VIG);w=np.exp(-((XF-215)**2+(YF-60)**2)/(2*95**2));k=BMK<w*.5;im[k]=u8(im[k]*.82+np.array([255,196,110])*.18)
    for i in range(16):a,b,e,f=RN[i];x=int((a*W+t*7*(1+e))%W);y=int((b*H-t*5+6*math.sin(t+f*6))%H);im[y:y+1,x:x+1+(i%3==0)]=(210,220,255)
    return im
def win(im,x,y,r,t,good=0.,br=0.,sc=.42):
    """a round window through the cloth onto the lungs"""
    q=np.hypot(XF-x,YF-y);k=q<r;im[k]=BG1[k];a,m=LN['bad'];s=np.zeros_like(im);mm=put(s,a,m,x,y+4,sc*(1+.05*br))&k;im[mm]=s[mm]
    if good>0:
        s=np.zeros_like(im);a,m=LN['good'];mm=put(s,a,m,x,y+4,sc*(1+.05*br),al=good)&k;im[mm]=s[mm]
    k=(q>=r)&(q<r+3);im[k]=(214,244,240);k=(q>=r+3)&(q<r+5);im[k]=(10,30,44)
def hook(t,o=0.):
    t_[0]=t;g=c['came'];gr=[.28,1.62];f=frame_g(t,gr[0],1.34);im=ward(t,'w%d'%f);mx,my=BB['w0']['mouth'];sh=0
    glassbox(im,t)
    for a in gr:ringq(im,mx,my,t-a,150,3)
    dx,dy=shake(t-gr[0],4);z=keys(t,[(0,(mx+2,my+26,2.05)),(.24,(mx+2,my+26,2.0)),(.75,(158,214,1.30)),(g,(152,236,1.17)),(c['grunts'],(154,232,1.24))]);v,p=view(im,z[0]+dx,z[1]+dy,z[2])
    LB(v,t,.04,g-.03,'1 HOUR OLD','',None,CH);LB(v,t,g,c['grunts']-.03,'11 WEEKS EARLY','',None,CH);return v
def close(t,t0,t1,key,lab=None):
    pass
def facesc(t,g0,per,z,rings=True,mx_=170):
    f=frame_g(t,g0,per);im=ward(t,'f%d'%f);mx,my=BB['f5']['mouth'];n=int((t-g0)//per) if t>g0 else -1
    if rings and n>=0:ringq(im,mx,my,t-g0-n*per,mx_,3)
    return im,(mx,my)
def grunt2(t):
    a=c['grunts'];w=c['what'];t_[0]=t
    if t<w:
        im,m=facesc(t,a+.28,1.02,1);v,p=view(im,*keys(t,[(a,(150,232,1.16)),(w,(150,252,1.34))]));LB(v,t,a+.05,w-.03,'SHE GRUNTS','WITH EVERY BREATH',None,CH);return v
    f=frame_g(t,w+.75,1.3);im=ward(t,'w%d'%f);x,y=BB['w0']['chest'];r=lp(0,58,ss(t,w+.25,w+.60))
    if r>4:win(im,x,y,r,t,0,1-abs(f-4)/5,.33*r/58)
    glassbox(im,t);v,p=view(im,*keys(t,[(w,(152,232,1.14)),(w+.5,(150,240,1.3)),(c['her']-.25,(x,y,1.75)),(c['her'],(x,y,3.2))]));LB(v,t,w+.02,c['her']-.03,'WHAT IS SHE','HOLDING OPEN?',None,GD);return v
def motes(im,t,n=30,col=(120,200,190)):
    for i in range(n):a,b,e,f=RN[i+40];x=int((a*W+5*math.sin(t*.7+f*6))%W);y=int((b*H-t*9*(1+e))%H);im[y:y+1,x:x+1+(i%4==0)]=col
def air(im,G_,t,dirn,n=26,amt=1.,spd=.9):
    """white beads of air in the pipe: dirn +1 in, -1 out"""
    (x0,y0),(x1,y1)=(150,-20),(S0[0],S0[1])
    for i in range(int(n*amt)):
        u=(RN[i,0]+dirn*t*spd*(.7+.6*RN[i,1]))%1;y=lp(y0,y1,u);x=150+(RN[i,2]-.5)*12+1.5*math.sin(t*5+i);iy=int(cl(y,0,H-1))
        if G_.d[iy,int(x)]<-2:sp(im,SP['air'][2 if i%3 else 3],x,y)
def bubbles1(t):
    a=c['her'];q=t-a;op=[.97+.03*math.sin(t*2.6+i) for i in range(9)];im=CL.draw(t,op,.12);motes(im,t);air(im,CL,t,1)
    v,p=view(im,*keys(t,[(a,(150,266,3.4)),(a+.6,(150,240,1.24)),(c['every'],(152,250,1.42))]));LB(v,t,a+.08,c['every']-.03,'HER LUNGS ARE','TINY BUBBLES',None,AQ);return v
NH=7
def handring(im,t,o,kind,n=NH,R0=None,al=1.,pull=0.,off=None,big='b'):
    """hands of water: they hold the wall and lean to the middle"""
    x,y,r=BIG;tag=big
    for i in range(n):
        a=-math.pi/2+(i+.5)/n*2*math.pi+.05*math.sin(t*1.7+i);R=r*(o+(1-o)*(.24+.13*math.cos(3*a)+.08*math.cos(5*a)))-(20 if big=='b' else 15)-pull*(3+3*math.sin(t*13+i*2));k=off[i] if off is not None else 0
        R=R-34*k
        s=SP[('wf' if kind(i) else 'wo')+tag][int(round((math.degrees(a)+90)/15))%24];sp(im,s,x+math.cos(a)*R,y+math.sin(a)*R+26*k*k,al*(1-k) if k>0 else al)
def wet(t):
    a=c['every'];g=c['tug'];s=c['snap'];e=c['fin'];w=ss(t,a+.25,a+1.2)
    up=ss(t,g-.05,g+.45);pl=ss(t,g+.35,s);o=1-.30*pl-.05*pl*abs(math.sin(t*9));sn=ss(t,s,s+.17)
    o=lp(o,.05,sn)
    if t>s+.3:o+=.035*abs(math.sin((t-s-.3)*9))*math.exp(-(t-s-.3)*2)
    im=ONE.draw(t,[o]+[.92]*7,[lp(.05,1,w)]+[.35]*7);motes(im,t,10)
    for i in range(12):                         # drops run down the inside
        a_,b,e_,f=RN[i+20];z=(t*.42+a_)%1;an=lp(-2.6,-.5,b)+lp(0,1.4,z)*(1 if b>.5 else -1);R=BIG[2]*o-7
        if sn<.1 and w>.1:sp(im,SP['drop'][3 if i%2 else 2],BIG[0]+math.cos(an)*R,BIG[1]+math.sin(an)*R,w)
    if up>0 and sn<.9:
        handring(im,t,o,lambda i:t>g+.35+.04*i,NH,al=up*(1-sn*.6),pull=pl)
    if 0<t-s<.5:
        q=(t-s)/.5
        for i in range(18):an=i/18*6.28;R=lp(18,110,q**.6);sp(im,SP['drop'][(2,3,4)[i%3]],BIG[0]+math.cos(an)*R,BIG[1]+math.sin(an)*R+30*q*q,1-q)
    dx,dy=shake(t-s-.12,8);z=keys(t,[(a,(150,250,1.7)),(a+.45,(150,254,1.12)),(g,(150,258,1.18)),(s,(150,256,1.34)),(s+.2,(150,258,1.5)),(e,(150,258,1.44))]);v,p=view(im,z[0]+dx,z[1]+dy,z[2])
    LB(v,t,a+.08,g-.03,'EVERY BUBBLE','IS WET INSIDE',None,AQ);LB(v,t,g,s-.03,'THE WATER','PULLS INWARDS',None,AQ);LB(v,t,s,e-.03,'AND SNAPS IT SHUT','',None,CH);return v
LBG=bgd('020a12 05181f 0a2a32 123f46 1d5a5c 2f7c76',9,(150,220,110)).astype(np.uint8)
def lungs(im,t,k,x=150,y=262,sc=.86,br=0.,al=None):
    a,m=LN['bad'];s=sc*(1+.045*br)
    if k<1:put(im,a,m,x,y,s)
    if k>0:a,m=LN['good'];put(im,a,m,x,y,s,al=None if k>=1 else k)
def finished(t):
    a=c['fin'];q=t-a;im=LBG.copy();motes(im,t,50);br=.5-.5*math.cos(q*3.6);k=ss(q,.10,.65);d=np.hypot(XF-150,YF-250);g=(BMK<.34*k*np.clip(1.3-d/150,0,1));im[g]=u8(im[g]*.5+np.array([255,170,120])*.42);lungs(im,t,k,br=br)
    v,p=view(im,*keys(t,[(a,(150,250,1.35)),(a+.5,(150,240,1.12)),(c['makes'],(156,264,1.3))]));LB(v,t,a+.05,c['makes']-.03,'A FINISHED LUNG','HAS AN ANSWER',None,GR);return v
CEL_=ONE.cells
def soap(t):
    a=c['makes'];b=c['breaks'];s=c['stay'];e=c['but'];q=t-a;k=ss(t,a+.5,b+.3);rl=ss(t,b,b+.7);o=lp(.74,1.,ss(t,b+.1,s+.35))+.02*math.sin(t*2.4)+(.05*math.sin((t-s-.35)*14)*math.exp(-(t-s-.35)*5) if t>s+.35 else 0)
    im=ONE.draw(t,[o]+[.95]*7,[lp(1,0,rl)]+[lp(.35,0,rl)]*7,[k]+[k*.9]*7);motes(im,t,10,(255,220,130))
    if rl<1:handring(im,t,o,lambda i:t<b+.05+.05*i,8,pull=1-rl,off=[ss(t,b+.04*i,b+.35+.05*i) for i in range(8)],big='m')
    x,y,r=BIG
    for i in range(54):                       # gold beads leave the soap makers and line the film
        j=i%4;cx,cy,_=CEL_[j];z=q-.10-1.5*RN[i,0]
        if z<0:continue
        a0=math.atan2(cy-y,cx-x);a1=a0+(RN[i,1]-.5)*2.6;R=r*(o+(1-o)*(.24+.13*math.cos(3*a1)))-6-4*RN[i,2];u=ss(z,0,.55);R0=math.hypot(cx-x,cy-y)-8;aa=lp(a0,a1,u)+(.10*math.sin(t*1.5+i) if u>=1 else 0);RR=lp(R0,R,u);sp(im,SP['gold'][(3,4,5,4,7)[i%5]],x+math.cos(aa)*RR,y+math.sin(aa)*RR)
    v,p=view(im,*keys(t,[(a,(196,300,2.1)),(a+.7,(182,280,1.7)),(b,(152,258,1.16)),(e,(150,256,1.24))]))
    LB(v,t,a+.05,c['surf']-.03,'IT MAKES','A KIND OF SOAP',None,GD);LB(v,t,c['surf'],b-.03,'SURFACTANT','',None,GD);LB(v,t,b,s-.03,'THE SOAP','BREAKS THE PULL',None,GD);LB(v,t,s,e-.03,'THE BUBBLES','STAY OPEN',None,GR);return v
def weeks(t):
    a=c['but'];w=c['w34'];b=c['before'];e=c['out'];q=t-a;im=LBG.copy();motes(im,t,50)
    wk=lp(29,36,ss(t,a+.45,w+.75)) if t<b else lp(36,29,ss(t,b+.05,b+.42));lv=cl((wk-29)/7)**1.6;wy=lambda n:326-(n-29)/7*196
    lungs(im,t,ss(lv,.45,.95),94,240,.42,.5-.5*math.cos(q*4))
    x0,x1,y0,y1=174,208,112,340;im[y0-8:y1+8,x0-6:x1+7]=(4,16,24);im[y0-6:y1+6,x0-4:x1+5]=(190,226,226);im[y0-4:y1+4,x0-2:x1+3]=(6,28,36)
    yl=int(lp(y1+1,wy(36)-4,lv));ys=slice(min(yl,y1),y1+3)
    if yl<y1:
        v_=.55-.0016*(XF[ys,x0-1:x1+2]-x0)*8+.08*np.sin(XF[ys,x0-1:x1+2]/5+YF[ys,x0-1:x1+2]/7+t*4);S5=SOAP;bb=BMK[ys,x0-1:x1+2];im[ys,x0-1:x1+2]=S5[np.clip(np.floor(v_*5+(bb-.5)*.9),0,4).astype(int)];im[yl:yl+2,x0-1:x1+2]=(255,250,220)
        for i in range(12):
            y=y1-((t*40*(.6+RN[i,1])+RN[i,0]*300)%max(8,y1-yl));sp(im,SP['gold'][3],x0+5+RN[i,2]*26,y)
    im[y0-4:y1+4,x0+3:x0+6]=u8(im[y0-4:y1+4,x0+3:x0+6]*.5+118)
    hi=ss(t,w-.05,w+.25)
    if hi>0:
        y2,y3=int(wy(36)),int(wy(34));k=(BMK[y2:y3,x1+6:x1+48]<.75*hi);z=im[y2:y3,x1+6:x1+48];z[k]=(20,120,96)
    for n in range(29,37):
        y=int(wy(n));L=12 if n in(29,34,36) else 6;im[y-1:y+1,x1+6:x1+6+L]=(224,246,240)
        if n in(29,34,36):txt(im,(x1+22,y),str(n),VT(32),(255,226,130) if n>30 else (255,130,146),'lm',(4,20,28))
    y=int(wy(wk));P=[np.array([(x0-8,y),(x0-24,y-9),(x0-24,y+9)],np.int32)];cv2.polylines(im,P,True,(4,14,20),4);cv2.fillPoly(im,P,(255,92,112) if wk<33.8 else (96,232,190))
    v,p=view(im,*keys(t,[(a,(148,240,1.12)),(w,(152,236,1.18)),(b,(152,236,1.18)),(e,(156,244,1.24))]))
    if t>b+.4:
        x,y=p(230,wy(29));x0_=x-4;g_=int(2+1.5*math.sin((t-b)*7));cv2.rectangle(v,(x0_-g_,y-14-g_),(x0_+36+g_,y+13+g_),(20,8,20),4);cv2.rectangle(v,(x0_-g_,y-14-g_),(x0_+36+g_,y+13+g_),(255,92,112),2)
    x,y=p(191,92);txt(v,(x,y),'WEEKS',VT(32),(222,250,244),'mm',(4,20,28))
    LB(v,t,a+.05,w-.03,'NOT ENOUGH SOAP','UNTIL...',None,GD);LB(v,t,w,b-.03,'34 TO 36 WEEKS','',None,GR);LB(v,t,b,e-.03,'SHE CAME','BEFORE THE SOAP',None,CH);return v
ORD=[8,2,5,7,0,4,6,3,1]
def hersacs(t,k):
    """k 0 all open .. 1 collapsed, bubble by bubble"""
    return [1-.95*ss(k,ORD.index(i)/9*.75,ORD.index(i)/9*.75+.25) if ORD.index(i)<7 else 1-.12*k for i in range(9)]
def shand(im,t,op,al):
    for i,(x,y,r) in enumerate(B1):
        if op[i]<.28:continue
        for j in range(4):
            a=i*1.1+j*1.571+.7;R=r*op[i]-7;s=SP['wfs'][int(round((math.degrees(a)+90)/15))%24];sp(im,s,x+math.cos(a)*R,y+math.sin(a)*R,al)
def breaths(t):
    a=c['out'];cc=c['coll'];b=c['inn'];p_=c['peel'];e=c['bril']
    k=ss(t,cc-.15,cc+.62) if t<p_-.1 else 1-.80*cl((t-p_+.1)/(e-p_+.05))
    tr=.05*abs(math.sin(t*16)) if b+.25<t<p_ else 0
    op=hersacs(t,k);op=[o+(tr if o<.3 else 0) for o in op];n=sum(o>.5 for o in op)
    st=[(1-abs(o-.40)/.32 if t>b and .08<o<.72 else 0) for o in op];im=CL.draw(t,op,.55,0,strand=[cl(z) for z in st]);motes(im,t);shand(im,t,op,1. if t<b+.1 else .7)
    air(im,CL,t,-1 if t<b else 1,26,1.,1.3)
    for i,(x,y,r) in enumerate(B1):           # little puffs where one shuts
        kk=ORD.index(i)
        if kk<7 and t<b:
            ts=cc-.15+.77*(.75*kk/9+.20);z=t-ts
            if 0<z<.3:cv2.circle(im,(int(x),int(y)),int(lp(30,12,z/.3)),(190,226,255),1)
    s_=0;dx,dy=shake((t-cc+.15)%.12,1.6) if cc<t<cc+.6 else (0,0);z=keys(t,[(a,(150,236,1.5)),(a+.4,(150,250,1.14)),(cc,(150,250,1.14)),(b,(150,252,1.20)),(e,(150,250,1.14))]);v,p=view(im,z[0]+dx,z[1]+dy,z[2]);hud(v,t,n,a+.1)
    if cc<t<b:edge(v,(200,40,70))
    LB(v,t,a+.05,cc-.03,'EACH BREATH OUT','',None,AQ);LB(v,t,cc,b-.03,'BUBBLES COLLAPSE','',None,CH);LB(v,t,b,p_-.03,'EACH BREATH IN','',None,AQ);LB(v,t,p_,e-.03,'PEELS THEM','OPEN AGAIN',None,AQ);return v
def bril(t):
    a=c['bril'];im=ward(t,'f%d'%frame_g(t,c['half']-.05,1.6));v,p=view(im,*keys(t,[(a,(150,240,1.2)),(c['half']-.3,(152,300,1.7)),(c['half'],(BB['f5']['mouth'][0],BB['f5']['mouth'][1],3.4))]));LB(v,t,a+.05,c['half']-.03,'BUT SHE DOES','SOMETHING CLEVER',None,GD);return v
def throat(t):
    a=c['half'];b=c['against'];e=c['keeps'];k=ss(t,a+.35,b-.1);j=.35*math.sin(t*40)*(t>b);D=TH_[int(round(cl(k*5/8+j/8)*8))];im=D['im'].copy()
    out=t>b
    for i in range(30 if out else 20):        # breath: down before, squeezed out after
        z=(RN[i,0]+t*(.95 if out else 1.3)*(.8+.4*RN[i,1]))%1
        if not out:z=1-z
        an=RN[i,2]*6.28;w=lp(.10,1,z**1.6);wx=(lp(38,17,k) if z<.35 else lp(lp(38,17,k),95,(z-.35)/.65));x=150+math.cos(an)*wx*w*.8;y=252+math.sin(an)*(58 if z<.35 else 95)*w*.8;sp(im,SP['air'][2 if z<.4 else 3],x,y,1 if z<.8 else (1-z)*5)
    if out:
        q=(t-b)%.55
        for d in(0,.27):
            z=((t-b)+d)%.55/.55;r=20+95*z;cv2.ellipse(im,(150,250),(int(r*.9),int(r)),0,0,360,(60,16,40),3);cv2.ellipse(im,(150,250),(int(r*.9),int(r)),0,0,360,(255,232,150),1)
    v,p=view(im,*keys(t,[(a,(150,260,2.2)),(a+.4,(150,268,1.26)),(b,(150,262,1.40)),(e,(150,256,1.62))]));LB(v,t,a+.05,b-.03,'SHE HALF CLOSES','HER THROAT',None,GD);LB(v,t,b,e-.03,'AND BREATHES OUT','AGAINST IT',None,GD);return v
WL2=hx('30061e 5c1036 901e4e bc3a66 dc6484 f2949c fcc4bc ffe8de')
def gate(im,t,k):
    """the half-shut door on top of the pipe: two pale cords in side view"""
    for g in(-1,1):
        x0=150+g*14;P=np.array([(x0+g*7,58),(x0,62),(150+g*lp(11,3,k),80+.8*math.sin(t*34+g)),(150+g*lp(11,3,k),88+.8*math.sin(t*34+g)),(x0,104),(x0+g*7,108)]).round().astype(np.int32);cv2.fillPoly(im,[P],(236,222,204));cv2.polylines(im,[P],True,(44,6,26),2);cv2.line(im,tuple(int(q) for q in P[1]+[-g*2,3]),tuple(int(q) for q in P[2]+[g*3,-1]),(255,252,240),2)
def pressure(t):
    a=c['keeps'];e=c['sound'];q=t-a;ko=.20+.22*ss(q,.2,1.3);op=hersacs(t,ko);n=sum(o>.5 for o in op);im=CL.draw(t,op,.5,0,bulge=.8+.3*math.sin(t*9));motes(im,t);shand(im,t,op,.8);gate(im,t,1)
    for i in range(34):                        # held air: crowded under the door, only a little slips out
        y=100+RN[i,0]*160;y+=5*math.sin(t*4+i);x=150+(RN[i,1]-.5)*13;sp(im,SP['air'][3 if i%3 else 2],x+1.5*math.sin(t*7+i*2),y)
    for i in range(4):z=(t*1.3+i/4)%1;sp(im,SP['air'][2],150+2*math.sin(i+t*6),lp(92,20,z),1-z)
    for j,(x,y,r) in enumerate([(S0[0],S0[1],S0[2])]):
        for i in range(8):an=i/8*6.283+.39;R=17+8*((t*1.5)%1);arrow(im,x+math.cos(an)*R,y+math.sin(an)*R,math.cos(an),math.sin(an),.62)
    v,p=view(im,*keys(t,[(a,(150,100,2.1)),(a+.5,(150,203,1.13)),(e,(150,205,1.15))]));hud(v,t,n);LB(v,t,a+.05,e-.03,'THAT KEEPS A','LITTLE PRESSURE',None,GD);return v
def arrow(im,x,y,dx,dy,s=1.,col=(255,226,120)):
    p=lambda a,b:(x+(a*dx-b*dy)*s,y+(a*dy+b*dx)*s);q=[np.array([p(10,0),p(0,-8),p(0,-3),p(-9,-3),p(-9,3),p(0,3),p(0,8)]).round().astype(np.int32)];cv2.polylines(im,q,True,(20,20,40),4);cv2.fillPoly(im,q,col)
def cry(t):
    a=c['sound'];k=c['cry'];x_=c['crying'];e=c['hold'];t_[0]=t;im,m=facesc(t,a+.10,1.45,1,True,190);v,p=view(im,*keys(t,[(a,(150,262,1.22)),(k,(150,266,1.30)),(e,(150,262,1.36))]));LB(v,t,a+.05,k-.03,'AND IT MAKES','THAT SOUND',None,CH)
    if k<=t<e:
        q=card(v,t-k,"SHE'S JUST",'CRYING',60)
        if t>x_:cross(v,t-x_,*q)
    return v
def holding(t):
    a=c['hold'];e=c['take'];t_[0]=t;f=frame_g(t,a+.35,1.4);im=ward(t,'w%d'%f);x,y=BB['w0']['chest'];r=lp(20,66,ss(t,a,a+.3));win(im,x,y,r,t,0,1-abs(f-4)/5,.38*r/66);mx,my=BB['w0']['mouth'];ringq(im,mx,my,t-a-.35,110,3)
    for i in range(6):an=i/6*6.283+.5;R=24+8*((t*1.4)%1);arrow(im,x+math.cos(an)*R,y+math.sin(an)*R,math.cos(an),math.sin(an),.6)
    glassbox(im,t);v,p=view(im,*keys(t,[(a,(x+8,y-10,1.75)),(e,(150,232,1.22))]));LB(v,t,a+.05,e-.03,'SHE HOLDS UP','HER OWN LUNGS',None,GD);return v
GI,GM=SP['gear'];HI,HMM=SP['hand']
_K=np.arange(H)[:,None]*0+1
def ghand(im,x,y,rot=0.,sc=1.):
    """gloved hand with a blue sleeve; x,y = where the fingertips are"""
    h,w=HMM.shape;A=cv2.getRotationMatrix2D((20,85),rot,sc);A[0,2]+=x-20;A[1,2]+=y-85;a=cv2.warpAffine(HI,A,(W,H),flags=0);m=cv2.warpAffine(HMM.astype(np.uint8),A,(W,H),flags=0)>0
    s=np.roll(np.roll(m,9,0),6,1)&~m;im[s]=(im[s]*.6).astype(np.uint8);o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;im[o]=(8,34,34);im[m]=a[m]
    ca,sa=math.cos(math.radians(-rot)),math.sin(math.radians(-rot));ux=(XF-x)*ca+(YF-y)*sa;uy=-(XF-x)*sa+(YF-y)*ca;L=(ux*.86+uy*.51)/sc;cr=(-ux*.51+uy*.86)/sc;k=(L>236+2*np.sin(cr*.3))&(np.abs(cr-6)<44)
    v=.62-.007*cr+.07*np.sin(L*.22+cr*.05)+.03*N3;P=hx('0a1440 16266a 26409a 4064c4 6c90e0 a4c0f4 dceafe');q=cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0;im[q]=(6,10,34);im[k]=lut(P,np.where(k,v,0))[k]
def takeover(t):
    a=c['take'];g=c['gentle'];e=c['cpap'];t_[0]=t;on=ss(t,a+.05,a+.62);nx,ny=SP['nose'];d=int((1-on)*-150);i=int(((t-g)*.55%1)*6)
    if on<.99:
        im=ward(t,'f%d'%(0 if t>a+.4 else 1))
        s=np.roll(GM,d,0);s[:max(0,0)]=False
        if d<0:s[d:]=False
        q=np.roll(GI,d,0);o=cv2.dilate(s.astype(np.uint8),np.ones((3,3)))>0;im[o]=(24,10,26);im[s]=q[s];ghand(im,nx+16,ny+d+8)
    else:
        im=ward(t,'cf%d'%i);w=ss(t,a+.75,a+1.2)
        if w<1:ghand(im,nx+16+170*w,ny+8+150*w)
        if t>g:                                # soft steady arrows along both tubes into the nose
            for P in(HPL,HPR):
                for j in range(5):
                    u=((t*.45+j/5)%1);A=at(P,u);B_=at(P,min(1,u+.03));dd=B_-A;n=np.hypot(*dd)+1e-6
                    if u<.97:arrow(im,A[0],A[1],dd[0]/n,dd[1]/n,.95,(150,240,255))
    v,p=view(im,*keys(t,[(a,(150,250,1.14)),(g,(152,262,1.24)),(e,(nx,ny-6,1.56))]));LB(v,t,a+.04,g-.03,'SO TAKE OVER','',None,GR,);LB(v,t,g,e-.03,'GENTLE PRESSURE','THROUGH THE NOSE',None,AQ);return v
import bisect
def _hp():
    sys.path.insert(0,ME);from r3 import rotm
    from scipy.interpolate import CubicSpline
    R=rotm(8,12,-13);o=[]
    for g in(-1,1):
        q=CubicSpline(np.arange(8),np.array([(g*.22,-.455,1.16),(g*.56,-.42,1.03),(g*.86,-.14,.74),(g*1.04,.28,.50),(g*.98,.75,.62),(g*.72,1.25,.60),(g*.5,1.75,.30),(g*.42,2.6,.1)]))(np.linspace(0,5.6,60))@R.T;o.append(np.stack([(q[:,0]+.02)*150+150,260-(q[:,1]+.50)*150],1)[::-1])
    return o
HPL,HPR=_hp()
def cpapin(t):
    a=c['cpap'];e=c['needs'];q=t-a;k=.42*(1-ss(q,.15,1.15));op=[min(1,o+.02*math.sin(t*2+i)) for i,o in enumerate(hersacs(t,k))];n=sum(o>.5 for o in op);im=CL.draw(t,op,.42,0,bulge=1.2*ss(q,0,.5));motes(im,t);air(im,CL,t,1,40,1.,.8)
    for i in range(3):u=((t*.7+i/3)%1);arrow(im,150,lp(20,230,u),0,1,1.,(150,240,255))
    for i in range(9):
        if op[i]>.6:x,y,r=B1[i];an=math.atan2(y-S0[1],x-150) if i>3 else (math.pi if x<150 else 0);R=6+5*math.sin(t*3);arrow(im,x+math.cos(an)*R,y+math.sin(an)*R,math.cos(an),math.sin(an),.75,(150,240,255))
    v,p=view(im,*keys(t,[(a,(150,80,2.)),(a+.5,(150,248,1.14)),(e,(150,250,1.20))]));hud(v,t,n);LB(v,t,a+.05,e-.03,'CPAP','HOLDS THEM OPEN',None,AQ);return v
TR=LN['tr'];SD=[np.array([TR[-1],(175,213),(205,226),(213,262),(232,293),(228,325)]),np.array([TR[-1],(126,193),(95,266),(97,296),(99,327)]),np.array([TR[-1],(126,193),(104,176),(96,150)]),np.array([TR[-1],(175,213),(205,226),(224,190),(228,160)])]
def drops(t):
    a=c['needs'];s=c['surf2'];i_=c['into'];e=c['quest'];q=t-a
    if t<i_+.10:
        im=LBG.copy();motes(im,t,40);dy=60;gd=ss(t,s+.5,i_+.3)
        sm=np.zeros((H,W,3),np.uint8);M_=np.zeros((H,W),bool);l,m=LN['bad'];g_,_=LN['good'];tr,tm=LN['tree'];sm[dy:dy+420]=l;M_[dy:dy+420]=m;k=M_&(BMK<.42);im[k]=u8(sm[k]*.72)
        s2=np.zeros((H,W,3),np.uint8);M2=np.zeros((H,W),bool);s2[dy:dy+420]=tr;M2[dy:dy+420]=tm;im[M2]=s2[M2]
        tip=lp(-10,TR[4][1]+dy,ss(t,a+.1,s-.05));k=(np.abs(XF-150)<4)&(YF<tip);im[k]=(8,34,50);k=(np.abs(XF-150)<2.5)&(YF<tip-1);im[k]=(196,238,240);k=(np.abs(XF-149)<.8)&(YF<tip-1);im[k]=255
        if t>s-.1:
            for i in range(9):u=((t*1.5+i/9)%1);sp(im,SP['gold'][3],150,u*tip)
            for i in range(80):
                z=(t-s+.05)-.95*RN[i,0]
                if z<0:continue
                P=SD[i%4];L1=.45;off=(RN[i,1]-.5)*9
                if z<L1:x,y=at(TR[4:],z/L1)
                else:x,y=at(P,min(1,(z-L1)/.7*(.6+.5*RN[i,2])));
                sp(im,SP['gold'][(3,4,5)[i%3]],x+off,y+dy+(RN[i,3]-.5)*7)
        v,p=view(im,*keys(t,[(a,(150,170,1.5)),(s,(150,200,1.5)),(i_,(150,290,1.24))]));LB(v,t,a+.05,s-.03,'WHEN SHE','NEEDS IT',None,GD);LB(v,t,s,i_+.07,'SURFACTANT','',None,GD);return v
    q=t-i_-.10;k=ss(q,.0,.55);im=CL.draw(t,[1+.02*math.sin(t*3+i) for i in range(9)],.42*(1-k),k);motes(im,t,30,(255,220,130))
    for i in range(60):
        z=q-.5*RN[i,0]
        if z<-.2:continue
        x,y,r=B1[i%9];an=RN[i,1]*6.28;u=ss(z,-.2,.4);tx,ty=x+math.cos(an)*(r-5),y+math.sin(an)*(r-5);mx_,my_=150,y-10 if y<200 else S0[1];x_,y_=(lp(150,mx_,u*2),lp(-20,my_,u*2)) if u<.5 else (lp(mx_,tx,u*2-1),lp(my_,ty,u*2-1));sp(im,SP['gold'][(3,4,5)[i%3]],x_,y_)
    v,p=view(im,*keys(t,[(i_+.1,(150,150,1.6)),(i_+.5,(150,248,1.14)),(e,(150,250,1.20))]));hud(v,t,9,-9,k);LB(v,t,i_+.12,e-.03,'STRAIGHT INTO','THE LUNGS',None,GD);return v
def end(t):
    a=c['quest'];b=c['can'];q=t-a;i=int((q*.55%1)*6);im=ward(t,'cw%d'%i);w=ss(t,b-.25,b+.35);t_[0]=t
    mx,my=BB['w0']['mouth'];z=(q-.35)
    if 0<z<1.1:                                # the old grunt, now a question
        r=int(12+26*ss(z,0,.35));al=1-ss(z,.8,1.1)
        x,y=98,128
        if al>.3:cv2.circle(im,(x,y),r,(40,16,50),4);cv2.circle(im,(x,y),r,(255,232,150),2)
        if r>24 and al>.3:txt(im,(x+1,y+1),'?',VT(48),(255,240,190),'mm',(40,16,50))
    if w>0:ghand(im,lp(330,150,w),lp(420,298,w)+1.5*math.sin(t*2.2),-4,.92)
    glassbox(im,t);v,p=view(im,*keys(t,[(a,(156,190,1.45)),(b,(150,236,1.18)),(LOOP,(156,232,1.26))]));LB(v,t,a+.05,b-.03,'EVERY GRUNT','WAS A QUESTION',None,GD);LB(v,t,b,LOOP-.03,'CAN SOMEBODY','HOLD THIS?',None,GR);return v
def loop(t):
    q=t-DUR;im=ward(t,'w%d'%(2 if q<-.2 else 3));glassbox(im,q);mx,my=BB['w0']['mouth'];return view(im,mx+2,my+26,lp(1.8,2.05,ss(t,LOOP,DUR)))[0]
SC=[('grunts',hook),('her',grunt2),('every',bubbles1),('fin',wet),('makes',finished),('but',soap),('out',weeks),('bril',breaths),('half',bril),('keeps',throat),('sound',pressure),('hold',cry),('take',holding),('cpap',takeover),('needs',cpapin),('quest',drops)]
def frame(t):
    t_[0]=t
    for k,f in SC:
        if t<c[k]:v=f(t);break
    else:v=end(t) if t<LOOP else loop(t)
    return cuts(v,t,C,CUTS)
if __name__=='__main__':main('soapbubbles',frame,DUR,sys.argv)
