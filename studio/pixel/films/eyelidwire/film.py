"""An eyelid droops after surgery low in the neck. We follow the wire: brain, cord, over the lung tip, back up to the eye."""
import sys;sys.path[:0]=['/home/claude/px/vid/eyelidwire','/home/claude/px']
from place import *
from sect import section
C,DUR=cues('eyelidwire',dict(next=('the next',0,-.06),lid0=('eyelid',0,-.10),how=('how',0,-.03),born=('he was',0,-.09),extra=('extra rib',0,-.05),sq=('it squeezed',0,-.05),out=('so they',0,-.03),took=('took it',0,0),now=('now one',0,-.09),pup=('and that',0,-.04),follow=('follow the',0,-.09),goes=('it goes',0,-.05),eye0=('the eye',0,0),long=('the long',0,-.08),down=('down the',0,-.08),past=('past the',0,-.03),top=('to the',1,-.03),over=('out over',0,-.05),beside=('just beside',0,-.04),back=('then all',0,-.05),lifts=('it lifts',0,-.09),opens=('it opens',0,-.07),dark=('the dark',0,-.05),sweat=('and it',0,-.08),hurt=('heard it',0,-.09),down2=('down here',0,0),three=('and three',0,-.04),l3=('three lights',0,0),up=('up there',0,-.22),tired=('just tired',0,-.09),pair=('tired lids',0,-.05),shr=('tiredness',0,-.08),one=('one pupil',0,-.05),horner=('its called',0,-.09),nobody=('and if',0,-.09),scan=('then scan',0,-.09),neck=('neck to',1,-.03),new=('new with',0,-.09),emer=('emergency',0,-.09),art=('the artery',0,-.09),torn=('may be',0,-.03),lid=('the lid',1,-.09),ends=('the wire ends',0,-.20)),tail=1.0)
c=C;NB=Body('near');WB=Body('wide');R1=lambda x:round(x*20)/20
DR=(.69,1.);PS=(1.2,2.6);GZ=(0,-1.3)
def blink(t):return 0. if (t*.31+.15)%1>.965 else 1.
def ring(v,x,y,t,col=(255,206,84),r0=10,r1=34):
    for j in range(2):p=(t*1.3+j*.5)%1;cv2.ellipse(v,(int(x),int(y)),(int(lp(r0,r1,p)),)*2,0,0,360,(20,8,14),4 if p<.4 else 3);cv2.ellipse(v,(int(x),int(y)),(int(lp(r0,r1,p)),)*2,0,0,360,col,2 if p<.4 else 1)
def lamps(v,t,t0,lv,y=26):
    """the score: three lamps at the end of the wire"""
    y=int(lp(-70,y,ss(t,t0,t0+.18)));x0,w,h=9,252,58
    if y<2:return
    v[y+3:y+h+3,x0+3:x0+w+3]=(5,6,8);v[y-1:y+h+1,x0-1:x0+w+1]=(8,8,12);v[y:y+h,x0:x0+w]=(16,26,28);v[y:y+2,x0:x0+w]=(96,190,160)
    cv2.line(v,(x0+4,y+17),(x0+w-5,y+17),(70,44,14),3);n=sum(a>.5 for a in lv);cv2.line(v,(x0+4,y+17),(x0+w-5,y+17),(230,164,40) if n else (74,72,84),1)
    for i,(nm,a) in enumerate(zip(('LID','PUPIL','SWEAT'),lv)):
        cx,cy=x0+42+i*84,y+17;fl=a if not .02<a<.98 else a*(int(t*31+i)%2)
        if fl>.05:
            yy,xx=np.mgrid[max(0,cy-22):cy+23,cx-34:cx+35];d=np.hypot((xx-cx)*.72,yy-cy);q=(BB2[yy,xx]<.62*fl*np.clip(1-d/22,0,1)**1.2);v[yy[q],xx[q]]=(255,196,70)
        cv2.circle(v,(cx,cy),12,(10,8,10),-1);cv2.circle(v,(cx,cy),11,(198,150,60) if fl>.05 else (88,84,92),-1);yy,xx=np.mgrid[cy-9:cy+10,cx-9:cx+10];d=np.hypot(xx-cx,yy-cy);q=d<9;s=np.clip(.62-.035*(xx-cx)-.045*(yy-cy)-.02*d,0,.99);P=ON_P if fl>.05 else OFF_P;v[yy[q],xx[q]]=P[np.clip((s*len(P)+(BB2[yy,xx]-.5)*.7),0,len(P)-1).astype(int)][q];cv2.circle(v,(cx,cy),9,(20,12,14),1);v[cy-5:cy-2,cx-5:cx-2]=(255,255,250) if fl>.05 else (150,150,164)
        txt(v,(cx,y+43),nm,VT(32),(255,226,140) if fl>.05 else (150,98,106) if int(t*5)%2 and a<.05 else (126,122,136),'mm')
ON_P=hx('b8600c e89018 ffc030 ffe070 fff6c0 ffffff');OFF_P=hx('1a1820 282632 3a3846 504e5e 6a687a');BB2=np.tile(B8+.5,(66,38))[:VH,:VW]
def redcard(v,q,a,b=None,y=170):
    w,h=246,92 if b else 64;x=(VW-w)//2;hh=max(4,int(h*ss(q,0,.12)));y0=y+(h-hh)//2;v[y0+5:y0+hh+5,x+5:x+w+5]=(10,4,8);v[y0-3:y0+hh+3,x-3:x+w+3]=(24,6,12);v[y0:y0+hh,x:x+w]=(206,30,46);v[y0:y0+2,x:x+w]=(255,120,120);j=min(4,hh//3);v[y0+j:y0+j+1,x+5:x+w-5]=(255,190,180);v[y0+hh-j-1:y0+hh-j,x+5:x+w-5]=(255,190,180)
    if q>.1:
        txt(v,(VW//2+2,y+h//2-(20 if b else 0)+3),a,VT(48),(90,6,18),'mm');txt(v,(VW//2,y+h//2-(20 if b else 0)+1),a,VT(48),(255,248,236),'mm')
def comet(B,u,t,back=1):
    def f(im,ox,oy):
        k=1. if B.near else .45
        for i in range(12,-1,-1):
            if u-i*.0045<0:continue
            x,y=B.at(u-i*.0045)-(ox,oy);r=max(1,int((9-i*.6)*k));cv2.circle(im,(int(x),int(y)),r,((255,250,220) if i<2 else (255,214,90) if i<6 else (232,140,30)),-1)
        x,y=B.at(u)-(ox,oy);cv2.circle(im,(int(x),int(y)),int(14*k+2*math.sin(t*30)),(255,236,150),1)
        for j in range(5):a=t*9+j*1.26;q=int((13+5*math.sin(t*17+j))*k);cv2.line(im,(int(x+q*math.cos(a)*.7),int(y+q*math.sin(a)*.7)),(int(x+q*math.cos(a)*1.3),int(y+q*math.sin(a)*1.3)),(255,246,190),1)
    return f
_xm=NB.D['xrib']['m'];_xe=dil(_xm)&~_xm;_xi=NB.D['xrib']['im'];XC=[float(q) for q in NB.px((-.060,.648))]
def ghostrib(im,ox,oy,t,a=1.):
    h,w=im.shape[:2];q=_xe[oy:oy+h,ox:ox+w]&((NB.XX+NB.YY+int(t*18))[oy:oy+h,ox:ox+w]%11<7);q=dil(q,2);im[q]=(255,236,200) if int(t*6)%2 else (255,170,90)
def ribfly(im,ox,oy,k):
    """the extra rib is lifted out: up and away to the left"""
    ys,xs=np.nonzero(_xm);x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1;a,m=_xi[y0:y1,x0:x1],_xm[y0:y1,x0:x1];put2(im,a,m,(x0+x1)/2-ox-70*k**1.6,(y0+y1)/2-oy-300*k**1.8,1+.35*k,-46*k)
def put2(im,a,m,x,y,sc,rot):
    h,w=m.shape;A=cv2.getRotationMatrix2D((w/2,h/2),rot,sc);A[0,2]+=x-w/2;A[1,2]+=y-h/2;s=(im.shape[1],im.shape[0]);aa=cv2.warpAffine(a,A,s,flags=0);mm=cv2.warpAffine(m.astype(np.uint8),A,s,flags=0)>0;im[dil(mm,5)]=(24,8,8);im[mm]=aa[mm]
_r=np.random.default_rng(8);SWT=[]
while len(SWT)<34:
    x,y=_r.uniform(-62,-6),_r.uniform(826,872)
    if len(SWT)>24:x,y=_r.uniform(-60,-46),_r.uniform(770,812)
    if (x/66)**2+((y-800)/78)**2<.96 and all(math.hypot(x-a,y-b)>5.5 for a,b,*_ in SWT):SWT.append((x,y,_r.uniform(1.0,1.9),_r.uniform(0,.75),_r.uniform()))
def sweat(M_,q):
    """beads on HIS RIGHT half only"""
    def f(im):
        for x,y,r,d,u in SWT:
            k=cl((q-d)/.35)
            if k<=0:continue
            run=max(0,q-d-.55)*(26 if u>.62 else 0);X,Y=M_.px(x,y-run);R=max(1.,r*k/M_.e*1.15);
            if run>1:cv2.line(im,tuple(int(e) for e in M_.px(x,y)),(int(X),int(Y)),(250,226,196),max(1,int(R*.5)))
            cv2.ellipse(im,(int(X+1),int(Y+R*.5+1)),(int(R),int(R*1.2)),0,0,360,(150,88,56),-1);cv2.ellipse(im,(int(X),int(Y)),(int(R),int(R*1.2)),0,0,360,(168,206,222),-1);cv2.ellipse(im,(int(X),int(Y+R*.35)),(max(1,int(R*.7)),max(1,int(R*.7))),0,0,360,(222,242,248),-1);X,Y,j=int(X-R*.4),int(Y-R*.5),max(1,int(R*.4))
            if 0<=Y<im.shape[0]-3 and 0<=X<im.shape[1]-3:im[Y:Y+j,X:X+j]=(255,255,255)
        return im
    return f
def frame(t):
    if t>DUR-.034:t=DUR-.034
    lamp=None
    if t<c['next']:                                                 # the mirror
        o=cl((t-.0)/.10);d=ss(t,.26,.46);op=(lp(1.,.68,d)*o,1.*o);im,p=mirror(t,dress=1.,open=(R1(op[0]),R1(op[1])),pup=(R1(lp(2.3,1.2,d)),2.3),gaze=GZ,brow=(R1(.25*ss(t,.6,.8)),0))
        v,q=view(im,*keys(t,[(0,(150,240,1.11)),(.5,(158,250,1.22)),(c['next'],(172,262,1.42))]));x,y=q(*p(-54,653));sx,sy=shake(t-.46,2.5);v=np.roll(v,(int(sy),int(sx)),(0,1))
        LB(v,t,.12,c['next']-.03,'SURGERY ABOVE','HIS COLLARBONE',None,RED,26);ring(v,x,y,t,(255,90,90),22,46) if t>.75 else None
    elif t<c['born']:                                               # him, directly: he tries to lift it, it sinks again
        a,b,h=c['next'],c['lid0'],c['how'];k=ss(t,a+.25,a+.55)*(1-ss(t,b,b+.40));op=(R1(lp(.66,.90,k)*blink(t)),blink(t));im,p=person(HE,ROOM,2,t,dress=1.,open=op,pup=PS,gaze=GZ,brow=(R1(.25+.55*k),R1(.35*k)),worry=R1(.4*ss(t,h,h+.2)))
        v,q=view(im,*keys(t,[(a,(150,268,1.12)),(b,(146,250,1.32)),(h-.05,(136,248,1.5)),(c['born'],(108,238,2.2))]))
        LB(v,t,a+.05,h-.03,'NEXT MORNING','HIS LID DROOPED',None,RED);LB(v,t,h,c['born']-.03,'HOW?','',None,GOLD)
    elif t<c['now']:                                                # the extra rib
        a,e,s,o=c['born'],c['extra'],c['sq'],c['took'];k=0.;ex=None
        if t<s:
            g=ss(t,e-.35,e+.1);rib=1. if g>.5 else 0.
            def ex(im,ox,oy):
                if g<=.5:ghostrib(im,ox,oy,t)
            kw=dict(rib=rib,plex=None)
        elif t<o:
            k=ss(t,s+.05,s+.75)
            def ex(im,ox,oy):
                h,w=im.shape[:2];sl=(slice(oy,oy+h),slice(ox,ox+w));m=NB.D['plex%d'%kw['plex']]['m'][sl];d=np.hypot(NB.XX[sl]-176,(NB.YY[sl]-690)*1.1);q=m&(BB(NB.h,NB.w)[sl]<k*(1.15-d/58)*(.75+.25*math.sin(t*14)));im[q]=np.clip(im[q]*.62+np.array([150,10,20])*.75,0,255).astype(np.uint8)
            kw=dict(rib=1.,plex=int(round(5*k+.35*math.sin(t*22)*(k>.95))) if k<1 else 5-int(math.sin(t*16)>.55))
        else:
            k=cl((t-o-.05)/.62);kw=dict(rib=0.,plex=int(round(5*(1-ss(t,o+.1,o+.5)))));
            def ex(im,ox,oy):
                if k<1:ribfly(im,ox,oy,k)
        v,p=NB.view(t,*keys(t,[(a,(300,560,.72)),(a+.55,(215,690,1.35)),(s,(200,692,1.6)),(s+.6,(176,706,1.75)),(o,(180,694,1.55)),(c['now'],(196,680,1.25))]),over=ex,wire=0,**kw)
        if e<t<s:ring(v,*p(*XC),t,(255,170,90),30,70)
        LB(v,t,a+.05,s-.03,'BORN WITH AN','EXTRA RIB',p(150,672) if t>e+.05 else None,GOLD);LB(v,t,s+.02,c['out']-.03,'IT SQUEEZED','HIS ARM NERVES',None,RED);LB(v,t,c['out']+.02,c['now']-.03,'SO THEY','TOOK IT OUT',None,GRN)
    elif t<c['follow']:                                             # lid, pupil
        a,b=c['now'],c['pup'];im,p=person(EY,ROOM,0,t,open=(DR[0]*blink(t),blink(t)),pup=PS,gaze=GZ,brow=(.25,0));v,q=view(im,*keys(t,[(a,(150,232,1.14)),(b-.1,(112,226,1.6)),(b+.5,(146,240,1.14)),(c['follow'],(146,240,1.22))]))
        if t>b+.35:
            ring(v,*q(*p(-36.5,809)),t,(255,90,90),25,40);x,y=q(*p(36.5,809));cv2.circle(v,(x,y),27,(20,8,14),3);cv2.circle(v,(x,y),27,(110,236,190),1)
        LB(v,t,a+.05,b-.03,'ONE LID','HANGS',None,RED);LB(v,t,b+.02,c['follow']-.03,'THAT PUPIL','IS SMALL',None,RED)
    elif t<c['long']:                                               # the short way is not the way
        a,g,e=c['follow'],c['goes'],c['eye0'];A=NB.at(0);E=np.array(NB.eyes[0])
        def ex(im,ox,oy):
            k=ss(t,g+.5,e+.15);n=int(13*k)
            for i in range(n):q=A*(1-i/12)+E*(i/12)-(ox,oy+22*math.sin(math.pi*i/12));cv2.circle(im,(int(q[0]),int(q[1])),4,(20,8,14),-1);cv2.circle(im,(int(q[0]),int(q[1])),3,(255,246,220) if (i-int(t*12))%4 else (255,190,60),-1)
        v,p=NB.view(t,*keys(t,[(a,(320,330,1.05)),(g,(318,300,1.75)),(c['long'],(290,296,1.95))]),over=ex,upto=.22*ss(t,a+.15,g),rib=0.)
        ring(v,*p(*A),t,(255,214,90),16,46)
        if t>e-.1:ring(v,*p(*E),t,(140,240,200),34,64)
        LB(v,t,a+.05,g-.03,'FOLLOW','THE WIRE',None,GOLD);LB(v,t,g+.02,c['long']-.03,'FROM THE BRAIN','TO THE EYE',None,GOLD)
    elif t<c['down']:
        a=c['long'];u=ss(t,a+.05,a+1.05);v,p=WB.view(t,*keys(t,[(a,(150,250,1.12)),(c['down'],(146,262,1.18))]),upto=u,rib=0.,over=comet(WB,u,t) if u<.99 else None);LB(v,t,a+.05,c['down']-.03,'THE LONG WAY','ROUND',None,GOLD)
    elif t<c['lifts']:                                              # the ride
        a,pa,tp,ov,be,bk,z=[c[k] for k in('down','past','top','over','beside','back','lifts')];ux,ug=NB.ux,NB.ug;ulo=(ux+ug)/2
        u=np.interp(t,[a,pa,tp+.55,ov,ov+.95,be+.25,bk+.02,z-.12],[.02,.24,ux-.05,ux-.005,ulo+.04,ug-.004,ug,.995]);z_=np.interp(t,[a,a+.4,ov,be,be+.4,bk,bk+.5,z],[1.25,1.5,1.5,1.7,1.95,1.95,1.35,2.1]);x,y=NB.at(u);la=NB.at(min(1,u+.02));off=np.interp(t,[a,ov,ov+.4,bk,bk+.3],[-26,-26,-20,0,14])
        def ex(im,ox,oy):
            if t>ov:ghostrib(im,ox,oy,t)
            comet(NB,u,t)(im,ox,oy)
        v,p=NB.view(t,lp(x,la[0],.5)+off,y+(26 if t<bk else 10),z_,over=ex,rib=0.)
        sp=abs(float(np.interp(t,[a,a+.3,ov-.7,ov,bk,bk+.2,z],[60,220,120,20,0,420,300])))
        if sp>150:
            up=t>bk
            for i in range(9):r=np.random.default_rng(i);xx=int(r.integers(4,266));yy=int((r.integers(0,480)+(1 if up else -1)*t*sp*3)%480);cv2.line(v,(xx,yy),(xx,yy+int(sp/12)),(150,226,200),1)
        LB(v,t,a+.05,pa-.03,'DOWN THE','SPINAL CORD',None,GOLD);LB(v,t,pa,tp-.03,'PAST','THE NECK',None,GOLD);LB(v,t,tp,ov-.03,'TO THE TOP','OF THE CHEST',None,GOLD);LB(v,t,ov,be-.03,'OUT OVER THE','TIP OF THE LUNG',None,RED);LB(v,t,be,bk-.03,'JUST BESIDE','THAT RIB',None,RED);LB(v,t,bk,z-.03,'ALL THE WAY','BACK UP',None,GOLD)
    elif t<c['hurt']:                                               # what it does
        a,o,s=c['lifts'],c['opens'],c['sweat']
        if t<s:
            k=ss(t,a+.12,a+.55);dk=ss(t,o+.15,c['dark']+.05);op=(R1(lp(.68,1.02,k)),1.);pu=R1(lp(1.6,3.9,ss(t,o+.45,c['dark']+.55)));im,p=person(ON,ROOM,0,t,fx=eyefx(ON,op,.92*dk) if dk>0 else None,open=op,pup=(pu,pu),gaze=(0,-.9),brow=(.05,0));v,q=view(im,*keys(t,[(a,(158,262,1.12)),(o,(150,250,1.25)),(s,(148,254,1.5))]))
            LB(v,t,a+.05,o-.03,'IT LIFTS','THE LID',None,GRN);LB(v,t,o+.02,s-.03,'OPENS THE PUPIL','IN THE DARK',None,GRN)
        else:
            im,p=person(EY,ROOM,0,t,fx=sweat(EY,t-s-.12),open=(1.,1.),pup=(2.2,2.2),gaze=GZ);v,q=view(im,*keys(t,[(s,(130,220,1.12)),(c['hurt'],(100,196,1.45))]));LB(v,t,s+.05,c['hurt']-.03,'LETS THAT SIDE','SWEAT',None,GRN)
        lamp=(ss(t,a+.40,a+.55),ss(t,c['dark']+.05,c['dark']+.2),ss(t,s+.55,s+.7));lamps(v,t,a+.05,lamp)
    elif t<c['tired']:                                              # hurt it down here
        a,b,l,u=c['hurt'],c['down2'],c['l3'],c['up'];lv=[1-ss(t,l+.02+i*.24,l+.16+i*.24) for i in range(3)]
        if t<u:
            br=ss(t,b-.12,b+.12);cu=ss(t,c['three']-.05,l+.55);sx,sy=shake(t-b,8);v,p=NB.view(t,*keys(t,[(a,(230,650,1.3)),(b,(200,726,2.2)),(c['three'],(206,716,1.9)),(l+.5,(240,480,.95)),(u,(240,340,1.7))]),rib=0.,bruise=br,cut=max(.012 if br>0 else 0,cu));v=np.roll(v,(int(sy),int(sx)),(0,1))
            if 0<=t-b<.35:edge(v,(150,14,60))
            if t<c['three']:ring(v,*p(*NB.at(NB.ug)),t,(220,90,200),22,60)
            LB(v,t,a+.05,c['three']-.03,'HURT IT','DOWN HERE',None,RED);LB(v,t,c['three'],c['tired']-.03,'THREE LIGHTS','GO OUT UP THERE',None,RED)
        else:
            k=ss(t,u+.02,u+.28);im,p=person(ON,ROOM,0,t,open=(R1(lp(1.,.66,k)),1.),pup=(R1(lp(2.4,1.2,k)),2.),gaze=GZ,brow=(R1(.25*ss(t,u+.4,u+.6)),0));v,q=view(im,*keys(t,[(u,(150,250,1.5)),(c['tired'],(154,254,1.22))]));LB(v,t,c['three'],c['tired']-.03,'THREE LIGHTS','GO OUT UP THERE',None,RED)
        lamps(v,t,-9,lv)
    elif t<c['shr']:                                                # tired lids droop as a pair
        a,b=c['tired'],c['pair'];k=ss(t,a+.05,a+.55);n=.05*math.sin(t*5);op=R1(lp(1.,.60,k)+n*k);y=3*math.sin(t*2.4)*k;im,p=person(HE,ROOM,int(2+y),t,dress=1.,open=(op,op),pup=(2.2,2.2),gaze=(0,-1.2),brow=(-.1,-.1),mouth=0.);v,q=view(im,*keys(t,[(a,(150,226,1.12)),(c['shr'],(150,222,1.34))]))
        for sd in(-1,1):
            if t>b+.05:x,y=q(*p(36.5*sd,820));w=int(4*math.sin(t*7));cv2.polylines(v,[np.array([(x-8,y-30+w),(x,y-22+w),(x+8,y-30+w)],np.int32)],False,(20,8,14),6);cv2.polylines(v,[np.array([(x-8,y-30+w),(x,y-22+w),(x+8,y-30+w)],np.int32)],False,(255,226,140),3)
        bx=card(v,t-a-.05,"HE'S JUST",'TIRED?',338);cross(v,t-c['shr']+.50,*bx);LB(v,t,b+.02,c['shr']-.03,'TIRED LIDS DROOP','AS A PAIR',None,GOLD,30)
    elif t<c['horner']:                                             # the light goes down: only one pupil answers
        a=c['shr'];dk=ss(t,a+.12,a+.45);w=ss(t,a+.40,a+.95);op=(DR[0],1.);im,p=person(EY,NIGHT if dk>.5 else ROOM,0,t,fx=eyefx(EY,op,.92*dk),open=op,pup=(R1(lp(1.2,1.45,w)),R1(lp(2.3,4.2,w))),gaze=GZ,brow=(.2,0));v,q=view(im,*keys(t,[(a,(150,236,1.12)),(c['horner'],(150,234,1.24))]))
        if t>c['one']-.25:ring(v,*q(*p(-36.5,808)),t,(255,90,90),25,42)
        LB(v,t,a+.05,c['horner']-.03,"TIREDNESS DOESN'T",'SHRINK ONE PUPIL',None,RED)
    elif t<c['nobody']:                                             # its name
        a=c['horner'];im,p=person(HE,ROOM,2,t,dress=1.,open=(DR[0]*blink(t),blink(t)),pup=PS,gaze=GZ,brow=(.25,0));v,q=view(im,*keys(t,[(a,(128,236,1.5)),(c['nobody'],(146,252,1.18))]));lamps(v,t,a+.02,(0,0,0));LB(v,t,a+.08,c['nobody']-.03,'HORNER','SYNDROME',None,RED)
    elif t<c['scan']:                                               # no dressing on this neck
        a=c['nobody'];im,p=person(HE,ROOM,2,t,dress=0.,open=DR,pup=PS,gaze=(R1(-1.5*ss(t,a+.3,a+.5)),-.9),brow=(.35,.2));v,q=view(im,*keys(t,[(a,(150,262,1.14)),(c['scan'],(120,322,1.5))]));LB(v,t,a+.05,c['scan']-.03,'NOBODY','OPERATED?',None,GOLD,30)
        if t>a+.4:ring(v,*q(*p(-52,664)),t,(255,206,84),14,40)
    elif t<c['new']:                                                # the scanner runs along the wire
        a,n=c['scan'],c['neck'];y=lp(214,470,cl((t-a-.25)/(c['new']-a-.45)));y1=int(y)
        def ex(im,ox,oy):
            yy=y1-oy;h,w=im.shape[:2]
            for d,k in((9,.25),(6,.4),(3,.65)):s=slice(max(0,yy-d),max(0,min(h,yy+d)));im[s]=np.clip(im[s]*(1-k*.5)+np.array([120,240,255])*k*.6,0,255).astype(np.uint8)
            im[max(0,min(h-1,yy)):max(1,min(h,yy+2))]=(240,255,255)
        v,p=WB.view(t,*keys(t,[(a,(150,300,1.13)),(n,(148,330,1.35)),(c['new'],(140,372,1.5))]),rib=0.,scan=(196,y1),over=ex)
        for y2 in(p(0,196)[1],):cv2.line(v,(0,y2),(VW,y2),(90,200,220),1)
        x,y=p(0,y1);[cv2.rectangle(v,(xx,y-15),(xx+15,y+15),cc,-1) for xx,cc in((0,(14,22,30)),(VW-16,(14,22,30)))];[cv2.rectangle(v,(xx+2,y-12),(xx+12,y+12),(150,176,190),-1) for xx in(0,VW-16)];[cv2.rectangle(v,(xx+5,y-4),(xx+9,y+4),(120,250,255) if int(t*12)%2 else (240,255,255),-1) for xx in(0,VW-16)]
        LB(v,t,a+.05,n-.03,'THEN SCAN','ALONG THE WIRE',None,BLU,30);LB(v,t,n,c['new']-.03,'NECK','TO LUNG',None,BLU,30)
    elif t<c['art']:                                                # new, with pain
        a,e=c['new'],c['emer'];w=ss(t,a+.2,a+.5);im,p=person(HE,ROOM,2,t,dress=0.,open=(R1(lp(.68,.50,w)),R1(lp(1.,.72,w))),pup=PS,gaze=(0,-1.2),brow=(-.1,-.15),worry=R1(w),mouth=R1(.18*w));sx,sy=shake(t-e,6);v,q=view(im,*keys(t,[(a,(150,262,1.12)),(e,(142,274,1.18)),(c['art'],(142,274,1.24))]));v=np.roll(v,(int(sy),int(sx)),(0,1))
        for x,y,t0 in((-48,682,a+.30),(-44,862,a+1.05)):
            if t>t0:
                X,Y=q(*p(x,y));d=np.hypot(VXX-X,VYY-Y);k=(d<34+6*math.sin(t*9))&(BB2<.75-d/56);v[k]=np.clip(v[k]*.45+np.array([236,24,40])*.6,0,255).astype(np.uint8);ring(v,X,Y,t,(255,80,80),12,46)
        LB(v,t,a+.05,c['art']-.03,'NEW + NECK PAIN','OR HEADACHE?',None,RED,26)
        if t>=e:edge(v,(200,20,40));redcard(v,t-e,'EMERGENCY',None,206)
    elif t<c['lid']:                                                # the artery next to the wire
        a,b=c['art'],c['torn'];z=a+.42
        if t<z:v,p=NB.view(t,*keys(t,[(a,(240,520,1.3)),(z,(236,470,2.6))]),rib=0.)
        else:k=ss(t,b-.15,b+.55);im=section(t,k);sx,sy=shake(t-b,5);v,p=view(im,*keys(t,[(z,(140,250,1.45)),(b,(140,250,1.14)),(c['lid'],(120,240,1.32))]));v=np.roll(v,(int(sy),int(sx)),(0,1));edge(v,(150,14,34)) if t>b else None
        LB(v,t,a+.05,b-.03,'THE ARTERY','BESIDE THE WIRE',None,RED);LB(v,t,b,c['lid']-.03,'MAY BE TORN','',None,RED)
    else:                                                           # up the wire, back to the mirror
        a,e=c['lid'],c['ends']
        if t<e:
            u=lp(NB.ug,1.,ss(t,a-.05,e-.08));x,y=NB.at(u);v,p=NB.view(t,x+10,y+10,np.interp(t,[a,a+.3,e],[1.5,1.3,2.6]),rib=0.,bruise=1.,cut=1.,over=comet(NB,u,t) if 0 else None)
        else:
            q0=1-ss(t,DUR-.13,DUR-.05);im,p=mirror(t if t<DUR-.6 else t-DUR,dress=1.,open=(R1(.68*q0),R1(q0)),pup=PS,gaze=GZ,brow=(R1(.25*q0),0));v,q=view(im,*keys(t,[(e,(196,170,2.3)),(e+.55,(172,240,1.36)),(DUR-.1,(150,240,1.11)),(DUR,(150,240,1.11))]))
        LB(v,t,a+.08,DUR-.22,'THE LID IS ONLY','WHERE IT ENDS',None,GOLD)
    return cuts(v,t,C,['next','born','now','follow','long','down','lifts','sweat','hurt','up','tired','shr','horner','nobody','scan','new','art','lid','ends',c['art']+.42])
VYY,VXX=np.mgrid[0:VH,0:VW].astype(float)
if __name__=='__main__':main('eyelidwire',frame,DUR,sys.argv)
