import sys;sys.path.insert(0,"/home/claude/px")
"""5 cm cyst at 23. A normal monthly bubble, running late. The best treatment is nothing."""
import sys;sys.path.insert(0,'/home/claude/px/vid/latebubble')
from scen import *
import kit
C,DUR=cues('latebubble',dict(cm=('5 cm',0,-.05),right=('and the right',0,-.10),noth=('nothing',0,-.02),how=('how can',0,.0),month=('every month',0,-.10),grows=('grows a',0,-.10),egg=('with an',0,-.08),foll=('a follicle',0,-.06),swell=('it swells',0,-.08),lets=('it lets',0,-.08),shr=('and it shrinks',0,-.08),this=('this month',0,-.10),one=('one of',0,-.08),kept=('just kept',0,-.05),hers=('thats her',0,-.08),norm=('its a normal',0,-.08),late=('running late',0,-.06),us=('on ultrasound',0,-.10),soap=('it looks',0,-.10),thin=('a thin',0,-.10),solid=('nothing solid',0,-.10),flow=('no blood',0,-.08),simp=('thats a simple',0,-.10),harm=('and its almost',0,-.06),cutq=('cut it',0,-.02),surg=('thats surgery',0,-.05),leaves=('something that',0,-.08),ndl=('a needle',0,-.10),fills=('it fills',0,-.05),pill=('the pill',0,-.10),wont=('it wont',0,-.05),bef=('before menopause',0,-.10),d1=('5 cm or',0,-.10),leave=('leave it',0,-.08),d2=('bigger up',0,-.10),scan=('scan again',0,-.08),d3=('solid parts',0,-.12),refer=('refer her',0,-.08),tell=('and tell',0,-.08),pain=('sudden',0,-.10),back=('means come',0,-.02),oth=('otherwise',0,-.10),best=('the best',0,-.08),was=('was nothing',0,.18),soon=('and soon',0,.04),left=('thats usually',0,-.0)),1.10)
c=C;LOOP=DUR-.36;TEAL=(20,150,138)
def kf(t,*q):return keys(t,list(q))
def add2(a,b):return [x+y for x,y in zip(a,b)]
def pop(q,k=9.,w=17.):return 1-math.exp(-q*k)*math.cos(q*w) if q>0 else 0.
# ---------------------------------------------------------------- small instruments on the frame
def hud(v,t,size,month,q=1.):
    """size ruler 0 to 10 cm with the 5 line, and the month"""
    y=int(lp(-48,24,ss(q,0,.18)));x,w,h=12,176,44;g=size<=5.05;col=(90,232,170) if g else (255,186,70)
    if y<0:return
    v[y+3:y+h+3,x+3:x+w+3]=(6,10,8);v[y-1:y+h+1,x-1:x+w+1]=(8,8,14);v[y:y+h,x:x+w]=(12,34,30);v[y:y+2,x:x+w]=col;txt(v,(x+8,y+13),'SIZE',SK,(160,214,190),'lm');txt(v,(x+w-7,y+14),f'{size:.1f} CM',VT(32),col,'rm');X0,L=x+10,156;v[y+29:y+36,X0:X0+L]=(30,64,56);v[y+29:y+36,X0:X0+int(L*cl(size/10))]=col;v[y+29:y+31,X0:X0+int(L*cl(size/10))]=tuple(min(255,z+60) for z in col)
    for i in range(11):v[y+(24 if i in(0,5,10) else 33):y+38,X0+int(i*(L-1)/10)]=(236,250,240)
    m=X0+int(L/2);v[y+23:y+39,m-1:m+1]=(255,96,120);x=196;w=62;v[y+3:y+h+3,x+3:x+w+3]=(6,10,8);v[y-1:y+h+1,x-1:x+w+1]=(8,8,14);v[y:y+h,x:x+w]=CREAM[y:y+h,x:x+w];v[y:y+11,x:x+w]=BER;txt(v,(x+w//2+1,y+28),month,VT(32),(40,20,54),'mm')
CK=('THIN SMOOTH WALL','NOTHING SOLID','NO FLOW INSIDE')
def checks(v,t,ts,y=318):
    x,w,h=10,250,104;v[y+4:y+h+4,x+4:x+w+4]=(10,8,14);v[y-2:y+h+2,x-2:x+w+2]=(18,16,24);v[y:y+h,x:x+w]=CREAM[y:y+h,x:x+w];v[y:y+4,x:x+w]=TEAL
    for i,(s,a) in enumerate(zip(CK,ts)):
        yy=y+22+i*31;on=t>=a;cv2.rectangle(v,(x+9,yy-9),(x+27,yy+9),(18,16,24),2)
        if on:
            n=int((t-a)*42);txt(v,(x+35,yy),s[:n],VT(32),(22,18,30),'lm');q=cl((t-a-.30)/.16)
            if q>0:
                P=[(x+11,yy-1),(x+17,yy+6),(x+30,yy-12)];e=P[1] if q>=.4 else (int(lp(P[0][0],P[1][0],q/.4)),int(lp(P[0][1],P[1][1],q/.4)));cv2.line(v,P[0],e,(10,90,70),5);cv2.line(v,P[0],e,(30,190,130),3)
                if q>.4:e=(int(lp(P[1][0],P[2][0],(q-.4)/.6)),int(lp(P[1][1],P[2][1],(q-.4)/.6)));cv2.line(v,P[1],e,(10,90,70),5);cv2.line(v,P[1],e,(30,190,130),3)
        else:cv2.line(v,(x+38,yy+4),(x+120+i*20,yy+4),(196,188,172),2)
def ring(im,x,y,r,col,th=2):cv2.circle(im,(int(x),int(y)),int(r),INK,th+2);cv2.circle(im,(int(x),int(y)),int(r),col,th)
def cream(im,x,y,s):pass
# ---------------------------------------------------------------- clinic
def clinic(t,R,k,cal=None,flow=0.,hx_=118,hy=506,person=True):
    im=CLN.copy();b=MS.img(t,R)
    if flow>0:doppler(b,t,R)
    if cal is not None:caliper(b,130,112,R,cal)
    monitor(im,b,t)
    if 'w' in k and 0:pass
    if person:
        if (t*.40+.2)%1>.955:k={'wide':'blink','neu':'blink','smi':'smib'}[k]
        her(im,k,hx_,hy,1.,t)
    return im
def doppler(b,t,R):
    """colour box: vessels blink in the ovary around it, none inside"""
    x,y=130,112;rs=np.random.default_rng(5);nn=n3[:b.shape[0],:b.shape[1]]
    for i in range(9):
        A=-.4+i*.72+.15*math.sin(i*3);D=R+9+4*(i%2);px,py=x+D*math.cos(A),y+D*math.sin(A)*.92;pu=.55+.45*max(0,math.sin(t*7.4-i*.5));d=((MS.x-px)*math.cos(A)+(MS.y-py)*math.sin(A))**2/(3.4*pu)**2+(-(MS.x-px)*math.sin(A)+(MS.y-py)*math.cos(A))**2/(8.5*pu)**2+.35*nn;k=(d<1)&MS.M&(MS.dc>R+2.5);b[k]=(236,66,40) if i%2 else (50,104,250);k=(d<.36)&MS.M&(MS.dc>R+2.5);b[k]=(255,206,110) if i%2 else (150,216,255)
    a0,a1,r0,r1=-.62,.62,44,184;P=[(MS.ax+r*math.sin(a),MS.ay+r*math.cos(a)) for r,a in((r0,a0),(r0,a1),(r1,a1*.72),(r1,a0*.72))]
    for p,q in zip(P,P[1:]+P[:1]):cv2.line(b,tuple(int(z) for z in p),tuple(int(z) for z in q),(240,230,120),1)
def hookR(t):
    q=t-.07;return 42*(cl(q/.30)*(1+.16*math.sin(cl(q/.55)*math.pi)) if q>0 else 0)
def facebg():
    z=cv2.resize(CLN[250:470,150:290],(W,H));z=cv2.GaussianBlur(z,(0,0),7);return (np.floor((z*.92+BB[...,None]*16)/13)*13).clip(0,255).astype(np.uint8)
FBG=facebg()
def face(t,eye,worry,gaze=(0,0),smile=0.,y=268):
    if (t*.42)%1>.955:eye=.1
    a=paint(FC['im'],FC['P'],FC['face'],eye,worry,gaze,1.,smile=smile);im=FBG.copy();put(im,a,FC['m'],150,y+1.6*math.sin(t*2.1),1.);return im
# ---------------------------------------------------------------- inside
def organ(t,n,g,bob=1.,bone=True,mote=True,dx=0,dy=0):
    """g 0..1 cyst size: nearest baked frame"""
    im=BGG.copy()
    if mote:motes(im,t)
    if bone:
        a,m=AN[n+'_b'];q=_BN[n];im[m]=q[m]
    L=AN[n];i=0 if g<=.02 else 1+int(round(cl((g-.04)/.96)*(len(L)-2)));a,m,p,k=L[i];oy=int(round(bob*1.6*math.sin(t*2)))+dy;s=np.roll(np.roll(m,8+oy,0),6+dx,1);im[s]=(im[s]*.5).astype(np.uint8);mm=np.roll(np.roll(m,oy,0),dx,1);im[mm]=np.roll(np.roll(a,oy,0),dx,1)[mm]
    return im,(p[0]+dx,p[1]+oy,p[2])
_BN={}
for n in('wide','med','close'):
    a,m=AN[n+'_b'];g=(a@np.array([.3,.59,.11]))/255.;_BN[n]=ramp(np.clip(g*.70,0,.99),hx('061a14 0c2a20 15402f 215842 327458 4c9274 74b296 a6d2bc'),.8)
FIM=AN['fim'];FX,FY=150,214
def section(t,R,egg=1.,gap=0.,thin=0.,fim=0.,base=True):
    """the cut ovary; our bubble sits at its top edge and bulges out as it grows"""
    im=OVB.copy() if base else BGG.copy();motes(im,t,22);y=FY-max(0,R-12)*.72
    if fim>0:put(im,(FIM[0]*.45).astype(np.uint8)*0,FIM[1],206,84-150*(1-fim)+2*math.sin(t*1.7),.86,-6,.45);put(im,FIM[0],FIM[1],198,74-150*(1-fim)+2*math.sin(t*1.7),.86,-6+2*math.sin(t*2.3))
    fol(im,FX,y,R,t,egg,thin,2.0,gap);return im,y
def eggfly(t):
    """from the opened bubble up into the fingers of the tube"""
    u=ss(t,c['lets']+.12,c['shr']+.05);P=bez([(150,176),(146,128),(170,124),(186,112)],40);return P[min(39,int(u*39))],u
def lens(im,t,x,y,r,z,src):
    """a magnifier: what is under it, nearer"""
    h=np.array([.70,.71]);a=np.array([x,y])+h*(r+3);b=a+h*66;a=tuple(int(q) for q in a);b=tuple(int(q) for q in b)
    for w,cc in((17,INK),(13,(120,58,150)),(5,(196,130,220))):cv2.line(im,a,b,cc,w)
    s=win(x,y,r+6);d=np.hypot(X[s]-x,Y[s]-y);u=np.clip((x+(X[s]-x)/z).round().astype(int),0,W-1);w=np.clip((y+(Y[s]-y)/z).round().astype(int),0,H-1);k=d<r;Q=im[s];Q[k]=np.clip(src[w,u][k].astype(int)+8,0,255);k=(d>=r)&(d<r+5);Q[k]=(255,214,110);k=np.abs(d-r-2)<1;Q[k]=(255,244,190);k=(np.abs(d-r)<1)|(np.abs(d-r-5)<1);Q[k]=INK;k=(np.abs(d-r*.82)<1.6)&(np.abs(np.arctan2(Y[s]-y,X[s]-x)+2.3)<.4);Q[k]=(255,255,255)
def card2(v,q,a,y):
    """one-line answer card"""
    w,h=218,46;x=(VW-w)//2;hh=max(3,int(h*ss(q,0,.13)));y0=y+(h-hh)//2;v[y0+4:y0+hh+4,x+4:x+w+4]=(10,8,14);v[y0-2:y0+hh+2,x-2:x+w+2]=(18,16,24);v[y0:y0+hh,x:x+w]=CREAM[y0:y0+hh,x:x+w]
    if q>.12:txt(v,(VW//2,y+24),a,VT(48),(22,18,30),'mm')
    return x,y,w,h
def ghost(im,x,y,r,t,col=(190,240,214)):
    for i in range(26):
        A=i*PI2/26+t*.5;p=(int(x+r*math.cos(A)),int(y+r*math.sin(A)));e=(int(x+r*math.cos(A+.13)),int(y+r*math.sin(A+.13)));cv2.line(im,p,e,col,2)
CUTS=['right','how','month','grows','this','norm','us','soap','thin','solid','simp','cutq','ndl','pill','bef','tell','pain','back','oth','best','soon']
def frame(t):
    t=float(t)
    if t>=LOOP:return cuts(view(clinic(0.,0.,'neu'),150,214,1.16)[0],t,C,[LOOP])
    if t<c['right']:
        a=c['cm'];im=clinic(t,hookR(t),'neu' if t<.34 else 'wide',t-a-.12 if t>a else None);dx,dy=shake(t-a-.28,4);v,p=view(im,*add2(kf(t,(0,(150,214,1.16)),(.5,(150,222,1.12)),(a,(150,226,1.12)),(a+.9,(150,206,1.24)),(c['right'],(150,212,1.30))),(dx,dy,0)));LB(v,t,.10,a-.03,"SHE'S 23",'',None,BER,26);LB(v,t,a,c['right']-.03,'A 5 CM CYST','ON HER OVARY',None,BER,26)
    elif t<c['how']:
        a=c['right'];q=t-a;im=pad(t,q,c['noth']-a+.02);dx,dy=shake(t-c['noth']-.02,8);v,p=view(im,*add2(kf(t,(a,(150,240,1.12)),(c['noth'],(150,256,1.15)),(c['how'],(150,264,1.18))),(dx,dy,0)));LB(v,t,a+.05,c['how']-.03,'THE RIGHT','TREATMENT?',None,BER)
    elif t<c['month']:
        a=c['how'];im=face(t,1.,1.,(0,0));v,p=view(im,*kf(t,(a,(150,220,1.12)),(c['month'],(150,206,1.32))));LB(v,t,a+.04,c['month']-.03,'HOW CAN THAT','BE SAFE?',None,GOLD)
    elif t<c['grows']:
        a=c['month'];im,_=organ(t,'med',0.);v,p=view(im,*kf(t,(a,(140,250,1.12)),(a+.45,(150,250,1.18)),(c['grows'],(187,247,3.0))));LB(v,t,a+.05,c['grows']-.05,'EVERY MONTH','',p(187,246),GRN)
    elif t<c['this']:
        a=c['grows'];e=c['egg'];f=c['foll'];s=c['swell'];l=c['lets'];h=c['shr']
        R=2+12*pop(t-a-.08,5,9) if t<s else lp(14,38,ss(t,s,l-.05))+1.2*math.sin(t*6) if t<h else lp(38,6,ss(t,h,h+.75));gap=ss(t,l,l+.16)*(1-ss(t,h+.1,h+.5));fm=ss(t,s-.1,s+.5)*(1-ss(t,h+.55,h+.95));im,y=section(t,R,1. if t<l+.14 else 0.,gap,0.,fm)
        if t>l+.05:
            for i in range(16):                                   # the fluid runs out with it
                q=(t-l-.05-i*.028)/.6
                if 0<q<1:b,g_,d,_=RN[i+5];kit._b(im,150+(b-.5)*70*q+6*math.sin(i),y-38-52*q*(.5+g_)+46*q*q,2.6*(1-q)+.8,FL[2:],(12,50,70))
            (ex,ey),u=eggfly(t)
            if u<.99:eggy(im,ex,ey,6.5,t*4)
        v,p=view(im,*kf(t,(a,(150,240,1.9)),(a+.5,(150,226,2.2)),(e,(150,220,2.5)),(f-.1,(148,216,3.4)),(s,(150,214,2.6)),(l,(158,180,1.62)),(h,(166,160,1.56)),(c['this'],(150,232,1.30))))
        LB(v,t,a+.05,e-.03,'A SMALL BUBBLE','OF FLUID',p(FX+5,y),CY);LB(v,t,e,f-.03,'WITH AN EGG','INSIDE',p(FX-3,y+7),GOLD);LB(v,t,f,s-.03,'A FOLLICLE','',p(FX+9,y),GRN);LB(v,t,s,l-.03,'IT SWELLS','',None,CY);LB(v,t,l,h-.03,'LETS THE EGG GO','',None,GOLD);LB(v,t,h,c['this']-.03,'AND SHRINKS AWAY','',None,GRN);hud(v,t,R*5/95,'JAN',t-a-.1)
    elif t<c['norm']:
        a=c['this'];k=c['kept'];h=c['hers'];g=ss(t,k-.10,h-.02);R=lp(8+6*ss(t,a,c['one']),95,g)+1.0*math.sin(t*3);im,y=section(t,R,1.,0.,g)
        if t>h:
            q=((t-h)*1.5)%1;ring(im,FX,y,R+4+16*q,(255,214,100),2) if q<.75 else 0
        dx,dy=shake(t-h,4);v,p=view(im,*add2(kf(t,(a,(150,240,1.45)),(k,(150,222,1.62)),(h,(150,206,1.13)),(c['norm'],(150,196,1.18))),(dx,dy,0)));m=['JAN','FEB','MAR','APR'][min(3,int((t-a)/.13))];hud(v,t,cl(R*5/95,0,5.),m);LB(v,t,a+.05,k-.03,'THIS MONTH','ONE OF THEM',p(FX,y),GOLD);LB(v,t,k,h-.03,'KEPT GROWING','',None,GOLD);LB(v,t,h,c['norm']-.03,"THAT'S HER CYST",'',p(FX,y+R*.5),BER)
    elif t<c['us']:
        a=c['norm'];b=c['late'];im=board(t,t-a,t-b);dx,dy=shake(t-b-.42,4);v,p=view(im,*add2(kf(t,(a,(150,220,1.12)),(b,(150,232,1.12)),(c['us'],(150,240,1.15))),(dx,dy,0)));LB(v,t,a+.05,b-.03,"IT'S A",'NORMAL JOB',None,GRN);LB(v,t,b,c['us']-.03,'RUNNING LATE','',None,GOLD)
    elif t<c['soap']:
        a=c['us'];im=clinic(t,42,'neu',9.);v,p=view(im,*kf(t,(a,(150,230,1.12)),(c['soap'],(158,152,2.1))));LB(v,t,a+.05,c['soap']-.03,'ON ULTRASOUND','',None,GRN)
    elif t<c['thin']:
        a=c['soap'];q=t-a;im=DUSK.copy()
        for i in range(7):
            b,g_,e,f=RN[i+90];u=((q*.34*(1+e)+f)%1.15);soap(im,18+b*264+8*math.sin(t*2+i),520-560*u,6+13*g_,t,i)
        soap(im,158+5*math.sin(q*2.6),152+56*ss(q,0,.7)-6*math.sin(q*3),lp(80,98,ss(q,0,.5)),t,0.,.035*math.sin(q*9)*math.exp(-q*1.2));v,p=view(im,*kf(t,(a,(158,176,1.32)),(c['thin'],(150,214,1.14))));LB(v,t,a+.05,c['thin']-.03,'LIKE A','SOAP BUBBLE',None,BER)
    elif t<c['solid']:
        a=c['thin'];q=(t-a)/(c['solid']-a);im=BGG.copy();motes(im,t);R=104;y=176;fol(im,150,y,R,t,0.,1.);src=im.copy();A=lp(-2.5,-.15,ss(q,-.05,1.05));lens(im,t,150+(R-1)*math.cos(A),y+(R-1)*math.sin(A),36,2.6,src);v,p=view(im,*kf(t,(a,(150,206,1.12)),(c['solid'],(156,204,1.16))));checks(v,t,(a+.08,99,99))
    elif t<c['simp']:
        a=c['solid'];b=c['flow'];im=clinic(t,42,'neu',None,flow=1. if t>b-.05 else 0.,person=False)
        if t<b:                                                    # a light searches the black and finds nothing
            q=ss(t,a+.05,b-.05);x,y=158+24*math.sin(q*PI2*1.1),152+20*math.sin(q*PI2*.8+.6);gl(im,x,y,17,(90,150,150),.6);ring(im,x,y,18,(255,214,100),2)
        v,p=view(im,*kf(t,(a,(152,172,1.36)),(b,(154,176,1.44)),(c['simp'],(156,176,1.50))));checks(v,t,(-9,a+.04,b+.04))
    elif t<c['cutq']:
        a=c['simp'];h=c['harm'];im,(x,y,r)=organ(t,'close',1.);gl(im,x,y,r*1.5,(120,240,180),.30*ss(t,h,h+.4)*(1+.2*math.sin(t*4))) if t>h else 0
        im2,_=organ(t,'close',1.,mote=False) if t>h else (None,0)
        if im2 is not None:k=np.hypot(X-x,Y-y)<r;im[k]=im2[k]
        v,p=view(im,*kf(t,(a,(160,262,1.62)),(a+.5,(156,250,1.26)),(c['cutq'],(152,240,1.12))));LB(v,t,a+.05,h-.03,'A SIMPLE CYST','',p(x,y+20),GRN);LB(v,t,h,c['cutq']-.04,'ALMOST ALWAYS','HARMLESS',None,GRN)
    elif t<c['ndl']:
        a=c['cutq'];s=c['surg'];l=c['leaves'];g=1-.80*ss(t,l+.1,c['ndl']-.15);im,(x,y,r)=organ(t,'close',g,1.,dy=26);x0,y0,r0=AN['close'][-1][2];y0+=26
        if t>l+.15:ghost(im,x0,y0,r0,t)
        u=ss(t,a-.05,a+.30);o=ss(t,s+.25,s+.60);sx,sy=lp(320,198,u)+150*o,lp(40,240,u)-230*o+3*math.sin(t*5);scalpel(im,sx,sy,-34-40*o)
        if u>.9 and o<.1 and (t*2.2)%1<.35:gl(im,sx+30,sy-28,20,(255,255,255),.8)
        v,p=view(im,*kf(t,(a,(160,240,1.14)),(s,(164,246,1.22)),(l,(158,268,1.18)),(c['ndl'],(152,262,1.24))))
        if t<l+.05:z=card2(v,t-a-.03,'CUT IT OUT?',34);cross(v,t-s-.12,*z)
        LB(v,t,s,l-.03,"THAT'S SURGERY",'',None,RED);LB(v,t,l,c['ndl']-.03,'IT USUALLY LEAVES','BY ITSELF',None,GRN)
    elif t<c['pill']:
        a=c['ndl'];f=c['fills'];im=BGG.copy();motes(im,t);em=ss(t,a+.16,f-.04)*(1-ss(t,f,f+.62)*1.0);R=lp(98,50,em);y=252+(98-R)*.55;fol(im,142,y,R,t,0.,1.,wr=em*.8);u=ss(t,a-.05,a+.16);o=ss(t,f+.05,f+.45);dr=ss(t,a+.16,f-.04);tx,ty=lp(250,158,u)+130*o,lp(120,y-16,u)-140*o;needle(im,tx,ty,-46,dr*.92)
        if t>f:
            for i in range(9):b,g_,e,_=RN[i+44];q=((t-f)*2.0+b)%1;A=PI2*g_;D=R+16-20*q;xx,yy=142+D*math.cos(A),y+D*math.sin(A);kit._b(im,xx,yy,2.6,FL[2:],(12,50,70))
        v,p=view(im,*kf(t,(a,(156,236,1.18)),(f,(150,250,1.26)),(c['pill'],(146,250,1.14))));z=card2(v,t-a-.03,'A NEEDLE?',34);cross(v,t-f-.05,*z);LB(v,t,f,c['pill']-.03,'IT FILLS UP AGAIN','',None,RED)
    elif t<c['bef']:
        a=c['pill'];w=c['wont'];im,(x,y,r)=organ(t,'close',1.,1.,dy=26);u=ss(t,a-.05,a+.25);o=ss(t,w+.30,w+.62);spr(im,STRIP,lp(-110,84,u)-210*o,396+30*o,.92,-12-20*o)
        for i in range(3):                                         # pills hop off the strip and bounce away
            q=(t-a-.22-i*.16)/.62
            if 0<q<1.5:
                px=lp(96+i*14,x-r*.62+i*10,cl(q/.55)) if q<.55 else lp(x-r*.62+i*10,-30,(q-.55)/.9);py=(lp(380,y+r*.45,cl(q/.55))-60*math.sin(cl(q/.55)*math.pi)) if q<.55 else y+r*.45+30*(q-.55)+260*(q-.55)**2-60*(q-.55)
                cv2.circle(im,(int(px+2),int(py+3)),11,(60,14,40),-1);cv2.circle(im,(int(px),int(py)),11,INK,-1);cv2.circle(im,(int(px),int(py)),9,(246,130,160),-1);cv2.circle(im,(int(px-3),int(py-3)),3,(255,240,246),-1)
        caliper(im,x,y,r,t-w,True) if t>w else 0
        v,p=view(im,*kf(t,(a,(150,270,1.12)),(w,(156,280,1.16)),(c['bef'],(162,288,1.24))));z=card2(v,t-a-.03,'THE PILL?',34);cross(v,t-w-.04,*z);LB(v,t,w,c['bef']-.03,"IT WON'T",'SHRINK IT',None,RED)
    elif t<c['tell']:
        a=c['bef'];cx=kf(t,(a,(238,)),(c['d1'],(150,)),(c['d2']-.12,(150,)),(c['d2']+.42,(380,)),(c['d3']-.12,(382,)),(c['d3']+.42,(628,)),(c['tell'],(630,)))[0];op=(ss(t,c['leave']-.12,c['leave']+.25)*(1-ss(t,c['d2']+.1,c['d2']+.5)),ss(t,c['scan']-.12,c['scan']+.28)*(1-ss(t,c['d3']+.1,c['d3']+.5)),ss(t,c['refer']-.12,c['refer']+.25));im=doors(t,cx,op)
        if t>c['leave']:                                           # her bubble floats out of the open door
            q=t-c['leave']-.1;x0=np.clip(cx-150,0,PW-W);soap(im,DX[0]-x0+16*math.sin(q*3),lp(330,150,cl(q/1.0)),15,t,2) if q<1.2 else 0
        z=kf(t,(a,(1.11,)),(c['leave']+.3,(1.17,)),(c['d2']+.2,(1.11,)),(c['scan']+.4,(1.17,)),(c['d3']+.1,(1.11,)),(c['refer']+.3,(1.17,)))[0];lx={0:130,1:380,2:630}[0 if t<c['d2']+.1 else 1 if t<c['d3']+.1 else 2]-np.clip(cx-150,0,PW-W);v,p=view(im,lp(150,lx,.8),520-240/z,z)
        LB(v,t,a+.05,c['d1']-.03,'BEFORE MENOPAUSE','',None,BER);LB(v,t,c['d1'],c['leave']-.03,'5 CM OR LESS','',None,GRN);LB(v,t,c['leave'],c['d2']-.03,'LEAVE IT','',None,GRN);LB(v,t,c['d2'],c['scan']-.03,'BIGGER','UP TO 10',None,GOLD);LB(v,t,c['scan'],c['d3']-.03,'SCAN AGAIN IN','8 TO 12 WEEKS',None,GOLD);LB(v,t,c['d3'],c['refer']-.03,'SOLID PARTS','OR EVEN BIGGER?',None,RED);LB(v,t,c['refer'],c['tell']-.03,'REFER HER','',None,RED)
    elif t<c['pain']:
        a=c['tell'];im=face(t,.86,.25,(0,0));v,p=view(im,*kf(t,(a,(150,226,1.12)),(c['pain'],(150,212,1.24))));LB(v,t,a+.04,c['pain']-.03,'TELL HER','ONE THING',None,GOLD)
    elif t<c['back']:
        a=c['pain'];q=t-a;im=HOME.copy();i=int(round(6*ss(q,.05,.45)));A_,m,h=BO[i];put(im,A_,m,162,272+1.2*math.sin(t*3),.96);x,y=162+(h[0]-200)*.96,248+(h[1]-260)*.96
        if q>.18:
            r=(q*1.8)%1;gl(im,x,y,46+6*math.sin(t*8),(255,60,60),.8);cv2.circle(im,(int(x),int(y)),int(12+40*r),INK,4);cv2.circle(im,(int(x),int(y)),int(12+40*r),(255,96,90),2)
        dx,dy=shake(q-.18,7);v,p=view(im,*add2(kf(t,(a,(150,240,1.12)),(a+.3,(152,284,1.14)),(c['back'],(158,300,1.24))),(dx,dy,0)));LB(v,t,a+.03,c['back']-.03,'SUDDEN','SEVERE PAIN',None,RED,30)
        if q>.18:v=edge(v,(206,36,56))
    elif t<c['oth']:
        a=c['back'];k=ss(t,a+.05,a+.45);im=ER[int(round(k*8))].copy();s=lp(.62,.84,ss(t,a+.1,c['oth']));A_,m,h=BO[4];w=np.zeros((H,W),bool);b=3*abs(math.sin(t*7));z=im.copy();shadow(z,150,452,60*s,10,.5,.7);put(z,A_,m,150+3*math.sin(t*7),lp(318,344,ss(t,a+.1,c['oth']))-b,s);im=z;v,p=view(im,*kf(t,(a,(150,236,1.12)),(c['oth'],(150,250,1.24))));LB(v,t,a+.05,c['oth']-.03,'COME BACK NOW','',None,RED)
    elif t<c['best']:
        a=c['oth'];b=c['best'];g=1-ss(t,a+.15,b-.10);im,(x,y,r)=organ(t,'med',g);x0,y0,r0=AN['med'][-1][2];ghost(im,x0,y0,r0,t);v,p=view(im,*kf(t,(a,(168,206,1.24)),(b,(178,206,1.36))));calendar(v,t,a+.05,b-.10,30,30);LB(v,t,a+.05,b-.03,'GIVE IT','A FEW MONTHS',None,GRN)
    elif t<c['soon']:
        a=c['best'];im=pad(t,t-a,c['was']-a);dx,dy=shake(t-c['was'],8);v,p=view(im,*add2(kf(t,(a,(150,250,1.20)),(c['soon'],(150,262,1.13))),(dx,dy,0)));LB(v,t,a+.05,c['soon']-.03,'THE BEST','TREATMENT',None,BER)
    else:
        a=c['soon'];R=14*(1-ss(t,a+.05,c['left']+.1));im=clinic(t,R,'smi');v,p=view(im,*kf(t,(a,(150,236,1.26)),(LOOP,(150,222,1.14))));LB(v,t,c['left']-.06,LOOP-.02,"THAT'S USUALLY","WHAT'S LEFT",None,GRN,26)
    return cuts(v,t,C,CUTS+[LOOP])
if __name__=='__main__':main('latebubble',frame,DUR,sys.argv)
