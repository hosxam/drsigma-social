"""One sore nipple, three months of cream: Paget disease, told as cells climbing a milk duct. No outside view, only an isolated tissue block."""
import sys;sys.path.insert(0,'/home/claude/px/vid/ductclimbers')
from parts import *
C,DUR=cues('ductclimbers',dict(one=('and one',0,-.06),what=('what is',0,-.06),out=('from outside',0,.02),looks=('it looks',0,-.05),red=('red',0,-.04),scaly=('scaly',0,-.05),so=('so she',0,-.07),go=('but go',0,-.07),behind=('behind it',0,-.08),thin=('thin tunnels',0,-.05),deep=('deep into',0,-.06),inone=('and in',0,-.07),some=('some cells',0,-.05),fill=('they fill',0,-.06),creep=('they creep',0,-.07),slip=('and then',0,-.07),skin=('into the skin',0,-.05),rash=('so the',0,-.07),isnt=('isnt a',0,-.03),top=('its the',0,-.07),paget=('its called',0,-.07),often=('and it',0,-.07),cancer=('breast cancer',0,-.05),clue=('the clue',0,.06),ecz=('eczema usually',0,-.07),this=('this starts',0,-.07),side=('and it stays',0,-.06),lump=('no lump',0,-.07),doesnt=('that doesnt',0,-.02),many=('many have',0,-.06),down=('so put',0,-.07),image=('image the',0,-.07),take=('and take',0,-.07),onen=('one nipple that',0,-.07),nask=('isnt asking',0,-.07),ask=('its asking',0,-.07),last=('biopsy',0,.42)),tail=1.05)
c=C;TX,TY,TR,TS=122,214,-14,1.0
CUT=['one','what','out','go','behind','inone','creep','slip','rash','top','paget','often','clue','side','lump','down','image','take','onen','nask','ask','last']
SCP=c['take']+1.0;PHIT=c['take']+.52
def cal(v,t,ts,x=186,y=112):
    """tear-off month pages"""
    n=1+sum(t>=q for q in ts[1:]);q=min([t-a for a in ts if t>=a] or [9]);w,h=70,78;v[y+4:y+h+4,x+4:x+w+4]=(8,8,14);v[y-2:y+h+2,x-2:x+w+2]=(18,16,24);v[y:y+h,x:x+w]=CREAM[y:y+h,x:x+w];v[y:y+18,x:x+w]=(38,120,102);v[y:y+2,x:x+w]=(110,200,176)
    for xx in(x+14,x+w-18):v[y-5:y+5,xx:xx+4]=(30,26,36);v[y-4:y+4,xx+1:xx+3]=(200,206,216)
    txt(v,(x+w//2,y+10),'MONTH',SK,(240,250,240),'mm');txt(v,(x+w//2+1,y+50),str(n),VT(48),(26,20,34),'mm')
    if n>1 and q<.2:hh=int((h-18)*(1-q/.2));v[y+18:y+18+hh,x:x+w]=(226,218,198);v[max(y+18,y+15+hh):y+18+hh,x+1:x+w-1]=(150,140,130)
def counter(t):
    """tube squeezed flat, dropped on the heap"""
    im=CT0.copy();s=.04;sq=ss(t,s,.34);f=cl((t-.42)/.30);x=lp(TX,142,f);y=lp(TY,404,f*f)-34*math.sin(math.pi*f);rot=lp(TR,-104,f);sc=lp(TS,.74,f)
    d=TUB[int(round(sq*8))];shadow(im,d['m'],x,y,sc,rot,8+int(14*math.sin(math.pi*f)));put(im,d['im'],d['m'],x,y,sc,rot)
    if f<=0 and sq<.25:tag(im,TX-2,TY-6,TR+90,.9)
    if t>.72:
        g=np.random.default_rng(3);q=(t-.72)/.35
        if q<1:
            for i in range(16):cv2.circle(im,(int(142+g.uniform(-70,70)*(.4+q)),int(404-30*q*g.uniform(.1,1.2)+16)),int(4*(1-q)+1),(226,196,150),-1)
    return im
def hand_tube(im,k,x,y,sc=1.):d=HOLD[k];shadow(im,d['m'],x,y,sc,0,10);put(im,d['im'],d['m'],x,y,sc)
def nozzle(im,tip,rot,q):
    d=TUB[int(cl(round(q*8),0,8))];m=d['m']&(d['id']!='tc');a=math.radians(-rot);dx,dy=0.,90.;ox=dx*math.cos(a)-dy*math.sin(a);oy=dx*math.sin(a)+dy*math.cos(a);x,y=tip[0]-ox,tip[1]-oy;shadow(im,m,x,y,1.,rot,9);put(im,d['im'],m,x,y,1.,rot)
def pun(im,x,y,sc=.9):
    d=PUN;tx,ty=d['tip'];px=x-(tx-210)*sc;py=y-(ty-220)*sc;shadow(im,d['m'],px,py,sc,0,9);put(im,d['im'],d['m'],px,py,sc)
def bracket(v,p,xa,xb,col,t,t0,up=26):
    """marks a stretch of the surface from above"""
    q=ss(t,t0,t0+.2)
    if q<=0:return
    ys=SEC['ys'];m=(xa+xb)/2;Y0=min(ys[int(xa)],ys[int(xb)],ys[int(m)]);P=[p(x,Y0-up-3*math.sin(t*5)) for x in np.linspace(m+(xa-m)*q,m+(xb-m)*q,14)];P=[np.array(P,np.int32)];cv2.polylines(v,P,False,INK,8);cv2.polylines(v,P,False,col,4)
    for e in(0,-1):x,y=P[0][e];cv2.line(v,(x,y),(x,y+9),INK,6);cv2.line(v,(x,y),(x,y+8),col,3)
    x,y=P[0][len(P[0])//2];y+=int(3+3*math.sin(t*7));a=np.array([(x-8,y+4),(x+8,y+4),(x,y+15)],np.int32);cv2.fillPoly(v,[a],col);cv2.polylines(v,[a],True,INK,2)
def ring(v,p,x,y,r,t,t0,col=(255,226,120)):
    q=t-t0
    for d in(0,.35):
        k=(q-d)%.9/.9
        if q>d:cv2.circle(v,p(x,y),int(r*(1+.55*k)),INK,4);cv2.circle(v,p(x,y),int(r*(1+.55*k)),col,2 if k<.6 else 1)
def panel(v,a,x,y,w,h,col):
    v[y+4:y+h+5,x+4:x+w+5]=(6,6,12);v[y-4:y+h+4,x-4:x+w+4]=INK;v[y-3:y+h+3,x-3:x+w+3]=col;v[y-1:y+h+1,x-1:x+w+1]=INK;v[y:y+h,x:x+w]=a[:h,:w]
def frame(t):
    t=float(t);v=None
    if t<c['one']:
        im=counter(t);dx,dy=shake(t-.72,6);v,p=vw(im,150+dx,262+dy,1.13);cal(v,t,(0,.32,.80));LB(v,t,-.3,c['one']-.04,'THREE MONTHS','OF CREAM',None,RED,36)
    elif t<c['what']:
        a=c['one'];v,p=vw(her(t,.75,(.0,-.12+.12*ss(t,a+.4,a+.7))),*keys(t,[(a,(150,222,1.42)),(c['what'],(150,210,1.62))]));LB(v,t,a+.02,c['what']-.04,'ONE NIPPLE',"STILL WON'T HEAL")
    elif t<c['out']:
        a=c['what'];im=ROOM.copy();hand_tube(im,'half' if t<a+.42 else 'flat',150+2*math.sin(t*3),252+lp(60,0,ss(t,a-.05,a+.25)),1.04);v,p=vw(im,*keys(t,[(a,(150,230,1.12)),(c['out'],(144,214,1.26))]));LB(v,t,a+.02,c['out']+.0,'WHAT IS THE','CREAM MISSING?',None,GOLD)
    elif t<c['so']:
        a=c['out'];v,p=vw(patch(t,ss(t,a-.2,c['red']+.15),ss(t,c['red'],c['scaly']+.35)),*keys(t,[(a,(150,214,1.9)),(c['looks'],(150,220,1.5)),(c['so'],(150,226,1.14))]));LB(v,t,a+.05,c['looks']-.03,'FROM OUTSIDE','',None,GOLD);LB(v,t,c['looks'],c['red']-.03,'IT LOOKS LIKE','ECZEMA',None,RED);LB(v,t,c['red'],c['so']-.04,'RED.','SCALY.')
    elif t<c['go']:
        a=c['so'];q=cl((t-a+.05)/(c['go']-a-.12));im=patch(t,1.,1.,q);nozzle(im,CRP[max(1,int(q*len(CRP)))-1]+np.array([2,-6]),-28+6*math.sin(t*4),.15+.6*q);v,p=vw(im,150,230,1.12);LB(v,t,a+.02,c['go']-.04,'SO SHE GOT','STEROID CREAM',None,GOLD)
    elif t<c['behind']:
        a=c['go'];v,p=vw(skc(t,0,0,.8,1.,.0),*keys(t,[(a,(150,196,1.12)),(a+.35,(150,196,1.16)),(c['behind']-.05,(150,300,3.0))]));depth(v,t,.0+.10*ss(t,a+.4,c['behind']),ss(t,a+.1,a+.3));LB(v,t,a+.02,c['behind']-.08,'GO IN THROUGH','THE NIPPLE',None,CY)
    elif t<c['inone']:
        a=c['behind'];cam=[(a,(186,250,1.75)),(c['thin']-.1,(180,330,.98)),(c['deep']-.05,(180,420,.90)),(c['inone']-.1,(176,590,1.30)),(c['inone'],(178,600,1.45))];q=keys(t,cam);v,p=vw(sec(t),*q);depth(v,t,cl((q[1]-190)/480));LB(v,t,a+.03,c['thin']-.03,'MILK DUCTS','',None,CY);LB(v,t,c['thin'],c['deep']-.03,'THIN TUNNELS','',None,CY);LB(v,t,c['deep'],c['inone']-.05,'DEEP INTO','THE BREAST',None,CY)
    elif t<c['creep']:
        a,s,f=c['inone'],c['some'],c['fill'];b=7.4*cl((t-s)/(f-s))**1.1;v,p=vw(duct(t,b,.88*ss(t,f-.1,c['creep']+.1)),*keys(t,[(a,(150,240,1.12)),(s,(160,210,1.16)),(s+.35,(196,190,1.55)),(f-.1,(160,220,1.2)),(c['creep'],(150,230,1.12))]))
        LB(v,t,a+.03,s-.03,'IN ONE DUCT','',None,VIOL);LB(v,t,s,f-.04,'SOME CELLS','STOPPED OBEYING',None,VIOL);LB(v,t,f,c['creep']-.05,'THEY FILL','THE TUNNEL',None,VIOL)
    elif t<c['slip']:
        a=c['creep'];q=t-a;v,p=vw(ride(t,1.7*q+.35*q*q,1.2+2.9*q),150+3*math.sin(t*3),240+2*math.cos(t*2.5),1.13+.05*q);LB(v,t,a+.03,c['slip']-.05,'THEY CREEP','TOWARDS THE LIGHT',None,VIOL)
    elif t<c['rash']:
        a,s=c['slip'],c['skin'];v,p=vw(skc(t,lp(.45,1,ss(t,a-.1,s)),ss(t,s-.15,c['rash']-.35)*1.02,ss(t,s+.4,c['rash']-.1),0,ss(t,s+.5,c['rash']-.1)),*keys(t,[(a,(150,330,1.5)),(s,(150,232,1.5)),(s+.7,(120,236,1.7)),(c['rash'],(150,240,1.14))]));depth(v,t,lp(.12,.0,ss(t,a,s)));LB(v,t,a+.03,s-.03,'THEN','THEY SLIP',None,VIOL);LB(v,t,s,c['rash']-.05,'INTO THE SKIN','OF THE NIPPLE',None,VIOL)
    elif t<c['top']:
        a=c['rash'];q=t-c['isnt']-.12;dx,dy=shake(q,5);v,p=vw(patch(t),150+dx,222+dy,lp(1.3,1.18,ss(t,a,a+.5)));b=card(v,t-a-.02,'JUST A','SKIN PROBLEM',160)
        if q>0:cross(v,q,*b);LB(v,t,c['isnt']+.35,c['top']-.04,'NOT','THE SKIN')
    elif t<c['paget']:
        a=c['top'];q=keys(t,[(a,(186,230,1.55)),(a+.55,(186,250,1.30)),(c['paget']-.25,(178,560,1.15)),(c['paget'],(178,570,1.15))]);v,p=vw(sec(t,1,1,1,.8,mass=1.),*q);depth(v,t,cl((q[1]-230)/440));LB(v,t,a+.03,c['paget']-.05,'THE TOP END OF','SOMETHING DEEPER',None,VIOL)
    elif t<c['often']:
        a=c['paget'];v,p=vw(skc(t,1,1.02,1,0,1),*keys(t,[(a,(100,226,1.5)),(c['often'],(190,226,1.7))]));LB(v,t,a+.02,c['often']-.05,'PAGET DISEASE','OF THE NIPPLE',None,RED)
    elif t<c['clue']:
        a=c['often'];q=keys(t,[(a,(186,240,1.2)),(c['cancer']-.1,(178,600,1.40)),(c['clue'],(178,612,1.75))]);v,p=vw(sec(t,1,1,1,mass=1.),*q);depth(v,t,cl((q[1]-230)/420));LB(v,t,a+.02,c['clue']-.05,'IT OFTEN SITS','OVER A CANCER',None,RED)
        if t>c['cancer']-.15:ring(v,p,175,588,46,t,c['cancer']-.15)
    elif t<c['side']:
        a,e,s=c['clue'],c['ecz'],c['this'];one=ss(t,s-.05,s+.25);im=sec(t,1. if t>=s else 0,one,one,ecz=ss(t,e+.2,e+.7)*(1-one));v,p=vw(im,*keys(t,[(a,(186,240,1.5)),(e,(186,268,1.0)),(s,(186,262,1.05)),(s+.35,(186,250,1.38)),(c['side'],(186,250,1.42))]))
        LB(v,t,a+.02,e-.04,'THE CLUE?','WHERE IT STARTS',None,GOLD)
        if t>=e and t<s:bracket(v,p,54,102,(255,170,60),t,e+.3);bracket(v,p,270,316,(255,170,60),t,e+.3)
        if t>=s:bracket(v,p,140,232,(240,60,76),t,s+.08)
        LB(v,t,e,s-.04,'ECZEMA: ON THE','RING AROUND',None,GOLD);LB(v,t,s,c['side']-.04,'THIS: ON THE','NIPPLE ITSELF')
    elif t<c['lump']:
        a=c['side'];v=BGP.copy();q=ss(t,a-.05,a+.22);A=vw(sec(t,1,1,1),186,262,1.18)[0];B=vw(sec(t+5),186,262,1.18)[0];y=int(lp(-280,56,q));y2=int(lp(480,56,q))
        for im,x,yy,col in((A,14,y,(226,52,70)),(B,142,y2,(70,190,160))):
            k=im[8:288,78:192]
            if yy==56:panel(v,k,x,yy,114,280,col)
            else:y0,y1=max(0,yy),min(VH,yy+280);v[y0:y1,x:x+114]=k[y0-yy:y1-yy]
        if q>=1:
            for x,s_,col in((71,'SORE',(255,140,140)),(199,'NORMAL',(150,240,210))):txt(v,(x,34),s_,VT(32),col,'mm')
        LB(v,t,a+.03,c['lump']-.04,'IT STAYS','ON ONE SIDE')
    elif t<c['down']:
        a=c['lump'];q=t-c['doesnt']-.12;v,p=vw(her(t,lp(.15,.9,ss(t,c['doesnt'],c['doesnt']+.25)),(0,0),lp(.45,0,ss(t,c['doesnt'],c['doesnt']+.2))),*keys(t,[(a,(150,232,1.34)),(c['down'],(150,214,1.5))]))
        if t<c['many']:
            b=card(v,t-a-.02,'NO LUMP,',"SO SHE'S CLEAR",340)
            if q>0:cross(v,q,*b)
        LB(v,t,c['many'],c['down']-.04,'MANY','HAVE NO LUMP')
    elif t<c['image']:
        a=c['down'];im=CT0.copy();q=ss(t,a,a+.55);r=ss(t,a+.68,a+1.0)
        if t<a+.62:hand_tube(im,'half',lp(210,164,q),lp(60,232,q),1.)
        else:
            h=HOLD['empty'];put(im,h['im'],h['m'],lp(164,520,r),lp(232,196,r),1.);d=TUB[4];shadow(im,d['m'],117,182,1.40,179,7) if r>.5 else None;put(im,d['im'],d['m'],117,182,1.40,179)
        dx,dy=shake(t-a-.55,3);v,p=vw(im,150+dx,250+dy,1.13);LB(v,t,a+.02,c['image']-.04,'PUT THE','CREAM DOWN',None,GRN)
    elif t<c['take']:
        a=c['image'];v,p=vw(scan(t,cl((t-a-.05)/.72)),*keys(t,[(a,(150,238,1.12)),(c['take'],(150,226,1.2))]));LB(v,t,a+.02,c['take']-.04,'IMAGE','THE BREAST',None,CY)
    elif t<c['onen']:
        a=c['take']
        if t<SCP:
            im=patch(t);h=PHIT;q=ss(t,a-.05,h);u=ss(t,h+.14,SCP);x,y=150,196
            if t>h:cv2.circle(im,(x,y),10,(70,12,24),-1);cv2.circle(im,(x,y),8,(150,34,48),-1);cv2.ellipse(im,(x,y),(10,10),0,150,300,(30,6,14),2);im[y+3:y+5,x+1:x+5]=(236,120,120)
            px,py=lp(230,x,q)+60*u,lp(90,y,q)-76*u;pun(im,px,py)
            if t>h:cv2.circle(im,(int(px)-3,int(py)+3),7,INK,-1);cv2.circle(im,(int(px)-3,int(py)+3),6,(214,66,74),-1);cv2.circle(im,(int(px)-5,int(py)+1),2,(255,190,170),-1)
            dx,dy=shake(t-h,3);v,p=vw(im,*keys(t,[(a,(160,220,1.14)),(h,(160,206,1.4)),(SCP,(168,200,1.3))]));
        else:v,p=vw(scope(t,ss(t,SCP-.05,SCP+.3)),150,232,1.14)
        LB(v,t,a+.02,c['onen']-.05,'TAKE A TINY','PIECE OF SKIN',None,GRN);v=cuts(v,t,c,[SCP])
    elif t<c['nask']:
        a=c['onen'];v,p=vw(her(t,.55,(0,0)),*keys(t,[(a,(150,226,1.36)),(c['nask'],(150,208,1.66))]));LB(v,t,a+.02,c['nask']-.04,'ONE NIPPLE THAT',"WON'T HEAL")
    elif t<c['ask']:
        a=c['nask'];im=ROOM.copy();hand_tube(im,'full',150+2*math.sin(t*3),252+lp(70,0,ss(t,a-.05,a+.25)),1.04);q=t-a-.62;dx,dy=shake(q,4);v,p=vw(im,150+dx,240+dy,1.13);b=card(v,t-a-.10,'IT WANTS','MORE CREAM',330)
        if q>0:cross(v,q,*b)
    elif t<c['last']:
        a=c['ask'];q=keys(t,[(a,(186,236,1.62)),(c['last'],(192,226,1.40))]);im=sec(t,1,1,1,mass=1.);u=ss(t,a+.42,a+.95);h=ss(t,a-.05,a+.38);X,Y_0=214,int(SEC['ys'][214])
        if t>a+.40:                                        # the round blade takes a core of that skin
            core=im[Y_0-2:Y_0+34,X-8:X+9].copy();im[Y_0-3:Y_0+34,X-9:X+10]=INK;im[Y_0+2:Y_0+32,X-7:X+8]=(70,16,38);yy=int(Y_0-2-46*u);im[yy-1:yy+37,X-9+int(16*u):X+10+int(16*u)]=INK;im[yy:yy+36,X-8+int(16*u):X+9+int(16*u)]=core
        d=PUN;pun(im,X+4+lp(70,0,h)+16*u,Y_0+4-lp(80,0,h)-46*u,.62);v,p=vw(im,*q);LB(v,t,a+.02,c['last']-.02,"IT'S ASKING FOR",'A BIOPSY',None,GRN)
    else:                                                  # the hand puts the cream back: first frame again
        a=c['last'];q=ss(t,a+.10,a+.90);im=CT0.copy();d=TUB[0];h=HOLD['empty']
        if q<1:put(im,h['im'],h['m'],lp(160,470,q),lp(262,236,q),.80)
        shadow(im,d['m'],TX,TY,TS,TR,8);put(im,d['im'],d['m'],TX,TY,TS,TR);tag(im,TX-2,TY-6,TR+90,.9)
        v,p=vw(im,150,262,1.13);LB(v,t,a+.05,DUR+.5,'PUT THE CREAM','BACK',None,GRN,36)
    return cuts(v,t,c,CUT)
BGP=vw(bgd('0a0e1c 12182c 1c2440 28345a',4,(135,200,150)),150,260,1.1)[0]
if __name__=='__main__':main('ductclimbers',frame,DUR,sys.argv)
