"""A stone the size of a pea blocks the door that bile and pancreas juice share; the juice (sleepy scissors) wakes inside the gland."""
import sys;sys.path.insert(0,'/home/claude/px/vid/sharedexit')
from scen import *
from scen import _al
C,DUR=cues('sharedexit',dict(began=('it began',0,-.08),pea=('stone the',0,-.05),how=('how',0,-.10),two=('two pipes',0,-.08),bile=('one brings',0,-.08),juice=('the other brings',0,-.08),share=('and they',0,-.08),door=('one small',0,-.05),gut=('into the',0,0),strong=('that juice',0,-.08),apart=('it takes',0,-.05),ship=('so the',0,-.08),wake=('it should',0,-.08),then=('then a',0,-.08),jams=('jams the',0,-.05),press=('the pressure',0,-.06),early=('and the juice',0,-.08),inside=('inside the',0,-.06),know=('it doesnt',0,-.08),him=('him',1,-.02),pain=('the pain',0,.18),some=('somebody',0,-.08),stops=('and stops',0,-.04),but=('but gallstones',0,-.05),most=('are the most',0,0),every=('so everyone',0,-.08),us=('an ultrasound',0,-.08),even=('even the',0,-.08),give=('give fluids',0,-.05),relief=('and pain',0,-.08),passs=('most stones',0,-.08),own=('on their',0,-.12),mild=('but if',0,-.08),take=('take the',0,-.10),home=('before he',0,-.06),nxt=('or the next',0,-.08),way=('on its',0,0)),tail=1.05)
c=C;LOOP=DUR-.46;JAM=c['jams']+.10
SC=lambda x,y,x0,y0:(x-x0,y-y0)
def kk(k,s):return (k[0]+s[0],k[1]+s[1],k[2])
def capsules(im,t,x0,y0,sp,n=9,a=0.,b=1.7,wake=1.35,jam=None,shake_=0.,st='sleep'):
    """clear capsules, one sleeping pair of scissors in each; past u=wake the shell bursts and the eyes open"""
    for i in range(n):
        u=a+(b-a)*((i/n+t*sp)%1)
        if jam is not None:u=jam-.115*i
        if u<0:continue
        p,d=track(u);x,y=p[0]-x0+shake_*math.sin(t*41+i*2),p[1]-y0+shake_*math.cos(t*37+i)
        if not(-20<x<W+20 and -20<y<H+20):continue
        if u<wake+.05:sc_s(im,x,y,d[0],d[1],st);pill(im,x,y,d[0],d[1],8.5,10.5)
        else:q=u-wake;sc_s(im,x,y,d[0],d[1],SNIP[int(t*7+i)%4],'m');shards(im,x,y,(q-.05)/.13,13,7,i)
def hookstone(t):
    """falls down the pipe, two bounces, wedge at .50 s"""
    if t<.50:q=cl((t+.10)/.60);u=lp(.30,2.,q**1.15);p=stone_at(u);p=p+np.array([9*math.sin(q*13),0])*(1-q)
    else:p=stone_at(2.)
    return p,int(max(0,.5-t)*34)
def pres(t):
    if t<JAM:return .15+.02*math.sin(t*5)
    if t<c['own']:return .15+.85*float(ss(t,JAM+.1,c['early']+.5))
    return .12+.88*(1-float(ss(t,c['own']+.35,c['own']+1.0)))
def frame(t):
    t=float(t);hd=0.
    if t<c['began']:
        d=float(ss(t,.5,1.1));hot=float(ss(t,.75,2.6))*.9;k=keys(t,[(0,(226,250,1.30)),(.46,(176,398,1.62)),(.72,(176,398,1.58)),(1.15,(290,300,1.24)),(c['began'],(312,300,1.42))]);im,x0,y0=cut(t,k[0],k[1],d,hot,bile=min(t,.5)*.5);p,r=hookstone(t);j=1.2*math.sin(t*50)*(t>.5);stone(im,p[0]-x0+j,p[1]-y0,r)
        if t>.62:gang(im,t,x0,y0,(t-.62)*7)
        else:capsules(im,t,x0,y0,0,5,jam=.9,shake_=1.5*(t>.5))
        v,p_=view(im,*kk((k[0]-x0,k[1]-y0,k[2]),shake(t-.50,8)))
        if .5<t<.78:
            x,y=p_(p[0]-x0,p[1]-y0);q=(t-.5)/.28
            for a in np.arange(0,6.28,.785):cv2.line(v,(int(x+math.cos(a)*(34+20*q)),int(y+math.sin(a)*(34+20*q))),(int(x+math.cos(a)*(40+60*q)),int(y+math.sin(a)*(40+60*q))),(255,244,170),3)
        LB(v,t,.52,c['began']-.04,'HIS BODY IS','DIGESTING HIM',None,RED)
        if t>1.2 and int(t*5)%2==0:edge(v,(170,20,40))
    elif t<c['two']:
        a,b,h=c['began'],c['pea'],c['how']
        if t<b:im=DIN['fr'][int(t*2.6)%2];v,p=view(im,*keys(t,[(a,(140,268,1.14)),(b,(124,252,1.42))]));LB(v,t,a+.03,b-.03,'IT BEGAN WITH','A STONE',None,AMB)
        elif t<h:
            q=t-b;im=SAND.copy();wv=((X.astype(int)//3+Y.astype(int)//3)%2==0);cl_=(Y>250);g=ramp(np.clip(.55+.10*np.sin(X*.05+Y*.02)+.04*n2+.05*n6-.0006*(Y-250)-.06*wv,0,.99),hx('0c2244 143462 1e4a82 2c64a2 4080be 5c9cd2 82b8e2'),.8);im[cl_]=g[cl_];im[(Y>246)&(Y<251)]=(10,20,44)
            z=abs(math.cos(min(q,.62)/.62*math.pi*1.5))*(1-min(1,q/.62))*150;y=262-z;x=96;f=PRP['st0_46'];A,m=f[int(min(q,.7)*20)%16];k=((X-x-4)/46)**2+((Y-304)/10)**2<1;im[k]=(im[k]*.5).astype(np.uint8);put(im,A,m,x,y)
            qp=float(1-(1-cl((q-.42)/.55))**3);x=lp(360,204,qp);A,m=SCI['pea'][110];k=((X-x-4)/44)**2+((Y-304)/10)**2<1;im[k]=(im[k]*.5).astype(np.uint8);put(im,A,m,x,262,.86,-(x-204)*1.2)
            v,p=view(im,*kk(keys(t,[(b,(136,250,1.13)),(b+.5,(150,252,1.13)),(h,(150,256,1.20))]),shake(q-.21,4)))
            if q>1.0:
                for yy in(217,307):
                    x0,y0=p(40,yy);x1,_=p(262,yy);s=cl((q-1.)/.2)
                    for xx in range(x0,int(lp(x0,x1,s)),9):v[y0-1:y0+2,xx-1:xx+6]=INK;v[y0,xx:xx+5]=(255,240,180)
            LB(v,t,b+.05,h-.04,'THE SIZE','OF A PEA',None,(100,190,60))
        else:im=DIN['cu'][int(t*3)%2];v,p=view(im,*keys(t,[(h,(136,262,1.5)),(c['two'],(138,262,1.72))]));LB(v,t,h+.02,c['two']-.03,'HOW?','',None,RED)
    elif t<c['strong']:
        a,b,j,s=c['two'],c['bile'],c['juice'],c['share']
        if t<b:
            im=organs(t,'far',.0,cb=cl((t-a)/.35),pd=cl((t-a-.15)/.35));v,p=view(im,*keys(t,[(a,(150,250,1.14)),(b,(140,284,1.62))]));x,y=p(*ORG['far']['p']['cb'][-1]);ring(v,x,y,20,t,a+.45);LB(v,t,a+.03,b-.04,'TWO PIPES','MEET HERE',None,AMB)
        elif t<j:
            im=organs(t,'far',.75*float(ss(t,b,b+.3)),juice=0,pd=.35);v,p=view(im,*keys(t,[(b,(98,300,1.72)),(j-.5,(118,276,1.72)),(j,(122,284,1.80))]));LB(v,t,b+.03,j-.04,'ONE BRINGS BILE','FROM GALLBLADDER',None,LIM)
        elif t<s:im=organs(t,'near',bile=0,cb=.4);v,p=view(im,*keys(t,[(j,(214,210,1.66)),(s,(116,264,1.52))]));LB(v,t,j+.03,s-.04,'ONE BRINGS JUICE','FROM PANCREAS',None,CYA)
        else:
            k=keys(t,[(s,(236,330,1.13)),(c['door'],(190,392,1.4)),(c['strong'],(150,440,1.75))]);im,x0,y0=cut(t,k[0],k[1],0,0,bile=t*.35);capsules(im,t,x0,y0,.16,9,wake=9)
            for i in range(14):   # bile and juice pour through
                u=(t*1.1+i/14)%1;x=118-62*u+5*math.sin(i*2.1)-x0;y=470+120*u*u+8*math.cos(i*3)-y0
                if 2<x<W-4 and 2<y<H-4:cv2.circle(im,(int(x),int(y)),4,(8,50,40),-1);cv2.circle(im,(int(x),int(y)),3,(150,214,60) if i%2 else (90,226,220),-1)
            v,p=view(im,k[0]-x0,k[1]-y0,k[2]);x,y=p(DOOR[0]+4-x0,DOOR[1]-4-y0)
            if t>c['door']:ring(v,x,y,26,t,c['door'])
            LB(v,t,s+.03,c['door']-.04,'THEY SHARE','',None,AMB);LB(v,t,c['door'],c['strong']-.04,'ONE SMALL DOOR','INTO THE GUT',None,AMB,40)
    elif t<c['ship']:
        a,b=c['strong'],c['apart'];im=GUTB.copy();n=int(t*8);A=SNIP
        g=max(0,t-c['apart']-.25);g1=float(ss(t,b+.28,b+.62));g2=float(ss(t,b+.80,b+1.12));by=4*math.sin(t*2.4)
        half(im,STK[2],96,250+by,1.25,24*g1,8);half(im,FATC,212,300-by,.86,24*g2,-8,2)
        if g1>0:chips(im,96,250,t,12,1,((150,80,40),(90,44,24),(224,160,110)),46)
        if g2>0:chips(im,212,300,t,12,2,((255,230,150),(230,180,90),(255,250,220)),46)
        x,y=keys(t,[(a,(150,150)),(b,(112,158)),(b+.55,(104,196)),(b+.80,(206,226)),(c['ship'],(208,250))]);w=.5-.5*math.cos(t*16);st=('a0','a1','a2','a3')[int(round(w*3))];rot=180+lp(0,14,float(ss(t,b-.2,b+.2)))
        s_=SCI['b'][st];
        if t<b-.02:rot=10*math.sin(t*5);y=196+4*math.sin(t*6)
        shadow(im,s_[1],x,y,1.05,rot,12);put(im,s_[0],s_[1],x,y,1.05,rot);v,p=view(im,*keys(t,[(a,(150,205,1.34)),(b,(140,216,1.14)),(c['ship'],(156,240,1.24))]));LB(v,t,a+.03,b-.04,'THAT JUICE','IS STRONG',None,RED);LB(v,t,b,c['ship']-.04,'IT TAKES APART','MEAT AND FAT',None,RED)
    elif t<c['then']:
        a,b=c['ship'],c['wake']
        if t<b:
            im=DUCT.copy();s=(t-a)*46
            for i,(x,y,r) in enumerate(((60,150,-16),(176,214,12),(70,318,-8),(276,336,18),(292,130,-10),(-30,236,8))):big(im,x+s+3*math.sin(t*2+i),y+5*math.sin(t*2.2+i*1.7),'sleep',.72,r+4*math.sin(t*1.8+i))
            v,p=view(im,*keys(t,[(a,(166,236,1.13)),(b,(178,232,1.30))]))
            for i,(x,y) in enumerate(((60,110),(180,166),(76,270))):zz(v,*p(x+s+30,y),t+i*.4)
            LB(v,t,a+.03,b-.04,'SO IT SHIPS','ASLEEP',None,CYA)
        else:
            k=keys(t,[(b,(216,346,1.40)),(c['then']-.7,(134,452,1.40)),(c['then'],(112,474,1.45))]);im,x0,y0=cut(t,k[0],k[1],0,0,bile=t*.3);capsules(im,t,x0,y0,.24,10,b=2.1);v,p=view(im,k[0]-x0,k[1]-y0,k[2]);LB(v,t,b+.03,c['then']-.04,'IT SHOULD WAKE','PAST THE DOOR',None,CYA,40)
    elif t<c['early']:
        a,e=c['then'],c['press'];d=float(ss(t,JAM+.2,c['early']-.3));hd=float(ss(t,a+.1,a+.3));q=cl((t-a-.02)/(JAM-a-.02));u=lp(.12,2.,q**1.25);p=stone_at(u)
        if t<e:
            p=p+np.array([8*math.sin(q*17),0])*(1-q);k=keys(t,[(a,(236,170,1.36)),(JAM-.1,(178,398,1.62)),(e,(176,400,1.74))]);k=(lp(k[0],p[0]+20,.4),max(k[1],p[1]*.98),k[2])
        else:k=keys(t,[(e,(180,392,1.62)),(e+.5,(214,360,1.5)),(c['early'],(312,276,1.34))])
        im,x0,y0=cut(t,k[0],k[1],d,0,bile=min(t,JAM)*.3);capsules(im,t,x0,y0,.12,8,b=1.3,wake=9) if t<JAM else capsules(im,t,x0,y0,0,10,jam=1.12-.10*float(ss(t,JAM,JAM+1.2)),wake=9,shake_=1.6*d)
        j=1.3*math.sin(t*48)*(t>JAM);stone(im,p[0]-x0+j,p[1]-y0,q*26);v,p_=view(im,*kk((k[0]-x0,k[1]-y0,k[2]),shake(t-JAM,8)))
        if JAM<t<JAM+.3:
            x,y=p_(p[0]-x0,p[1]-y0);q=(t-JAM)/.3
            for z in np.arange(0,6.28,.785):cv2.line(v,(int(x+math.cos(z)*(34+20*q)),int(y+math.sin(z)*(34+20*q))),(int(x+math.cos(z)*(40+56*q)),int(y+math.sin(z)*(40+56*q))),(255,244,170),3)
        if t>e:
            for i in range(5):    # chevrons run back up the pipe
                u=1-((t*.9+i/5)%1);P,dd=track(u);x,y=p_(P[0]-x0,P[1]-y0);n=np.array([-dd[1],dd[0]]);tip=np.array([x,y])-dd*8;z=[tip+dd*13+n*10,tip,tip+dd*13-n*10];z=[np.array(z).astype(np.int32)];cv2.polylines(v,z,False,INK,7);cv2.polylines(v,z,False,(255,236,120),3)
            if int(t*6)%2:edge(v,(150,20,40))
        LB(v,t,a+.03,JAM-.14,'A GALLSTONE','ROLLS DOWN',None,AMB);LB(v,t,JAM-.06,e-.03,'IT JAMS','THE EXIT',None,RED);LB(v,t,e,c['early']-.04,'PRESSURE CLIMBS','BACK UP THE PIPE',None,RED)
    elif t<c['know']:
        a,b=c['early'],c['inside'];hd=1.
        if t<b:
            im=DUCT.copy();B=[(74,150,-14,.42),(196,206,10,.62),(84,314,-6,.82),(236,338,16,1.0),(276,110,-12,.9)]
            for i,(x,y,r,q0) in enumerate(B):
                q=t-a-q0;j=2.2*math.sin(t*46+i);st='sleep' if q<-.16 else 'half' if q<0 else ('a1','a2','a3','a2')[int(t*9+i)%4];big(im,x+j,y+1.5*math.cos(t*39+i),st,.72+.05*(q>0),r+(6*math.sin(t*9+i) if q>0 else 0),0 if q>0 else 1)
                if q>0:shards(im,x,y,q/.4,54,11,i)
            v,p=view(im,*keys(t,[(a,(150,226,1.16)),(b,(156,226,1.34))]));LB(v,t,a+.03,b-.03,'THE JUICE','WAKES UP EARLY',None,RED)
        else:
            q=t-b;k=keys(t,[(b,(300,286,1.55)),(c['know'],(300,300,1.22))]);im,x0,y0=cut(t,k[0],k[1],1.,.55*float(ss(t,b+.1,c['know']+.2)));p=stone_at(2.);stone(im,p[0]-x0,p[1]-y0,0);gang(im,t,x0,y0,q*9);v,p=view(im,k[0]-x0,k[1]-y0,k[2]);LB(v,t,b+.03,c['know']-.04,'INSIDE','THE GLAND',None,RED)
        if int(t*6)%2:edge(v,(170,20,40))
    elif t<c['pain']:
        a,h=c['know'],c['him'];im=NIGHT.copy();k=X>150;im[k]=ramp(np.clip(.36+.06*n20+.02*n2,0,.99),hx('2a0410 480a18 6c1422 92222e b63a3c'),.9).astype(np.uint8)[k];im[(X>148)&(X<152)]=INK
        A=FOOD['steak'];shadow(im,A['m'],80,330,.50,0,9);put(im,A['im'],A['m'],80,330,.50);q=float(ss(t,h-.05,h+.15));o=ORG['near'];im2=im;M_=o['hot']['m'];ys,xs=np.nonzero(M_);D=o['hot'] if (t>h or int(t*3)%2) else o['org'];put(im,D['im'],D['m'],204,342+2*math.sin(t*7)*(t>h),.52*(1+.05*q*math.sin(t*20)))
        w=t-a;L=math.sin(w*5.2+.3)>0;st='l' if L else 'r'
        if t>h-.05:st=('a1','a2','a3','a2')[int(t*10)%4]
        x,y=(150,226) if t<h-.05 else (lp(150,204,q),lp(226,250,q));rot=5*math.sin(t*5) if t<h-.05 else lp(0,180,q);s_=SCI['b'][st];shadow(im,s_[1],x,y,1.05,rot,11);put(im,s_[0],s_[1],x,y,1.05,rot);v,p=view(im,*keys(t,[(a,(150,262,1.12)),(h,(150,262,1.18)),(c['pain'],(166,276,1.30))]))
        for s,xx,on in(('DINNER',80,t>a+.9),('HIM',214,t>h-.02)):
            if on:x,y=p(xx,412);w_=52 if s=='HIM' else 92;v[y-17:y+17,x-w_//2-2:x+w_//2+2]=INK;v[y-15:y+15,x-w_//2:x+w_//2]=CREAM[y-15:y+15,x-w_//2:x+w_//2];txt(v,(x+1,y),s,VT(32),(22,18,30),'mm')
        LB(v,t,a+.03,c['pain']-.04,"IT CAN'T TELL",'THE DIFFERENCE',None,RED,34)
    elif t<c['some']:
        a=c['pain'];im=TEALB.copy();im=(im*np.array([.50,.42,.62])).astype(np.uint8);k=XRY['bm'];s=np.roll(np.roll(k,10,0),8,1)&~k;im[s]=(im[s]*.5).astype(np.uint8);im[k]=(XRY['body'][k]*.86).astype(np.uint8);e=(cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0)&~k;im[e]=(140,220,255);m=XRY['om'];g=(cv2.dilate(m.astype(np.uint8),np.ones((7,7)))>0)&~m&(BB<.5);im[g]=(255,150,90);im[m]=XRY['org'][m]
        P=np.array(XRY['line']);q=float(ss(t,a+.25,a+1.05));p0,p1=P[0]*1.12-P[1]*.12,P[-1]*1.25-P[-2]*.25;dd=(p1-p0);L=np.hypot(*dd);dd/=L;n=np.array([-dd[1],dd[0]]);N=int(L*q)
        v,p=view(im,*kk(keys(t,[(a,(150,250,1.14)),(a+.5,(142,300,1.28)),(c['some'],(134,302,1.42))]),(1.2*math.sin(t*43),0)));z=[]
        for i in range(0,N,2):o=7*math.sin(i*.5-t*30);z.append(p(*(p0+dd*i+n*o)))
        if len(z)>2:
            z=[np.array(z,np.int32)]
            for w,cc in((13,(80,6,20)),(8,(240,60,50)),(3,(255,230,150))):cv2.polylines(v,z,False,cc,w)
            tip=np.array(p(*(p0+dd*(N+6))));pn=[tip+dd*16,tip-dd*8+n*13,tip-dd*8-n*13];cv2.fillPoly(v,[np.array(pn,np.int32)],(255,230,150));cv2.polylines(v,[np.array(pn,np.int32)],True,(80,6,20),3)
        if q>=1:
            for i in range(3):kq=((t-a)*1.6+i/3)%1;x,y=p(*p1);cv2.circle(v,(x,y),int(12+50*kq),(255,90,70),max(1,int(4*(1-kq))))
        LB(v,t,a+.03,c['some']-.04,'THE PAIN BORES','TO HIS BACK',None,RED,36)
    elif t<c['every']:
        a,b,e=c['some'],c['stops'],c['but']
        if t<e:
            im=(WAR['fr'][int(t*2)%2]*np.array([.62,.60,.74])).astype(np.uint8);g=PRP['glass'];y=lp(560,372,float(1-(1-cl((t-a+.05)/.35))**3));shadow(im,g['m'],128,y,1.35,0,12);put(im,g['im'],g['m'],128,y,1.35);k=(X>95)&(X<101)&(np.abs(Y-y+10)<44)&(BB<.7);im[k]=(255,240,200);v,p=view(im,*keys(t,[(a,(160,268,1.14)),(e,(150,276,1.24))]));bx=card(v,t-b+.25,'HE DRANK','TOO MUCH',96);LB(v,t,a+.03,b-.28,'SOMEBODY HEARS','THAT HE DRINKS',None,AMB,40)
        else:
            i=int(round(6*float(ss(t,e+.30,e+.95))+ (0)));w=t-e-.95;B=PRP['bal'][min(6,i)] if w<0 else PRP['bal'][6-int(round(1.2*math.exp(-w*3)*abs(math.sin(w*9))))];im=SAND.copy();k=Y>372;im[k]=ramp(np.clip(.42+.08*np.sin(Y*.35+2*n20)+.03*n2,0,.99),hx('200a08 381410 562018 743020 92482e ae6440'),.8).astype(np.uint8)[k];shadow(im,B['m'],150,272,.80,0,11);put(im,B['im'],B['m'],150,272,.80);v,p=view(im,*kk(keys(t,[(e,(156,262,1.16)),(e+.6,(150,262,1.11)),(c['every'],(146,266,1.16))]),shake(t-e-.92,5)))
            if t<e+.42:bx=card(v,1.,'HE DRANK','TOO MUCH',96);cross(v,t-e-.02,*bx)
            LB(v,t,max(c['most'],e+.45),c['every']-.04,'GALLSTONES:','MOST COMMON CAUSE',None,AMB,50)
    elif t<c['give']:
        a,u,e=c['every'],c['us'],c['even']
        if t<u+.12:
            v=np.zeros((VH,VW,3),np.uint8);v[:]=INK;fs=[('P',(16,70,96)),('W',(118,44,60)),('H',(24,96,84))]
            for i,(w,cc) in enumerate(fs):
                im=(TEALB*np.array([1,1,1.])).astype(np.uint8) if i==0 else (SAND.copy() if i==1 else NIGHT.copy())
                if w=='W':A,m=wife(.95*blink(t,3.1,.4),.6),WF['m'];put(im,A,m,144,316,.66)
                else:M_=MP_['bust',w];A=M_.draw(open=(blink(t,2.7,i),)*2,smile=.4);put(im,A,M_.m,150,316,.70)
                y=int(lp(520,0,float(ss(t,a-.08+.07*i,a+.16+.07*i))));x0=2+i*90;s=im[40:40+VH,105:105+87];v[min(VH,y):,x0:x0+87]=s[:VH-min(VH,y)]
                sy_=int(110+((t-a)*330+i*60)%250);v[sy_:sy_+3,x0:x0+87]=(150,255,240)
                tick(v,x0+42,84,t-a-.30-.12*i,1.3)
        else:
            if t<e:im=monitor(t,cl((t-u-.05)/.25));v,p=view(im,*keys(t,[(u,(150,232,1.11)),(e,(154,246,1.26))]));[ring(v,*p(x,y),int(18*1.15),t,u+.4,(255,206,80)) for x,y,r in USS]
            else:
                im=TEALB.copy();M_=MP_['bust','H'];A=M_.draw(open=(blink(t,2.3,1.),)*2,worry=.2);bust(im,M_,A,134,300,.86);g=PRP['glass'];put(im,g['im'],g['m'],236,342,.78);v,p=view(im,*keys(t,[(e,(150,246,1.13)),(c['give'],(152,250,1.22))]));sy_=int(60+((t-e)*420)%330);v[sy_:sy_+3]=np.clip(v[sy_:sy_+3].astype(int)+90,0,255);tick(v,214,96,t-e-.45,2.)
        if t<e:LB(v,t,a+.03,e-.04,'EVERYONE GETS','AN ULTRASOUND',None,CYA)
        else:LB(v,t,e+.03,c['give']-.04,'EVEN THE','HEAVY DRINKER',None,CYA)
    elif t<c['passs']:
        a,b=c['give'],c['relief']
        if t<b:
            im=(WAR['fr'][1]*np.array([.7,.7,.8])).astype(np.uint8);d=PRP['bag'];q=float(1-(1-cl((t-a+.06)/.3))**3);y=lp(-160,214,q);sw=3*math.sin(t*4)*math.exp(-(t-a)*1.5);y-=24;shadow(im,d['m'],196,y,1.,sw,14);put(im,d['im'],d['m'],196,y,1.,sw);k=(np.abs(X-196)<50)&(np.abs(Y-y+16)<80)&(Y>y-60+10*(t-a)+2*np.sin(X*.1+t*5))&(BB<.45);im[k]=np.clip(im[k]*.7+np.array([20,120,170])*.45,0,255).astype(np.uint8)
            yy=y+156
            for i in range(3):u=((t*1.9+i/3)%1);z=int(yy+u*u*120);cv2.circle(im,(196,z),6,(10,50,80),-1);cv2.circle(im,(196,z),5,(170,240,250),-1);im[z-2,194:196]=255
            v,p=view(im,*keys(t,[(a,(150,240,1.12)),(b,(164,246,1.22))]));LB(v,t,a+.03,b-.04,'GIVE FLUIDS','',None,CYA)
        else:
            im=WAR['fr'][1 if t<b+.55 else 2].copy();v,p=view(im,*keys(t,[(b,(104,262,1.42)),(c['passs'],(92,254,1.66))]));o=np.zeros((H,W,3),np.uint8);x=lp(320,96,float(1-(1-cl((t-b+.02)/.28))**3));cv=np.zeros((H,W,3),np.uint8);cv[:VH,:VW]=v;syringe(cv,x,330,cl((t-b-.28)/.45));v=cv[:VH,:VW].copy();LB(v,t,b+.03,c['passs']-.04,'AND PAIN RELIEF','',None,VIO,372)
    elif t<c['mild']:
        a,o=c['passs'],c['own'];hd=1.;q=cl((t-o-.05)/.75);u=2.+.9*q**1.3;d=1-float(ss(t,o+.3,o+.8));k=keys(t,[(a,(186,384,1.44)),(o,(160,424,1.72)),(o+.5,(120,470,1.6)),(c['mild'],(122,466,1.45))]);im,x0,y0=cut(t,k[0],k[1],d,.55*(1-float(ss(t,o+.2,c['mild']))),bile=max(0,t-o-.35)*.5);p=stone_at(u);j=1.4*math.sin(t*48)*(q<=0)
        if q<=.4:capsules(im,t,x0,y0,0,8,jam=1.02,wake=9,shake_=.8)
        else:capsules(im,t,x0,y0,.3,9,wake=1.35,b=2.)
        stone(im,p[0]-x0+j,p[1]-y0,q*18);v,p_=view(im,*kk((k[0]-x0,k[1]-y0,k[2]),shake(t-o-.28,5)))
        LB(v,t,a+.03,c['mild']-.04,'MOST STONES','PASS ON THEIR OWN',None,GRN)
    elif t<c['take']:
        a=c['mild'];im=WAR['fr'][2];v,p=view(im,*keys(t,[(a,(116,262,1.20)),(c['take'],(100,254,1.52))]));tick(v,206,96,t-a-.55,1.8);LB(v,t,a+.03,c['take']-.04,'IF THE ATTACK','WAS MILD',None,GRN)
    elif t<c['home']:
        a=c['take'];o=ORG['far'];im=organs(t,'far',0,gb=False,bile=0,cb=1.);g=o['gb'];u=float(ss(t,a+.38,c['home']-.02));P=o['p'];nk=P['cy'][1];A=cv2.getRotationMatrix2D((60,300),12*u,1+.25*u);A[0,2]+=-40*u*u;A[1,2]+=-250*u**1.5
        ga=cv2.warpAffine(g['im'],A,(W,H),flags=0);gm=cv2.warpAffine(g['m'].astype(np.uint8),A,(W,H),flags=0)>0;s=np.roll(np.roll(gm,int(6+12*u),0),int(5+8*u),1)&~gm&(BB<.8);im[s]=(im[s]*.5).astype(np.uint8);im[gm]=ga[gm];tf=lambda x,y:(A[0,0]*x+A[0,1]*y+A[0,2],A[1,0]*x+A[1,1]*y+A[1,2])
        ax=P['ax']
        for i,(e_,ox) in enumerate(((.8,-5),(.9,7),(1.5,-3),(1.7,8),(2.4,1))):f=PRP[('st2_10','st3_11')[i%2]][i*3%12];z=_al(ax)(e_/5);x,y=tf(z[0]+ox,z[1]);mm=f[1]&(np.tile(B8+.5,(6,6))[:f[1].shape[0],:f[1].shape[1]]<.80);put(im,f[0],mm,x,y,.75)
        x,y=tf(*ax[-1]);h=float(ss(t,a-.05,a+.18));gr=QP['gshut' if t>a+.2 else 'gopen'];tx,ty=QP['gtip'];G=cv2.getRotationMatrix2D((tx,ty),24,1.);G[0,2]+=x-60*(1-h)-tx;G[1,2]+=y-130*(1-h)-ty;qa=cv2.warpAffine(gr['im'],G,(W,H),flags=0);qm=cv2.warpAffine(gr['m'].astype(np.uint8),G,(W,H),flags=0)>0;im[qm]=qa[qm]
        for i,(cx,cy,aa) in enumerate(((P['cy'][2][0],P['cy'][2][1],1.4),(P['cy'][3][0],P['cy'][3][1],1.7))):
            if t>a+.26+.08*i:cv2.line(im,(int(cx),int(cy-7)),(int(cx),int(cy+7)),INK,5);cv2.line(im,(int(cx),int(cy-6)),(int(cx),int(cy+6)),(214,226,240),2)
        v,p=view(im,*keys(t,[(a,(96,266,1.75)),(a+.35,(98,262,1.62)),(c['home'],(120,236,1.24))]));LB(v,t,a+.03,c['home']-.04,'TAKE THE','GALLBLADDER OUT',None,GRN)
    elif t<c['nxt']:
        a=c['home'];n=(t-a)/(c['nxt']-a);im=HAL['fr'][min(7,int(n*8))].copy();x,y=HAL['sign'];txt(im,(int(x)-4,int(y)),'HOME',VT(48),(255,250,230),'mm');v,p=view(im,*keys(t,[(a,(150,240,1.11)),(c['nxt'],(176,226,1.20))]));LB(v,t,a+.02,c['nxt']-.04,'BEFORE HE','GOES HOME',None,GRN)
    elif t<LOOP:
        a=c['nxt'];o=ORG['far'];im=organs(t,'far',.75,bile=0,juice=0,pd=.4);P=o['p'];f=_al(P['ax']);g=_al(P['cy']+P['cb'][4:5])
        for i,(e_,ox) in enumerate(((.06,-7),(.08,7),(.24,-9),(.26,8),(.42,0))):z=f(e_);q=PRP[('st2_10','st3_11')[i%2]][i*3%12];put(im,q[0],q[1],z[0]+ox+math.sin(t*3+i)*.7,z[1],.9)
        q=cl((t-a-.08)/(LOOP-a-.1));z=np.array(f(lp(.50,1.,min(1,q/.5)))) if q<.5 else np.array(g((q-.5)/.5));s_=PRP['st1_12'][int(q*22)%12];cv2.circle(im,(int(z[0]),int(z[1])),int(13-4*float(ss(q,.42,.62))),(255,236,140),1);put(im,s_[0],s_[1],z[0],z[1],.95-.38*float(ss(q,.42,.62)));v,p=view(im,*keys(t,[(a,(84,302,1.9)),(a+.6,(96,276,2.1)),(LOOP,(116,262,2.3))]))
        LB(v,t,a+.03,LOOP-.02,'OR THE NEXT PEA','IS ON ITS WAY',None,AMB)
    else:
        q=(t-LOOP)/(DUR-LOOP);im,x0,y0=cut(t,226,250,0,0,bile=0);u=lp(.02,.62,q**1.2);u0=.10/.60;p0=stone_at(lp(.30,2.,u0**1.15))+np.array([9*math.sin(u0*13)*(1-u0),0]);p=stone_at(lp(-.02,.0,q))*(1-q)+p0*q;capsules(im,0.,x0,y0,0,5,jam=.9);stone(im,p[0]-x0,p[1]-y0,17-10*(1-q));v,p=view(im,226-x0,250-y0,1.30)
    if hd:hud(v,pres(t),hd,t)
    return cuts(v,t,c,['began','pea','how','two','bile','juice','share','strong','ship','wake','then','early','inside','know','pain','some','but','every',c['us']+.12,'even','give','relief','passs','mild','take','home','nxt',LOOP])
MP_={k:Man(*k) for k in(('bust','P'),('bust','H'))}
bust=lambda im,M_,a,x,y,sc:(shadow(im,M_.m,x,y,sc,0,8,.6),put(im,a,M_.m,x,y,sc))
def blink(t,p=2.7,o=1.):b=max(0,1-abs(((t+o)%p)-.10)/.10);return 1-b
if __name__=='__main__':main('sharedexit',frame,DUR,sys.argv)
