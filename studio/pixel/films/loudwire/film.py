"""The camera found nothing. The pain is real. The wire between gut and brain is turned up too loud."""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/loudwire']
from scen import *
from scen import _xx,_yy
C,DUR=cues('loudwire',dict(blood=('the blood',0,-.06),bent=('and shes',0,-.10),who=('whos right',0,-.05),both=('both of',0,-.08),watch=('watch this',0,-.10),gas=('its just',0,-.05),str=('it stretches',0,-.06),nerve=('the nerve',0,-.08),brain=('and the brain',0,-.05),you=('that happens',0,-.10),same=('the same',0,-.10),size=('same size',0,-.05),here=('but here',0,-.10),scream=('the nerve doesnt',0,-.08),shout=('it screams',0,.10),rush=('and her bowel',0,-.10),stall=('or it',0,.02),loose=('loose one',0,-.08),stones=('stones the',0,-.08),head=('so is',0,-.10),no=('no',0,-.04),wire=('its in',0,.30),cam=('and a camera',0,-.10),hear=('but you',0,-.10),months=('months of',0,-.10),toilet=('tied to',0,-.06),stools=('and stools',0,-.06),ibs=('thats irritable',0,-.10),real=('a real',0,-.05),first=('first rule',0,-.10),coe=('out',0,.10),infl=('and inflammation',0,-.05),fl=('blood weight',0,-.10),wt=('weight loss',0,-.05),fifty=('starting after',0,-.05),night=('or it',1,-.06),look=('look again',0,-.05),turn=('then turn',0,-.10),meals=('regular meals',0,-.10),oats=('oats',0,-.10),bran=('not bran',0,-.05),med=('a medicine',0,-.10),right=('the camera was',0,-.10),she=('so was',0,-.10)),tail=1.05)
c=C;END=DUR-.34;GOLD_=(236,170,40);TEA=(20,150,138)
_q=np.array(PPL['q']);MON=(float(_q[:,0].mean()),float(_q[:,1].mean()))                                              # monitor centre on the room canvas
ZIN=(*MON,4.5)
def add(a,b):return [i+j for i,j in zip(a,b)]
def finder(v,t,k=1.):
    """camera marks at the edge of the picture"""
    if k<=0:return
    o=int(26*(1-k))
    for x,sx in((16-o,1),(253+o,-1)):
        for y,sy in((30-o,1),(338+o,-1)):
            for w_,cc in((5,(18,10,20)),(2,(255,250,236))):cv2.line(v,(x,y),(x+sx*22,y),cc,w_);cv2.line(v,(x,y),(x,y+sy*22),cc,w_)
    if int(t*2.5)%2==0:cv2.circle(v,(36-o,50-o),7,(30,6,12),-1);cv2.circle(v,(36-o,50-o),5,(240,44,56),-1)
def rock(t):return [0,1,2,1][int(t*3.6)%4]
def hud(v,t,val):panel(v,111,26,'VOLUME',val,t,150)
# ---------------------------------------------------------------- the room
def hook(t):
    T=t;tk=ss(t,.12,.24)*(.0) + max(0,t-.16)
    if t<c['bent']:
        dx,dy=shake(t-.30,5);z=keys(t,[(0,ZIN),(.9,(MON[0],MON[1],3.6)),(c['bent']-.35,(MON[0],MON[1],3.2)),(c['bent'],(MON[0]-4,MON[1]+30,2.4))]);v,p,q=room(t,add(z,(dx/3,dy/3,0)),'wide',rock(t),None)
        if t>c['blood']-.05:                               # the blood tube drops in beside it, also ticked
            u=ss(t,c['blood']-.05,c['blood']+.22);b=.0 if u<1 else 5*math.exp(-(t-c['blood']-.22)*7)*math.sin((t-c['blood'])*30);puts(v,PR['tube'],196,int(lp(-200,196,u)+b),1.05,7+2*math.sin(t*2),sh=8);tick(v,212,150,t-c['blood']-.55,1.5)
        finder(v,t,1-ss(t,c['blood']-.1,c['blood']+.1));tick(v,206,86,(t-.16)*(t<c['blood']+.2),2.6);LB(v,t,.04,c['blood']-.04,'THE CAMERA','FOUND NOTHING',None,TEA);LB(v,t,c['blood'],c['bent']-.04,'THE BLOOD TESTS','FOUND NOTHING',None,TEA);return v
    if t<c['who']:
        a=c['bent'];dx,dy=shake(t-a-.42,5);z=keys(t,[(a,(MON[0]-4,MON[1]+30,2.4)),(a+.42,(152,214,1.12)),(c['who'],(150,226,1.24))]);v,p,q=room(t,add(z,(dx,dy,0)),'wide',rock(t),9);LB(v,t,a+.16,c['who']-.03,"SHE'S STILL",'BENT DOUBLE');throb(v,p,t,(146,306));return v
    if t<c['both']:
        a=c['who'];im=PPL['cm'][[0,1,0,2][int((t-a)*5)%4]]['im'];v,p=view(im,*keys(t,[(a,(120,226,1.36)),(c['both'],(112,216,1.62))]));LB(v,t,a+.01,c['both']-.03,"WHO'S RIGHT?",'');return v
    a=c['both'];z=keys(t,[(a,(152,214,1.12)),(a+.50,(152,216,1.13)),(c['watch']+.02,(146,300,4.2))]);v,p,q=room(t,z,'wide',rock(t),t-a-.06);x,y=p(170,232)
    if t<a+.75:tick(v,min(x+44,226),y,t-a-.30,2.2)
    LB(v,t,a+.02,c['watch']-.12,'BOTH OF THEM','',None,TEA);return v
def throb(v,p,t,at,c_=(255,110,90)):
    x,y=p(*at)
    for r in range(3):
        q=(t*1.3+r/3)%1;R=int(14+46*q);cl_=(c_ if q<.6 else (170,60,80));cv2.ellipse(v,(x,y),(R,int(R*.62)),0,200,340,cl_,2)
# ---------------------------------------------------------------- one bubble, one wire, one brain (tall canvas)
BYC=596;R0=36;XW=150
def tall(t,bx,hot=0.,calm=None,glim=0.,meas=0.,R=30):
    im=backdrop(780,300,t,hot,((330,1.),(486,.8)));s=bowel(im,BYC,R0,t,[(bx,R)] if bx is not None else (),hot=hot);y0=BYC-s['rr'][XW]+3*math.sin(XW/60.);P=path([(XW,y0),(143,500),(162,440),(146,370),(158,300),(157,262)]);wire(im,P,t,hot,9,calm);brain(im,'big',150,150,t,hot,glim);return im,s
def measure(v,p,s,bx,k,y=BYC,lab=False):
    """arrowed line across the lumen at the bubble"""
    if k<=0:return
    j=int(cl(bx,0,299));yc=y+3*math.sin(bx/60.);r=s['r'][j]*k;x0,a=p(bx+46,yc-r);x1,b=p(bx+46,yc+r);a,b=int(a),int(b)
    for w_,cc in((5,(18,14,24)),(2,(255,250,230))):
        cv2.line(v,(x0,a),(x0,b),cc,w_)
        for yy in(a,b):cv2.line(v,(x0-6,yy),(x0+6,yy),cc,w_)
def bubx(t):
    """where the bubble is while it rolls through"""
    a=c['watch'];return keys(t,[(a-.05,(-34,)),(a+.75,(96,)),(c['str'],(128,)),(c['nerve']+.2,(154,)),(c['you'],(190,)),(c['you']+1.2,(330,))])[0]
def quiet(t):
    a,s_,n,b,y=c['watch'],c['str'],c['nerve'],c['brain'],c['you'];bx=bubx(t);pc=(t-n-.05)/(b+.35-n) if t>n else None;gl=ss(t,b+.25,b+.40)*(1-ss(t,b+.55,b+1.0));im,s=tall(t,bx,0.,pc,gl,R=30+0*ss(t,s_,s_+.4))
    if t>y:
        for i in range(3):
            q=bx-90-70*i
            if q>-30:pass
    z=keys(t,[(a,(110,BYC,2.4)),(a+.7,(120,BYC,1.75)),(s_,(150,BYC-6,1.75)),(n-.05,(160,BYC-10,1.9)),(n+.25,(152,500,1.5)),(b+.25,(154,214,1.22)),(y,(152,196,1.16))]);v,p=viewL(im,*z)
    measure(v,p,s,bx,ss(t,s_+.05,s_+.35)*(1-ss(t,n-.15,n)))
    if t>s_:hud(v,t,2)
    LB(v,t,a+.02,c['gas']-.03,'WATCH','THIS BUBBLE',None,BLU);LB(v,t,c['gas'],s_-.04,"IT'S JUST GAS",'',None,BLU);LB(v,t,s_,n-.04,'IT STRETCHES','THE BOWEL',None,GOLD_);LB(v,t,n,b-.02,'THE NERVE','WHISPERS',None,GOLD_);LB(v,t,b,y-.04,'THE BRAIN','IGNORES IT',None,TEA);return v
# ---------------------------------------------------------------- YOU | HER
HC=300
def half(t,bx,hot,val,name,k=1.,fill=None,flow=0.,tk=0.):
    """one side of the split, 135 x 480"""
    im=backdrop(480,135,t+(9 if hot else 0),hot,((214,.8),));s=bowel(im,HC,25,t,bx,hot=hot,off=82,th=1.35,fill=fill,flow=flow,bend=2.);xw=62;j=xw;y0=s['c'][j]-s['rr'][j];P=path([(xw,y0),(58,226),(70,204),(67,180)],40);pc=None
    if not hot and bx:pc=(bx[0][0]+10)/110 if len(bx)==1 else (t*.7)%1
    wire(im,P,t,hot,7,pc);brain(im,'small',67,128,t,hot,.0);panel(im,5,24,name,val,t,125)
    return im,s
def split(t,wide_=False):
    a,s_,h=c['you'],c['same'],c['here']
    if t<s_-1e-6 or wide_:                                 # all day long, in you: bubbles keep passing
        bx=[(((t-a)*95+i*78)%234-40,21-3*(i%2)) for i in range(3)];L,_=half(t,bx,0,2,'YOU');im=np.zeros((VH,VW,3),np.uint8);wide=backdrop(520,300,t,0,((214,.8),));bb=[(((t-a)*110+i*118)%360-30,24-4*(i%2)) for i in range(3)];s=bowel(wide,330,27,t,bb,th=1.25);y0=s['c'][150]-s['rr'][150];wire(wide,path([(150,y0),(145,250),(155,226),(152,204)],40),t,0,8,(t*.8)%1);brain(wide,'small',152,152,t,0,0,1.0);v,p=view(wide,*keys(t,[(a,(150,262,1.34)),(s_,(150,262,1.12))]));panel(v,72,26,'YOU',2,t,125);clock(v,38,100,(t-a)/(s_-a)*2.2);LB(v,t,a+.02,s_-.04,'THAT HAPPENS','IN YOU ALL DAY',None,TEA);return v
    u=ss(t,s_-.02,s_+.24);bx=lp(-26,66,ss(t,s_+.15,c['size']+.1));hv=lp(2,9,ss(t,h+.35,c['scream']-.1));hot=ss(t,c['scream']-.02,c['scream']+.25) if t>c['scream']-.02 else 0.
    if t>c['scream']:bx=66+2*math.sin(t*3)
    L,sl=half(t,[(bx,21)],0,2,'YOU');Rr,sr=half(t,[(bx,21)],hot,2 if t<c['here'] else 9,'HER');o=int(lp(135,0,u))
    v=split(s_-.02,True) if o>0 else np.zeros((VH,VW,3),np.uint8);v[:,:135-o]=L[:,o:];v[:,135+o:]=Rr[:,:135-o]
    dx=int(round(2*hot*math.sin(t*55)))
    if dx:v[:,135:]=np.roll(v[:,135:],dx,1)
    
    for X in {134-o,134+o}:v[:,max(0,X-2):X+3]=(14,10,20);v[:,max(0,X):X+1]=(246,240,224)
    if t>c['size']-.05 and t<h:                            # the same width on both sides
        k=ss(t,c['size']-.05,c['size']+.2)
        for x0,s in((0,sl),(135,sr)):
            j=int(bx);r=s['r'][j]*k;yy=[int(s['c'][j]-r),int(s['c'][j]+r)]
            for w_,cc in((5,(18,14,24)),(2,(255,250,230))):
                cv2.line(v,(x0+j+34,yy[0]),(x0+j+34,yy[1]),cc,w_);[cv2.line(v,(x0+j+28,y),(x0+j+40,y),cc,w_) for y in yy]
        if t>c['size']+.25:txt(v,(135,HC),'=',VT(48),(255,250,230),'mm',(18,14,24))
    if hot>0 and int(t*9)%2:e=v[:,137:];q=(np.arange(133)>120)[None]|(np.arange(VH)<8)[:,None]|(np.arange(VH)>VH-9)[:,None];q=q&(BY[:VH,:133]<.5);e[q]=(240,50,56)
    LB(v,t,s_+.02,c['size']-.04,'THE SAME BUBBLE','IN HER',None,BLU);LB(v,t,c['size'],h-.05,'SAME SIZE','',None,BLU);LB(v,t,c['scream'],c['shout']-.03,"THE NERVE DOESN'T",'WHISPER',None,GOLD_);LB(v,t,c['shout'],c['rush']-.04,'IT SCREAMS','')
    return v
def clock(v,x,y,k,r=22):
    cv2.circle(v,(x+3,y+4),r+3,(6,6,12),-1);cv2.circle(v,(x,y),r+3,(20,14,26),-1);cv2.circle(v,(x,y),r+1,(244,238,222),-1)
    for i in range(12):a=i*math.pi/6;v[int(y+math.sin(a)*(r-3)),int(x+math.cos(a)*(r-3))]=(60,50,70)
    for a,l,w in((k*2*math.pi,r-5,2),(k*2*math.pi/12+.6,r-11,3)):cv2.line(v,(x,y),(int(x+math.sin(a)*l),int(y-math.cos(a)*l)),(40,30,56) if w==3 else (214,50,60),w)
def knob(t):
    a=c['here'];val=lp(2,9,ss(t,a+.40,c['scream']-.30));val+=.10*math.sin(t*50)*(val>8);im=bigdial(t,val);dx,dy=shake(t-c['scream']+.32,5);z=1.0+.10*ss(t,a+.4,c['scream']);v,p=viewL(im,135+dx,236+dy,z)
    if val>6:
        for r in range(4):
            q=(t*1.9+r/4)%1;cv2.ellipse(v,(135,240),(int(100+80*q),)*2,0,0,360,LC(val/10) if q<.6 else (120,40,50),2)
    if val>8 and int(t*10)%2:edge(v,(240,50,56))
    LB(v,t,a+.02,c['scream']-.04,'IN HER, THE VOLUME','IS TURNED UP') if 0 else LB(v,t,a+.02,c['scream']-.04,'HER VOLUME','IS TURNED UP');return v
# ---------------------------------------------------------------- rush and stall
CBG=backdrop(520,300,0.,1.)
def colon(t):
    a,s_=c['rush'],c['stall'];im=CBG.copy();st=t>=s_;n=6.;q=(t-a)*(2.6 if not st else 0)+ (0 if not st else (s_-a)*2.6);ph=(COLW*n-q)%1;a_=COLIM.copy();sq=np.exp(-((ph-.5)/.13)**2)
    # contents move under the wall as warm swellings, squeezes run ahead of them
    k=(BY[:H,:W]<sq*(1.15 if st else .80))&COLMK;col=np.array([255,214,120]) if not st else np.array([58,26,14]);a_[k]=u8(a_[k]*.36+col*.66);sq2=np.exp(-((ph-.86)/.05)**2);k=(BY[:H,:W]<sq2*.9)&COLMK
    if not st:a_[k]=u8(a_[k]*.4+np.array([255,246,226])*.6)
    jx=0 if st else 1.6*math.sin(t*46);y=262;m=COLMK;g=cv2.distanceTransform((~m).astype(np.uint8),cv2.DIST_L2,3);k=(BY[:H,:W]<(.55 if not st else .28)*np.exp(-g/10.)-.04);im[k]=u8(im[k]*.4+(np.array([255,120,60]) if not st else np.array([90,90,170]))*.55);puts(im,dict(im=a_,m=m),150+jx,260,1.)
    dx,dy=shake(t-s_,7);v,p=view(im,*add(keys(t,[(a,(150,240,1.35)),(s_-.05,(150,262,1.14)),(s_,(150,262,1.14)),(c['loose'],(150,300,1.35))]),(dx,dy,0)))
    if not st:
        for i in range(9):y_=int(RR[i,0]*VH);x_=int(VW+40-((t*620+RR[i,1]*400)%(VW+90)));cv2.line(v,(x_,y_),(x_+30,y_),(255,190,130),1)
    hud(v,t,9);LB(v,t,a+.02,s_-.02,'HER BOWEL','RUSHES',None,GOLD_);LB(v,t,s_,c['loose']-.03,'OR IT STALLS','',None,(110,90,190));return v
def week(v,t,t0,s,x=14,y=80):
    q=(t-t0)/.16;w,h=88,72;v[y+4:y+h+4,x+4:x+w+4]=(8,6,14);v[y-2:y+h+2,x-2:x+w+2]=(18,14,24);v[y:y+h,x:x+w]=(246,240,224);v[y:y+26,x:x+w]=(206,56,66);txt(v,(x+w//2,y+13),'WEEK',VT(32),(255,246,230),'mm');txt(v,(x+w//2,y+50),s,VT(48),(22,18,30),'mm')
    for i in(-22,22):cv2.rectangle(v,(x+w//2+i-2,y-7),(x+w//2+i+2,y+5),(30,24,40),-1)
    if 0<=q<1:hh=int((h-26)*(1-q));v[y+26:y+26+hh,x:x+w]=(226,216,196)
def stool(t):
    a,b=c['loose'],c['stones'];hd=t>=b;im=backdrop(520,300,t,1.,((150,.9),));bowel(im,268,40,t,(), 'hard' if hd else 'loose',(t-a)*230,hot=.6,th=1.);dx,dy=shake(t-b,6) if hd else (1.2*math.sin(t*40),0);v,p=view(im,*add(keys(t,[(a,(150,268,1.5)),(b-.02,(150,268,1.3)),(b,(140,268,1.3)),(c['head'],(150,268,1.42))]),(dx,dy,0)));hud(v,t,9);week(v,t,b if hd else a,'2' if hd else '1',14,84);LB(v,t,a+.02,b-.03,'LOOSE','ONE WEEK',None,GOLD_);LB(v,t,b,c['head']-.04,'STONES','THE NEXT',None,(150,100,50));return v
# ---------------------------------------------------------------- not in her head: in the wire
def inhead(t):
    a,n=c['head'],c['no'];im=backdrop(520,300,t,0,((120,1),(420,1)));brain(im,'big',150,190,t,0,0);dx,dy=shake(t-n-.02,7);v,p=view(im,*add(keys(t,[(a,(150,200,1.5)),(n,(150,226,1.2)),(c['wire'],(150,236,1.14))]),(dx,dy,0)));z=card(v,t-a,"IT'S ALL IN",'HER HEAD?',316);cross(v,t-n,*z)
    if n<t<n+.4 and int(t*8)%2:edge(v,(224,30,50))
    return v
BOD=AN['body'];GBK=backdrop(520,300,3.,0.)
def ghost(t):
    a,b=c['wire'],c['cam'];im=GBK.copy();puts(im,BOD,150,260);hot=ss(t,a+.05,a+.3)
    puts(im,BOD['col'],150,260);k=BOD['col']['m']&(BY[:H,:W]<.35+.2*math.sin(t*8));im[k]=u8(im[k]*.8+np.array([60,30,10]));P=path(BOD['wire'],70);wire(im,P,t,hot,6);puts(im,BOD['br'],150+math.sin(t*50)*.6,260)
    for m_,j in((BOD['col']['m'],.5),(BOD['br']['m'],0)):
        pass
    v,p=view(im,*keys(t,[(a,(150,410,2.0)),(a+.55,(150,400,2.0)),(a+1.25,(152,170,2.0)),(b-.45,(150,250,1.14)),(b,(150,262,1.12))]))
    if t>b-.95:
        k=ss(t,b-.95,b-.7);x,y0=p(BOD['wire'][-1][0]+34,BOD['wire'][-1][1]+20);y1=p(0,BOD['wire'][0][1])[1];ym=(y0+y1)//2
        for w_,cc in((6,(18,14,24)),(3,(255,236,150))):cv2.line(v,(x+22,ym-int((ym-y0)*k)),(x+22,ym+int((y1-ym)*k)),cc,w_);[cv2.line(v,(x+14,yy),(x+22,yy),cc,w_) for yy in(ym-int((ym-y0)*k),ym+int((y1-ym)*k))]
    hud(v,t,9);LB(v,t,a+.02,a+1.0,"IT'S IN",'THE WIRE',None,GOLD_);LB(v,t,a+1.03,b-.04,'BETWEEN GUT','AND BRAIN',None,GOLD_);return v
def blind(t):
    """the scope lights up a perfect lining; the wire outside it is roaring"""
    a=c['cam'];im=backdrop(520,300,t,1.,((120,1.),));x=lp(20,86,ss(t,a,a+.9))+2*math.sin(t*5);s=bowel(im,290,42,t,(),hot=.9,light=x);y=290+3*math.sin(x/60.)
    yy=np.arange(-14,15);
    for q,w_,cc in((0,30,(8,8,14)),(0,26,(44,48,66)),(-6,8,(96,104,128)),(-9,2,(180,190,206))):cv2.line(im,(-10,int(y+q)),(int(x-16),int(y+q)),cc,w_)
    for i in range(0,int(x)-10,14):cv2.line(im,(i,int(y-13)),(i,int(y+13)),(22,24,36),2)
    cv2.ellipse(im,(int(x-12),int(y)),(8,15),0,0,360,(8,8,14),-1);cv2.ellipse(im,(int(x-11),int(y)),(6,13),0,0,360,(150,160,178),-1);cv2.circle(im,(int(x-10),int(y)),5,(16,20,34),-1);cv2.circle(im,(int(x-11),int(y-2)),2,(120,190,240),-1)
    for o in(-9,9):cv2.circle(im,(int(x-10),int(y+o)),3,(255,250,220),-1)
    y0=s['c'][176]-s['rr'][176];wire(im,path([(176,y0),(170,150),(184,90),(176,-6)]),t,1.,9);v,p=view(im,*keys(t,[(a,(130,270,1.45)),(c['hear'],(158,262,1.2))]))
    # what it sees: a clean picture
    w,h=104,76;X,Y=10,82;pic=cv2.resize(SCR[1][tunf(t)],(w,h),interpolation=cv2.INTER_AREA);v[Y+4:Y+h+8,X+4:X+w+8]=(8,6,12);v[Y-4:Y+h+4,X-4:X+w+4]=(24,22,34);v[Y:Y+h,X:X+w]=pic;tick(v,X+82,Y+58,t-a-.35,.8)
    hud(v,t,9);LB(v,t,a+.02,c['hear']-.04,"A CAMERA CAN'T",'SEE VOLUME');return v
# ---------------------------------------------------------------- but you can hear it
def talk(t,x=0):return [1,2,0,2,1,0,1,2][int(t*8)%8]
def wavebar(v,t,y,g=1.,col=(255,206,90)):
    v[y-30:y+30]=u8(v[y-30:y+30]*.30+np.array([18,14,34])*.8);v[y-31:y-29]=(18,14,24);v[y+29:y+31]=(18,14,24)
    for i in range(0,VW,6):h=int((3+24*abs(math.sin(i*.09+t*9)*math.sin(i*.037-t*5.3))*(.6+.4*math.sin(i*.31+t*21)))*g);v[y-h:y+h+1,i+1:i+5]=col;v[y-h:y-h+2,i+1:i+5]=(255,246,206)
def hear(t):
    a=c['hear'];im=PPL['cu'][talk(t)]['im'];v,p=view(im,*keys(t,[(a,(150,214,1.25)),(c['months'],(148,206,1.6))]));wavebar(v,t,318);hud(v,t,9);LB(v,t,a+.02,c['months']-.04,'YOU CAN HEAR IT','IN HER STORY',None,GOLD_);return v
MN=['JAN','FEB','MAR','APR','MAY','JUN']
def tagl(v,s,y,q):
    if q<=0:return
    n=int(q*52);w=int(ImageDraw.Draw(Image.new('1',(1,1))).textlength(s,font=VT(32)))+38;v[y-15:y+19,8:8+w+4]=(12,8,18);v[y-16:y+16,6:6+w]=(246,240,224);txt(v,(36,y),s[:n],VT(32),(22,18,30),'lm');tick(v,20,y,q-.05,.5)
def story(t):
    """three clues, three strips; each lights up on its word"""
    v=np.zeros((VH,VW,3),np.uint8);T0=[c['months'],c['toilet'],c['stools']];Y=[(0,158),(162,310),(314,480)];v[:]=(18,14,28)
    b=v[0:158];b[:]=PAN[40:198]*np.array([.5,.5,.9]);k=t-T0[0]
    for i in range(6):
        q=ss(k,.0+i*.06,.10+i*.06);x,y=12+(i%3)*84,int(lp(-60,26+(i//3)*50,q));w,h=78,46
        if y<0:continue
        v[y+3:y+h+3,x+3:x+w+3]=(8,6,14);v[y:y+h,x:x+w]=(246,240,224);v[y:y+19,x:x+w]=(206,56,66);txt(v,(x+w//2,y+10),MN[i],VT(32),(255,246,230),'mm')
        for d in range(18):
            xx,yy=x+5+(d%6)*12,y+22+(d//6)*8;v[yy:yy+5,xx:xx+8]=(196,190,180)
            if RR[i*18+d,0]<.32 and k>.12+i*.06+.015*d:v[yy-1:yy+6,xx-1:xx+9]=(228,60,64)
    q,p=view(np.pad(PR['loo']['im'],((0,H-170),(0,0),(0,0))),150,0,1.10+.05*cl((t-T0[1])/2));v[162:310]=q[8:156]
    a=np.zeros((H,W,3),np.uint8)+np.uint8([12,14,34]);bowel(a,100,30,t,(), 'loose' if t<T0[2]+.50 else 'hard',t*200,th=1.35);q,p=view(a,150,218,1.10);v[314:480]=q[14:180]
    for i,(y0,y1) in enumerate(Y):
        if i and t<T0[i]:v[y0:y1]=u8(v[y0:y1]*.16+np.array([8,6,16]))
        w=1-(t-T0[i])/.14
        if i and 0<w<=1:v[y0:y1]=u8(v[y0:y1]+80*w)
    for y in(158,310):v[y:y+4]=(246,240,224)
    for i,(s,y) in enumerate((('MONTHS OF PAIN',138),('TIED TO TOILET',290),('STOOLS CHANGED',428))):tagl(v,s,y,t-T0[i]-.08)
    return v
def paper():
    im=np.zeros((H,W,3),np.uint8);im[:]=ramp(np.clip(.40+.10*noise(H,W,24,6),0,.99),hx('04201c 0a342c 124c40 1e6656 34826e 5aa28c'),.9);im[66:440,44:270]=(8,20,20);im[60:434,38:264]=ramp(np.clip(.82+.05*noise(374,226,2,4),0,.99),hx('b8a88c d0c2a6 e6dac2 f6eedc fffaf0'),.8);cv2.rectangle(im,(104,46),(198,72),(60,64,80),-1);cv2.rectangle(im,(108,50),(194,68),(190,198,210),-1);cv2.circle(im,(151,56),5,(60,64,80),-1);txt(im,(151,100),'DIAGNOSIS',VT(32),(90,70,90),'mm');im[118:120,58:244]=(206,56,66)
    for i in range(5):im[296+i*20:299+i*20,58:58+[176,150,186,120,160][i]]=(176,166,160)
    return im
PAP=paper()
def diag(t):
    a,r=c['ibs'],c['real'];im=PAP.copy();n=int((t-a-.05)*34);L=['IRRITABLE','BOWEL','SYNDROME'];k=0
    for i,s in enumerate(L):
        m=max(0,n-k);k+=len(s);txt(im,(151,150+i*42),s[:m],VT(48),(22,18,40),'mm')
    q=t-r-.12
    if q>0:                                                # stamp comes down
        s=lp(2.4,1.,ss(q,0,.12));lay=np.zeros((120,300,3),np.uint8);mk=np.zeros((120,300,3),np.uint8);cv2.rectangle(mk,(58,26),(242,94),(255,)*3,5);txt(mk,(150,60),'REAL',VT(48),(255,255,255),'mm');txt(mk,(151,60),'REAL',VT(48),(255,255,255),'mm');A=cv2.getRotationMatrix2D((150,60),12,s);A[:,2]+=(0,300);z=cv2.warpAffine(mk,A,(W,H),flags=0)[...,0]>127;z&=(noise(H,W,1.2,9)>-1.5);im[z]=(20,140,116)
    dx,dy=shake(q-.12,7);v,p=view(im,*add(keys(t,[(a,(150,190,1.35)),(r,(150,226,1.18)),(c['first'],(150,236,1.14))]),(dx,dy,0)));LB(v,t,r+.02,c['first']-.04,'A REAL DIAGNOSIS','',None,TEA,24);return v
# ---------------------------------------------------------------- tests, red flags
BEN=ramp(np.clip(.36+.09*noise(H,W,26,14)+.30*np.exp(-((X_-150)**2+(Y_-210)**2)/16000)-.18*(Y_>352),0,.99),hx('1a0c2c 2c1644 44245e 62387c 86549c ac7cbc d4acd8'),.9).astype(np.uint8);BEN[350:354]=(230,200,226)
def tests(t):
    a,i=c['first'],c['infl'];im=BEN.copy();u=ss(t,a-.02,a+.25);w=ss(t,i-.05,i+.2);puts(im,PR['tube'],lp(-60,84,u),226,.88,2*math.sin(t*3)*math.exp(-(t-a)*2)*4,sh=9);puts(im,PR['pot'],lp(380,204,w),274,.84,0,sh=9);v,p=view(im,*keys(t,[(a,(130,232,1.24)),(i,(150,240,1.12)),(c['fl'],(150,240,1.10))]))
    if t>c['coe']+.1:tag(v,66,356,'COELIAC');tick(v,p(100,0)[0],150,t-c['coe']-.45,1.5)
    if t>i+.15:tag(v,180,394,'INFLAMMATION');tick(v,p(214,0)[0]+6,176,t-i-.40,1.5)
    LB(v,t,a+.02,c['fl']-.04,'FIRST, RULE OUT','',None,TEA,30);return v
FL=[('fl','BLOOD',''),('wt','WEIGHT','LOSS'),('fifty','STARTED','AFTER 50'),('night','WAKES HER','TO GO')]
def _tiles():
    o=[]
    for j,pal in enumerate(('2a0610 480c1a 701626 98263a','0a1434 142456 20387c 3252a2','2a1a04 4a2e08 72480e 9c6a1c','060822 0e1238 181e54 283074')):
        a=ramp(np.clip(.45+.12*noise(168,122,14,j+3)+.25*np.exp(-((np.arange(122)[None]-60)**2+(np.arange(168)[:,None]-66)**2)/2400.),0,.99),hx(pal),.9).astype(np.uint8);o.append(a)
    a=o[0]                                                 # one clean red drop
    yy,xx=np.mgrid[0:168,0:122];cx,cy=61,76;r=np.where(yy>cy,30,30*np.clip((yy-26)/50.,0,1)**1.25);d=np.where(yy>cy,np.hypot(xx-cx,yy-cy)/30,np.abs(xx-cx)/np.maximum(r,.1));k=(d<1.08)&(yy>24);a[k]=(26,4,12);k=(d<1)&(yy>27);v=.62-.010*(xx-cx)-.008*(yy-cy)-.2*d**4;a[k]=ramp(np.clip(v,0,.99),hx('5a0410 8c0c1c bc1c2c e04048 f8807c ffd0c8'),.8)[k];cv2.ellipse(a,(50,72),(4,11),18,0,360,(255,220,214),-1)
    put(o[1],np.zeros(PR['scales']['m'].shape+(3,),np.uint8),cv2.dilate(PR['scales']['m'].astype(np.uint8),np.ones((3,3)))>0,61,62,.74);put(o[1],PR['scales']['im'],PR['scales']['m'],61,62,.74)
    a=o[3];cv2.circle(a,(61,68),31,(255,240,190),-1);cv2.circle(a,(74,60),27,tuple(int(q) for q in a[20,20]),-1)
    for i in range(16):x,y=int(RR[i,0]*118)+1,int(RR[i,1]*116)+1;a[y,x]=(255,250,220)
    return o
TIL=_tiles()
def flags(t):
    v=np.zeros((VH,VW,3),np.uint8);v[:]=(16,10,20);lk=c['look']
    for i,(k,s,s2) in enumerate(FL):
        x,y=9+(i%2)*130,24+(i//2)*168;q=(t-c[k])/.16;a=TIL[i].copy()
        if t<c[k]:a=u8(a*.22)
        else:
            if i==2:txt(a,(61,66),'50+',VT(48),(255,244,220),'mm')
            if i==1:
                g=ss(t,c[k]+.1,c[k]+.8);cv2.arrowedLine(a,(100,int(20)),(100,int(20+44*g)),(20,10,30),7,tipLength=.4);cv2.arrowedLine(a,(100,20),(100,int(20+44*g)),(255,226,110),3,tipLength=.4)
            if i==3:y_=int(66+2*math.sin(t*5));
            txt(a,(61,120 if s2 else 134),s,VT(32),(255,246,226),'mm');txt(a,(61,146),s2,VT(32),(255,246,226),'mm') if s2 else None
        w=max(0,1-max(0,q)) if t>=c[k] else 0;h=162;a=a[:162];o=int(-8*math.sin(math.pi*cl(q))) if t>=c[k] else 0;v[y+o:y+o+h,x:x+122]=a
        if w>0:v[y+o:y+o+h,x:x+122]=u8(v[y+o:y+o+h,x:x+122]+90*w)
        cv2.rectangle(v,(x-1,y+o-1),(x+122,y+o+h),(230,60,66) if t>=c[k] else (60,40,64),2)
        if t>=c[k]:                                        # little red flag
            fx,fy=x+12,y+o+10;cv2.line(v,(fx,fy),(fx,fy+26),(240,236,226),2);n=[(fx+2,fy),(fx+20,fy+3+int(2*math.sin(t*12+i))),(fx+2,fy+13)];cv2.fillPoly(v,[np.array(n,np.int32)],(236,44,56))
    if t>lk:
        if int(t*9)%2:edge(v,(236,40,56))
        d=np.hypot(_xx-135,_yy-204);k=(np.abs(d-118-3*math.sin(t*12))<3);v[k]=(255,240,190);u=ss(t,lk,lk+.15);s=SCR[1][tunf(t)];s=cv2.resize(s,(int(210*max(.1,u)),int(151*max(.1,u))),interpolation=cv2.INTER_AREA);h,w=s.shape[:2];x,y=135-w//2,204-h//2;v[y-4:y+h+4,x-4:x+w+4]=(18,14,24);v[y:y+h,x:x+w]=s
    LB(v,t,c['fl']+.02,lk-.05,'ANY OF THESE?','');LB(v,t,lk,c['turn']-.04,'LOOK AGAIN','');return v
# ---------------------------------------------------------------- turn it down
def down(t):
    a=c['turn'];val=9-1.2*ss(t,a+.2,a+.75);val+=.08*math.sin(t*50)*(val>8.2);v,p=viewL(bigdial(t,val),135,236,1.0+.08*ss(t,a,a+.9));LB(v,t,a+.02,c['meals']-.04,'THEN TURN','IT DOWN',None,TEA);return v
def _tab():
    v=.40+.06*np.sin((Y_+5*noise(H,W,18,3))*.5)+.05*noise(H,W,2,4)+.05*noise(H,W,20,8)-.24*(np.abs((X_%76)-38)>36.6)+.20*np.exp(-((X_-90)**2+(Y_-140)**2)/20000.);return ramp(np.clip(v,0,.99),hx('062a2c 0c4242 165c5a 267a74 429a90 70bcae a8dccc'),.85).astype(np.uint8)
TB=_tab()
def volt(t):return keys(t,[(c['meals'],(7.8,)),(c['meals']+.6,(6.6,)),(c['oats']+.1,(6.6,)),(c['oats']+.45,(5.2,)),(c['med']+.3,(5.0,)),(c['med']+1.0,(3.,)),(c['right'],(3.,)),(DUR,(3.,))])[0]
def table(t):
    a,o,b,m,e=c['meals'],c['oats'],c['bran'],c['med'],c['right'];im=TB.copy();lk=0
    if t<o:
        u=ss(t,a-.05,a+.18);puts(im,PR['plate'],150,lp(700,250,u),.92,0,sh=9)
        for i in range(3):
            q=t-a-.15-i*.14
            if q>0:clock(im,70+i*80,132,[.66,1.08,1.58][i]*1.0+.0,24)
    elif t<m:
        u=ss(t,o-.05,o+.15);w=ss(t,b-.05,b+.12);puts(im,PR['oat'],150,lp(-140,186,u),.74,0,sh=9);tick(im,222,146,t-o-.22,1.7)
        if t>b-.06:puts(im,PR['bran'],lp(480,150,w),328,.72,0,sh=9)
    else:
        u=ss(t,m-.05,m+.15);puts(im,PR['tab'],150,lp(-90,250,u),1.05,14*(1-u),sh=11)
        for r in range(3):
            q=((t-m)*.9+r/3)%1;cv2.circle(im,(150,250),int(78+60*q),(150,240,214) if q<.6 else (60,140,130),2)
    v,p=view(im,*keys(t,[(a,(150,250,1.28)),(o-.02,(150,250,1.18)),(o,(150,250,1.24)),(m-.02,(150,250,1.14)),(m,(150,250,1.5)),(e,(150,250,1.16))]))
    if b<t<m:x,y=p(150,328);cross(v,t-b-.12,x-64,y-42,128,78)
    hud(v,t,volt(t));LB(v,t,a+.02,o-.04,'REGULAR MEALS','',None,TEA);LB(v,t,o,b-.02,'OATS','',None,TEA);LB(v,t,b,m-.04,'NOT BRAN','');LB(v,t,m,e-.04,'A MEDICINE FOR THE' if 0 else 'A MEDICINE FOR','THE WORST SYMPTOM',None,TEA);return v
# ---------------------------------------------------------------- both were right
def last(t):
    a,s=c['right'],c['she']
    if t<s:
        v,p,q=room(t,keys(t,[(a,(MON[0],MON[1],3.5)),(s,(MON[0],MON[1],3.0))]),'ok',0,None);finder(v,t,1-ss(t,s-.2,s));tick(v,206,96,t-a-.25,2.6);LB(v,t,a+.02,s-.03,'THE CAMERA','WAS RIGHT',None,TEA);return v
    k=2 if .55<(t-s)%1.4<.68 else int((t-s)*1.6)%2
    if t<END+.02:z=keys(t,[(s,(MON[0],MON[1],3.0)),(s+.40,(152,214,1.12)),(END-.12,(152,214,1.18)),(END+.02,(152,212,1.2))])
    else:z=keys(t,[(END+.02,(152,212,1.2)),(DUR,ZIN)])
    v,p,q=room(lp(t,0,0) if t<END else t,z,'ok',k,9 if t<END else 0);x,y=p(204,216)
    if t<END:tick(v,x+4,y,t-s-.42,2.0)
    # the same bubble goes by, and nothing happens
    k_=ss(t,s+.45,s+.62)*(1-ss(t,END-.12,END))
    if k_>.05:
        X,Y=p(146,280)[0],316;r=int(44*k_);im=backdrop(120,120,t,0,((10,.6),));bowel(im,60,17,t,[(lp(-14,128,(t-s-.45)/(END-s-.5)),13)],th=1.9,bend=1.5);yy,xx=np.mgrid[-r:r,-r:r];m=np.hypot(yy,xx)<r;w=v[Y-r:Y+r,X-r:X+r];w[m]=im[60-r:60+r,60-r:60+r][m];cv2.circle(v,(X,Y),r+2,(18,14,24),2);cv2.circle(v,(X,Y),r,(250,236,200),2)
    if t<END:hud(v,t,2 if t>s+.5 else 3)
    if t>=DUR-.12:finder(v,0,ss(t,DUR-.12,DUR))
    LB(v,t,s+.03,END,'SO WAS SHE','',None,TEA);return v
SEQ=[('watch',hook),('you',quiet),('here',split),('scream',knob),('rush',split),('loose',colon),('head',stool),('wire',inhead),('cam',ghost),('hear',blind),('months',hear),('ibs',story),('first',diag),('fl',tests),('turn',flags),('meals',down),('right',table)]
def frame(t):
    t=float(t)
    for k,f in SEQ:
        if t<c[k]:v=f(t);break
    else:v=last(t)
    return cuts(v,t,C,['who','both','watch','you','here','scream','rush','loose','stones','head','wire','cam','hear','months','ibs','first','fl','turn','meals','oats','med','right'])
if __name__=='__main__':main('loudwire',frame,DUR,sys.argv)
