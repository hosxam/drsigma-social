import sys;sys.path.insert(0,'/home/claude/px/vid/yellowlunch')
from scen import *
import kit
C,DUR=cues('yellowlunch',dict(looked=('and he looked',0,-.05),today=('today his',0,-.08),why=('so why',0,-.08),back=('go back',0,-.08),drank=('he drank',0,-.08),slip=('a virus',0,-.08),moved=('and moved',0,-.05),hepa=('hepatitis',0,-.10),copied=('it copied',0,-.05),felt=('and he felt',0,-.08),immune=('then his',0,-.08),attack=('and attacked',0,-.02),week=('that was',0,-.08),fever=('fever',0,-.10),nausea=('nausea',0,-.10),ache=('and ache',0,-.06),but=('but liver',0,-.08),yellow=('a yellow',0,-.06),bili=('bilirubin',0,-.06),many=('with so',0,-.06),backs=('the yellow backs',0,-.08),first=('first his',0,-.08),dark=('goes dark',0,-.02),then=('then his eyes',0,-.08),so=('so the',0,.16),smoke=('like smoke',0,-.08),virus=('the virus is',0,-.08),andso=('and so are',0,-.08),scare=('what should',0,-.08),conf=('confusion',0,-.08),bleed=('or easy',0,-.05),fail=('thats a',0,-.08),rare=('its rare',0,-.08),hosp=('but it means',0,-.06),now=('hospital now',0,0),other=('otherwise',0,-.06),alc=('alcohol',0,0),protect=('and protect',0,-.08),test=('yellow eyes need',0,-.08),his=('his says',0,-.08),believe=('believe the',0,-.08)),tail=1.0)
c=C;LOOP=DUR-.44;vw=lambda im,cx,cy,z:view(im,cx,cy,max(1.11,z))
VT_=[(0,0),(c['copied'],.06),(c['copied']+.8,.42),(c['felt'],.62),(c['immune'],1.),(c['attack']+.3,.97),(c['week'],.80),(c['but'],.62),(c['many'],.52),(c['first'],.42),(c['so'],.32),(c['virus'],.22),(c['andso'],.05),(99,.04)]
YT=[(0,0),(c['many'],0),(c['backs']+.3,.12),(c['first'],.40),(c['then'],.60),(c['so'],.80),(c['virus'],.93),(99,.96)]
fv=lambda t:float(np.interp(t,[a for a,_ in VT_],[b for _,b in VT_]));fy=lambda t:float(np.interp(t,[a for a,_ in YT],[b for _,b in YT]))
ORDER=[int(i) for i in np.random.default_rng(3).permutation(NC)]
RANK=np.argsort(ORDER)
def hv(t,a,b,mx=1.):return np.clip((float(ss(t,a,b))*1.5*mx-RANK/NC*.5*1)/1.*1.4,0,1)*(RANK<NC*mx)
def chip(v,t,t0,s,col,x=150,y=26,w=None):
    if t<t0:return
    q=float(ss(t,t0,t0+.14));w=w or 14+13*len(s);yy=int(lp(-50,y,q));x=int(x)
    if yy<-24:return
    v[max(0,yy+3):yy+39,x+3:x+w+3]=(8,4,14);v[max(0,yy-2):yy+38,x-2:x+w+2]=INK;v[max(0,yy):yy+36,x:x+w]=(248,242,230);v[max(0,yy):max(0,yy+7),x:x+w]=col
    if yy>0:
        for a in(.25,.75):v[yy-5:yy+4,x+int(w*a)-2:x+int(w*a)+1]=(210,214,224)
        txt(v,(x+w//2,yy+22),s,VT(32),(26,16,34),'mm')
def bigface(t,yel,ill,M_='head',y=252,sc=.98,dy=0.,rot=0.,bg=None,**kw):
    m=MP[M_];im=(HB_ if ill<.5 else HBill).copy() if bg is None else bg.copy();a=m.draw(yel=yel,sick=round(.32*ill*8)/8*(ill>.55),**kw);face(im,m,a,150,y+dy,sc,rot);return im
def frame(t):
    t=float(t);v=None
    if t<c['today']:
        ill=float(ss(t,.08,.36));yel=1-float(ss(t,.10,.40));lk=c['looked'];up=float(ss(t,lk,lk+.3));drop_=26*ss(t,.10,.34)*(1-.55*up)+3*math.sin(t*3.1)
        o=lp(1.,.52,ill)+.42*up;im=bigface(t,yel,ill*(1-up),dy=drop_,rot=(5.5*ill+1.2*math.sin(t*2.3))*(1-.7*up),open=(o*blink(t,2.4,1.1),)*2,smile=lp(.9,-.3,ill),worry=ill*(1-.5*up),gaze=(0,-1.2*ill*(1-up)))
        th=float(ss(t,.30,.55))*(1-float(ss(t,lk-.05,lk+.18)))
        if th>0:thermo(im,lp(330,204,th),362+drop_,cl((t-.4)/.9),lp(80,58,th),.86)
        dx,dy=shake(t-.12,5);v,p=vw(im,*(lambda k:(k[0]+dx,k[1]+dy,k[2]))(keys(t,[(0,(150,238,1.18)),(.4,(150,250,1.13)),(lk,(150,252,1.20)),(lk+.35,(150,246,1.42)),(c['today'],(150,244,1.5))])))
        if .08<t<.5:
            for s in(-1,1):x,y=p(150+s*37,245);cv2.circle(v,(x,y),int(18+150*(t-.08)/.42),(255,240,190),2)
        chip(v,t,.10,'LAST WEEK',(206,56,84),8);LB(v,t,.10,lk-.04,'HE FELT','TERRIBLE',None,RD,72);LB(v,t,lk,c['today']-.04,'BUT HE','LOOKED FINE',None,TE,72)
    elif t<c['why']:
        a=c['today'];q=float(ss(t,a+.30,a+.98));M_=MP['eyes'];A0=M_.draw(yel=0.,open=(1.*blink(t,1.9,.2),1.));A1=M_.draw(yel=1.,open=(1.*blink(t,1.9,.2),1.),gaze=(1.*math.sin(t*2),0));d=np.abs(M_.X+36.5)+.6*np.abs(M_.Y-808);R_=lp(60,-6,q);k=d+3*np.sin(M_.Y*.7+t*7)>R_;im=np.where(k[...,None],A1,A0).astype(np.uint8);e=np.abs(d+3*np.sin(M_.Y*.7+t*7)-R_)<.8
        if q<1:im[e]=(255,244,170)
        v,p=vw(im[:H,:W],*keys(t,[(a,(150,226,1.14)),(c['why'],(138,220,1.42))]));chip(v,t,a+.02,'TODAY',(240,176,30),8);LB(v,t,a+.10,c['why']-.04,'HIS EYES ARE','YELLOW',None,YL)
    elif t<c['back']:
        a=c['why'];q=(t-a)/(c['back']-a);i=0 if q<.16 else 2 if q<.36 else 3;im=bedshot('cl',i,'day',1.);steam(im,86,320,t);dust(im,t);v,p=vw(im,*keys(t,[(a,(150,232,1.13)),(c['back'],(134,250,1.30))]));LB(v,t,a+.02,c['back']-.04,'SO WHY IS HE','ASKING FOR LUNCH?',None,YL)
    elif t<c['drank']:
        a=c['back'];q=(t-a-.06)/.105;im=ROSEB.copy();i=int(q) if q>0 else 0;pages(im,58,112,184,196,(q%1) if 0<q<7.6 else 0,back=True)
        for j in(1,2):
            if 0<q<7:qq=(q+j*.33)%1;k=1-qq;pages_ghost(im,k,j)
        dx,dy=shake(((t-a)%.105),2.2) if q<7.6 else (0,0);v,p=vw(im,*(lambda k:(k[0]+dx,k[1]+dy,k[2]))(keys(t,[(a,(150,236,1.32)),(c['drank'],(150,236,1.12))])))
        for i in range(2):x=60+i*38+int(6*math.sin(t*20));cv2.fillPoly(v,[np.array([(x,60),(x+30,42),(x+30,78)],np.int32)],INK);cv2.fillPoly(v,[np.array([(x+4,60),(x+27,46),(x+27,74)],np.int32)],(255,244,220))
        LB(v,t,a+.02,c['drank']-.04,'GO BACK','A MONTH',None,RO)
    elif t<c['slip']:
        a=c['drank'];im=water(t,float(ss(t,a+.25,c['slip']-.1))*.62);v,p=vw(im,*keys(t,[(a,(150,236,1.13)),(c['slip'],(150,292,1.62))]));LB(v,t,a+.02,c['slip']-.04,'HE DRANK','DIRTY WATER',None,(150,150,40))
    elif t<c['hepa']:
        a,m=c['slip'],c['moved'];q=lp(.12,1.12,(t-a)/(m-a)) if t<m else lp(1.12,2.75,(t-m)/(c['hepa']-m));im=gut(t,q,float(ss(t,m+.45,c['hepa'])));v,p=vw(im,*keys(t,[(a,(176,262,1.34)),(m,(180,300,1.30)),(m+.55,(132,212,1.36)),(c['hepa'],(112,166,1.75))]))
        LB(v,t,a+.02,m-.04,'A VIRUS SLIPPED','THROUGH HIS GUT',None,VI);LB(v,t,m,c['hepa']-.04,'AND MOVED INTO','HIS LIVER',None,VI)
    elif t<c['copied']:
        a=c['hepa'];im=hero(t,float(ss(t,a-.05,a+.28)));v,p=vw(im,*keys(t,[(a,(150,250,1.12)),(c['copied'],(150,244,1.3))]));LB(v,t,a+.02,c['copied']-.03,'HEPATITIS A','',None,VI)
    elif t<c['felt']:
        a=c['copied'];n=2**(1+4.3*cl((t-a-.05)/.85));vi=np.zeros(NC);ord_=[6,17,5,18,7,16,4,19];r_=n
        for j in ord_:vi[j]=min(20,max(0,r_));r_=max(0,(r_-6)*.42)
        im,b=tissue(t,2.4,-43,0,vir=vi);v,p=vw(im,*keys(t,[(a,(160,262,1.5)),(c['felt'],(150,260,1.12))]));LB(v,t,a+.02,c['felt']-.04,'IT COPIED','ITSELF',None,VI)
    elif t<c['immune']:
        a=c['felt'];vi=np.clip(9*float(ss(t,a-.6,a+.8))+3-RANK*.12,0,14);im,b=tissue(t,1.,0,0,vir=vi);v,p=vw(im,150,300,1.14);m=MP['bust'];up=soft_ok.copy();A=m.draw(open=(blink(t,2.2,.7),)*2,smile=.7);face(up,m,A,150,248+1.4*math.sin(t*2),.88);w,_=vw(up,150,196,1.18);k=int(lp(0,236,ss(t,a-.02,a+.18)));v=v.copy();v[:k]=w[:k];v[k:k+4]=(255,236,170);v[k+4:k+6]=INK;LB(v,t,a+.03,c['immune']-.03,'AND HE','FELT NOTHING',None,TE)
    elif t<c['week']:
        a,k=c['immune'],c['attack'];tg=[2,4,6,14,16,18,5,17,3,15];tc=[]
        for j,i in enumerate(tg):
            cx,cy=cen(i);sd=-1 if CID[i][0]==0 else 1;s=float(ss(t,a+.05+j*.05,k+.12+j*.05));u=lp(sd*190,cx+sd*16,s);vv=lp(cy-230,cy+6,s**.8);u+=1.6*math.sin(t*7+j);tc.append((u,vv+1.4*math.cos(t*6+j),j*.13))
        h=np.zeros(NC)
        for j,i in enumerate(tg):h[i]=float(ss(t,k+.30+j*.05,k+.75+j*.06))
        vi=np.clip(12-RANK*.12,0,14)*(1-h*.8);im,b=tissue(t,1.,0,0,vir=vi,hurt=h,tc=tc);
        for j,i in enumerate(tg):
            z=t-k-.22-j*.05
            if 0<z<.22:x,y=pt(b,tc[j][0]*.9,tc[j][1]);cv2.circle(im,(int(x),int(y)),int(6+90*z),(255,250,220) if z<.1 else (255,170,70),2)
        dx,dy=shake(t-k-.25,5);v,p=vw(im,*(lambda q:(q[0]+dx,q[1]+dy,q[2]))(keys(t,[(a,(150,250,1.13)),(k,(150,262,1.22)),(c['week'],(146,256,1.62))])));LB(v,t,a+.02,k-.03,'THEN HIS IMMUNE','SYSTEM NOTICED',None,BL_);LB(v,t,k,c['week']-.04,'IT ATTACKED THE','INFECTED CELLS',None,BL_)
    elif t<c['fever']:
        a=c['week'];i=2 if .55<t-a<.68 else int((t-a)*2.6)%2;im=bedshot('sick',i,'ill');dx=1.2*math.sin(t*52);v,p=vw(im,*keys(t,[(a,(150+dx,262,1.14)),(c['fever'],(146+dx,220,1.55))]));chip(v,t,a,'LAST WEEK',(206,56,84),8,84);LB(v,t,a+.02,c['fever']-.04,'THAT WAS HIS','TERRIBLE WEEK',None,RD)
    elif t<c['ache']:
        a,n=c['fever'],c['nausea'];na=t>=n;im=bigface(t,0.,1.,dy=20+(6*math.sin((t-n)*9) if na else 0),rot=(7*math.sin((t-n)*8) if na else 4),open=(.5 if na else .62,)*2,worry=1.,smile=-.5,gaze=(0,-1.5))
        if not na:thermo(im,206,390,cl((t-a)/.5),58,.86);k=MP['head'];z=(BB<.24)&(np.hypot((X-150)/95,(Y-270)/130)<1);im[z]=(im[z]*.6+np.array([255,60,40])*.4).astype(np.uint8)
        else:z=(BB<.30)&(np.hypot((X-150)/95,(Y-270)/130)<1);im[z]=(im[z]*.6+np.array([90,190,70])*.4).astype(np.uint8)
        v,p=vw(im,*keys(t,[(a,(150,250,1.14)),(n,(150,250,1.20)),(n+.05,(150,262,1.30)),(c['ache'],(150,262,1.36))]))
        if na:   # the room turns
            for i in range(3):cv2.ellipse(v,(135,52+0*i),(74+i*16,16+i*5),0,(t*420+i*110)%360,(t*420+i*110)%360+120,(190,240,120),3)
        LB(v,t,a+.01,n-.03,'FEVER','',None,RD);LB(v,t,n,c['ache']-.03,'NAUSEA','',None,(110,170,50))
    elif t<c['but']:
        a=c['ache'];im=torso(t,float(ss(t,a-.05,a+.38)),1. if t>a+.34 else 0.);v,p=vw(im,*keys(t,[(a,(150,250,1.13)),(a+.35,(140,300,1.25)),(c['but'],(118,358,2.0))]));LB(v,t,a+.02,c['but']-.04,'AN ACHE','UNDER THE RIBS',None,RD,56 if 0 else 366)
    elif t<c['backs']:
        a,y_,m=c['but'],c['yellow'],c['many'];h=np.zeros(NC) if t<m else hv(t,m+.02,c['backs']-.05,.92);im,b=tissue(t,1.7,30,-10,hurt=h,yb=.22*float(ss(t,m+.3,c['backs'])),swept=1.,flow=1-.8*float(ss(t,m+.1,c['backs'])))
        # one bead is followed all the way : blood, cell, green channel
        if t<m:
            u0=((t-a)*.80)%1 if t<y_-.05 else cl((t-y_+.05)/(m-y_-.1))*.93;sd=1
            if u0<.8:uu=lp(118,2,ss(u0,0,.8));vv=-8+6*math.sin(u0*8)
            else:uu=0;vv=-8+(u0-.8)*420
            x,y=pt(b,uu,vv);bead(im,x,y,8)
        v,p=vw(im,*keys(t,[(a,(170,262,1.12)),(y_,(166,258,1.18)),(m,(158,256,1.30)),(c['backs'],(170,262,1.14))]));ptr=p(*[int(q) for q in (x,y)]) if t<m else None
        if ptr is not None and not(6<ptr[0]<264 and 90<ptr[1]<350):ptr=None
        LB(v,t,a+.02,y_-.04,'LIVER CELLS','ALSO CLEAR',None,(210,110,70));LB(v,t,y_,c['bili']-.04,'A YELLOW WASTE','',ptr,YL);LB(v,t,c['bili'],m-.04,'BILIRUBIN','',ptr,YL);LB(v,t,m,c['backs']-.04,'WITH SO MANY','HURT...',None,(130,110,140))
    elif t<c['first']:
        a=c['backs'];q=float(ss(t,a,c['first']-.1));im,b=tissue(t,1.7,60,20,hurt=np.full(NC,.92),yb=.18+.82*q,swept=.10,flow=.15,rate=1.7);v,p=vw(im,*keys(t,[(a,(150,260,1.13)),(c['first'],(200,256,1.42))]))
        for i in range(3):
            u=(t*1.5+i/3)%1;x,y=p(150+lp(-26,64,u),(180,262,330)[i]);P=[np.array([(x-6,y-8),(x+4,y),(x-6,y+8)],np.int32)];cv2.polylines(v,P,False,INK,7);cv2.polylines(v,P,False,(255,226,100),3)
        LB(v,t,a+.02,c['first']-.04,'THE YELLOW BACKS','UP INTO HIS BLOOD',None,YL)
    elif t<c['then']:
        a=c['first'];im=urine(t,float(ss(t,c['dark']-.22,c['dark']+.42)));v,p=vw(im,*keys(t,[(a,(150,244,1.13)),(c['then'],(150,250,1.36))]));LB(v,t,a+.02,c['then']-.04,'FIRST HIS URINE','GOES DARK',None,(150,80,20))
    elif t<c['so']:
        a=c['then'];k=float(ss(t,a+.16,a+.66));im=bigface(t,0.,0.,open=(1.05,1.05),worry=.3) if k<=0 else None
        if im is None:
            m=MP['head'];A0=m.draw(yel=0.,open=(1.05,1.05),worry=.3);A1=m.draw(yel=1.,open=(1.05,1.05),worry=.3);d=np.minimum(np.hypot(m.X-36.5,m.Y-808),np.hypot(m.X+36.5,m.Y-808))+4*np.sin(m.X*.3+m.Y*.2);A=np.where((d<150*k**1.5)[...,None],A1,A0).astype(np.uint8);im=HB_.copy();face(im,m,A,150,252,.98)
        v,p=vw(im,*keys(t,[(a,(150,236,1.5)),(c['so'],(150,238,1.34))]));LB(v,t,a+.02,c['so']-.04,'THEN HIS EYES','CHANGE',None,YL)
    elif t<c['smoke']:
        a=c['so'];im=chart(t,lp(.30,1.,float(ss(t,a-.35,c['smoke']-.12))));v,p=vw(im,*keys(t,[(a,(150,240,1.11)),(c['smoke'],(150,240,1.16))]));LB(v,t,a+.02,c['smoke']-.04,'SO THE COLOUR','COMES LATE',None,YL)
    elif t<c['virus']:
        a=c['smoke'];q=float(ss(t,a+.25,c['virus']-.2));im=fire(t,q);v,p=vw(im,*keys(t,[(a,(150,282,1.24)),(c['virus'],(150,268,1.12))]));LB(v,t,a+.02,a+.94,'LIKE SMOKE...','',None,YL);LB(v,t,a+.98,c['virus']-.04,'WHEN THE FIRE','IS SHRINKING',None,(240,110,40),300 if 0 else 366)
    elif t<c['andso']:
        a=c['virus'];q=(t-a)/(c['andso']-a);vi=np.clip((7*(1-q*1.05)-RANK*.12),0,9);h=np.clip(.92-(q*.9)-(RANK/NC)*.3,0,1);tc=[(-46+3*math.sin(t*2),-70+40*q,.1),(44,40-30*q,.4),(-40,120-30*q,.7),(52,-150+30*q,.2)];im,b=tissue(t,1.,0,0,vir=vi,hurt=h,yb=.85,swept=.5,flow=.6,tc=tc);v,p=vw(im,*keys(t,[(a,(150,260,1.34)),(c['andso'],(150,260,1.13))]));LB(v,t,a+.02,c['andso']-.04,'THE VIRUS IS','ON ITS WAY OUT',None,VI)
    elif t<c['scare']:
        a=c['andso'];q=t-a;i=0 if q<.45 else 2 if q<.6 else 3 if q<.85 else 4 if q<1.02 else 5;im=bedshot('up',i,'day',1.);steam(im,128,280,t);dust(im,t);v,p=vw(im,*keys(t,[(a,(140,232,1.13)),(c['scare'],(138,226,1.26))]));B=card(v,q-.05,'YELLOW MEANS',"HE'S WORSE",36);
        if q>.62:cross(v,q-.62,*B)
        LB(v,t,a+.02,c['scare']-.04,'SO ARE THE FEVER','AND THE NAUSEA',None,TE)
    elif t<c['conf']:
        a=c['scare'];im=bigface(t,1.,0.,bg=DARKR,open=(1.,1.),worry=.9,brow=(.2,.2),smile=-.4);v,p=vw(im,*keys(t,[(a,(150,240,1.14)),(c['conf'],(150,240,1.4))]));edge(v,(220,30,50)) if int(t*6)%2 else None;LB(v,t,a+.02,c['conf']-.04,'WHAT SHOULD','SCARE YOU?',None,RD)
    elif t<c['bleed']:
        a=c['conf'];g=2.6*math.sin((t-a)*8);im=bigface(t,1.,0.,bg=DARKR,dy=6,rot=5*math.sin((t-a)*4),open=(.70,.62),gaze=(g,.8*math.cos((t-a)*6)),worry=1.,brow=(.5,-.2),smile=-.3,mouth=.25);z=im.copy();s=int(9+5*math.sin(t*7));z2=np.roll(im,s,1);k=(BB<.45);z[k]=z2[k];v,p=vw(z,*keys(t,[(a,(150,244,1.2)),(c['bleed'],(150,244,1.34))]))
        for i in range(3):an=t*3+i*2.1;x,y=int(135+82*math.cos(an)),int(58+16*math.sin(an));txt(v,(x,y),'?',VT(48),(255,226,120),'mm',INK)
        edge(v,(220,30,50));LB(v,t,a+.01,c['bleed']-.03,'CONFUSION','',None,RD)
    elif t<c['fail']:
        a=c['bleed'];im=arm(t,cl((t-a-.05)/.65));v,p=vw(im,*keys(t,[(a,(150,240,1.13)),(c['fail'],(140,262,1.36))]));edge(v,(220,30,50));LB(v,t,a+.01,c['fail']-.04,'OR EASY','BLEEDING',None,RD)
    elif t<c['hosp']:
        a,r=c['fail'],c['rare'];im=liver(t,float(ss(t,a+.05,a+.95)));v,p=vw(im,*keys(t,[(a,(140,240,1.34)),(r,(148,244,1.16)),(c['hosp'],(150,244,1.13))]));edge(v,(220,30,50))
        if t>r:sz=float(ss(t,r,r+.18));L=PR['v4'];g_,m_=L[int(t*11)%16];w=int(172*lp(.1,.52,sz));q=(cv2.resize(g_,(w,w),interpolation=0),cv2.resize(m_.astype(np.uint8),(w,w),interpolation=0)>0);spr_(v,q,212,86)
        LB(v,t,a+.02,r-.04,"THAT'S A LIVER",'FAILING',None,RD);LB(v,t,r,c['hosp']-.04,'RARE WITH','THIS VIRUS',None,VI)
    elif t<c['other']:
        a=c['hosp'];im=hospital(t,(t-a-.10)/.55);v,p=vw(im,*keys(t,[(a,(150,226,1.13)),(c['now'],(150,250,1.22)),(c['other'],(154,276,1.75))]));LB(v,t,a+.02,c['other']-.04,'BUT IT MEANS','HOSPITAL, NOW',None,RD)
    elif t<c['protect']:
        a=c['other'];h=c['alc']-.12;q=float(ss(t,h,h+.45));im=alcohol(t,q);gx=lp(150,256,q**1.3);push_(im,min(gx-112,lp(-150,38,ss(t,a+.02,h))) if t<h else gx-112,300);v,p=vw(im,*keys(t,[(a,(150,262,1.13)),(c['protect'],(158,262,1.24))]));LB(v,t,a+.02,c['protect']-.04,'OTHERWISE,','NO ALCOHOL',None,(220,120,40))
    elif t<c['test']:
        a=c['protect'];im=family(t,cl((t-a-.10)/.5));v,p=vw(im,*keys(t,[(a,(150,270,1.12)),(c['test'],(150,274,1.2))]));LB(v,t,a+.02,c['test']-.04,'AND PROTECT','HIS FAMILY',None,TE,40)
    elif t<c['his']:
        a=c['test'];im=tube(t,float(ss(t,a+.10,a+.95)));v,p=vw(im,*keys(t,[(a,(150,262,1.12)),(c['his'],(150,264,1.22))]));LB(v,t,a+.02,c['his']-.04,'YELLOW EYES NEED','A BLOOD TEST',None,RD)
    elif t<c['believe']:
        a=c['his'];im=report(t,float(ss(t,a-.05,a+.25)),cl((t-a-.72)/.2));v,p=vw(im,*keys(t,[(a,(150,240,1.13)),(c['believe'],(150,244,1.26))]));LB(v,t,a+.02,c['believe']-.04,'HIS SAYS','HEPATITIS A',None,VI)
    elif t<LOOP:
        a=c['believe'];q=t-a;i=2 if q<.18 else 3 if q<.42 else 4 if q<.58 else (5 if int((q-.58)*5)%2==0 else 6);im=bedshot('cl',i,'day',1.);steam(im,86,320,t);dust(im,t);v,p=vw(im,*keys(t,[(a,(150,236,1.14)),(LOOP,(156,196,1.40))]));LB(v,t,a+.02,LOOP-.03,'BELIEVE','THE LUNCH',None,YL)
    else:
        im=bigface(t,1.,0.,open=(1.,1.),smile=.9);v,p=vw(im,*keys(t,[(LOOP,(150,240,1.30)),(DUR,(150,238,1.18))]))
    s0=c['copied']+.12;s1=c['scare']-.05
    if s0<t<s1 and not(c['so']<=t<c['smoke']) and not(c['felt']<=t<c['immune']) and not(c['andso']<=t):hud(v,t,fv(t),fy(t),float(ss(t,s0,s0+.2)))
    return cuts(v,t,C,['today','why','back','drank','slip','hepa','copied','immune','week','fever','ache','but','backs','first','then','so','smoke','virus','andso','scare','bleed','fail','hosp','other','protect','test','his','believe'])
def pages_ghost(im,k,j):
    A=np.full((150,184,3),(250,244,232),np.uint8);A[:2]=INK;A[-2:]=INK;A[:,:2]=INK;A[:,-2:]=INK
    for r in range(4):
        for q in range(7):A[14+r*34:32+r*34,10+q*25:26+q*25]=(206,196,188)
    put(im,A,np.ones(A.shape[:2],bool),150+(150 if j==1 else -170)*k,240-190*k*(1.2-k)+120*k*k,1-.3*k,(-60 if j==1 else 80)*k)
soft_ok=soft('0c1430 16204a 243266 364884 4c62a2 667ebc 8ca4dc',120,150);DARKR=soft('0a0208 1a0510 30081a 4c0e24 6c162e 90243c',150,240,160,.26,.36)
if __name__=='__main__':main('yellowlunch',frame,DUR,sys.argv)
