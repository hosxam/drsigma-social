"""A pill for his knee narrows one gate in the kidney, and the lithium stays."""
import sys;sys.path[:0]=['/home/claude/px/vid/kneepill','/home/claude/px']
from scen import *
import kit;os.chdir('/home/claude/px')
C,DUR=cues('kneepill',dict(lvl=('his lithium level',0,-.06),hurt=('then he hurt',0,-.08),why=('so why',0,-.08),mood=('lithium keeps',0,-.08),steady=('steady',0,-.05),only=('but it has',0,-.08),out=('one real way',0,-.05),kid=('his kidneys',0,-.08),look=('look at one',0,-.08),tiny=('tiny filter',0,-.05),blood=('blood comes',0,-.08),gate=('gate',0,-.05),treats=('the kidney treats',0,-.08),salt=('salt',0,-.05),keeps=('it keeps some',0,-.08),rest=('and lets',0,-.05),every=('every day',0,-.08),bal=('balanced',0,-.04),now=('now',0,-.06),ibu=('ibuprofen',0,-.06),nopre=('no prescription',0,-.05),calms=('it calms',0,-.08),but=('but it also',0,-.08),narrow=('narrows',0,-.03),less=('less blood',0,-.08),filt=('less gets',0,-.06),stays=('and the lithium',0,-.05),same=('same dose',0,-.08),night=('every night',0,-.05),climb=('and the level',0,-.07),hands=('his hands',0,-.08),stom=('his stomach',0,-.07),vis=('his vision',0,-.07),sleepy=('he gets sleepy',0,-.07),fine=('but his last',0,-.08),before=('that was before',0,-.06),pill2=('pill',1,-.05),hosp=('so hospital',0,-.08),stop=('they stop',0,-.08),both=('both pills',0,-.03),check=('check the level',0,-.10),kid2=('kidneys',1,-.12),ask0=('and if you',0,-.08),ask=('ask before',0,-.06),buy=('buy a painkiller',0,-.03),fever=('fever',0,-.10),water=('or too little',0,-.05),same2=('can do the same',0,-.05),knee=('his knee feels',0,-.08),cup=('his cup is',0,-.08)),tail=1.05)
c=C;SIL=(150,165,215);VIO=(130,110,230);AMB=(230,160,40);COR=(236,110,70);TEAL=(30,150,140)
import film3 as F3,inspect
exec(inspect.getsource(F3.label).replace("y=min(y,366) if y>200 else y","y=int(y)"),globals().update({k:v for k,v in vars(F3).items() if k not in globals() and not k.startswith('__')}) or globals())
def LB(v,t,a,b,s1,s2='',ptr=None,acc=RED,y=None):label(v,t,a,b,s1,s2,26,(374 if s2 else 392) if y is None else y,ptr,acc)
DROP=.34;HIT=.80;CX0,CY0=142,240
def level(t):return k1(t,[(0,.30),(c['stays'],.31),(c['same'],.40),(c['climb'],.50),(c['hands']-.15,.86),(c['hosp'],.92),(c['fever'],.40),(c['fever']+.25,.40),(c['same2']+.4,.82)])+.006*math.sin(t*4)
def drop(t,rev=False):
    """hand, cup, the long way down, the floor"""
    im=TALL.copy();q=t-DROP;sc=1.12
    r=np.random.default_rng(2)
    if t<DROP:held(im,HAN['h'],CX0,CY0,sc,t,.55+.45*ss(t,.0,.2))
    else:
        i=0 if q<.05 else 1 if q<.13 else 2;big(im,HAN['open'][i],CX0+3*math.sin(t*50)*math.exp(-q*3),CY0-10*ss(q,0,.2),sc,0,(8,10),at=HAN['h']['cc'])
    fx,fy=150,FY0+250;z=(q/(HIT-DROP))
    if q>=0 and z<1:                        # falling, turning, the tea leaves it
        x=lp(CX0,fx,z);y=lp(CY0,fy,.25*z+.75*z*z);k=int(z*13+.5)%20
        for j in range(16):
            rr=np.random.default_rng(j+20);d=rr.uniform(.02,.16);zz=max(0,z-d);xx=lp(CX0,fx,zz)+rr.uniform(-34,34)*(.4+z);yy=lp(CY0,fy,.25*zz+.75*zz*zz)-rr.uniform(20,90)*z;s=rr.uniform(3,9);cv2.ellipse(im,(int(xx),int(yy)),(int(s)+1,int(s*1.9)+1),8*math.sin(j),0,360,(40,12,6),-1);cv2.ellipse(im,(int(xx),int(yy)),(int(s),int(s*1.9)),8*math.sin(j),0,360,(186,90,28),-1);cv2.circle(im,(int(xx-s*.3),int(yy-s*.6)),2,(255,220,150),-1)
        kk=((X_[:1]-0)*0);sh=np.array([fx,fy+30]);
        if z>.45:e=(int(30+40*z),int(10+14*z));o=im.copy();cv2.ellipse(o,(fx,fy+34),e,0,0,360,(20,16,50),-1);k_=TL[:1180,:W]<.55*z;im[k_]=o[k_]
        big(im,HAN['fall'][k],x,y,1.12,0)
        for l in range(5):xx=int(x-44+l*22);cv2.line(im,(xx,int(y-110-30*(l%2))),(xx,int(y-64)),(255,250,226),1)
    elif z>=1:rest(im,t,t-HIT)
    cam=k1(t,[(0,250),(DROP+.03,250),(HIT-.02,FY0+232),(9,FY0+232)]);dx,dy=shake(t-HIT,9);return im,(150+dx,cam+dy)
def rest(im,t,h,roll=True):
    """after the hit: a wave of tea, the cup rocks on its side"""
    fx,fy=150,FY0+250;puddle(im,fx+16,fy+44,cl(.10+h/.75),t)
    a=4+4*math.exp(-h*2.0)*math.cos(h*9) if roll else 4;hop=-26*abs(math.sin(h*9))*math.exp(-h*5)
    k=int(cl(round(a),0,8));o=im.copy();cv2.ellipse(o,(fx+4,fy+48),(92,26),-6,0,360,(24,14,40),-1);m=TL[:1180,:W]<.62;im[m]=o[m];(drops(im,fx+6,fy+20,h,40,9,430,260) if .03<h<.75 else None);big(im,HAN['lie'][k],fx,fy+hop,1.06,2.5*math.exp(-h*2)*math.sin(h*13))
    if .05<h<.7:drops(im,fx+70,fy+30,h*.9,16,5,260,300)
    if h<.22:cv2.ellipse(im,(fx+6,fy+30),(int(60+520*h),int(26+240*h)),0,0,360,(255,232,180),3)
def twinkle(im,t,n=20,col=(255,240,190),top=400):
    r=np.random.default_rng(2)
    for i in range(n):px=(r.uniform(20,300)+t*r.uniform(-7,7))%W;py=(r.uniform(20,top)-t*r.uniform(3,10))%top;im[int(py),int(px)]=col
def room(t,i,kind='hurt'):
    im=KIT[kind][i]['im'].copy();twinkle(im,t)
    if kind=='better':x,y=KIT['cup'];o=im.copy();cv2.ellipse(o,(int(x+4),int(y+3)),(30,11),-4,0,360,(178,88,30),-1);cv2.ellipse(o,(int(x+4),int(y+3)),(30,11),-4,0,360,(250,206,140),1);b=im[int(y-12):int(y+10),int(x-12):int(x+12)].copy();im[:]=o;im[int(y-9):int(y+8),int(x-10):int(x+10)]=b[3:20,2:22]
    return im
def bars(v,t,q,x,y,ok=(46,190,130)):pass
def moodpanel(v,t,a,s):
    x,y,w,h=14,272,242,90;v[y+5:y+h+5,x+5:x+w+5]=(v[y+5:y+h+5,x+5:x+w+5]*.45).astype(np.uint8);v[y-2:y+h+2,x-2:x+w+2]=(16,12,34);v[y-1:y+h+1,x-1:x+w+1]=(130,140,200);v[y:y+h,x:x+w]=(18,16,50);v[y:y+h:12,x:x+w]=(32,30,78);v[y:y+h,x:x+w:12]=(32,30,78);txt(v,(x+8,y+15),'MOOD',VT(32),(236,240,255),'lm')
    n=int(w*cl((t-a)/(s+.30-a)));P=[];cy=y+56
    for i in range(0,n,2):u=i/w;am=30*(1-ss(u,.30,.78))+2.2;P.append((x+i,int(cy+am*math.sin(u*21+.4)*(1 if u<.8 else math.sin(t*3+u*9)))))
    if len(P)>1:
        p=[np.array(P,np.int32)];cv2.polylines(v,p,False,(90,30,60),5)
        for (x0,y0),(x1,y1) in zip(P,P[1:]):k=ss((x0-x)/w,.30,.75);cv2.line(v,(x0,y0),(x1,y1),tuple(int(lp(a_,b_,k)) for a_,b_ in zip((255,96,110),(110,240,180))),3)
        li(v,P[-1][0],P[-1][1],8,.5)
        for j in range(9):
            i=int((j+1)/10*len(P));
            if .35<(P[i][0]-x)/w and i<len(P)-6:li(v,P[i][0],P[i][1],4)
def legend(v,t,t0):
    q=ss(t,t0,t0+.16);x=int(lp(-140,12,q));
    for i,(s,yy) in enumerate((('LITHIUM',66),('SALT',98))):
        w=134 if i==0 else 98;v[yy-1:yy+29,max(0,x-1):max(0,x+w+1)]=(120,130,190);v[yy:yy+28,max(0,x):max(0,x+w)]=(20,18,52)
        if x>0:
            li(v,x+15,yy+14,8) if i==0 else salt(v,x+15,yy+14,1,1.);txt(v,(x+30,yy+14),s,VT(32),(236,240,255),'lm')
def arrow(v,x0,y0,x1,y1,col,t):
    a=math.atan2(y1-y0,x1-x0);k=3*math.sin(t*9);x1+=k*math.cos(a);y1+=k*math.sin(a)
    for w,cc in((9,(20,12,30)),(5,col)):
        cv2.line(v,(int(x0),int(y0)),(int(x1),int(y1)),cc,w)
        for s in(-1,1):cv2.line(v,(int(x1),int(y1)),(int(x1-13*math.cos(a+s*.7)),int(y1-13*math.sin(a+s*.7))),cc,w)
def tubegauge(im,t,k):
    """tall glass: silver beads climb out of the green, through amber, into the red"""
    x0,x1,y0,y1=92,208,84,452;im[y0+10:y1+14,x0+10:x1+14]=(im[y0+10:y1+14,x0+10:x1+14]*.5).astype(np.uint8);cv2.rectangle(im,(x0-7,y0-7),(x1+7,y1+7),(14,10,30),-1);cv2.rectangle(im,(x0-5,y0-5),(x1+5,y1+5),(170,186,226),-1);cv2.rectangle(im,(x0,y0),(x1,y1),(16,14,44),-1);yy=np.arange(y0,y1);f=1-(yy-y0)/(y1-y0)
    for y,g in zip(yy,f):cc=np.array((24,92,72) if g<.52 else (110,76,20) if g<.64 else (112,20,34));im[y,x0:x1]=cc*(.75+.25*((y//4)%2))
    n=int(150*k);r=np.random.default_rng(3)
    for j in range(n):row=j//8;x=x0+9+(j%8)*14+(7 if row%2 else 0)*(1 if j%8<7 else 0)+r.uniform(-1,1);y=y1-9-row*18.6+(1.5*math.sin(t*8+j) if j>n-14 else 0);li(im,x,y,8)
    for j in range(5):u=(t*1.5+j/5)%1;top=y1-9-(n//8)*18.6;li(im,x0+20+j*19,lp(-10,top,u*u),8)
    v=np.arange(x0+4,x0+12);im[y0+8:y1-8,x0+5:x0+9]=dclip(im[y0+8:y1-8,x0+5:x0+9]*.5+120)
    for g,cc in((.52,(240,190,70)),(.64,(255,90,90))):y=int(y1-g*(y1-y0));cv2.line(im,(x0-16,y),(x0-6,y),cc,3);cv2.line(im,(x1+6,y),(x1+16,y),cc,3)
def frame(t):
    t=float(t);lv=level(t);vis=None
    if t<c['lvl']+.55 or t>DUR-.62 and False:
        im,(cx,cy)=drop(t);v,p=vw(im,cx,cy,lp(1.14,1.20,ss(t,HIT,1.6)));LB(v,t,.06,c['lvl']+.50,'SIX YEARS ON','LITHIUM',None,VIO)
        if HIT<=t<HIT+.05:v[:]=255-(255-v)//4
    elif t<c['hurt']:                                                   # six good years
        a=c['lvl']+.55;im=dclip(CLOTH*np.array([.62,.64,.86]));v,p=vw(im,150,lp(268,262,ss(t,a,c['hurt'])),1.12)
        for i in range(6):q=t-a-.02-i*.075;yearcard(v,20+(i%2)*120,28+(i//2)*110,i+1,ss(q,0,.10),t) if q>0 else None
        for i in range(6):tick(v,20+(i%2)*120+92,28+(i//2)*110+84,t-a-.42-i*.05)
        LB(v,t,a+.04,c['hurt']-.03,'HIS LEVEL','WAS PERFECT',None,GRN)
    elif t<c['why']:
        a=c['hurt'];n=[0,1,2,1][int(t*5)%4];im=room(t,n);x,y=KIT['kn'][0];k=ss(t,a+.15,a+.4)
        for j in range(3):rr=(t*1.3+j/3)%1;cv2.circle(im,(int(x),int(y-4)),int(8+34*rr),(255,int(150-120*rr),60),2) if k>0 and rr<.9 else None
        halo(im,x,y-4,24,(255,80,40),.8*k);v,p=vw(im,*keys(t,[(a,(140,262,1.14)),(a+.35,(136,270,1.5)),(c['why'],(138,276,1.66))]));LB(v,t,a+.05,c['why']-.03,'THEN HE HURT','HIS KNEE',None,RED)
    elif t<c['mood']:                                                   # the question
        a=c['why'];im=face(t,-6,-62,open=(1.2,1.2),worry=1.,brow=(.7,.7),gaze=(2.,-4.),mouth=.25 if int(t*6)%2 else .1);held(im,HAN['d'],206,338,.90,t,1.,0);v,p=vw(im,*keys(t,[(a,(150,240,1.13)),(c['mood'],(156,250,1.22))]));LB(v,t,a+.05,c['mood']-.04,"WHY CAN'T HE",'HOLD A CUP?')
        if int(t*7)%2:edge(v,(224,40,50))
    elif t<c['only']:
        a,s=c['mood'],c['steady'];k=ss(t,s-.35,s+.2);im=face(t,0,-92,open=(1.,1.),smile=.6*k,brow=(.3-.2*k,)*2,worry=.6*(1-k));v,p=vw(im,*keys(t,[(a,(150,226,1.13)),(c['only'],(150,222,1.18))]));moodpanel(v,t,a,s);LB(v,t,a+.05,c['only']-.04,'KEEPS HIS MOOD','STEADY',None,GRN)
    elif t<c['look']:                                                   # the only way out
        a,k=c['only'],c['kid'];im=back(t,t-a-.35,0,ss(t,k-.05,k+.2));v,p=vw(im,*keys(t,[(a,(150,200,1.14)),(k-.1,(150,205,1.30)),(k+.35,(150,232,1.95)),(c['look'],(150,238,2.1))]));LB(v,t,a+.05,k-.03,'ONLY ONE REAL','WAY OUT',None,SIL);LB(v,t,k+.02,c['look']-.03,'HIS KIDNEYS','',None,AMB)
    elif t<c['blood']:                                                  # into the kidney, to one filter
        a,b=c['look'],c['blood'];im=KCT[0].copy();u=ss(t,a+.35,b);fx,fy=228,190
        for i in range(26):
            r=np.random.default_rng(i);an=r.uniform(-2.0,1.9);R=r.uniform(.80,.92);x,y=140+98*R*math.cos(an),252+170*R*math.sin(an);cv2.circle(im,(int(x),int(y)),3,(60,8,20),-1);cv2.circle(im,(int(x),int(y)),2,(255,170,140),-1)
        cv2.circle(im,(fx,fy),4,(60,8,20),-1);cv2.circle(im,(fx,fy),3,(255,220,120),-1)
        for j in range(18):q=(t*.5+j/18)%1;P=bez([(-6,259),(60,258),(110,230),(170,190),(226,190)],40);x,y=along(P,q);li(im,x,y,4)
        v,p=vw(im,*keys(t,[(a,(150,252,1.14)),(a+.4,(160,244,1.3)),(b,(fx,fy+10,5.2))]));x,y=p(fx,fy);rr=int(13+3*math.sin(t*9)+10*u)
        for w,cc in((6,(20,10,30)),(3,(255,226,120))):cv2.circle(v,(x,y),rr*2 if u>.6 else rr+6,cc,w)
        LB(v,t,a+.05,b-.04,'LOOK AT ONE','TINY FILTER',None,AMB)
    elif t<c['treats']:                                                 # through the gate
        a,b=c['blood'],c['treats'];im=tun(t,1.);flow(im,t*1.25,1.,34);v,p=vw(im,150,250,lp(1.14,1.75,ss(t,c['gate']-.1,b+.1)**1.3));LB(v,t,a+.05,c['gate']-.30,'BLOOD COMES IN','');LB(v,t,c['gate']-.26,b-.03,'THROUGH','A GATE',None,(230,90,150))
    elif t<c['now']:                                                    # lithium goes where salt goes
        a,k,r_,e=c['treats'],c['keeps'],c['rest'],c['every'];im=filt(t,hi=t<k);cam=keys(t,[(a,(200,190,1.12)),(k-.1,(196,250,1.12)),(k+.35,(246,420,1.9)),(r_-.05,(250,424,2.0)),(r_+.4,(170,480,1.8)),(e-.05,(160,486,1.8)),(e+.35,(196,250,1.12)),(c['now'],(196,240,1.14))]);v,p=vw(im,*cam)
        if t<k:legend(v,t,a+.12)
        if t<k+.2:LB(v,t,a+.05,k-.03,'KIDNEYS TREAT IT','LIKE SALT',None,SIL)
        if k<t<r_:x,y=p(258,412);arrow(v,x-34,y,x+30,y,(150,130,255),t)
        if r_+.1<t<e:x,y=p(128,520);arrow(v,x+46,y-60,x+46,y-4,(255,206,90),t)
        LB(v,t,k+.02,r_-.02,'KEEPS SOME','',None,VIO);LB(v,t,r_+.02,e-.02,'LETS THE REST GO','',None,AMB);LB(v,t,e+.05,c['now']-.02,'EVERY DAY','BALANCED',None,GRN);hud(v,t,lv,e+.1)
        tick(v,238,74,t-c['bal']) if t>c['bal'] else None
    elif t<c['calms']:                                                  # the pill for his knee
        a,b,n=c['now'],c['ibu'],c['nopre'];im=CLOTH.copy();x=lp(420,150,ss(t,b-.10,b+.14));big(im,IBOX,x,148,1.0,3*math.exp(-6*max(0,t-b))*math.sin(t*30),(10,14)) if t>b-.12 else None
        q=t-a-.02;L_=.36;y=lp(-70,318,cl(q/L_)**1.7) if q<L_ else 318-30*abs(math.sin((q-L_)*11))*math.exp(-(q-L_)*6);i=int(q*16)%5 if q<L_ else 0;big(im,PR['ibu'][i],158,y,1.18 if q>=L_ else 1.35,8*math.sin(t*2) if q>L_+.6 else 0,(10,16))
        dx,dy=shake(q-L_,8);cam=keys(t,[(a,(152,300,1.5)),(b-.12,(154,300,1.7)),(b+.2,(150,244,1.13)),(c['calms'],(150,240,1.17))]);v,p=vw(im,cam[0]+dx,cam[1]+dy,cam[2])
        if L_<q<L_+.25:x,y=p(158,322);cv2.ellipse(v,(x,y),(int(70+260*(q-L_)),int(40+150*(q-L_))),0,0,360,(255,240,220),2)
        LB(v,t,a+.05,b-.03,'NOW THE PILL','FOR HIS KNEE',None,COR);LB(v,t,b+.02,n-.03,'IBUPROFEN','',None,COR);LB(v,t,n+.0,c['calms']-.02,'NO PRESCRIPTION','',None,COR)
    elif t<c['but']:                                                    # the knee cools down
        a=c['calms'];k=ss(t,a+.15,a+.75);im,(x,y)=knee(t,1+int(3*k*.99),1-k)
        for j in range(12):
            u=cl((t-a-.02-j*.03)/.5);xx=lp(60+j*20,x+24*math.cos(j*2.4),u);yy=lp(-20,y+24*math.sin(j*2.4),u)
            if 0<u<1:cv2.circle(im,(int(xx),int(yy)),5,(60,16,12),-1);cv2.circle(im,(int(xx),int(yy)),4,(250,140,96),-1);im[int(max(1,yy))-1,int(xx)-1]=(255,236,220)
        if k>.6:halo(im,x,y,60,(110,230,190),.5*k)
        v,p=vw(im,*keys(t,[(a,(150,240,1.35)),(c['but'],(160,256,1.18))]));LB(v,t,a+.05,c['but']-.04,'IT CALMS','THE PAIN',None,GRN)
    elif t<c['less']:                                                   # but the same pill closes the gate
        a,n=c['but'],c['narrow'];op=1-ss(t,n-.05,n+.62);im=tun(t,op,.7);flow(im,t*1.0,op,34 if op>.5 else 18,True,int(20*(1-op)));sx,sy=shake(t-n-.55,5);v,p=vw(im,150+sx,250+sy,lp(1.14,1.42,ss(t,n-.1,c['less'])));LB(v,t,a+.05,n-.03,'BUT IT ALSO','',None,COR);LB(v,t,n+.02,c['less']-.03,'NARROWS','THAT GATE');hud(v,t,lv,-9)
        if t>n+.5 and int(t*7)%2:edge(v,(224,40,50))
    elif t<c['same']:                                                   # less in, less out, the beads stay
        a,f,s=c['less'],c['filt'],c['stays'];im=filt(t,0.,.42 if t<f else lp(.42,.12,ss(t,f,f+.5)),lp(.25,1,ss(t,a,c['same'])),t*.12);v,p=vw(im,*keys(t,[(a,(262,130,1.7)),(f-.05,(264,134,1.8)),(f+.3,(176,280,1.5)),(s-.02,(176,290,1.55)),(s+.35,(250,150,1.55)),(c['same'],(258,146,1.75))]))
        LB(v,t,a+.05,f-.03,'LESS BLOOD','COMES IN');LB(v,t,f+.03,s-.03,'LESS GETS','FILTERED',None,AMB);LB(v,t,s+.03,c['same']-.03,'THE LITHIUM','STAYS',None,SIL);hud(v,t,lv,-9)
    elif t<c['climb']:                                                  # the same capsule, night after night
        a,b=c['same'],c['climb'];im=NIGHT.copy();u=(t-a)/(b-a)*4;n=min(3,int(u));f=u-n;mx,my=lp(-30,330,f),130-70*math.sin(math.pi*f);cv2.circle(im,(int(mx),int(my)),19,(255,246,206),-1);cv2.circle(im,(int(mx)-6,int(my)-4),4,(228,214,176),-1);cv2.circle(im,(int(mx)+5,int(my)+6),3,(228,214,176),-1);halo(im,mx,my,52,(250,236,190),.35)
        im[0:12]=dclip(im[0:12]);d=PR['week'];sc=.80;big(im,d,150,388,sc,0,(6,10),f=(.80,.82,1.0))
        for i in range(7):
            x=150+(d['c'][i][0]-150)*sc;y=388+(d['c'][i][1]-55)*sc
            if i<n or i==n and f>.5:cv2.rectangle(im,(int(x-13),int(y-17)),(int(x+13),int(y+17)),(12,16,50),-1);cv2.rectangle(im,(int(x-13),int(y-17)),(int(x+13),int(y+17)),(120,150,220),1)
            else:stamp(im,*CAPM,x,y)
        if f<.6:x=150+(d['c'][n][0]-150)*sc;q=ss(f,.0,.30);big(im,PR['li'][int(f*10)%3 if f<.3 else 0],lp(x,150,q),lp(380,306,q)-20*math.sin(q*3.1),lp(.45,1.1,q),0,(6,10) if q>.8 else None)
        else:big(im,PR['li'][0],150,300-(f-.6)*60,1.1,0,None,1-(f-.6)*2)
        v,p=vw(im,150,262,1.12);LB(v,t,a+.05,c['night']-.03,'SAME DOSE','',None,VIO,180);LB(v,t,c['night']+.0,b-.03,'EVERY NIGHT','',None,VIO,180);hud(v,t,lv,-9)
    elif t<c['hands']:
        a=c['climb'];im=dclip(CLOTHN*1.1);tubegauge(im,t,lp(.42,.98,ss(t,a,c['hands']-.05)));v,p=vw(im,*keys(t,[(a,(150,330,1.25)),(c['hands'],(150,250,1.14))]));LB(v,t,a+.04,c['hands']-.03,'THE LEVEL CLIMBS','',None,RED,34)
        if int(t*7)%2:edge(v,(224,40,50))
    elif t<c['stom']:
        im=dclip(BACK*np.array([.62,.60,.72]))
        for k,x,ph in(('l',90,0),('r',210,1.7)):j=lambda f,a_:a_*math.sin(t*f+ph);big(im,TWO[k][int(t*16+ph)%2],x+j(63,3.4)+j(41,1.8),292+j(71,2.8),.90,j(53,2.6),(9,12))
        v,p=vw(im,150,250,lp(1.13,1.20,ss(t,c['hands'],c['stom'])));LB(v,t,c['hands']+.05,c['stom']-.03,'HIS HANDS SHAKE','',None,RED);hud(v,t,lv,-9)
    elif t<c['vis']:
        v,p=vw(stomach(t),160+5*math.sin(t*7),lp(230,226,1),1.2+.03*math.sin(t*9));LB(v,t,c['stom']+.05,c['vis']-.03,'STOMACH TURNS','',None,(150,170,40));hud(v,t,lv,-9)
    elif t<c['sleepy']:
        a=c['vis'];v,p=vw(clockwall(t),*keys(t,[(a,(158,170,1.5)),(c['sleepy'],(154,176,1.72))]));v=double(v,ss(t,a+.10,a+.5),t);LB(v,t,a+.05,c['sleepy']-.03,'VISION BLURS','',None,BLU);hud(v,t,lv,-9)
    elif t<c['fine']:
        a=c['sleepy'];k=ss(t,a,a+.55);im=face(t,2*math.sin(t*2),-52+16*k,open=(lp(.7,.16,k),)*2,brow=(0,0),worry=.3,shade=(.80,.78,.90));v,p=vw(im,*keys(t,[(a,(150,232,1.3)),(c['fine'],(150,248,1.42))]));v[:int(46*k)]=(v[:int(46*k)]*.5).astype(np.uint8) if k>0 else v[:0];LB(v,t,a+.05,c['fine']-.03,'HE GETS SLEEPY','',None,VIO);hud(v,t,lv,-9)
    elif t<c['hosp']:                                                   # the trap
        a,b,pl=c['fine'],c['before'],c['pill2'];im=dclip(CLOTH*np.array([.62,.64,.86]));v,p=vw(im,150,260,1.12);kx=int(lp(81,16,ss(t,b-.05,b+.18)));yearcard(v,kx,52,6,ss(t,a,a+.12),t);tick(v,kx+92,136,t-a-.2)
        if t>b:
            for w,cc in((11,(20,14,40)),(7,(240,234,214))):cv2.line(v,(10,186),(int(lp(10,260,ss(t,b,b+.35))),186),cc,w)
            cv2.circle(v,(kx+54,186),10,(20,14,40),-1);cv2.circle(v,(kx+54,186),7,(46,190,130),-1)
            q=t-pl+.12
            if q>0:y=lp(-40,108,cl(q/.2)**1.6) if q<.2 else 108-14*abs(math.sin((q-.2)*12))*math.exp(-(q-.2)*7);big(v,PR['ibu'][0],200,y,.95,0,(6,8));q>.2 and (cv2.circle(v,(200,186),12,(20,14,40),-1),cv2.circle(v,(200,186),8,(236,90,60),-1))
        bx=card(v,t-a-.05,'HIS LAST LEVEL','WAS FINE',236)
        if t>b-.28:cross(v,t-b+.28,*bx)
        LB(v,t,b+.02,c['hosp']-.03,'THAT WAS BEFORE','THE PILL',None,COR)
    elif t<c['stop']:                                                   # hospital, today
        a=c['hosp'];im=HOS['fr'][int(t*1.6)%2]['im'].copy();(x0,y0),(x1,y1)=HOS['scr'];n=int(x1-x0)-6
        P=[(int(x0+3+i),int((y0+y1)/2+4+i*.09-8*max(0,math.sin((i/n*3-t*1.6)*6.28))**14)) for i in range(n)];cv2.polylines(im,[np.array(P,np.int32)],False,(110,240,170),1)
        bx,by=HOS['bag'];u=(t*1.8)%1;cv2.circle(im,(int(bx),int(by+16+22*u)),1,(200,240,255),-1);v,p=vw(im,*keys(t,[(a,(150,236,1.12)),(c['stop'],(136,236,1.24))]));LB(v,t,a+.05,c['stop']-.04,'HOSPITAL','TODAY')
        if int(t*5)%2:edge(v,(224,40,50))
    elif t<c['check']:
        a,b=c['stop'],c['both'];im=HOSB.copy();j=2*math.sin(t*3);big(im,PR['li'][0],lp(-120,150,ss(t,a-.05,a+.16)),158+j,1.45,0,(10,14));big(im,PR['ibu'][0],lp(420,150,ss(t,a+.02,a+.24)),304-j,1.22,0,(10,14));v,p=vw(im,150,240,lp(1.13,1.19,ss(t,a,c['check'])));_x=lambda cy,q:cross(v,q,*[int(z) for z in(84,cy-32,102,64)])
        _x(p(150,158)[1],t-b);_x(p(150,304)[1],t-b-.20);LB(v,t,a+.05,c['check']-.03,'THEY STOP','BOTH PILLS')
    elif t<c['ask0']:                                                   # blood level and kidneys
        a,k=c['check'],c['kid2'];im=HOSB.copy();q=ss(t,k-.05,k+.22);x=lp(150,70,q);y=lp(-240,230,ss(t,a-.06,a+.20));big(im,PR['tube'],x,y,1.12,4*math.sin(t*2.2),(9,12))
        if q>0:
            d=KDN['kid'];w=lp(330,60,q);kk=d['m']&(X>105);sx=int(w);A=np.float32([[1,0,sx-70],[0,1,-20]]);aa=cv2.warpAffine(d['im'],A,(W,H),flags=0);mm=cv2.warpAffine(kk.astype(np.uint8),A,(W,H),flags=0)>0;im[dil(mm)]=(24,10,24);im[mm]=dclip(aa[mm]*(1.+.07*math.sin(t*7)))
        v,p=vw(im,150,240,1.13);X0,Y0=p(x,y)
        w=(t-a-.30)*1.1 if q<=0 else (t-k-.25)*1.5
        if w>0:                         # a scan line runs over what is being checked
            yy=int(66+280*(.5-.5*math.cos(w*3.0)));xa,xb=(X0-62,X0+62) if q<=0 else (92,262);v[yy-9:yy+10,xa:xb][BV[yy-9:yy+10,xa:xb]<.35]=(120,255,220);v[yy-1:yy+2,xa:xb]=(230,255,250)
        LB(v,t,a+.05,k-.04,'CHECK HIS LEVEL','',None,GRN);LB(v,t,k+.02,c['ask0']-.03,'AND HIS KIDNEYS','',None,GRN)
    elif t<c['fever']:                                                  # the counter
        a,b,bu=c['ask0'],c['ask'],c['buy'];i=0 if t<b+.02 else 1;im=PHA['fr'][i]['im'].copy();x,y=PHA['box'];br=.5+.5*math.sin(t*8);halo(im,x,y-3,30,(255,150,90),.30+.25*br);b0=PHA['fr'][i]['im'];yy,xx=int(y),int(x);im[yy-14:yy+14,xx-22:xx+22]=b0[yy-14:yy+14,xx-22:xx+22]
        v,p=vw(im,*keys(t,[(a,(146,240,1.11)),(b,(146,240,1.12)),(b+.3,(148,236,1.15)),(c['fever'],(150,232,1.19))]))
        LB(v,t,a+.05,b-.03,'ON LITHIUM?','',None,VIO);LB(v,t,b+.0,c['fever']-.04,'ASK BEFORE YOU','BUY A PAINKILLER',None,COR)
    elif t<c['knee']:                                                   # heat, and an empty bottle
        a,w,s=c['fever'],c['water'],c['same2'];im=HOT.copy();r=np.random.default_rng(3)
        for j in range(10):yy=(Y_[:, :1]*0);x=20+j*30;P=[(int(x+6*math.sin(q*.05+t*5+j)),q) for q in range(60,480,8)];cv2.polylines(im,[np.array(P,np.int32)],False,(255,196,96) if j%2 else (240,130,60),1)
        sp=ss(t,w-.05,w+.15);x=lp(150,84,sp);y=lp(-230,254,ss(t,a-.06,a+.16));d=PR['th'];big(im,d,x,y,.86,0,(9,12));wx,wy=x+(d['w'][0]-55)*.86,y+(d['w'][1]-200)*.86;h=int(66*ss(t,a+.10,a+.55));cv2.rectangle(im,(int(wx-7),int(wy+33-h)),(int(wx+7),int(wy+33)),(255,70,60),-1) if h>1 else None
        if sp>0:
            bxx=lp(420,212,sp);bg_=im.copy();m_=big(im,PR['bot'],bxx,256,.80,0,(9,12));l_=(im@np.array([.3,.55,.15]))[...,None];lb_=(im[...,2].astype(int)-im[...,0]>70)&m_;g_=dclip(bg_*.62+np.clip(l_-120,0,140)*np.array([.75,.9,1.0]));im[m_&~lb_]=g_[m_&~lb_];e_=dil(m_)&~(cv2.erode(m_.astype(np.uint8),np.ones((5,5)))>0);im[e_]=(236,248,255);lv_=lp(150,398,ss(t,w+.05,s+.30));wa=(cv2.erode(m_.astype(np.uint8),np.ones((7,7)))>0)&(Y>lv_+2*np.sin(X/6+t*9))&~lb_;im[wa]=dclip(im[wa]*.35+np.array([40,140,220])*.75)
        v,p=vw(im,150,250,1.13);LB(v,t,a+.04,w-.03,'FEVER','');LB(v,t,w+.02,s-.03,'TOO LITTLE WATER','',None,BLU);LB(v,t,s+.0,c['knee']-.03,'CAN DO THE SAME','',None,SIL);hud(v,t,lv,a+.05)
    elif t<c['cup']:                                                    # the knee is fine
        a=c['knee'];q=.5-.5*math.cos((t-a)*6.2);im=room(t,int(round(3*q)),'better');v,p=vw(im,*keys(t,[(a,(140,290,1.36)),(a+.45,(140,296,1.30)),(c['cup'],(142,304,1.18))]));LB(v,t,a+.05,c['cup']-.03,'HIS KNEE','FEELS BETTER',None,GRN,28)
        x,y=p(*KIT['kn'][1]);tick(v,x+34,y-22,t-a-.45,1.1)
    else:                                                               # the cup, then back up into his hand
        a=c['cup'];R0=DUR-.46
        if t<R0:im=TALL.copy();rest(im,t,.62+(t-a),True);v,p=vw(im,150,FY0+232,lp(1.30,1.18,ss(t,a,R0)));LB(v,t,a+.05,R0-.02,'HIS CUP IS','ON THE FLOOR')
        else:
            k=(t-R0)/.46;tt=HIT+.04-k*(HIT-DROP+.06) if k<.92 else DROP-.02;im,(cx,cy)=drop(tt);v,p=vw(im,150,cy,lp(1.18,1.14,k))
    return cuts(v,t,C,[c['lvl']+.55]+['hurt','why','mood','only','look','blood','treats','now','calms','but','less','same','climb','hands','stom','vis','sleepy','fine','hosp','stop','check','ask0','fever','knee','cup'])
CAPM=mini(PR['li'][0],.33)
HOSB=dclip(np.floor(cv2.GaussianBlur(cv2.resize(HOS['fr'][0]['im'][60:330,60:216],(W,H)),(0,0),7)*np.array([.62,.70,.84])/18.+BMW[...,None]*.9)*18)
HOT=bgd('5a1408 8a2a0c b84a14 dc7424 f2a040 fcc868',5,(150,120,130))
if __name__=='__main__':main('kneepill',frame,DUR,sys.argv)
