"""Lunch at one, sick by four: the poison was already in the bowl."""
import sys;sys.path.insert(0,'/home/claude/px/vid/buffetclock')
from scen import *
import kit;os.chdir('/home/claude/px')
C,DUR=cues('buffetclock',dict(four=('by four',0,-.06),bath=('hes on',0,-.18),how=('how can',0,-.07),cant=('it cant',0,-.08),move=('has to',0,-.05),mult=('multiply',0,-.05),day=('that often',0,-.06),back=('go back',0,-.08),morn=('that morning',0,-.08),cook=('a cooks',0,-.06),touch=('touches',0,-.02),leaves=('and leaves',0,-.05),staph=('staff',0,-.44),sits=('the bowl sits',0,-.10),few=('a few become',0,-.08),mill=('millions',0,-.05),grow=('and as',0,-.06),poison=('they make',0,-.05),takes=('he takes',0,-.08),ready=('the poison is',0,-.08),hits=('it hits',0,-.08),sig=('the gut signals',0,-.08),ans=('and the brain',0,-.08),out=('everything out',0,-.05),
    virus=('someone says',0,.12),look=('look at',0,-.10),usual=('the usual',0,-.06),two=('a day or two',0,0),heat=('could they',0,-.08),kills=('heat kills',0,-.08),surv=('this poison',0,-.06),abx=('antibiotics',0,-.09),noinf=('theres no',0,-.06),sips=('small sips',0,-.08),better=('most people',0,-.06),fever=('a fever',0,-.08),blood=('blood',0,-.05),water=('or he',0,-.05),checked=('get him',0,-.06),sick=('sick within',0,-.08),catch=('he didnt',0,-.06),served=('it was',0,-.05)),tail=1.05)
def LB(v,t,a,b,s1,s2='',ptr=None,acc=RED,y=366):label(v,t,a,b,s1,s2 or '',26,y,ptr,acc)
c=C;PUR=(176,80,240);TEAL=(44,146,156);TER=(222,120,74)
D=lambda v,k:(v*k).astype(np.uint8)
def wh(v,p,d,a=1.):return None
def table(L,t,sx,warm=0.):return L.draw(sx,warm)
def drop_spoon(im,x,y,full,sc=1.,rot=0.):spoon(im,'fulldip' if full else 'emptydip',x,y,sc,rot)
def handon(im,x,y):
    d=HANDC;h,w=d['m'].shape;ox,oy=x-d['tip'][0],y-d['tip'][1];s=np.roll(d['m'],(0,0),0);sm=dil(d['m'],3)
    kk=np.zeros((H,W),bool);yy,xx=np.nonzero(d['m']);xx=(xx+ox+16).astype(int);yy=(yy+oy+12).astype(int);g=(xx>=0)&(xx<W)&(yy>=0)&(yy<H);kk[yy[g],xx[g]]=True;im[kk]=D(im[kk],.62)
    stamp(im,np.zeros(d['im'].shape,np.uint8)+np.array([18,8,14],np.uint8),sm,ox,oy);stamp(im,d['im'],d['m'],ox,oy)
BC=(150,196)                       # middle of the cream in the bowl picture
def rewind(v,t):
    """old tape running backwards"""
    r=np.random.default_rng(int(t*30))
    for j in range(5):
        y=int((t*-420+j*110)%VH);h=10+4*j;q=v[y:y+h];v[y:y+h]=np.roll(q,int(r.integers(-26,26)),1);v[y:y+1]=(240,240,250)
    k=r.random((VH,VW))<.02;v[k]=(230,230,240);x0=int(203+3*math.sin(t*20))
    for i in range(2):P=np.array([(x0+i*22,60),(x0+20+i*22,46),(x0+20+i*22,74)],np.int32);cv2.fillPoly(v,[P+[2,3]],(10,8,14));cv2.fillPoly(v,[P],(250,242,222))
    return v
# how many bacteria, how much poison
def germs(t):return lambda i:(3.+.4*(i==1) if i<3 else 0) if t<c['few'] else max(0,(3 if i<3 else 0)+(46 if i<14 else 36)*cl((t-c['few']-.055*i)/2.15)**1.7)
def tile3(v,t,t0,x,y,kind,w=76,h=100):
    q=ss(t,t0,t0+.16)
    if q<=0:return
    y=int(lp(-120,y,q)+6*math.exp(-7*max(0,t-t0-.16))*math.sin(max(0,t-t0-.16)*26)*(q>=1));v[max(0,y+4):y+h+4,x+4:x+w+4]=(6,6,10);v[max(0,y-3):y+h+3,x-3:x+w+3]=(18,14,22);v[max(0,y-2):y+h+2,x-2:x+w+2]=(224,60,70);v[max(0,y):y+h,x:x+w]=(248,238,218)
    if y<0:return
    cx=x+w//2;pu=.5+.5*math.sin((t-t0)*7)
    if kind=='fever':
        yb=y+76;cv2.line(v,(cx,y+16),(cx,yb),(24,18,30),17);cv2.circle(v,(cx,yb),14,(24,18,30),-1);cv2.line(v,(cx,y+17),(cx,yb),(214,230,236),12);cv2.circle(v,(cx,yb),12,(214,230,236),-1);cv2.circle(v,(cx,yb),9,(224,44,56),-1);yt=int(lp(yb-10,y+22,ss(t,t0+.15,t0+.7)));cv2.line(v,(cx,yt),(cx,yb),(224,44,56),5);cv2.line(v,(cx-2,yt),(cx-2,yb),(255,140,130),1);cv2.circle(v,(cx-3,yb-3),2,(255,220,210),-1)
        for i in range(5):cv2.line(v,(cx+9,y+24+i*9),(cx+14+3*(i%2==0),y+24+i*9),(24,18,30),2)
    if kind=='blood':
        P=np.array([(cx,y+14)]+[(cx+25*math.sin(a),y+62-24*math.cos(a)) for a in np.linspace(.75,2*math.pi-.75,26)]).astype(np.int32);cv2.fillPoly(v,[P],(188,20,36));cv2.polylines(v,[P],True,(40,6,14),3);cv2.ellipse(v,(cx-9,y+62),(4,11),20,0,360,(255,130,130),-1);cv2.ellipse(v,(cx+7,y+72),(9,6),-30,0,360,(140,10,26),-1)
    if kind=='water':
        P=np.array([(cx-21,y+22),(cx+21,y+22),(cx+16,y+84),(cx-16,y+84)],np.int32);cv2.fillPoly(v,[P],(220,236,240));yw=y+40;Q_=np.array([(cx-19,yw),(cx+19,yw),(cx+16,y+82),(cx-16,y+82)],np.int32);cv2.fillPoly(v,[Q_],(64,160,204));cv2.line(v,(cx-18,yw),(cx+18,yw),(210,244,250),2);cv2.polylines(v,[P],True,(24,18,30),3);cv2.line(v,(cx-12,y+34),(cx-10,y+74),(255,255,255),2);k=cl((t-t0-.3)/.15)
        if k>0:
            for a,b in(((x+10,y+12),(x+w-10,y+h-12)),((x+w-10,y+12),(x+10,y+h-12))):e=(int(lp(a[0],b[0],k)),int(lp(a[1],b[1],k)));cv2.line(v,a,e,(60,6,16),8);cv2.line(v,a,e,(226,34,52),5)
def compare(v,t):
    """his clock against the usual stomach virus"""
    a=c['usual'];q=ss(t,c['look']+.05,c['look']+.25);y0=int(lp(VH,128,q));x,w,h=14,242,176
    if q<=0:return
    y1=min(VH,y0+h);v[min(VH,y0+4):min(VH,y1+4),x+4:x+w+4]=(6,6,10);v[max(0,y0-2):y1+2,x-2:x+w+2]=TER;v[y0:y1,x:x+w]=(14,24,34)
    if q<1:return
    txt(v,(x+10,y0+20),'HIM',VT(32),(255,214,150),'lm');txt(v,(x+10,y0+98),'STOMACH VIRUS',VT(32),(170,226,226),'lm');px=(w-20)/50.       # pixels per hour: the bar is 50 hours long
    for j,(yy,n,col,c2,t0,dd) in enumerate(((y0+38,3,(240,120,60),(255,200,150),c['look']+.35,.25),(y0+116,48,(60,160,170),(170,236,236),a,1.1))):
        v[yy:yy+22,x+10:x+w-10]=(34,48,60);e=int(n*px*ss(t,t0,t0+dd));
        if e>0:v[yy:yy+22,x+10:x+10+e]=col;v[yy:yy+3,x+10:x+10+e]=c2
        if j:
            f=int(24*px);
            for xx in range(x+10+f,x+10+e,4):v[yy+4:yy+20,xx:xx+1]=(28,104,116)
        for i in((24,48) if j else ()):X0=int(x+10+i*px);v[yy-3:yy+25,X0:X0+2]=(240,232,214)
    if t>c['look']+.4:txt(v,(x+44,y0+49),'3 HOURS',VT(32),(255,240,214),'lm')
    if t>a+.35:txt(v,(x+w-10,y0+158),'1 TO 2 DAYS',VT(32),(170,236,236),'rm')
def callb(v,t,t0,x=188,y=30):
    """the page turns once: tomorrow"""
    q=t-t0;w,h=62,66;v[y+4:y+h+4,x+4:x+w+4]=(6,6,10);v[y-2:y+h+2,x-2:x+w+2]=(18,14,22);v[y:y+h,x:x+w]=(248,240,222);v[y:y+18,x:x+w]=(206,60,54)
    for i in(14,46):cv2.line(v,(x+i,y-5),(x+i,y+6),(210,216,224),3)
    f=cl((q-.45)/.35);txt(v,(x+w//2+1,y+44),'DAY' if 0 else ('2' if f>.5 else '1'),VT(48),(30,20,30),'mm')
    if 0<f<1:hh=int((h-18)*abs(math.cos(f*math.pi)));yy=y+18;s=(224,214,190) if f>.5 else (240,230,208);v[yy:yy+max(2,hh),x:x+w]=s;v[yy+max(2,hh)-2:yy+max(2,hh),x:x+w]=(150,130,110)
def frame(t):
    if t<c['bath']:                                 # one spoonful, and three hours in a blink
        o=1-ss(t,.24,.40);sx=lp(214,152,ss(t,-.10,.24));sx=lp(sx,330,ss(t,.40,.66));ch=max(0,math.sin((t-.45)*13)) if .5<t<1.0 else 0;w=ss(t,c['four'],c['four']+.40);pl=w
        im=face(t,0,-4,sweat=w,o=o,chew=ch,pale=pl,open=(lp(1,.55,w),)*2,worry=.9*w,brow=(.35*w,)*2,shade=(lp(1,.80,w),lp(1,.86,w),lp(1,.98,w)))
        if t<.72:spoon(im,'fullfront' if t<.36 else 'emptyfront',sx,lp(376,366,ss(t,0,.24)),.86,6)
        v,p=view(im,*keys(t,[(0,(158,322,1.30)),(.40,(152,320,1.42)),(c['four'],(150,300,1.20)),(c['bath'],(150,290,1.12))]))
        h=1+3*ss(t,c['four']-.02,c['four']+.40);k=ss(t,c['four']-.30,c['four']-.12);clock(v,lp(226,135,k),lp(58,92,k),lp(30,62,k),h,(224,60,70) if w>.5 else None,(1,h) if h>1.02 else None)
        LB(v,t,.04,c['four']-.04,'LUNCH','AT ONE',None,TEAL);LB(v,t,c['four']+.02,c['bath']-.03,'BY FOUR')
        if w>.3 and int(t*12)%2:edge(v,(224,40,50))
    elif t<c['cant']:                               # on the floor
        a,b=c['bath'],c['how'];q=t-a;im,bl=bath(t,q);dx,dy=shake(q-.30,8)
        if t>b-.1:
            for j in range(3):
                r=((t*1.1+j/3)%1);k=np.abs(np.hypot(X-bl[0]-7,(Y-bl[1]-6)*1.05)-(6+r*44))<2.2;dith(im,k,(255,70,60),.95*(1-r),.85)
            k=np.hypot(X-bl[0]-7,Y-bl[1]-6)<20+3*math.sin(t*9);dith(im,k,(255,90,60),.42,.7)
        v,p=view(im,*[i+j for i,j in zip(keys(t,[(a,(160,262,1.12)),(b-.2,(160,262,1.18)),(b+.6,(bl[0]+26,bl[1]-26,1.50)),(c['cant'],(bl[0]+26,bl[1]-24,1.60))]),(dx,dy,0))]);clock(v,228,54,28,4+.1*math.sin(t),(224,60,70),(1,4))
        LB(v,t,a+.12,b-.04,'ON THE','BATHROOM FLOOR');LB(v,t,b+.02,c['cant']-.05,'HOW CAN A GERM','WORK THAT FAST?')
        if q<.5:edge(v,(224,40,50))
    elif t<c['back']:                               # an ordinary germ needs time
        a,m,u,d=c['cant'],c['move'],c['mult'],c['day'];h=4+30*cl((t-m)/(c['back']-m-.2))**1.25;nt=.5-.5*math.cos((h-4)/24*2*math.pi) if t>m else 0;im=gut(t,0,.75*nt)
        T0=(TIPS[2][0]+6,TIPS[2][1]-9);k=ss(t,a-.1,m+.45);x=lp(60,T0[0],k)+12*math.sin(t*3)*(1-k);y=lp(40,T0[1],k);r=np.random.default_rng(9);P=[(T0[0],T0[1],.05,0)];
        SP_=[(TIPS[i][0]+dx_,TIPS[i][1]+dy_) for i,dx_,dy_ in((2,-24,8),(2,30,10),(1,4,-9),(3,2,-9),(2,-34,38),(1,26,12),(3,-26,12),(1,-24,16),(3,28,18),(2,38,46),(1,34,52),(3,-34,50),(2,-6,-24),(1,-10,-22),(3,16,-20))]
        n=2**(4.05*cl((t-u)/(c['back']-u-.35)))
        rod(im,x,y,lp(.9+.4*math.sin(t*2),.05,k),12,5.4,cl((t-u+.5)/.5) if t<u else 0)
        for i,(sx,sy) in enumerate(SP_):
            g=cl((n-1-i)*1.2)
            if g>0:e=g*g*(3-2*g);qx,qy=(T0 if i<4 else SP_[i//2]);rod(im,lp(qx,sx,e),lp(qy,sy,e)-8*math.sin(e*math.pi),.3*math.sin(i*2+t*1.5)+(.0 if i%3 else 1.1),11,5.2,0)
        v,p=view(im,*keys(t,[(a,(130,190,1.12)),(m+.5,(142,176,1.55)),(u+.3,(140,190,1.45)),(c['back'],(140,214,1.12))]))
        dk=nt>.5;clock(v,228,54,28,h);
        if t>m:                                      # sun or moon beside the clock
            cv2.circle(v,(180,54),13,(12,10,24),-1);cv2.circle(v,(180,54),11,(200,214,240) if dk else (255,206,70),-1)
            if dk:cv2.circle(v,(185,50),9,(12,10,24),-1)
        LB(v,t,a+.02,m-.05,'IT CAN\'T');LB(v,t,m+.02,u-.04,'A GERM HAS','TO MOVE IN',p(x,y),GRN);LB(v,t,u+.02,d-.04,'AND MULTIPLY','',None,GRN);LB(v,t,d+.02,c['back']-.05,'OFTEN A DAY','OR MORE',None,GRN)
    elif t<c['morn']:                               # wind back
        a=c['back'];k=ss(t,a+.05,c['morn']-.1);im=BUF.draw(lp(.35,-.42,k));v,p=view(im,*keys(t,[(a,(150,230,1.45)),(c['morn'],(150,262,1.12))]));v=rewind(v,t) if k<.97 else v;clock(v,135,96,50,16-7*k);LB(v,t,a+.02,c['morn']-.04,'BACK TO','THE BUFFET',None,TER)
    elif t<c['leaves']:                             # a bare hand
        a,b,e=c['morn'],c['cook'],c['touch'];im=BOWL.draw(-.46);y=lp(-40,BC[1]+16,ss(t,b-.25,e+.05));y+=5*math.sin(cl((t-e-.05)/.75)*math.pi*2)+(-3 if t>e+.05 else 0);y=lp(y,-60,ss(t,c['leaves']-.38,c['leaves']+.05));x=BC[0]-4+10*math.sin(cl((t-e)/.9)*math.pi)
        if t>e+.10:
            for i in range(9):
                r_=np.random.default_rng(i);gx,gy=BC[0]-24+r_.uniform(0,46),BC[1]+4+r_.uniform(0,22);
                if int(t*9+i)%3 and t>e+.12+i*.08:cv2.circle(im,(int(gx),int(gy)),2,(255,196,40),-1);im[int(gy),int(gx)]=(255,255,230)
        if y>-58:handon(im,x,y)
        v,p=view(im,*keys(t,[(a,(150,230,1.12)),(b,(150,220,1.14)),(e,(150,196,1.42)),(c['leaves'],(150,206,1.75))]));clock(v,228,54,28,9+.4*(t-a))
        LB(v,t,a+.02,b+.0,'THAT MORNING','',None,TER);LB(v,t,b+.08,c['leaves']-.04,'A COOK\'S HAND','IN THE SALAD',None,TER)
    elif t<c['sits']:                               # down into the cream
        a,b=c['leaves'],c['staph'];im=cream(t,germs(t),0,R=8.6,nsite=3);s=SITES[0]
        v,p=view(im,*keys(t,[(a,(150,260,1.12)),(a+.9,(s[0],s[1]+10,1.60)),(b,(s[0],s[1]+12,2.0)),(c['sits'],(s[0],s[1]+14,2.5))]));bars(v,.09,0,t);LB(v,t,a+.05,b-.05,'A FEW BACTERIA','STAY BEHIND',p(*s),GOLD);LB(v,t,b+.02,c['sits']-.04,'STAPH','',p(s[0],s[1]),GOLD)
    elif t<c['few']:                                # hours in the sun
        a=c['sits'];k=cl((t-a)/(c['few']-a));im=BOWL.draw(lp(-.42,.12,k),.9*k);
        for j in range(3):                           # warm air over the cream
            for i in range(26):
                u=((t*.8+i/26+j*.3)%1);x=BC[0]+(j-1)*46+8*math.sin(u*8+j+t*2);y=BC[1]-10-u*110;g=np.hypot(X-x,Y-y)<2+3*u;dith(im,g,(255,214,140),.34*(1-u),.6)
        v,p=view(im,*keys(t,[(a,(150,226,1.14)),(c['few'],(150,204,1.36))]));bars(v,.09+.10*k,0,t);clock(v,234,54,26,9.3+2.2*k,None,(9.3,9.3+2.2*k));LB(v,t,a+.05,c['few']-.04,'LEFT OUT','IN THE WARM',None,GOLD)
    elif t<c['takes']:                              # a few become millions, and they make a poison
        a,b,g=c['few'],c['mill'],c['poison'];tx=120*ss(t,c['grow']-.1,c['takes']+.1)**1.3;im=cream(t,germs(t),tx,R=6.6,heat=.18)
        v,p=view(im,*keys(t,[(a,(150,240,1.95)),(b+.3,(150,262,1.30)),(c['grow'],(150,270,1.14)),(g,(150,280,1.3)),(c['takes'],(140,300,1.9))]));k=cl((t-a)/2.2);bars(v,.15+.85*k**1.5,ss(t,c['grow']-.1,c['takes']-.1),t);clock(v,234,54,26,11.5+1.5*cl((t-a)/3.0),None,(9.3,11.5+1.5*cl((t-a)/3.0)))
        LB(v,t,a+.02,c['grow']-.05,'A FEW BECOME','MILLIONS',None,GOLD);LB(v,t,c['grow']+.04,c['takes']-.05,'AND THEY MAKE','A POISON',None,PUR)
    elif t<c['ready']:                              # one spoonful
        a=c['takes'];q=t-a;im=BOWL.draw(.18,.5);
        for i in range(22):
            r_=np.random.default_rng(i+40);an_,rr=r_.uniform(0,6.28),r_.uniform(0,1)**.5
            if int(t*6+i)%3:toxin(im,2,BC[0]+math.cos(an_)*rr*88,BC[1]+8+math.sin(an_)*rr*42,t,i)
        k=ss(t,a+.0,a+.42);u=ss(t,a+.62,c['ready']);x=lp(lp(250,166,k),150,u);y=lp(lp(90,BC[1]+2,k),BC[1]-66,u);drop_spoon(im,x,y,t>a+.5,1.1+1.0*u,0)
        if t>a+.5:
            for i in range(10):toxin(im,3 if i%2 else 2,x-(16+12*u)+(i*7.3)%(36+18*u),y-6-(i*5.1)%(12+10*u),t,i)
        v,p=view(im,*keys(t,[(a,(150,226,1.14)),(a+.6,(152,214,1.26)),(c['ready'],(152,176,1.55))]));bars(v,1,1,t);clock(v,234,54,26,13,TER if int(t*6)%2 else (255,236,190));LB(v,t,a+.02,c['ready']-.04,'ONE SPOONFUL','',None,TEAL)
    elif t<c['hits']:                               # the spoon, close: the poison is already made
        a=c['ready'];q=t-a;im=np.clip(cv2.GaussianBlur(BOWL.C,(0,0),2.2)*.62,0,255).astype(np.uint8);yy=250+4*math.sin(t*5);spoon(im,'fullfront',lp(150,132,ss(t,a,c['hits'])),yy,2.05,4)
        r_=np.random.default_rng(4)
        for i in range(44):
            x=lp(150,132,ss(t,a,c['hits']))+r_.uniform(-116,104);y=yy-10+r_.uniform(-50,34)-20*(1-((x-140)/120)**2);toxin(im,(3,4,5,6)[i%4],x+2*math.sin(t*3+i),y+2*math.cos(t*2.6+i*2),t,i)
        v,p=view(im,*keys(t,[(a,(146,250,1.12)),(c['hits'],(134,246,1.42))]));bars(v,1,1,t);LB(v,t,a+.02,c['hits']-.04,'THE POISON','IS READY',None,PUR)
    elif t<c['sig']:                                # it hits the gut
        a=c['hits'];q=t-a;hot=ss(t,a+.22,a+.50);im=gut(t,hot);dx,dy=shake(q-.24,6)
        for i in range(70):
            r_=np.random.default_rng(i);j=i%5;tx,ty=TIPS[j][0]+r_.uniform(-26,26),TIPS[j][1]+abs(r_.uniform(-1,1))**2*46-8;k=cl((q-.004*i+.12)/.26);x=lp(tx+r_.uniform(-20,20),tx,k);y=lp(-20-r_.uniform(0,60),ty,k*k);toxin(im,3+i%3,x,y,t,i)
            if 0<q-.004*i-.16<.16 and i%4==0:cv2.circle(im,(int(tx),int(ty)),int(4+90*(q-.004*i-.16)),(255,214,255),1)
        if q>.35:nervepulse(im,t,1.3)
        v,p=view(im,*[i+j for i,j in zip(keys(t,[(a,(150,190,1.12)),(c['sig'],(140,240,1.32))]),(dx,dy,0))]);LB(v,t,a+.02,c['sig']-.04,'IT HITS','HIS GUT',None,PUR)
    elif t<c['ans']:                                # up the wire
        a=c['sig'];k=cl((t-a-.05)/.95);im=side(t,0,k,ss(t,a+.92,a+1.1));u=cl(k)
        q=VG[int(u*(len(VG)-1))];v,p=viewL(im,lp(240,225,u),lp(640,250,u*u*(3-2*u)),lp(1.05,.98,u))
        LB(v,t,a+.02,c['ans']-.04,'THE GUT SIGNALS','THE BRAIN',None,GOLD)
    elif t<c['virus']+.02:                          # one answer
        a,b=c['ans'],c['out'];hit=b+.10;im=side(t,.55,1.,1.);pr=ss(t,hit-.05,hit);v,p=viewL(im,225,lp(250,300,ss(t,a,a+.5)),lp(1.0,1.12,ss(t,a,a+.6)));dx,dy=shake(t-hit,10)
        if t>=hit:v=np.roll(np.roll(v,int(dx),1),int(dy),0)
        x,y=135,int(lp(560,322,ss(t,a+.18,a+.45)));s=p(*STEM)
        W_=[np.array(bez([s,(s[0]+22,s[1]+40),(x+6,y-110),(x,y-54)],22)).astype(np.int32)];cv2.polylines(v,W_,False,(20,10,14),8);cv2.polylines(v,W_,False,(222,176,76),4)
        for j in range(3):u=(t*1.8+j/3)%1;pp=W_[0][int(u*21)];cv2.circle(v,(int(pp[0]),int(pp[1])),4,(255,252,200),-1)
        d=PROP['btn2' if pr>.9 else 'btn1' if pr>.3 else 'btn0'];sc=1.0+.03*math.sin(t*9)*(t<hit);z=dil(np.pad(d['m'],3));put(v,np.pad(d['im'],((3,3),(3,3),(0,0)))*0+np.array([14,8,16],np.uint8),z,x,y,sc);put(v,d['im'],d['m'],x,y,sc)
        if t>=hit:
            q=t-hit
            for i in range(12):an=i*math.pi/6;r0,r1=70+260*q,96+300*q;cv2.line(v,(int(x+math.cos(an)*r0),int(y+math.sin(an)*r0*.8)),(int(x+math.cos(an)*r1),int(y+math.sin(an)*r1*.8)),(255,120,90),4)
            flash(v,q);edge(v,(224,30,50))
        LB(v,t,a+.10,b-.04,'ONE ANSWER','',None,RED,40);LB(v,t,b+.0,c['virus']+.0,'EVERYTHING OUT','',None,RED,40)
    elif t<c['heat']:                               # the tempting wrong answer
        a,l=c['virus'],c['look'];im,bl=bath(t);im=D(im,.62);v,p=view(im,*keys(t,[(a,(176,232,1.12)),(l,(190,244,1.36)),(c['heat'],(180,250,1.2))]))
        if t<l+.1:clock(v,228,54,28,4,(224,60,70),(1,4))
        compare(v,t);y=int(lp(98,36,ss(t,l-.02,l+.22)));bx=card(v,t-a-.05,'IT\'S A','STOMACH VIRUS',y)
        if t>c['two']+.12:cross(v,t-c['two']-.12,*bx)
        LB(v,t,l+.12,c['usual']-.03,'LOOK AT','THE CLOCK',None,TER);LB(v,t,c['usual']+.04,c['heat']-.05,'THE USUAL ONE','IS SLOWER',None,TER)
    elif t<c['kills']:                              # reheat it?
        a=c['heat'];im=STOVE.copy();x=150+3*math.sin(t*9);k=np.abs(X-150)<96;im[(np.abs(Y-388)<5)&k]=(26,24,34);flames(im,t,72,228,384,48);d=PROP['pan'];y=lp(150,292,ss(t,a-.1,a+.22));put(im,np.zeros_like(d['im'])+np.array([14,8,14],np.uint8),dil(d['m']),x+25,y,1.0,2*math.sin(t*9));put(im,d['im'],d['m'],x+25,y,1.0,2*math.sin(t*9));steam(im,t,150,y-24,110,6,150)
        v,p=view(im,*keys(t,[(a,(150,300,1.12)),(c['kills'],(150,290,1.30))]));LB(v,t,a+.02,c['kills']-.04,'REHEAT IT?','',None,TER,384);
    elif t<c['abx']:                                # germs burst, beads stay
        a,b=c['kills'],c['surv'];dd=cl((t-a-.10)/.95);im=cream(t,lambda i:44,120,dead=dd if t>a+.1 else None,heat=ss(t,a-.1,a+.6),R=6.6)
        r=np.random.default_rng(2)
        for i in range(24):
            u=(t*r.uniform(.8,1.4)+r.uniform())%1;x=r.uniform(20,280);y=r.uniform(130,480);rr=int(2+6*u)
            cv2.circle(im,(int(x),int(y)),rr,(255,244,214),1) if u<.8 else None
        steam(im,t,150,240,260,7,190);v,p=view(im,*keys(t,[(a,(150,270,1.14)),(b,(150,280,1.22)),(c['abx'],(132,306,2.0))]));bars(v,1-dd,1,t);LB(v,t,a+.02,b-.04,'HEAT KILLS','THE GERM',None,GOLD);LB(v,t,b+.02,c['abx']-.05,'THE POISON','SURVIVES',None,PUR)
    elif t<c['sips']:                               # antibiotic with nobody to kill
        a,b=c['abx'],c['noinf'];im=gut(t,.35);q=t-a
        for i in range(26):r_=np.random.default_rng(i);j=i%5;toxin(im,3+i%3,TIPS[j][0]+r_.uniform(-26,26),TIPS[j][1]+abs(r_.uniform(-1,1))**2*46-8,t,i)
        op=ss(t,b-.15,b+.15);cy=lp(-30,96,ss(t,a-.05,a+.4))+4*math.sin(t*3);cx=150+3*math.sin(t*2)
        capsule(im,cx,cy,.35+.25*math.sin(t*2),op*1.5)
        if op>0:                                     # its grains look everywhere and find nobody
            for i in range(54):
                r_=np.random.default_rng(i+9);u=ss(t,b-.1+.004*i,b+.75+.008*i);gx,gy=r_.uniform(12,288),r_.uniform(30,300);x=lp(cx,gx,u)+3*math.sin(t*3+i);y=lp(cy,gy,u)+3*math.cos(t*2+i)
                if LUM[int(np.clip(y,0,H-1)),int(np.clip(x,0,W-1))]:cv2.circle(im,(int(x),int(y)),3,(10,40,60),-1);cv2.circle(im,(int(x),int(y)),2,(130,230,250),-1)
            sx,sy=(150+84*math.sin((t-b)*4.2),150+34*math.sin((t-b)*6.1+1));k=np.hypot(X-sx,Y-sy);dith(im,k<33,(150,230,250),.22,.4);cv2.circle(im,(int(sx),int(sy)),34,(10,30,44),5);cv2.circle(im,(int(sx),int(sy)),34,(190,244,255),2)
        v,p=view(im,*keys(t,[(a,(150,170,1.45)),(b+.2,(150,190,1.2)),(c['sips'],(150,200,1.12))]))
        if op>.9 and int(t*5)%4:txt(v,(p(sx,sy)[0],p(sx,sy)[1]),'?',VT(48),(255,255,255),'mm')
        LB(v,t,a+.02,b-.04,'ANTIBIOTICS?','',None,TER);LB(v,t,b+.02,c['sips']-.05,'NO INFECTION','TO TREAT',None,TEAL)
    elif t<c['fever']:                              # sips, and the colour comes back
        a,b=c['sips'],c['better'];k=ss(t,b+.1,c['fever']-.35);sp=max(0,math.sin((t-a)*5.2));im=face(t,0,-58,sweat=.8*(1-k),pale=.9*(1-k),open=(lp(.55,1,k),)*2,worry=.6*(1-k),smile=.75*k,brow=(.2*(1-k),)*2,chew=.35*(sp>.6),shade=(lp(.86,1,k),lp(.90,1,k),1.))
        lv=.95-.09*math.floor((t-a)*5.2/6.283+.5) if t<b+.4 else .60;gy=lp(520,376,ss(t,a-.1,a+.28));gy=lp(gy,560,ss(t,b+.35,b+.75))
        if gy<515:tumbler(im,160,gy,lv,t,1.)
        v,p=view(im,*keys(t,[(a,(150,300,1.22)),(b,(150,296,1.32)),(c['fever'],(150,250,1.12))]));
        if t>b-.05:callb(v,t,b)
        LB(v,t,a+.02,b-.04,'SMALL SIPS','OF FLUID',None,BLU,26);LB(v,t,b+.02,c['fever']-.05,'MOST ARE BETTER','IN A DAY OR SO',None,GRN)
    elif t<c['sick']:                               # when it is not that simple
        a,g=c['fever'],c['checked'];im=face(t,0,-20,sweat=1,pale=.75,open=(.5+.12*math.sin(t*2),)*2,worry=.9,brow=(.4,.4),shade=(.76,.74,.84));v,p=view(im,*keys(t,[(a,(150,270,1.12)),(c['sick'],(150,280,1.26))]))
        for i,(n,s) in enumerate((('fever',a),('blood',c['blood']),('water',c['water']))):tile3(v,t,s,12+i*85,92,n)
        LB(v,t,a+.02,c['blood']-.03,'A FEVER','');LB(v,t,c['blood']+.02,c['water']-.03,'BLOOD','');LB(v,t,c['water']+.02,g-.04,'CAN\'T KEEP','WATER DOWN');LB(v,t,g+.02,c['sick']-.05,'GET HIM','CHECKED',None,GRN)
        if t>g and int(t*7)%2:edge(v,(224,60,70))
    else:                                           # it was served
        a,b,s=c['sick'],c['catch'],c['served']
        if t<s-.0:
            im=BUF.draw(.10+.05*math.sin(t));k=ss(t,b-.05,s);v,p=view(im,*keys(t,[(a,(150,262,1.12)),(b,(150,258,1.20)),(s,(150,262,1.75))]));z=1-ss(t,b-.05,b+.15)
            if z>.05:clock(v,135,110,max(8,66*z),1+3*ss(t,a+.05,a+.6),(224,60,70),(1,1.01+3*ss(t,a+.05,a+.6)))
            LB(v,t,a+.02,b-.04,'SICK WITHIN','HOURS?',None,TER);LB(v,t,b+.02,s-.03,'HE DIDN\'T','CATCH IT',None,TER)
        else:
            q=t-s;im=BOWL.draw(.18,.5);k=ss(t,s-.05,s+.30);u=ss(t,s+.62,DUR);
            for i in range(26):
                r_=np.random.default_rng(i+40);an_,rr=r_.uniform(0,6.28),r_.uniform(0,1)**.5
                if int(t*6+i)%3:toxin(im,2+i%2,BC[0]+math.cos(an_)*rr*88,BC[1]+8+math.sin(an_)*rr*42,t,i)
            x=lp(lp(262,166,k),170,u);y=lp(lp(80,BC[1]+2,k),BC[1]+4,u);drop_spoon(im,x,lp(y,y-40,u),t>s+.45,1.1+1.1*u)
            if t>s+.45:
                for i in range(12):toxin(im,3 if i%2 else 4,x-(18+16*u)+(i*7.3)%(38+26*u),lp(y,y-40,u)-6-(i*5.1)%(12+14*u),t,i)
            v,p=view(im,*keys(t,[(s,(150,214,1.14)),(s+.6,(152,206,1.3)),(DUR,(160,176,1.75))]));LB(v,t,s+.02,DUR-.12,'IT WAS SERVED','',None,PUR)
    return cuts(v,t,C,['bath','cant','back','morn','leaves','sits','few','takes','ready','hits','sig','virus','heat','kills','abx','sips','fever','sick','served'])
if __name__=='__main__':main('buffetclock',frame,DUR,sys.argv)
