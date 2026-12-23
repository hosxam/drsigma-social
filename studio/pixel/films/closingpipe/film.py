"""A newborn whose lungs are fed only by the duct. Day three: the duct closes, as in every baby."""
import sys;sys.path.insert(0,'/home/claude/px/vid/closingpipe');sys.path.insert(0,'/home/claude/px')
from scen import *
import kit
C,DUR=cues('closingpipe',dict(day3=('day 3',0,-.08),blue=('and hes',0,-.06),what=('what changed',0,-.08),some=('something that',0,-.08),womb=('in the womb',0,-.08),lungs=('the lungs',0,-.06),so=('so theres',0,-.08),short=('a shortcut',0,-.06),between=('between the',0,-.08),after=('after birth',0,-.08),nobody=('nobody needs',0,-.05),closes=('so it closes',0,-.06),
  but=('but this',0,-.08),blocked=('blocked road',0,-.05),two=('and for two',0,-.08),job=('was quietly',0,-.05),other=('it carried',0,-.06),into=('into his lungs',0,-.06),now=('now its closing',0,-.08),ontime=('on time',0,-.05),less=('less and less',0,-.08),pick=('to pick up',0,-.05),inf=('could it be',0,-.02),check=('check for',0,-.06),bb=('but a blue',0,-.08),week=('in the first',0,-.05),think=('think heart',0,-.06),
  sig=('theres a signal',0,-.08),born=('before he was',0,-.05),pg=('prostaglandin',0,-.06),give=('give it back',0,-.08),dripw=('through a drip',0,-.05),opn=('and the pipe can',0,-.08),wait=('dont wait',0,-.08),start=('to start it',0,-.05),cure=('it isnt the',0,-.08),buys=('it buys time',0,-.08),watch=('watch his',0,-.08),pink=('pink again',0,-.08),hold=('the pipe is',0,-.08)),tail=1.05)
c=C;LOOP=DUR-.40;VIO=(122,92,200);AMB=(226,150,30)
def oxy(t):return float(np.interp(t,[0,.4,1.6,c['what'],c['some'],c['two']-.01,c['two'],c['now'],c['ontime'],c['less'],c['inf'],c['sig'],c['opn'],c['wait'],c['watch'],c['pink'],c['pink']+.6,DUR],[.92,.90,.62,.34,.30,.30,.78,.78,.62,.52,.24,.24,.24,.56,.66,.74,.86,.90]))
def bl(t):return float(np.interp(t,[0,.22,.50,1.5,2.4,3.4,c['pink']-.05,c['pink']+.62],[0,.03,.13,.27,.58,.80,.62,0])) if t<c['some']+3 or t>=c['pink']-.05 else (.80 if t<c['opn'] else .62)
def gauge(v,t,t0):
    if t<t0:return
    q=oxy(t);y=int(lp(-46,26,ss(t,t0,t0+.16)));x,w,h=12,150,44
    if y<3:return
    col=(255,74,88) if q<.40 else (255,186,70) if q<.66 else (90,214,255);v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y-1:y+h+1,x-1:x+w+1]=(18,16,24);v[y:y+h,x:x+w]=(12,22,34);v[y:y+2,x:x+w]=col;txt(v,(x+8,y+6),'OXYGEN',SK,(170,206,220));n=17;f=int(round(q*n))
    for i in range(n):
        a=x+8+i*8;v[y+21:y+36,a:a+6]=col if i<f else (34,48,62)
        if i<f:v[y+21:y+23,a:a+6]=np.minimum(255,np.array(col)+60)
    mol(v,x+w-13,y+10,OX,3.2,t*1.5)
    if q<.40 and int(t*6)%2:v[y+18:y+39,x+4]=v[y+18:y+39,x+w-4]=(255,74,88)
def cal(v,t,evs,y0=24,t0=-1):
    """day page, top right. evs = [(time, day after the flip)], first entry is the day shown before any flip"""
    x,w,h=184,72,80;y=int(lp(-100,y0,ss(t,t0,t0+.16)))
    if y<2:return
    I=Image.fromarray(v);d=ImageDraw.Draw(I);ol=(18,16,24);d.rectangle((x+4,y+5,x+w+4,y+h+5),fill=(8,6,14));d.rectangle((x-1,y-1,x+w+1,y+h+1),fill=ol);d.rectangle((x,y,x+w,y+h),fill=(246,241,226));d.rectangle((x,y,x+w,y+26),fill=(206,60,66));d.rectangle((x,y,x+w,y+2),fill=(255,140,130));d.rectangle((x,y+24,x+w,y+26),fill=(120,20,36))
    for i in(0,1):xx=x+18+i*36;d.rectangle((xx-3,y-6,xx+3,y+5),fill=ol);d.rectangle((xx-1,y-5,xx+1,y+4),fill=(206,216,222))
    v[:]=np.array(I);txt(v,(x+w//2+1,y+15),'DAY',VT(32),(255,240,226),'mm');a=b=evs[0][1];q=1.
    for tt,n in evs[1:]:
        if t>=tt:a,b,q=b,n,cl((t-tt)/.26)
    txt(v,(x+w//2+1,y+53),str(b if q>.5 else a),VT(48),(22,18,30),'mm')
    if q<1:hh=int(52*abs(1-2*q));g=(52-hh)//2;v[y+27:y+27+g,x:x+w+1]=(222,214,194);v[y+27+g:y+29+g,x:x+w+1]=(70,54,66)
def breathp(v,t,t0,y=26):
    y=int(lp(-60,y,ss(t,t0,t0+.16)));x,w,h=12,150,50
    if y<3:return
    v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y-1:y+h+1,x-1:x+w+1]=(18,16,24);v[y:y+h,x:x+w]=(8,24,26);v[y:y+h:9,x:x+w]=(12,42,44);v[y:y+2,x:x+w]=(90,240,180);txt(v,(x+8,y+6),'BREATHING',SK,(170,220,206));xs=np.arange(x+5,x+w-5);yy=y+33-10*np.sin((t*.9-(xs[-1]-xs)*.0085*1.2)*6.283-1.57);P=[np.stack([xs,yy],1).round().astype(np.int32)];cv2.polylines(v,P,False,(20,96,74),4);cv2.polylines(v,P,False,(90,240,180),2)
def arrowon(im,P,t,n=3,col=(255,232,120),rev=False):
    """big arrows that run along a road"""
    for i in range(n):
        u=(t*.75+i/n)%1;p,_=at(P,u);p2,_=at(P,min(1,u+.05));v=p2-p;v/=np.hypot(*v)+1e-6;w=np.array([-v[1],v[0]]);s=1.15;q=np.array([v*12,w*9,w*3.6,-v*11+w*3.6,-v*11-w*3.6,-w*3.6,-w*9])*s+p;q=q.round().astype(np.int32);cv2.fillPoly(im,[q],col);cv2.polylines(im,[q],True,(40,14,16),1)
R_UP=resamp(DU[20:200],80,2.);R_DN=R_UP[::-1]
def hookim(t):return cot(t,bl(t) if t>=0 else 0.,1.)
def beadsin(im,t,t0,k):
    """prostaglandin comes with the blood and settles on the duct wall"""
    r=duct_r(k)
    for i in range(30):
        a,b,c_,d,e=RN[i+140];s=cl((t-t0-.45*a)/.55);u=.08+.84*(i%15)/14;sd=1 if i%2 else -1;p,n=at(DU,u);g=float(12.5*(1-k)*(1-.35*k*math.exp(-((u-.42)/.30)**2)));tx,ty=p+n*sd*(g+3.4);sp_,_=at(AO,.18+.2*b);mx,my=at(DU,.98)[0]
        if t<t0:continue
        if s<1:x,y=(lp(sp_[0],mx,ss(s,0,.6)),lp(sp_[1],my,ss(s,0,.6))) if s<.6 else (lp(mx,tx,ss(s,.6,1)),lp(my,ty,ss(s,.6,1)))
        else:x,y=tx,ty
        M.spr(im,PG[1 if i%3 else 2],x+.6*math.sin(t*5+i),y+.6*math.cos(t*4+i))
def frame(t):
    t=float(t);p=None
    if t>=LOOP:
        im=cot(t-DUR,0.,1.);v,p=view(im,*keys(t,[(LOOP,(158,238,1.34)),(DUR,(160,214,1.60))]));gauge(v,t,-9) if False else None;cal(v,t,[(0,1)]);return cuts(v,t,C,[LOOP])
    if t<c['some']:                            # pink, then the lips and finger tips go blue
        a=c['what'];im=hookim(t);v,p=view(im,*keys(t,[(0,(160,214,1.60)),(.7,(158,220,1.66)),(c['day3'],(156,224,1.62)),(c['blue'],(152,226,1.80)),(a,(154,222,2.02)),(c['some'],(154,232,1.62))]))
        cal(v,t,[(0,1),(.10,2),(c['day3']+.02,3)]);gauge(v,t,.30);LB(v,t,-.55,c['day3']-.05,'BORN PINK','',None,(236,110,120));LB(v,t,c['day3'],c['blue']-.04,"IT'S DAY 3",'',None,RED);LB(v,t,c['blue'],a-.05,"HE'S TURNING",'BLUE',p(*MO),VIO);LB(v,t,a,c['some']-.05,'WHAT CHANGED?','',None,RED)
        if t>c['blue'] and int(t*5)%2==0:edge(v,(110,90,210))
    elif t<c['womb']:                          # look inside his chest
        a=c['some'];w=ss(t,a+.05,a+.40);im=cot(t,.80,1-ss(t,a,a+.3),w,1.);v,p=view(im,*keys(t,[(a,(150,250,1.30)),(a+.5,(150,300,1.42)),(c['womb'],(ductpt()[0],ductpt()[1]+16,3.1))]));gauge(v,t,-9);LB(v,t,a+.06,c['womb']-.05,'IT HAPPENS TO','EVERY BABY',None,GRN)
    elif t<c['so']:                            # womb
        a=c['womb'];l=ss(t,c['lungs']-.10,c['lungs']+.40);im=womb(t,l);v,p=view(im,*keys(t,[(a,(160,300,1.62)),(c['lungs']-.05,(165,270,1.18)),(c['so'],(150,246,1.40))]));LB(v,t,a+.05,c['lungs']-.05,'IN THE WOMB','',None,AMB);LB(v,t,c['lungs'],c['so']-.05,'THE LUNGS','ARE NOT USED YET',None,AMB)
    elif t<c['short']:                         # the real heart, the duct on it
        a=c['so'];im=whole(t,ss(t,a+.25,a+.6));x,y=WHO['sduct'];v,p=view(im,*keys(t,[(a,(150,290,1.42)),(a+.35,(152,286,1.46)),(c['short'],(x,y+14,2.5))]));LB(v,t,a+.05,c['short']-.05,'A LITTLE PIPE','',p(x,y),AMB)
    elif t<c['after']:                         # cut open: it joins the two arteries
        a=c['short'];b=c['between'];im=hero(t,'womb');
        if t>a+.12:arrowon(im,W_P2A[64:172],t*.8,3)
        v,p=view(im,*keys(t,[(a,(156,196,1.85)),(b-.05,(152,200,1.40)),(c['after'],(150,206,1.22))]))
        LB(v,t,a+.05,b-.04,'A SHORTCUT','PAST THE LUNGS',p(*ptr('duct')),AMB);LB(v,t,b,c['after']-.05,'BETWEEN THE 2','BIG ARTERIES',None,RED)
        if t>b+.25:
            for nm,s,cc,tt,(ox,oy) in(('ao','AORTA',(255,120,104),b+.3,(-4,-24)),('lpa','LUNG ARTERY',(196,164,255),b+.7,(-34,46))):
                if t>tt:
                    x,y=p(*ptr(nm));x+=ox;y+=oy;w=int(ImageDraw.Draw(Image.new('1',(1,1))).textlength(s,font=VT(32)))+12;x=int(cl(x-w//2,6,VW-w-6));hh=int(28*ss(t,tt,tt+.12));v[y+3:y+hh+3,x+3:x+w+3]=(6,4,10);v[y-1:y+hh+1,x-1:x+w+1]=(14,10,20);v[y:y+hh,x:x+w]=(26,18,36);v[y:y+2,x:x+w]=cc
                    if hh>=28:txt(v,(x+w//2,y+16),s,VT(32),cc,'mm')
    elif t<c['but']:                           # any baby after birth
        a=c['after'];n=ss(t,c['nobody']+.1,c['closes']+.45);im=hero(t,'born',n);v,p=view(im,*keys(t,[(a,(150,214,1.16)),(c['nobody'],(152,204,1.34)),(c['closes'],(160,190,1.75)),(c['but'],(160,190,1.95))]))
        LB(v,t,a+.05,c['nobody']-.05,'AFTER BIRTH','',None,GRN);LB(v,t,c['nobody'],c['closes']-.05,'NOBODY','NEEDS THE PIPE',p(*ptr('duct')),GRN);LB(v,t,c['closes'],c['but']-.05,'SO IT CLOSES','',p(*ptr('duct')),GRN)
    elif t<c['two']:                           # this boy: the way out of the right heart is shut
        a=c['but'];b=c['blocked'];im=hero(t,'boy',0.);x,y=ptr('door');dx,dy=shake(t-b-.05,6);v,p=view(im,*[i+j for i,j in zip(keys(t,[(a,(130,240,1.20)),(b,(92,300,1.85)),(c['two'],(96,292,2.0))]),(dx,dy,0))])
        LB(v,t,a+.05,b-.05,'BUT THIS BOY','',None,RED);LB(v,t,b,c['two']-.05,'BLOCKED ROAD','TO HIS LUNGS',p(x,y),RED)
        if b<t<b+.9:
            q=(t-b)/.9;
            for j in(0,.25):
                r=(q-j)*70
                if r>3:cv2.circle(v,p(x,y),int(r*1.8),(255,236,200),2)
    elif t<c['now']:                           # the duct does the job, the other way round
        a=c['two'];o=c['other'];il=c['into'];im=hero(t,'boy',0.)
        if t>o-.1:arrowon(im,W_A2P[95:235],t*.95,3)
        x,y=ptr('duct');v,p=view(im,*keys(t,[(a,(110,240,1.5)),(a+.5,(158,192,1.62)),(o,(156,196,1.52)),(o+.8,(166,190,1.34)),(il,(178,210,1.45)),(c['now'],(216,226,1.72))]));gauge(v,t,a+.1);LB(v,t,a+.05,c['job']-.05,'FOR 2 DAYS','',None,GRN);LB(v,t,c['job'],o-.05,'THAT LITTLE PIPE','DID THE JOB',p(x,y),GRN);LB(v,t,o,il-.05,'BLOOD RAN','THE OTHER WAY',None,AMB);LB(v,t,il,c['now']-.05,'INTO HIS LUNGS','',p(*ptr('lpa')),GRN)
    elif t<c['less']:                          # looking down the pipe while it tightens
        a=c['now'];n=.05+.72*ss(t,a+.10,c['less']-.02);im=ring(t,n,.40);squeeze(im,t,n) if t>a+.15 else 0;v,p=view(im,*keys(t,[(a,(150,232,1.16)),(c['less'],(150,240,1.52))]));gauge(v,t,-9);LB(v,t,a+.05,c['ontime']-.05,"NOW IT'S CLOSING",'',None,RED);LB(v,t,c['ontime'],c['less']-.05,'RIGHT','ON TIME',None,RED)
        if int(t*5)%2==0:edge(v,(224,30,50))
    elif t<c['inf']:                           # few cells reach the air
        a=c['less'];b=c['pick'];im=sac(t,1-ss(t,a-.1,b+.2)*.93);v,p=view(im,*keys(t,[(a,(150,240,1.12)),(b,(150,252,1.2)),(c['inf'],(150,262,1.32))]));gauge(v,t,-9);LB(v,t,a+.05,b-.05,'LESS BLOOD','GETS THROUGH',None,VIO);LB(v,t,b,c['inf']-.05,'LESS PICKS UP','OXYGEN',None,(60,150,220))
    elif t<c['sig']:                           # infection? heart!
        a=c['inf'];k=c['check'];b=c['bb'];th=c['think'];w=ss(t,th-.02,th+.28);im=cot(t,.80,1-ss(t,th-.05,th+.2) if t>th-.05 else 1.,w,ss(t,th+.2,th+.4));dx,dy=shake(t-th,6);v,p=view(im,*[i+j for i,j in zip(keys(t,[(a,(152,230,1.30)),(k,(152,236,1.36)),(b,(152,214,1.62)),(th-.05,(152,212,1.84)),(th+.3,(150,314,1.45)),(c['sig'],(150,322,1.56))]),(dx,dy,0))])
        if t<th:gauge(v,t,-9)
        if t<th+.08:
            bx=card(v,t-a-.06,'ONLY','AN INFECTION',286) if t<th+.06 else None
            if bx and t>th-.62:cross(v,t-th+.62,*bx)
        LB(v,t,k,b-.05,'CHECK FOR','INFECTION TOO',None,AMB,374) if False else None
        if k<t<b-.02:                          # a tick: it is checked as well
            yy=88;q=ss(t,k,k+.12);h=int(34*q);v[yy+3:yy+h+3,15:207]=(8,6,14);v[yy-1:yy+h+1,11:205]=(18,16,24);v[yy:yy+h,12:204]=CREAM[yy:yy+h,12:204]
            if q>.95:txt(v,(20,yy+18),'CHECK THAT TOO',VT(32),(22,18,30),'lm');z=cl((t-k-.2)/.15);P=np.array([(214,yy+18),(222,yy+28),(240,yy+4)]);e=P[0]+(P[1]-P[0])*cl(z*2);[cv2.line(v,tuple(map(int,P[0])),tuple(map(int,e)),cc,ww) for ww,cc in((8,(14,30,26)),(4,(60,224,150)))];
            if q>.95 and z>.5:e=P[1]+(P[2]-P[1])*(z*2-1);[cv2.line(v,tuple(map(int,P[1])),tuple(map(int,e)),cc,ww) for ww,cc in((8,(14,30,26)),(4,(60,224,150)))]
        LB(v,t,b+.02,th-.05,'BLUE BABY IN','THE FIRST WEEK?',None,VIO,88);LB(v,t,th+.02,c['sig']-.05,'THINK HEART','',p(*ductpt()) if t>th+.25 else None,RED)
    elif t<c['give']:                          # the signal that held it open, and its loss
        a=c['sig'];b=c['born'];g=c['pg'];ls=ss(t,b+.55,g+.45)*1.0 if t>b+.55 else 0;n=.02+.60*ss(t,b+.7,c['give']);im=ring(t,n,.7,1.15*cl((t-a+.25)/1.0),ls);v,p=view(im,*keys(t,[(a,(150,232,1.6)),(b,(150,236,1.16)),(g,(150,236,1.22)),(c['give'],(150,240,1.42))]));LB(v,t,a+.05,b-.05,'A SIGNAL KEPT','THE PIPE OPEN',None,AMB);LB(v,t,b,g-.05,'BEFORE BIRTH','',None,AMB);LB(v,t,g,c['give']-.05,'PROSTAGLANDIN','',None,AMB)
    elif t<c['opn']:                           # drip
        a=c['give'];b=c['dripw']
        if t<b+.16:im=drip(t);v,p=view(im,*keys(t,[(a,(150,170,1.5)),(b+.2,(150,250,1.34))]))
        else:im=cot(t,.80,None,0,0,1);v,p=view(im,*keys(t,[(b,(214,220,1.6)),(c['opn'],(166,276,1.95))]))
        gauge(v,t,-9);LB(v,t,a+.05,c['opn']-.05,'GIVE IT BACK','THROUGH A DRIP',None,AMB)
    elif t<c['wait']:                          # the duct opens again
        a=c['opn'];n=lp(.80,.08,ss(t,a+.40,a+1.12));im=hero(t,'boy',n,.45);beadsin(im,t,a-.35,round(n*16)/16);x,y=ptr('duct');v,p=view(im,*keys(t,[(a,(164,190,1.95)),(c['wait'],(160,196,1.50))]));gauge(v,t,-9);LB(v,t,a+.05,c['wait']-.05,'THE PIPE','CAN OPEN AGAIN',p(x,y),GRN)
    elif t<c['cure']:                          # before the scan
        a=c['wait'];im=echo(t,lp(.42,.86,cl((t-a)/1.7)));q=bez([(280,30),(226,110),(252,230),(222,330),(244,430),(230,540)],60);P=[q.round().astype(np.int32)]
        for w,cc in((17,(10,16,24)),(13,(184,214,222)),(8,(238,198,104))):cv2.polylines(im,P,False,cc,w)
        cv2.polylines(im,[(q-[5,0]).round().astype(np.int32)],False,(250,255,255),1)
        for j in range(11):u=(t*.5+j/11)%1;z=q[int(u*58)];M.spr(im,PG[2],z[0],z[1])
        if t<c['start']:glass(im,82,276,t,.95)
        else:glass(im,82,276,t,.95);cross(im,t-c['start'],56,244,52,64)
        v,p=view(im,*keys(t,[(a,(150,200,1.14)),(c['cure'],(152,208,1.26))]));LB(v,t,a+.05,c['start']-.05,"DON'T WAIT FOR",'THE HEART SCAN',None,RED);LB(v,t,c['start'],c['cure']-.05,'START IT NOW','',p(*q[42]),GRN)
    elif t<c['watch']:                         # still blocked, but the lungs are fed
        a=c['cure'];b=c['buys'];im=hero(t,'boy',.08,.30);beadsin(im,t,a-3,.0625);x,y=ptr('door') if t<b else ptr('duct');v,p=view(im,*keys(t,[(a,(92,296,1.95)),(b-.12,(96,290,1.95)),(b+.30,(156,196,1.62)),(c['watch'],(158,200,1.40))]));gauge(v,t,-9);LB(v,t,a+.05,b-.05,'NOT THE CURE','STILL BLOCKED',p(x,y),RED);LB(v,t,b,c['watch']-.05,'IT BUYS TIME','',p(x,y),GRN)
    elif t<c['pink']:                          # breathing
        a=c['watch'];im=cot(t,.62,None,0,0,1);v,p=view(im,*keys(t,[(a,(150,270,1.16)),(c['pink'],(150,300,1.30))]));breathp(v,t,a-.05);LB(v,t,a+.05,c['pink']-.05,'WATCH HIS','BREATHING',None,RED)
    else:                                      # pink again
        a=c['pink'];b=c['hold'];w=ss(t,b-.02,b+.28)*(1-ss(t,LOOP-.35,LOOP-.05));im=cot(t,bl(t),ss(t,LOOP-.3,LOOP) if t>LOOP-.3 else None,w,1.,1);v,p=view(im,*keys(t,[(a,(156,222,1.9)),(b,(156,226,1.75)),(b+.35,(150,308,1.50)),(LOOP-.35,(150,306,1.56)),(LOOP,(158,238,1.34))]));gauge(v,t,a+.02) if t<b else None
        LB(v,t,a+.03,b-.05,'PINK AGAIN','',None,(236,110,120));LB(v,t,b,LOOP-.08,'THE PIPE','IS HOLDING',p(*ductpt()) if t>b+.25 and w>.9 else None,GRN);cal(v,t,[(0,3),(LOOP-.42,2),(LOOP-.16,1)],24,b+.25)
    return cuts(v,t,C,['some','womb','so','short','after','but','two','now','less','inf','sig','give',c['dripw']+.16,'opn','wait','cure','watch','pink',LOOP])
if __name__=='__main__':main('closingpipe',frame,DUR,sys.argv)
