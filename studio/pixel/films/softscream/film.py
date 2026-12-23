"""She screams, her belly is soft: a clot from a quivering heart has shut the artery of the gut."""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/softscream']
from scen import *
C,DUR=cues('softscream',dict(belly=('but her belly',0,-.07),relax=('so everyone',0,-.07),should=('should they',0,-.07),start=('start in',0,-.08),years=('for years',0,-.08),top=('the top',0,-.08),sits=('so blood',0,-.06),sets=('and sets',0,-.04),morn=('and this morning',0,-.08),piece=('let go',0,-.52),let=('let go',0,.06),ride=('ride with',0,-.05),down=('down the',0,-.12),turn=('then a',0,-.08),branch=('into the',0,-.05),narrow=('the pipe',0,-.05),clot=('and the clot',0,-.03),jam=('jams',0,.02),beyond=('beyond it',0,-.08),starv=('the bowel',0,-.05),scr2=('thats the scream',0,-.08),press=('now press',0,-.08),soft2=('soft because',0,-.06),hand=('because your',0,-.05),outer=('trouble once',0,-.05),hasnt=('and it hasnt',0,-.06),so=('so soft',0,-.08),mean=('doesnt mean',0,.05),time=('it means',0,-.07),die=('but bowel',0,-.08),six=('6 hours',0,-.20),hard=('and when',0,-.08),turns=('turns hard',0,.05),dying=('thats the bowel',0,-.05),lact=('her lactate',0,-.08),late=('that can',0,-.05),huge=('huge pain',0,-.08),sb=('soft belly',0,-.05),irr=('irregular pulse',0,-.05),dont=('dont watch',0,-.08),ct=('get a',0,-.08),ang=('angiogram',0,-.05),call=('and call',0,-.08),vas=('vascular',0,-.05),whis=('her belly is',1,-.08),bel=('believe the',0,-.08)),1.25)
c=C;LOOP=DUR-.50;GRNc=(20,150,138);LBL=LB
# ---------------------------------------------------------------- flat things
def bench():
    v=.34+.10*noise(H,W,24,7)+.22*np.exp(-((X-150)**2+(Y-190)**2)/30000);im=ramp(np.clip(v,0,.99),hx('06141a 0a2229 10343c 184a54 266870'),.9).astype(np.uint8);d=Y-392-2*np.sin(X/40);k=d>0;w=ramp(np.clip(.66-.0022*d+.05*noise(H,W,2,3)+.08*np.exp(-d.clip(0)/5),0,.99),hx('241c34 4a3e60 766890 a89cc0 d4cce2'),.8);im[k]=w[k];im[np.abs(d)<1.2]=(10,8,18);return im
BENCH=bench();TB=pk('tube')
def _blood():
    a=TB['im'];m=TB['m'];h,w=m.shape;yy,xx=np.mgrid[0:h,0:w];k=m&(TB['pid']==0)&(yy>float(TB['top'][1])+38);a[k]=ramp(np.clip(.88-.79*np.abs((xx-w/2+7)/38.)**1.6,0,.99),hx('2a0208 54060e 82101a b01e26 d2403c ee7c68 ffc4b0'),.7)[k];a[k&(yy<float(TB['top'][1])+41)]=(255,140,120);a[k&(xx>w*.27)&(xx<w*.32)]=(255,214,204);z=m&(TB['pid']==0)&(yy>h*.58)&(yy<h*.80)&(xx>9)&(xx<w-10);a[z]=ramp(np.clip(.95-.9*np.abs((xx-w*.42)/w)**1.2,0,.99),hx('8c8478 b8b0a0 dcd4c0 f2ecd8 fffaf0'),.5)[z]
    for i,ww in enumerate((52,66,40)):y=int(h*(.63+.05*i));a[y:y+4,28:28+ww]=(60,52,70) if i else (210,60,70)
_blood()
def tube_(v,x,y,sc,rot,t):
    a,m=TB['im'],TB['m'];h,w=m.shape;A=cv2.getRotationMatrix2D((w/2,h/2),rot,sc);A[0,2]+=x-w/2;A[1,2]+=y-h/2;mm=cv2.warpAffine(m.astype(np.uint8),A,(v.shape[1],v.shape[0]),flags=0)>0;aa=cv2.warpAffine(a,A,(v.shape[1],v.shape[0]),flags=0);o=cv2.dilate(mm.astype(np.uint8),np.ones((3,3)))>0;s=np.roll(np.roll(o,8,0),7,1);v[s]=(v[s]*.5).astype(np.uint8);v[o]=(14,4,12);v[mm]=aa[mm]
def graph(v,t,q,x=112,y=118,w=146,h=150):
    """lactate over time: flat for hours, up only at the end"""
    v[y+4:y+h+4,x+4:x+w+4]=(6,6,10);v[y-2:y+h+2,x-2:x+w+2]=(150,164,172);v[y:y+h,x:x+w]=(8,16,28);v[y+26:y+h-18:16,x+10:x+w-8]=(22,38,56);v[y+26:y+h-18,x+10:x+w-8:16]=(22,38,56);txt(v,(x+8,y-1),'LACTATE',VT(32),(255,226,150))
    x0,y0,x1=x+12,y+h-34,x+w-12;cv2.line(v,(x0,y+30),(x0,y+h-16),(170,186,200),1);cv2.line(v,(x0,y+h-16),(x1+4,y+h-16),(170,186,200),1);txt(v,((x0+x1)//2,y+h-9),'TIME',SK,(170,186,200),'mm')
    u=np.linspace(0,1,90);n=max(2,int(90*q));yy=y0-2*np.sin(u*20)*0-76*np.clip((u-.62)/.38,0,1)**1.7;P=np.stack([lp(x0+2,x1,u),yy],1).round().astype(np.int32)[:n];late=q>.66;cv2.polylines(v,[P],False,(20,60,50),4)
    k=int(.62*90);cv2.polylines(v,[P[:k+1]],False,(80,236,170),2)
    if n>k+1:cv2.polylines(v,[P[k:]],False,(255,84,80),2)
    cv2.circle(v,tuple(int(a) for a in P[-1]),4 if int(t*8)%2 else 3,(255,250,230),-1)
def phone(v,t,q,call):
    """a phone on the bench, ringing the vascular surgeon"""
    y0=int(lp(520,92,q));x0=62+(int(2*math.sin(t*70)) if call and (t*1.4)%1<.55 else 0);w,h=146,250;I=Image.fromarray(v);d=ImageDraw.Draw(I);d.fontmode='1'
    d.rounded_rectangle((x0+7,y0+9,x0+w+7,y0+h+9),16,fill=(6,14,20));d.rounded_rectangle((x0-3,y0-3,x0+w+3,y0+h+3),18,fill=(10,8,18));d.rounded_rectangle((x0,y0,x0+w,y0+h),16,fill=(62,66,92));d.rounded_rectangle((x0+2,y0+2,x0+w-4,y0+h-4),15,fill=(36,38,58));d.rounded_rectangle((x0+8,y0+14,x0+w-8,y0+h-14),8,fill=(16,34,52));v[:]=np.array(I)
    if y0>VH-30:return
    a,b,c_,d_=max(0,y0+14),min(v.shape[0],y0+h-14),x0+8,x0+w-8;yy,xx=np.mgrid[a:b,c_:d_];g=ramp(np.clip(.25+.5*np.exp(-(((xx-x0-73)/60.)**2+((yy-y0-80)/60.)**2)),0,.99),hx('0a1c30 10304a 184a66 266c86 3e94a4'),.9).astype(np.uint8);v[a:b,c_:d_]=g
    X0,Y0=x0+w//2,y0+76
    for j in range(3):
        r=26+((t*30+j*14)%42);cc=tuple(int(z*(1-(r-26)/46)+30) for z in(110,230,200));cv2.circle(v,(X0,Y0),int(r),cc,1)
    cv2.circle(v,(X0,Y0),25,(10,20,30),-1);cv2.circle(v,(X0,Y0),23,(240,236,226),-1)
    # a small vessel emblem: artery that forks
    for th,cl_ in((8,(90,14,24)),(5,(216,48,52)),(1,(255,170,150))):
        for P in([(X0,Y0-17),(X0,Y0+1)],[(X0,Y0),(X0-9,Y0+15)],[(X0,Y0),(X0+9,Y0+15)]):cv2.line(v,P[0],P[1],cl_,th)
    txt(v,(X0,y0+128),'VASCULAR',VT(32),(255,250,240),'mm');txt(v,(X0,y0+150),'SURGEON',VT(32),(255,250,240),'mm');txt(v,(X0,y0+176),'CALLING'+'.'*(int(t*4)%4),SK,(150,230,210),'mm')
    for x,cc in((X0-32,(60,190,120)),(X0+32,(214,56,66))):cv2.circle(v,(x,y0+206),14,(8,16,24),-1);cv2.circle(v,(x,y0+206),12,cc,-1);cv2.ellipse(v,(x,y0+208),(6,4),0,180,360,(255,255,250),3)
def tick(v,x,y,q,cc=(255,120,90)):
    if q<=0:return
    P=[(x,y+6),(x+6,y+13),(x+18,y-3)]
    for w,k in((6,(8,20,22)),(3,cc)):
        cv2.line(v,P[0],P[1],k,w)
        if q>.5:cv2.line(v,P[1],P[2],k,w)
def panel(v,t,y=300):
    a=c['huge'];x,w,h=14,242,124;u=ss(t,a-.02,a+.14);hh=max(4,int(h*u));v[y+4:y+hh+4,x+4:x+w+4]=(6,6,10);v[y-2:y+hh+2,x-2:x+w+2]=(236,220,190);v[y:y+hh,x:x+w]=(16,12,28)
    if u<.98:return
    for i,(s,k) in enumerate((('HUGE PAIN',a+.08),('SOFT BELLY',c['sb']),('IRREGULAR PULSE',c['irr']))):
        yy=y+6+i*38;q=t-k
        if i<2:v[yy+34:yy+35,x+10:x+w-10]=(52,44,76)
        if q>0:txt(v,(x+42,yy+3),s,VT(32),(255,244,226));tick(v,x+12,yy+14,q/.12)
def scan_ui(v,t):
    txt(v,(12,26),'CT ANGIOGRAM',SK,(255,206,130));txt(v,(VW-12,26),'ABDOMEN',SK,(170,190,214),'ra')
    for x,y,a,b in((8,22,1,1),(VW-9,22,-1,1),(8,432,1,-1),(VW-9,432,-1,-1)):cv2.line(v,(x,y),(x+14*a,y),(150,170,196),1);cv2.line(v,(x,y),(x,y+14*b),(150,170,196),1)
def ring(v,x,y,t,r=22,col=(255,96,84)):
    r=int(r+3*math.sin(t*9));cv2.circle(v,(x,y),r,(20,4,10),4);cv2.circle(v,(x,y),r,col,2)
# ---------------------------------------------------------------- score values
def painv(t):return .04+.96*ss(t,.10,.34)
def heavy(t):
    """writhing: which picture of her"""
    q=(t*1.15)%3;return 3 if q<.9 else 4 if q<1.6 else 5 if q<2.4 else 2
FRT=[(c['press'],.04),(c['soft2'],.22),(c['outer'],.44),(c['hasnt']+.4,.62),(c['so'],.64)]
fr=lambda t,k:float(np.interp(t,[a for a,_ in k],[b for _,b in k]))
MOUTH={2:(156,238),3:(160,240),4:(152,250),5:(142,236)}
def hook(T,t):
    """calm, then the pain folds her"""
    i=0 if T<.10 else 1 if T<.17 else 2 if T<.26 else heavy(T+1.0);return bay(MID[i],t,.0 if T<.1 else .20+.14*math.sin(T*9)),i
# ---------------------------------------------------------------- the film
def frame(t):
    t=float(t)
    if t<c['belly'] or t>=LOOP:
        T=t if t<LOOP else 0.;im,i=hook(T,t if t<LOOP else 0.);dx,dy=shake(T-.17,6);a=keys(T,[(0,(118,262,1.30)),(.30,(140,262,1.50)),(c['belly'],(150,252,1.74))]);v,q=view(im,a[0]+dx,a[1]+dy,a[2]);
        if t<LOOP and T>.26:
            x,y=q(*MOUTH[i]);screamlines(v,x+6,y,T)
            if int(T*7)%2==0:edge(v,(224,30,50))
        bars(v,T,painv(T),.05);LBL(v,t,.06,c['belly']-.03,"SHE'S SCREAMING",'')
    elif t<c['relax']:                                     # a flat hand sinks in
        a=c['belly'];b=.5-.5*math.cos(2*math.pi*(t-a+.05)/.78);o=DOC[int(round(b*2))];v,q=view(bay(o,t,.10),*keys(t,[(a,(150,232,1.16)),(a+.4,(146,256,1.40)),(c['relax'],(140,290,2.0))]));bars(v,t,1.,.05+.03*b);LBL(v,t,a+.03,c['relax']-.04,'BUT HER BELLY','IS SOFT',None,GOLD)
    elif t<c['should']:                                    # the room lets go
        a=c['relax'];o=REL[0 if t<a+.42 else 1];v,q=view(bay(o,t,.10),*keys(t,[(a,(170,252,1.14)),(c['should'],(196,238,1.42))]));bars(v,t,1.,.05);LBL(v,t,a+.03,c['should']-.04,'SO EVERYONE','RELAXES',None,GRNc)
        x,y=q(48,216);screamlines(v,x,y,t,7)
    elif t<c['start']:                                     # her face says no
        a=c['should'];o=.75+.25*math.sin(t*17);v,q=view(face(t,o,1.15,1.,(0,0),.5,-int(3*o)),*keys(t,[(a,(150,236,1.14)),(c['start'],(150,222,1.34))]));bars(v,t,1.,.05);LBL(v,t,a+.02,c['start']-.04,'SHOULD THEY?','')
        if int(t*6)%2==0:edge(v,(224,30,50))
    elif t<c['years']:                                     # through the dress, to the heart
        a=c['start'];x,y=lpix((.012,.49,.03));v,q=viewL(longb(t),*keys(t,[(a,(280,430,.56)),(a+.35,(280,400,.62)),(c['years']-.1,(x,y,2.1)),(c['years'],(x,y,4.6))]));LBL(v,t,a+.04,c['years']-.04,'START IN','HER HEART')
    elif t<c['down']:                                      # the opened heart
        g=lp(0,50,ss(t,c['sits']+.5,c['sets']+.45));L=c['let'];n=t-L;g=g if n<0 else 30
        im=heartin(t,g,1.,ss(t,c['sits'],c['sets']));w=c['sits'];z=keys(t,[(c['years'],(208,240,2.6)),(c['years']+.35,(196,238,1.04)),(c['top']-.1,(200,236,1.10)),(c['top']+.35,(262,176,1.9)),(w,(272,172,2.0)),(w+.7,(318,166,2.9)),(c['morn'],(322,170,3.1)),(L,(318,172,3.3)),(L+.15,(312,170,3.0)),(L+.75,(230,250,1.45)),(c['down'],(150,150,1.7))]);dx,dy=shake(n,5);v,q=viewL(im,z[0]+dx,z[1]+dy,z[2])
        if n>=0:
            u=keys(t,[(L,(0,)),(L+.22,(.09,)),(c['ride'],(.17,)),(c['ride']+.45,(.52,)),(c['down'],(.93,))])[0]
            for j in range(7,0,-1):
                x,y=q(*hway(u-.012*j))
                if u>.02:cv2.circle(v,(x,y),max(1,int(z[2]*(5-.5*j))),(150+10*(7-j),40,46),1)
            x,y=q(*hway(u));clot(v,x,y,max(30,24*z[2]),40+u*330,t*10,.8)
            if n<.09:v[:]=np.clip(v.astype(int)+70,0,255)
        if t<w:ecgbox(v,t,14,24,242,56,'HER PULSE')
        LBL(v,t,c['years']+.08,c['top']-.04,'OUT OF RHYTHM','FOR YEARS');LBL(v,t,c['top'],w-.04,'TOP CHAMBERS','ONLY QUIVER',None,GOLD);LBL(v,t,w,c['sets']-.04,'BLOOD SITS','IN A CORNER',q(322,172) if t>w+.6 else None,BLU);LBL(v,t,c['sets'],c['morn']-.04,'AND SETS','');LBL(v,t,c['morn'],c['piece']-.03,'THIS MORNING...','',None,GOLD);LBL(v,t,c['piece'],c['ride']-.03,'A PIECE LETS GO','');LBL(v,t,c['ride'],c['down']-.02,'RIDE WITH IT','')
    elif t<c['turn']:                                      # over the arch and down the aorta
        a=c['down'];b=c['turn'];u=keys(t,[(a,(.0,)),(a+.45,(.26,)),(b-.15,(.80,)),(b,(.93,))])[0];x,y=aop(u);z=keys(t,[(a,(3.0,)),(a+.5,(1.75,)),(b-.3,(2.1,)),(b,(4.6,))])[0];v,q=viewL(longb(t),x+10/z,y+26/z*(1-ss(t,b-.3,b)),z)
        for i in range(9,0,-1):
            p=aop(u-.018*i)
            if u>.018*i:cv2.circle(v,q(*p),max(1,int(z*(3.4-.28*i))),(255-14*i,120-8*i,80),1)
        x,y=q(x,y);clot(v,x,y,40,(200+t*240)%360,t*10,.85);LBL(v,t,a+.04,b-.04,'THE BIGGEST','ARTERY')
    elif t<c['beyond']:                                    # the turn, narrower, stuck
        a=c['turn'];j=c['jam'];k=keys(t,[(a,(.14,)),(c['branch'],(.36,)),(c['narrow'],(.68,)),(j,(1.,))])[0];st=t-j if t>=j else None;im,p0=tunride(t,k,st,j);dx,dy=shake(t-j,15);w=ss(t,c['narrow'],j);z=keys(t,[(a,(1.9,)),(a+.22,(1.14,)),(j,(1.24,)),(j+.08,(1.5,)),(c['beyond'],(1.36,))])[0];v,q=view(im,lp(150,p0[0],w)+dx,lp(236,p0[1]+14,w)+dy,z)
        LBL(v,t,a+.05,c['branch']-.03,'THEN A TURN','',None,GOLD);LBL(v,t,c['branch'],c['narrow']-.04,'INTO THE BRANCH','TO THE GUT');LBL(v,t,c['narrow'],c['clot']-.03,'THE PIPE NARROWS','',None,GOLD);LBL(v,t,c['clot'],c['beyond']-.04,'THE CLOT JAMS','')
        if st is not None:
            if st<.08:v[:]=np.clip(v.astype(int)+90,0,255)
            if int(st*9)%2==0:edge(v,(224,30,50))
    elif t<c['scr2']:                                      # everything it fed goes pale
        a=c['beyond'];s=c['starv'];v,q=view(gutscene(t,ss(t,a+.25,c['scr2']-.15),0,1-ss(t,a+.05,a+.75)),*keys(t,[(a,(CLQ[0],CLQ[1],3.4)),(a+.55,(140,262,1.24)),(c['scr2'],(146,304,1.34))]));x,y=q(*CLQ)
        if t>a+.2:ring(v,x,y,t,18)
        LBL(v,t,a+.05,s-.03,'BEYOND IT...','',None,GOLD);LBL(v,t,s,c['scr2']-.04,'THE BOWEL','IS STARVING')
    elif t<c['press']:
        a=c['scr2'];o=.8+.2*math.sin(t*19);v,q=view(face(t,o,.42+.5*(math.sin(t*5)>0),1.,(0,0),.5,-int(4*o)),*keys(t,[(a,(150,226,1.5)),(c['press'],(150,232,1.18))]));bars(v,t,1.,.05);LBL(v,t,a+.02,c['press']-.03,"THAT'S",'THE SCREAM')
        if int(t*7)%2==0:edge(v,(224,30,50))
    elif t<c['so']:                                        # cut through: hand, belly wall, bowel wall
        a=c['press'];p=ss(t,a+.25,c['soft2']+.02);p=p*(1-.45*max(0,math.sin((t-c['soft2'])*4.2))**2) if t>c['soft2'] else p;f=fr(t,FRT);im,ys=section(t,p,f,0.);v,q=view(im,*keys(t,[(a,(150,190,1.14)),(c['soft2'],(150,214,1.34)),(c['hand']+.3,(150,232,1.20)),(c['outer'],(150,262,1.16)),(c['outer']+.7,(150,318,1.40)),(c['hasnt'],(150,320,1.44)),(c['so'],(150,310,1.22))]));bars(v,t,1.,.06)
        LBL(v,t,a+.04,c['soft2']-.03,'PRESS HER BELLY','',None,GOLD);LBL(v,t,c['soft2'],c['hand']-.02,'SOFT','',None,GRNc)
        LBL(v,t,c['hand']+.02,c['outer']-.03,'YOUR HAND ONLY','FEELS TROUBLE',None,GOLD);LBL(v,t,c['outer'],c['hasnt']-.03,'AT THE','OUTER WALL',q(210,484) if t>c['outer']+.5 else None,GOLD);LBL(v,t,c['hasnt'],c['so']-.04,"IT HASN'T",'REACHED IT YET',None,BLU)
    elif t<c['time']:                                      # the tempting answer
        a=c['so'];v,q=view(bay(DOC[1+int(math.sin(t*5)>0)],t,.05),*keys(t,[(a,(150,250,1.2)),(c['time'],(146,272,1.44))]));v[:]=(v*.62).astype(np.uint8);bars(v,t,1.,.06);r=card(v,t-a-.02,'SOFT BELLY','MEANS SAFE?',182);cross(v,t-c['mean'],*r)
    elif t<c['hard']:                                      # the clock
        a=c['time'];d=c['die'];s=c['six'];hr=keys(t,[(a,(0.,)),(a+.2,(.3,)),(d,(2.2,)),(s,(5.1,)),(s+.3,(6.,))])[0];dk=ss(t,d,c['hard']+.2)*.98;v,q=view(gutscene(t,1.,dk,0.),*keys(t,[(a,(150,300,1.30)),(d,(140,310,1.24)),(c['hard'],(140,322,1.52))]));bars(v,t,1.,.07);clock(v,t,hr,212,116,30,ss(t,a,a+.15));LBL(v,t,a+.04,d-.04,'YOU MAY STILL','HAVE TIME',None,GRNc);LBL(v,t,d,s-.03,'BOWEL CAN START','TO DIE');LBL(v,t,s,c['hard']-.04,'AFTER JUST','6 HOURS')
        if t>s+.25 and int(t*7)%2==0:edge(v,(224,30,50))
    elif t<c['lact']:                                      # it reaches the outer wall
        a=c['hard'];b=c['turns'];f=fr(t,[(a,.66),(b,1.0),(b+.25,1.2)]);h=ss(t,b-.02,b+.14);p=(.55+.45*math.sin((t-a)*8))*(1-h);dx,dy=shake(t-b,10);im,ys=section(t,p,f,h);z=keys(t,[(a,(150,300,1.24)),(b,(150,262,1.14)),(b+.12,(150,226,1.40)),(c['dying'],(150,232,1.34)),(c['lact'],(150,316,1.22))]);v,q=view(im,z[0]+dx,z[1]+dy,z[2]);bars(v,t,1.,.07+.93*ss(t,b,b+.2));clock(v,t,6.,238,108,20)
        if 0<t-b<.07:v[:]=np.clip(v.astype(int)+60,0,255)
        if t>b and int(t*7)%2==0:edge(v,(224,30,50))
        LBL(v,t,a+.04,c['dying']-.03,'BELLY TURNS HARD','');LBL(v,t,c['dying'],c['lact']-.04,'THE BOWEL','IS DYING')
    elif t<c['huge']:                                      # the blood test
        a=c['lact'];b=c['late'];im=BENCH.copy();w=ss(t,b-.05,b+.3);tube_(im,lp(150,58,w),lp(262,280,w),lp(.86,.62,w),2.5*math.sin(t*2.2),t);v,q=view(im,*keys(t,[(a,(150,240,1.12)),(b,(150,236,1.2)),(b+.35,(150,250,1.10)),(c['huge'],(150,246,1.14))]))
        if t<b+.42:r=card(v,t-a-.12,'NORMAL LACTATE','ALL CLEAR?',62);cross(v,t-b+.02,*r)
        else:graph(v,t,ss(t,b+.42,c['huge']-.2))
        LBL(v,t,b+.05,c['huge']-.04,'IT CAN RISE','LATE, TOO')
    elif t<c['ct']:                                        # the three clues
        a=c['huge'];s=c['sb'];r_=c['irr'];d=c['dont']
        if t<s:i=heavy(t);v,q=view(bay(MID[i],t,.25),*keys(t,[(a,(140,300,1.36)),(s,(146,300,1.5))]));x,y=q(*MOUTH[i]);screamlines(v,x+6,y,t)
        elif t<r_:b=.5-.5*math.cos(2*math.pi*(t-s)/.7);v,q=view(bay(DOC[int(round(b*2))],t),*keys(t,[(s,(140,350,1.5)),(r_,(136,360,1.7))]))
        elif t<d:v,q=view(bay(MID[heavy(t)],t,.15),*keys(t,[(r_,(150,290,1.24)),(d,(146,296,1.36))]));ecgbox(v,t,14,86,242,104,'HER PULSE')
        else:v,q=view(face(t,.55+.3*math.sin(t*15),1.15,1.,(0,.03),.55),*keys(t,[(d,(150,250,1.2)),(c['ct'],(150,236,1.44))]))
        if t<d:panel(v,t)
        bars(v,t,1.,.06);LBL(v,t,d,c['ct']-.03,"DON'T WATCH HER",'')
    elif t<c['call']:                                      # the dye stops dead
        a=c['ct'];g=c['ang'];qq=ss(t,a+.10,g+.1);im,pt=ctscene(t-a,qq,ss(t,g+.1,g+.3),keys(t,[(a,(1,)),(g,(5,)),(g+.35,(15,)),(c['call'],(16,))])[0]);v,q=view(im,*keys(t,[(a,(150,250,1.10)),(g,(150,232,1.16)),(g+.45,(pt[0],pt[1]+20,1.95)),(c['call'],(pt[0],pt[1]+20,2.1))]));scan_ui(v,t)
        if t>g+.2:ring(v,*q(*pt),t,20,(255,226,120))
        LBL(v,t,a+.04,g-.03,'GET A CT...','',None,BLU);LBL(v,t,g,c['call']-.04,'CT ANGIOGRAM','NOW',None,BLU)
    elif t<c['whis']:
        a=c['call'];im=BENCH.copy();v,q=view(im,*keys(t,[(a,(150,250,1.12)),(c['whis'],(150,240,1.2))]));phone(v,t,ss(t,a-.05,a+.28),t>a+.3);LBL(v,t,a+.04,c['whis']-.04,'CALL THE','VASCULAR SURGEON',None,GRNc)
    elif t<c['bel']:                                       # the soft belly again
        a=c['whis'];b=.5-.5*math.cos(2*math.pi*(t-a)/1.0);v,q=view(bay(DOC[int(round(b*2))],t,.05),*keys(t,[(a,(150,300,1.5)),(c['bel'],(150,250,1.18))]));bars(v,t,1.,.06);LBL(v,t,a+.03,c['bel']-.04,'HER BELLY','IS WHISPERING',None,GOLD)
    else:
        a=c['bel'];o=.8+.2*math.sin(t*18);m=a+.72
        if t<m:v,q=view(face(t,o,1.18,1.,(0,0),.5,-int(4*o)),*keys(t,[(a,(150,232,1.16)),(m,(150,226,1.4))]))
        else:i=heavy(t);v,q=view(bay(MID[i],t,.3),*keys(t,[(m,(150,254,1.66)),(LOOP,(120,262,1.32))]));x,y=q(*MOUTH[i]);screamlines(v,x+6,y,t)
        bars(v,t,1.,.06);LBL(v,t,a+.03,LOOP-.10,'BELIEVE','THE SCREAM')
        if int(t*6)%2==0:edge(v,(224,30,50))
    return cuts(v,t,c,['belly','relax','should','start','years','down','turn','beyond','scr2','press','so','time','hard','lact','huge','sb','irr','dont','ct','call','whis','bel',LOOP])
if __name__=='__main__':main('softscream',frame,DUR,sys.argv)
