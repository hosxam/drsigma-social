"""Blood on the paper: the pile at the exit, and the bump round the bend."""
import sys;sys.path.insert(0,'/home/claude/px/vid/hiddenbump')
from scen import *
C,DUR=cues('hiddenbump',dict(he=('and he already',0,-.05),piles=('piles',0,-.06),half=('what if',0,-.05),start=('start at',0,-.08),there=('yes there',0,-.05),swol=('a swollen',0,-.05),bleeds=('it bleeds a',0,-.05),strain=('strains',0,-.10),most=('most people',0,-.08),keep=('keep going',0,-.08),bend=('round the bend',0,-.05),years=('years ago',0,-.08),bump=('bump grew',0,-.10),polyp=('a polyp',0,-.05),bigger=('it grew bigger',0,-.05),cells=('and one day',0,-.08),stopped=('stopped following',0,-.05),stool=('now stools',0,-.08),andit=('and it bleeds',0,-.05),bl2=('bleeds',1,0),two=('two different',0,-.08),leave=('and they leave',0,-.08),so=('so the paper',0,-.08),but=('but hes',0,-.08),age=('59',0,-.05),his=('his stools',0,-.08),thin=('thin',0,-.05),feel=('and he keeps',0,-.08),expl=('piles dont',0,-.08),tube=('another tube',0,-.08),no=('no',0,-.04),exam=('examine him',0,-.08),send=('then send',0,-.08),allw=('all the way',0,-.08),startof=('to the start',0,-.05),sample=('and take',0,-.08),clean=('if its clean',0,-.08),fine=('fine',0,-.05),now=('now you',0,-.08),they=('they really',0,-.08),just=('they were just',0,-.06)),tail=1.05)
c=C;FALL=c['just']+1.42
def seq(n,k):f=T_[n];return f[int(round(cl(k)*(len(f)-1)))].copy()
def hang(q):
    """length of the paper q seconds after it is let go"""
    return 256*min(1,(q/.26)**2) if q<.26 else 256+14*math.exp(-(q-.26)*9)*math.sin((q-.26)*34)
PV=pars_v=None
def bigcard(v,q,s,y,tear=-1.,s2='?'):
    """one word on a cream card; the right half tears away and shows a red question"""
    if q<0:return
    w,h=206,70;x=(VW-w)//2;hh=max(3,int(h*ss(q,0,.12)));y0=y+(h-hh)//2
    def body(a0,a1):
        b=np.zeros((h,w,3),np.uint8);b[:]=CREAM[:h,:w];b[:2]=b[-2:]=(18,16,24);b[:,:2]=b[:,-2:]=(18,16,24);txt(b,(w//2,h//2+1),s,VT(48),(22,18,30),'mm');return b
    if hh<h:v[y0-2:y0+hh+2,x-2:x+w+2]=(18,16,24);v[y0:y0+hh,x:x+w]=CREAM[y0:y0+hh,x:x+w];return
    v[y+5:y+h+5,x+5:x+w+5]=(v[y+5:y+h+5,x+5:x+w+5]*.4).astype(np.uint8);b=body(0,w);zz=w//2+(5*np.sign(np.sin(np.arange(h)*.62))*(.5+.5*np.sin(np.arange(h)*.31+1))).astype(int);xx=np.arange(w)[None];R=xx>=zz[:,None]
    if tear<=0:v[y:y+h,x:x+w]=b;return
    r=np.zeros((h,w,3),np.uint8);r[:]=np.where((BM[:h,:w]>.5)[...,None],np.array([188,30,48]),np.array([170,22,42]));r[:2]=r[-2:]=r[:,-2:]=(18,16,24);txt(r,(int(w*.75),h//2+1),s2,VT(48),(255,240,226),'mm');v[y:y+h,x:x+w]=np.where(R[...,None],r,b);e=np.abs(xx-zz[:,None])<1;v[y:y+h,x:x+w][e]=(18,16,24)
    q=tear;cx=x+w*.75+70*q;cy=y+h/2+40*q+620*q*q;ang=-95*q;A=cv2.getRotationMatrix2D((w*.75,h/2),ang,1);A[0,2]+=cx-w*.75;A[1,2]+=cy-h/2
    if cy<VH+60:mm=cv2.warpAffine(R.astype(np.uint8),A,(VW,VH),flags=0)>0;aa=cv2.warpAffine(b,A,(VW,VH),flags=0);v[cv2.dilate(mm.astype(np.uint8),np.ones((3,3)))>0]=(18,16,24);v[mm]=aa[mm]
def cal(v,t,t0,yr,q,x=196,y=24):
    """a small wall calendar; q 0..1 page being flipped"""
    w,h=62,58;yy=int(lp(-70,y,ss(t,t0,t0+.14)));
    if yy<0:return
    v[yy+3:yy+h+3,x+3:x+w+3]=(6,6,10);v[yy-1:yy+h+1,x-1:x+w+1]=(18,16,24);v[yy:yy+h,x:x+w]=CREAM[yy:yy+h,x:x+w];v[yy:yy+15,x:x+w]=(190,34,52);txt(v,(x+w//2,yy+8),'YEARS',SK,(255,236,230),'mm')
    for i in range(5):
        for j in range(6):
            if (i*6+j)!=0 and i*6+j<28:v[yy+20+i*7:yy+24+i*7,x+6+j*9:x+11+j*9]=(190,34,52) if (i*6+j)==(yr*11)%27+1 else (120,112,116)
    if q<1:
        hh=int((h-15)*(1-q));v[yy+15:yy+15+hh,x:x+w]=(226,218,198);v[yy+15+hh:yy+17+hh,x:x+w]=(120,108,100)
def clues(v,t,rows,y=36,h=0):
    x,w=30,212;n=sum(t>=a for a,_ in rows)
    if not n:return
    h=16+34*len(rows);v[y+4:y+h+4,x+4:x+w+4]=(6,6,10);v[y-2:y+h+2,x-2:x+w+2]=(150,166,180);v[y:y+h,x:x+w]=(12,26,38)
    for i,(a,s) in enumerate(rows):
        if t<a:continue
        yy=y+8+i*34;f=t-a<.14;v[yy+9:yy+25,x+10:x+15]=(224,60,70) if i else (190,110,200);txt(v,(x+26,yy+17),s,VT(32),(255,255,255) if f else (226,236,240),'lm')
def pileblood(im,t,t0,src,vy=90.,n=3,gap=.55):
    """slow drops from a point on the tunnel picture, with a wet track"""
    if t<t0:return
    x,y=src;L=min(150,(t-t0)*vy);P=[(x+3*math.sin(k*.09)+k*.10,y+k) for k in np.arange(0,L+1,5)]
    if len(P)>1:p=np.array(P).round().astype(np.int32);cv2.polylines(im,[p],False,(84,6,18),7);cv2.polylines(im,[p],False,(178,22,36),4);cv2.polylines(im,[p-[1,0]],False,(255,120,110),1)
    for i in range(n):
        u=(t-t0)/gap-i*.9
        if u>0:u=(u%(n*.9))/(n*.9);k=u*150;
        else:continue
        if k<=L:drop(im,x+3*math.sin(k*.09)+k*.10,y+k,5.5)
def pencil(v,x,y0,y1):
    """standing pencil on screen, point down"""
    y0,y1=int(y0),int(y1)
    if y1<4:return
    for j,cc in enumerate(((150,86,10),(236,170,34),(255,214,92),(242,180,40),(196,124,20),(150,86,10))):a=max(0,y0);v[a:max(a,y1-26),x-9+j*3:x-6+j*3]=cc
    v[max(0,y0):max(0,y1-26),x-10]=v[max(0,y0):max(0,y1-26),x+9]=(18,12,20)
    for k in range(26):
        yy=y1-26+k;w=int(9*(1-k/26))
        if 0<=yy<VH:v[yy,x-w-1:x+w+1]=(18,12,20);v[yy,x-w:x+w]=(238,204,156) if k<17 else (40,38,48)
CLIN=ramp(np.clip(.36+.08*noise(H,W,24,8)+.30*np.exp(-((X-150)**2+(Y-210)**2)/16000),0,.99),hx('06121e 0c2334 163a50 245a70 3a8292 62aab0'),.9).astype(np.uint8)
MANC=(lambda a:np.clip(a*np.array([.42,.50,.62]),0,255).astype(np.uint8))(manim(1.,'bust',bg=CLIN))
PX,PY=66,345                      # where the pile sits on the entrance picture
def frame(t):
    t=float(t);v=None
    if t<c['he'] or t>=FALL:                               # paper drops from the roll, one red mark
        q=t if t<c['he'] else t-FALL;im=WALL.copy();f=ss(q,.80,1.14) if t<c['he'] else 0;hx_=lp(420,236,ss(q,.42,.76))
        im,mk=paper(im,q,max(6,hang(q)),1.,f)
        if t<c['he'] and q>.42:handon(im,hx_,92+hang(q)-150*f-16,.92,4)
        dx,dy=shake(q-.26,4);v,p=view(im,*[a+b for a,b in zip(keys(q,[(0,(150,250,1.12)),(.5,(150,262,1.16)),(1.2,(150,280,1.24))]),(dx,dy,0))])
        if t<c['he']:LB(v,t,-.35,c['he']-.04,'BLOOD','ON THE PAPER')
    elif t<c['start']:                                     # he already knows why
        a,pl,h=c['he'],c['piles'],c['half'];kn=ss(t,a+.2,a+.6)*(1-ss(t,h+.2,h+.6));dt=ss(t,h+.25,h+.7);im=manim(t,'bust',brow=(.15+.35*dt,.75*kn+.5*dt),smile=.7*kn,gaze=(-3*kn+0*dt,1.5*kn-2*dt),worry=.9*dt);dx,dy=shake(t-pl-.10,5);v,p=view(im,*[i+j for i,j in zip(keys(t,[(a,(150,190,1.34)),(pl,(150,196,1.40)),(h,(150,214,1.24)),(c['start'],(150,212,1.36))]),(dx,dy,0))]);LB(v,t,a+.03,pl-.04,'HE KNOWS WHY','',None,GOLD);bigcard(v,t-pl,'PILES',286,t-h-.62)
        LB(v,t,h,c['start']-.05,'WHAT IF THAT IS','ONLY HALF RIGHT?')
    elif t<c['most']:                                      # in at the exit
        a,th,b,s=c['start'],c['there'],c['bleeds'],c['strain'];e=c['there']+.15
        if t<e:im=seq('enter',ss(t,a-.1,e)*1.)
        else:k=.5-.5*math.cos((t-e)*2.4);st=ss(t,b+.1,s)*(1-ss(t,s+.35,s+.6));im=seq('swell',max(.35*k,st))
        pileblood(im,t,s-.05,(112,338),150,3,.4);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(e,(150,252,1.12)),(c['swol'],(112,300,1.36)),(b,(96,320,1.62)),(s,(102,340,1.55)),(c['most'],(106,356,1.45))]))
        LB(v,t,a+.03,th-.05,'START','AT THE EXIT',None,GRN);LB(v,t,th,c['swol']-.05,'THERE IT IS','',p(PX,PY),(150,70,170));LB(v,t,c['swol'],b-.05,'A PILE','SWOLLEN VEINS',p(PX,PY),(150,70,170));LB(v,t,b,c['most']-.04,'BLEEDS A LITTLE','WHEN HE STRAINS',None,RED,392);gauge(v,t,.055)
    elif t<c['keep']:                                      # most people stop here
        a=c['most'];im,tip=colmap(t,.055);q=t-a-.18;v,p=view(im,*keys(t,[(a,(147,440,2.2)),(a+.45,(150,305,1.12)),(c['keep'],(150,305,1.14))]))
        if q>0:
            y=p(0,454)[1];w=int(92*ss(q,0,.12));dx=int(shake(q-.1,5)[0]);x0=VW//2-3+dx
            v[y-8:y+9,x0-w-2:x0+w+2]=(14,8,14)
            for i in range(-w,w,1):v[y-6:y+7,x0+i]=np.where((((np.arange(-6,7)+i)//9)%2==0)[:,None],np.array([240,232,214]),np.array([214,36,52]))
        LB(v,t,a+.04,c['keep']-.03,'MOST PEOPLE','STOP HERE',None,RED,300);gauge(v,t,.055)
    elif t<c['cells']:                                     # round the bend; the bump grows
        a,b,y,bu,po,bi=c['keep'],c['bend'],c['years'],c['bump'],c['polyp'],c['bigger']
        if t<y+.05:u=lp(.22*ss(t,a,b),1,0) if t<b else lp(.22,1,ss(t,b,y+.05)*.5+.5*cl((t-b)/(y+.05-b)));im=seq('ride',u)
        else:g=(7/21)*ss(t,bu,bu+.75)+(6/21)*ss(t,bi+.05,bi+.6);im=seq('grow',g)
        v,p=view(im,*keys(t,[(a,(150,260,1.12)),(b,(150,256,1.14)),(y,(150,250,1.12)),(bu,(126,232,1.40)),(po,(112,222,1.62)),(bi,(112,222,1.70)),(c['cells'],(112,214,1.72))]));gauge(v,t,lp(.055,.28,ss(t,a+.1,y)))
        LB(v,t,a+.02,b-.04,'KEEP GOING','',None,GRN);LB(v,t,b,y-.04,'ROUND THE BEND','',None,GRN);LB(v,t,y,po-.05,'YEARS AGO','A BUMP GREW',None if t<bu+.5 else p(106,212),GOLD);LB(v,t,po,bi-.04,'A POLYP','',p(108,212),GOLD);LB(v,t,bi,c['cells']-.04,'IT GREW BIGGER','',None,GOLD)
        yr=1+sum(t>k for k in(bu+.35,po-.1,po+.3,bi,bi+.3,bi+.55));last=max([y]+[k for k in(bu+.35,po-.1,po+.3,bi,bi+.3,bi+.55) if t>k]);cal(v,t,y,yr,cl((t-last)/.12) if yr>1 else 1,199)
    elif t<c['stool']:                                     # cells stop following the rules
        a,s=c['cells'],c['stopped'];k=ss(t,a+.55,c['stool']-.05)*.85+.15*ss(t,s,s+.4);im=cellscene(t,min(1,k));v,p=view(im,*keys(t,[(a,(150,340,1.12)),(a+.5,(150,344,1.16)),(s,(152,336,1.42)),(c['stool'],(152,300,1.24))]));LB(v,t,a+.05,s-.05,'ONE DAY','SOME CELLS...',None,GOLD,40);LB(v,t,s,c['stool']-.05,'STOPPED OBEYING','THE RULES',None,RED,40)
    elif t<c['two']:                                       # stool scrapes past
        a,b=c['stool'],c['andit'];u=ss(t,a-.2,b+.3);im,y0=section(t,370);hi=lp(1130,900,u);lo=lp(790,500,u);stool(im,y0,lo,hi,t,None,0+(hi-900)*-1.)
        x,y=pt(TS-30,TSD*18);y-=y0
        for i in range(5):
            q=t-(a+.55+i*.22)
            if 0<q<.9:dx,dy=(i-2)*7,0;drop(im,x+dx+4*math.sin(i),y+20+210*q*q+20*q,4+i%2)
        for i in range(10):
            q=(t*2.3+i*.1)%1
            if a+.35<t<b+.2:r=np.random.default_rng(int(t*30)+i);im[int(y-10+r.integers(-30,34)),int(cl(x+r.integers(-14,34),2,W-3))]=(255,220,190)
        dx,dy=shake((t-a-.5)%.16,2) if a+.5<t<b else (0,0);v,p=view(im,*[i+j for i,j in zip(keys(t,[(a,(170,190,1.2)),(a+.7,(176,240,1.5)),(b,(176,250,1.6)),(c['two'],(166,290,1.5))]),(dx,dy,0))]);LB(v,t,a+.05,b-.05,'STOOL SCRAPES IT','',None,GOLD);LB(v,t,b,c['two']-.04,'AND IT BLEEDS','',None,RED);gauge(v,t,.28)
    elif t<c['leave']:                                     # one tunnel, two wounds
        a,b=c['two'],c['leave'];u=ss(t,a+.45,b-.35);yc=lp(380,800,u);im,y0=section(t,yc)
        def run(s0,off,s1,k):
            ss_=[lp(s0,s1,q) for q in np.linspace(0,k,max(2,int(30*k)+2))];R=[pt(s,off+3*math.sin(s*.05)) for s in ss_];return [(x,y-y0) for x,y in R]
        k1=ss(t,a+.1,b+.05)*.98;P=run(TS-32,TSD*2,30,k1);drop(im,P[-1][0],P[-1][1],6.5,P);
        q=ss(t,b-.95,b+.05)
        if q>0:Pp=run(PS-34,-6,30,q);drop(im,Pp[-1][0],Pp[-1][1],6,Pp)
        for j in range(3):
            z=(t*1.2+j/3)%1
            for (sx,sy) in((SEC['full']['tumc'][0],SEC['full']['tumc'][1]-y0),(SEC['full']['pilec'][0]+4,SEC['full']['pilec'][1]-y0)):
                if j==0:cv2.circle(im,(int(sx),int(sy)),int(34+18*z),(255,236,190),1)
        v,p=view(im,*keys(t,[(a,(160,260,1.34)),(a+.5,(156,262,1.14)),(b,(150,290,1.24))]));LB(v,t,a+.04,b-.05,'TWO WOUNDS','SAME TUNNEL',None,RED,30)
    elif t<c['but']:                                       # one mark on the paper
        a,s=c['leave'],c['so'];im=WALL.copy();k=ss(t,a+.42,a+.62)*.62+.38*ss(t,a+.78,a+.98);im,mk=paper(im,t*.3,310,k,0)
        for t0,x0 in((a+.02,mk[0]-46),(a+.38,mk[0]+46)):
            q=(t-t0)/.42
            if 0<q<1:drop(im,lp(x0,mk[0],q),lp(-20,mk[1],q*q),8)
        v,p=view(im,*keys(t,[(a,(150,270,1.14)),(s,(150,290,1.24)),(s+.4,(150,300,1.5)),(c['but'],(150,300,1.56))]))
        if t>s:
            r=int(46*ss(t,s,s+.18));x,y=p(*mk)
            if r>6:
                for cx,fr,n in((62,T_['swell'][3],0),(208,T_['grow'][-1],1)):
                    f2=np.roll(np.roll(fr,(-70 if n==0 else 40),0),(56 if n==0 else 34),1);l=(int(cx+(20 if n==0 else -20)),110+r-6);cv2.line(v,l,(x+(-12 if n==0 else 12),y-14),(18,16,24),4);cv2.line(v,l,(x+(-12 if n==0 else 12),y-14),(246,241,226),2);scopeview(v,f2,cx,112,r)
                txt(v,(135,112),'?',VT(48),(255,246,226),'mm',(18,16,24))
        LB(v,t,a+.05,s-.05,'THE SAME MARK','ON THE PAPER',None,RED);LB(v,t,s,c['but']-.05,"PAPER CAN'T",'TELL YOU WHICH',None,RED)
    elif t<c['his']:                                       # but he is 59
        a=c['but'];im=manim(t,'bust',worry=.4,brow=(.4,.4),gaze=(0,1));v,p=view(im,*keys(t,[(a,(150,200,1.18)),(a+.5,(150,186,1.42)),(c['his'],(150,184,1.46))]));stat(v,t,c['age'],'59','HIS AGE',(255,186,70),73,28);LB(v,t,a+.03,c['his']-.05,"BUT HE'S 59",'',None,GOLD)
    elif t<c['feel']:                                      # thin stool, next to a pencil
        a,b=c['his'],c['thin'];yc=lp(420,560,ss(t,a,b));im,y0=section(t,yc);lo=lp(560,250,ss(t,a-.1,b+.25));stool(im,y0,lo,980,t,9.5,lo);v,p=view(im,*keys(t,[(a,(160,250,1.3)),(b,(140,290,1.34)),(c['feel'],(136,300,1.42))]));gauge(v,t,.28);k=ss(t,b-.25,b);pencil(v,212,lp(-330,60,k),lp(-10,344,k));LB(v,t,a+.05,b-.05,'HIS STOOLS','',None,GOLD);LB(v,t,b,c['feel']-.05,'THIN','LIKE A PENCIL',None,GOLD)
    elif t<c['expl']:                                      # never finished
        a=c['feel'];w=.5+.5*math.sin(t*3.2);im=manim(t,'head',dx=2.5*math.sin(t*2.6),dy=-2,worry=.95,brow=(.5,.5),gaze=(3*math.sin(t*2.2),-3.4),open=(.8,.8));v,p=view(im,*keys(t,[(a,(150,250,1.14)),(c['expl'],(150,240,1.3))]))
        s_,y0=section(t,470);r=int(54*ss(t,a+.35,a+.55))
        if r>8:
            f2=np.roll(s_,(0,0),(0,1));f2=f2.copy();z=(t*1.3)%1;cv2.circle(f2,(int(SEC['full']['tumc'][0]),int(SEC['full']['tumc'][1]-y0)),int(40+26*z),(255,226,150),2);scopeview(v,f2,204,86,r)
        LB(v,t,a+.05,c['expl']-.05,'STILL FEELS','NOT FINISHED',None,GOLD)
    elif t<c['tube']:                                      # piles do not explain all that
        a=c['expl'];im=seq('swell',.5+.4*math.sin(t*3));v,p=view(im,*keys(t,[(a,(110,300,1.3)),(c['tube'],(104,310,1.44))]));v[:300]=(v[:300]*.55).astype(np.uint8);clues(v,t,[(a-1,'BLOOD'),(a+.10,'AGE 59'),(a+.28,'THIN STOOLS'),(a+.46,'NOT FINISHED')],34);LB(v,t,a+.05,c['tube']-.05,"PILES DON'T",'EXPLAIN ALL THAT')
    elif t<c['exam']:                                      # more cream? no
        a,n=c['tube'],c['no'];q=(t-a)/.22;im=WALL.copy();y=lp(-160,196,min(1,q)**2) if q<1 else 196-10*math.exp(-(t-a-.22)*9)*abs(math.sin((t-a-.22)*16));cream(im,150,y,-14+3*math.sin(t*2.2));dx,dy=shake(t-n-.05,6) if t>n else shake(t-a-.22,5);v,p=view(im,*[i+j for i,j in zip(keys(t,[(a,(150,250,1.12)),(n,(150,246,1.2)),(c['exam'],(150,246,1.24))]),(dx,dy,0))]);z=card(v,t-a-.30,"IT'S ONLY PILES",'MORE CREAM',330) if t>a+.3 else None
        if z:cross(v,t-n,*z)
        if n<t<n+.5 and int(t*8)%2:edge(v,(224,30,50))
    elif t<c['send']:                                      # examine him
        a=c['exam'];im=MANC.copy();d=GL['stop'];h=ss(t,a-.02,a+.22);x,y=150+3*math.sin(t*4),lp(620,330,h)+3*math.sin(t*3);o=cv2.dilate(d['m'].astype(np.uint8),np.ones((3,3)))>0;put(im,d['im']*0+np.array([8,8,18],np.uint8),o,x,y,1.1,-4);put(im,d['im'],d['m'],x,y,1.1,-4);dx,dy=shake(t-a-.2,5);v,p=view(im,*[i+j for i,j in zip(keys(t,[(a,(150,262,1.12)),(c['send'],(150,270,1.22))]),(dx,dy,0))]);LB(v,t,a+.02,c['send']-.04,'EXAMINE HIM','',None,GRN,392)
    elif t<c['sample']:                                    # a camera, all the way round
        a,w,s=c['send'],c['allw'],c['startof']
        if t<w-.02:
            im=CLIN.copy();v,p=view(im,150,260,1.12);k=ss(t,a-.05,a+.2);fr=seq('clean',.05+.35*ss(t,a,w+.2));scopeview(v,fr,135,190,int(lp(20,118,k)));LB(v,t,a+.03,w-.05,'SEND A CAMERA','',None,GRN)
            if int(t*3)%2:cv2.circle(v,(40,60),5,(230,40,50),-1)
        else:
            u=ss(t,w-.1,c['sample']-.25)*.5+.5*cl((t-w+.1)/(c['sample']-.15-w));u=lp(.03,1.,min(1,u));im,tip=colmap(t,u,True);v,p=view(im,*keys(t,[(w,(148,300,1.2)),(w+.5,(150,262,1.12)),(c['sample'],(150,262,1.12))]));cx,cy=p(146,226);scopeview(v,seq('clean',(u*2.1)%1 if u<.476 else (u*2.1-1)%1),cx+6,cy+8,43);x,y=p(*tip);gauge(v,t,u);LB(v,t,w+.02,s-.03,'ALL THE WAY','ROUND',None,GRN,380);LB(v,t,s,c['sample']-.04,'TO THE START','OF LARGE BOWEL',p(62,330) if t>s+.35 else None,GRN,384)
    elif t<c['clean']:                                     # take a sample
        a=c['sample'];im=T_['grow'][-1].copy();b=a+.42;q=ss(t,a-.05,b-.08);bk=ss(t,b+.10,b+.4);x,y=lp(230,138,q)+46*bk,lp(360,250,q)+52*bk;an=-2.35;op=lp(.75,.12,ss(t,b-.08,b+.03));forceps(im,x-0,y,an,op)
        if t>b:M.blob(im,x-20,y-20,6,5,hx('5c0610 a02030 dc5a58 ffb09c'),(30,4,10));
        if t>b:cv2.circle(im,(120,232),5,(120,10,24),-1)
        dx,dy=shake(t-b,3);v,p=view(im,*[i+j for i,j in zip(keys(t,[(a,(130,230,1.3)),(c['clean'],(136,240,1.55))]),(dx,dy,0))]);d=np.hypot(np.arange(VW)[None]-135,(np.arange(VH)[:,None]-215));v[d>176]=(8,10,16);v[(d>172)&(d<=176)]=(120,136,150);LB(v,t,a+.02,c['clean']-.04,'TAKE A SAMPLE','',None,GRN,392)
    elif t<c['now']:                                       # clean?
        a,f=c['clean'],c['fine'];im=seq('clean',.1+.8*(t-a)/(c['now']-a));v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['now'],(150,250,1.16))]));tick(v,135,120,t-f,2.0);LB(v,t,a+.04,c['now']-.05,"IF IT'S CLEAN",'FINE',None,GRN);gauge(v,t,1.)
    elif t<c['they']:                                      # now blame the piles
        a=c['now'];im=seq('swell',.35-.35*math.cos((t-a)*3));v,p=view(im,*keys(t,[(a,(110,290,1.2)),(c['they'],(96,316,1.5))]));LB(v,t,a+.04,c['they']-.05,'NOW YOU CAN','BLAME THE PILES',p(PX,PY-14),GRN);bigcard(v,t-a-.55,'PILES',84);tick(v,214,140,t-a-.80,1.15)
    else:                                                  # they were standing in front
        a,j=c['they'],c['just'];u=ss(t,j-.05,j+.95);im=seq('reveal',.12*ss(t,a,j)+.88*u);k=.5+.5*math.sin(t*6)
        dx=0;v,p=view(im,*keys(t,[(a,(140,250,1.30)),(j,(142,256,1.18)),(j+1.0,(140,256,1.22)),(FALL,(136,250,1.4))]))
        if u>.75:
            x,y=p(118,250);z=(t*1.4)%1;cv2.circle(v,(int(x),int(y)),int(40+22*z),(255,226,150),2)
        LB(v,t,a+.03,j-.04,'THE PILES REALLY','WERE THERE',None,(150,70,170));LB(v,t,j,FALL-.05,'JUST STANDING','IN FRONT',None,RED)
    return cuts(v,t,C,['he','start','most','keep','cells','stool','two','leave','but','his','feel','expl','tube','exam','send',C['allw']-.02,'sample','clean','now','they',FALL])
if __name__=='__main__':main('hiddenbump',frame,DUR,sys.argv)
