"""Milk without a baby. The brain shouts at a slow thyroid, and the milk cells in the same small office overhear it. Score: prolactin."""
import sys;sys.path.insert(0,'/home/claude/px/vid/overheard')
from oset import *
C,DUR=cues('overheard',dict(baby=('but theres',0,-.08),test=('and the pregnancy',0,-.10),neg=('negative',0,-.12),why=('so why',0,-.06),per=('her periods',0,-.08),horm=('the milk hormone',0,-.08),high=('high',0,-.05),called=('its called',0,-.08),under=('in a gland',0,-.05),tum=('so everyone',0,-.06),card=('thinking',0,.10),listen=('but listen',0,-.08),here=('here in',0,-.08),slow=('has slowed',0,-.05),little=('too little',0,-.08),brain=('so the brain',0,-.08),shout=('shouts',0,-.04),work=('work harder',0,-.06),that=('that shout',0,-.08),wake=('that wake',0,-.05),milkc=('but the milk',0,-.08),same=('in the same',0,-.05),hear=('and they hear',0,-.06),start=('so they start',0,-.08),climb=('prolactin climbs',0,-.02),comes=('milk comes',0,-.10),ov=('and the ovaries',0,-.06),nob=('nobody grew',0,-.08),some=('somebody overheard',0,-.06),scan=('so before',0,-.08),send=('send one',0,-.08),tsh=('tsh',0,-.05),thi=('high',1,-.05),low=('and her thyroid',0,-.05),lows=('low',0,-.05),st=('start there',0,-.06),give=('give back',0,-.06),stop=('the shouting',0,-.08),prd=('and the prolactin',0,-.08),down=('come down',0,-.05),was=('the milk was',0,-.08),came=('it came',0,-.06),nk=('neck',2,-.06)),tail=1.15)
c=C;LOOP=round(DUR-.42,3)
PKC=(226,84,120);TEA=(20,150,138);AMB=(230,150,30);VIO=(120,80,200)
# ================================================================ the score
def level(t):
    K=[(0,.86),(c['here'],.86),(c['here']+.05,.26),(c['start']+.15,.26),(c['climb']+.1,.42),(c['climb']+1.0,.90),(c['prd'],.90),(c['prd']+.30,.88),(c['was']-.25,.24),(DUR+9,.24)]
    return float(np.interp(t,[a for a,_ in K],[b for _,b in K]))
def meter(v,t,t0,y=26):
    u=ss(t,t0,t0+.18);y=int(lp(-60,y,u))
    if y<0:return
    L=level(t)+(.018*math.sin(t*19) if c['start']<t<c['st'] else 0);hi=L>.55;col=(255,92,128) if hi else (120,226,206);x0,w,h=14,242,42
    v[y+3:y+h+3,x0+3:x0+w+3]=(6,6,12);v[y-2:y+h+2,x0-2:x0+w+2]=(18,14,28);v[y:y+h,x0:x0+w]=(30,20,48);v[y:y+2,x0:x0+w]=col
    # a little bottle that fills
    bx_,by=x0+7,y+6;cv2.rectangle(v,(bx_+5,by),(bx_+13,by+5),(250,240,250),-1);v[by+6:by+31,bx_:bx_+19]=(250,240,250);v[by+8:by+29,bx_+2:bx_+17]=(58,40,84);hh=int(21*cl(L));v[by+29-hh:by+29,bx_+2:bx_+17]=(255,214,222);v[by+29-hh:by+31-hh,bx_+2:bx_+17]=(255,255,255)
    txt(v,(x0+33,y+4),'PROLACTIN',VT(32),(244,226,240))
    if not hi or int(t*6)%2 or t>c['here']:txt(v,(x0+w-6,y+4),'HIGH' if hi else 'OK' if t>c['prd'] or t<c['start'] else 'UP',VT(32),col,'ra')
    n=L*25
    for i in range(25):
        x=x0+33+i*8;v[y+31:y+38,x:x+6]=(62,44,86)
        if i<n:v[y+31:y+38,x:x+6]=col;v[y+31:y+33,x:x+6]=tuple(min(255,q+60) for q in col)
def chipr(v,q,x,y,w,a,b,col,up):
    """result row that slides in: name, arrow, value"""
    if q<0:return
    x=int(lp(VW+10,x,ss(q,0,.16)));h=52;x1=min(VW,x+w)
    if x>=VW:return
    v[y+3:y+h+3,min(VW,x+3):min(VW,x1+3)]=(6,8,14);v[y-2:y+h+2,max(0,x-2):x1]=(16,14,26);v[y:y+h,x:x1]=(14,34,46);v[y:y+h,x:min(VW,x+5)]=col
    if q<.14:return
    txt(v,(x+13,y+1),a,VT(32),(230,240,244));txt(v,(x+13,y+24),b,VT(32),col);d=1 if up else -1;ax,ay=x+w-20,y+26+int(-d*3*abs(math.sin(q*6)));p=np.array([(ax-11,ay),(ax,ay-13*d),(ax+11,ay),(ax+4,ay),(ax+4,ay+13*d),(ax-4,ay+13*d),(ax-4,ay)],np.int32);cv2.fillPoly(v,[p],col);cv2.polylines(v,[p],True,(10,10,18),1)
def pad(v,q,qs):
    """the request form: scan first is crossed down, blood test jumps on top"""
    x0,y0,w,h=30,int(lp(-300,66,ss(q,0,.18))),210,270
    a=max(0,y0);v[a+5:max(0,y0+h+5),x0+5:x0+w+5]=(v[a+5:max(0,y0+h+5),x0+5:x0+w+5]*.4).astype(np.uint8)
    if y0+h<4:return
    v[a:y0+h,x0:x0+w]=CREAM[a:y0+h,x0:x0+w];cv2.rectangle(v,(x0,y0),(x0+w,y0+h),(22,18,30),2);v[max(0,y0+1):max(0,y0+38),x0+1:x0+w]=(30,104,120)
    if y0<-30:return
    txt(v,(x0+w//2,max(4,y0+5)),'REQUEST',VT(32),(240,250,250),'ma');s=ss(qs,.0,.22)
    for i,(nm,ya,yb,on) in enumerate((('HEAD SCAN',56,150,0),('BLOOD TEST',150,56,1))):
        y=int(y0+lp(ya,yb,s));xx=x0+12+int((-1 if on else 1)*10*math.sin(math.pi*s));wd=w-24;foc=on and s>.5;v[y:y+62,xx:xx+wd]=(255,222,120) if foc else (226,216,196) if s<.5 else (204,196,186);cv2.rectangle(v,(xx,y),(xx+wd,y+62),(22,18,30),2);col=(22,18,30) if (foc or s<.5) else (134,126,130);txt(v,(xx+42,y+16),nm,VT(32),col);cv2.rectangle(v,(xx+10,y+20),(xx+32,y+42),(22,18,30),2);v[y+22:y+41,xx+12:xx+31]=(250,248,240)
        if foc and qs>.28:k=cl((qs-.28)/.14);P=[(xx+13,y+30),(xx+20,y+39),(xx+37,y+14)];cv2.line(v,P[0],P[1],(14,120,104),4);e=(int(lp(P[1][0],P[2][0],k)),int(lp(P[1][1],P[2][1],k)));cv2.line(v,P[1],e,(14,120,104),4)
    for i in range(3):y=y0+232+i*11;v[y:y+2,x0+14:x0+w-14-i*34]=(176,168,160)
def tabl(v,x,y,t,sc=.9):d=TAB['t'][int(t*9)%len(TAB['t'])];spr(v,d,x,y,sc)
def burst(v,x,y,q):
    for i in range(40):
        a=VR[i,0]*6.28;d=(30+130*VR[i,1])*ss(q,0,.5);bead(v,x+math.cos(a)*d,y+math.sin(a)*d+90*q*q,'gold',(2.8,3.4,4.2)[i%3])
def W_(t,ks):return keys(t,ks)
SG=lambda v,p,T_=1.,M_=1.:(sign(v,p,'T','THYROID',(18,120,124),T_),sign(v,p,'M','MILK',(196,62,100),M_))
# ================================================================ the film
def frame(t):
    t=float(t)
    if t>=LOOP:q=t-LOOP;v,p=view(cloth(t,(),form=ss(q,0,.42)*.55),*(150,230,1.14))
    elif t<c['baby']:
        dx,dy=shake(t-.24,5);z=lp(1.14,1.5,ss(t,.25,1.0));v,p=view(cloth(t,(.24,.72)),150+dx,lp(230,222,ss(t,.2,1))+dy,z);LB(v,t,.02,c['baby']-.05,"SHE'S MAKING",'MILK',None,PKC)
    elif t<c['test']:
        a=c['baby'];im=cot(t);v,p=view(im,*W_(t,[(a,(150,262,1.12)),(c['test'],(154,282,1.24))]));LB(v,t,a+.05,c['test']-.05,"BUT THERE'S",'NO BABY',None,(90,130,220))
    elif t<c['why']:
        a,n=c['test'],c['neg'];q=t-a;im=test(t,q);x,y=rotp(*TST['win'],150,232,1.12,-14,250,70);v,p=view(im,*W_(t,[(a,(150,236,1.12)),(n-.1,(140,236,1.25)),(n+.25,(x+8,y+22,1.8)),(c['why'],(x+8,y+22,1.95))]))
        LB(v,t,a+.12,n-.02,'PREGNANCY TEST','',None,VIO);LB(v,t,n+.02,c['why']-.05,'NEGATIVE','ONLY ONE LINE',p(*rotp(*TST['line'],150,232,1.12,-14,250,70)),PKC)
    elif t<c['per']:
        a=c['why'];im,(x,y)=clinic(t,t-a);v,p=view(im,*W_(t,[(a,(150,236,1.12)),(a+.5,(152,240,1.14)),(c['per'],(160,270,1.42))]));LB(v,t,a+.03,c['per']-.05,'SO WHY CHECK','HER NECK?',None,RED,24)
    elif t<c['horm']:
        a=c['per'];v,p=view(calendar(t-a),*W_(t,[(a,(150,250,1.12)),(c['horm'],(150,244,1.22))]));LB(v,t,a+.05,c['horm']-.05,'HER PERIODS','HAVE STOPPED',None,VIO)
    elif t<c['called']:
        a=c['horm'];im=vessel(t,t-a,lp(6,56,ss(t,a+.2,c['high']+.25)));v,p=view(im,*W_(t,[(a,(150,260,1.12)),(c['called'],(150,262,1.3))]));meter(v,t,a);LB(v,t,a+.05,c['called']-.05,'THE MILK HORMONE','IS HIGH',None,PKC)
    elif t<c['listen']+.12:
        a,u,w,l=c['called'],c['under'],c['tum'],c['listen'];im=head(t,ss(t,u-.1,u+.3));x,y=HP_;v,p=view(im,*W_(t,[(a,(148,240,1.12)),(u,(148,240,1.16)),(w-.1,(x,y+6,2.2)),(c['card'],(x,y+4,2.5)),(l-.05,(x,y+4,2.6)),(l+.14,(x,y+4,4.6))]));meter(v,t,-1)
        LB(v,t,a+.04,u-.04,"IT'S CALLED",'PROLACTIN',None,PKC);LB(v,t,u,w-.05,'MADE IN A GLAND','UNDER THE BRAIN',p(x,y),AMB)
        if c['card']-.35<t:q=t-c['card']+.35;yy=96+int(420*ss(t,l-.12,l+.10));card(v,q,"IT'S A","BRAIN TUMOUR?",yy) if yy<390 else None
    elif t<c['here']:
        a=c['listen']+.12;im=office(t,'idle','sleep',.35,0,.34,shout=.55);v,p=viewT(im,*W_(t,[(a,(230,OY+330,1.9)),(c['here'],(230,OY+310,1.12))]));LB(v,t,a+.03,c['here']-.04,'LISTEN TO','THAT GLAND',None,AMB)
    elif t<c['brain']:
        a,s,l=c['here'],c['slow'],c['little'];sl=ss(t,s,s+.7);ph=5.2*(t-a) if t<s else 5.2*(s-a)+2.0*(t-s);im=neck(t if t<s else s+(t-s)*lp(1,.55,sl),sl*.92,lp(26,3,ss(t,s,l+.3)),ph);v,p=view(im,*W_(t,[(a,(150,200,1.12)),(a+.45,(150,262,1.3)),(s,(146,268,1.42)),(l,(146,264,1.5)),(c['brain'],(150,240,1.2))]));x,y=NE['pt']['lobe']
        LB(v,t,a+.05,s-.04,'HER THYROID','IN HER NECK',p(x,y),AMB);LB(v,t,s,l-.05,'IT HAS','SLOWED DOWN',None,VIO);LB(v,t,l,c['brain']-.05,'TOO LITTLE','HORMONE COMES OUT',None,AMB)
    elif t<c['that']:
        a,s,w=c['brain'],c['shout'],c['work'];sh=ss(t,s,s+.12);ra=ss(t,a+.12,s+.05);im=office(t,'idle','sleep',.35,0,.34,shout=sh,raise_=ra);dx,dy=shake(t-s-.03,7) if t<w else shake(t-w-.03,9);k=W_(t,[(a,(292,150,1.12)),(s,(290,200,1.35)),(w-.05,(288,236,1.45)),(c['that'],(270,318,1.3))]);v,p=viewT(im,k[0]+dx,k[1]+dy,k[2])
        LB(v,t,a+.05,w-.04,'THE BRAIN','SHOUTS',None,RED);LB(v,t,w,c['that']-.04,'WORK HARDER!','',None,RED)
    elif t<c['start']:
        a,w,m,s,h=c['that'],c['wake'],c['milkc'],c['same'],c['hear'];lit=ss(t,a+.55,a+.7);Tw='idle' if t<a+.5 else 'perk' if t<a+.95 else 'work';hr=t>h+.05;lM=ss(t,h+.25,h+.4);im=office(t,Tw,'perk' if hr else 'sleep',lp(.35,1,lit),lM,.34,shout=1.,tsh=.5*ss(t,a+1.1,a+1.6),trace=ss(t,h-.05,h+.35))
        v,p=viewT(im,*W_(t,[(a,(262,330,1.3)),(a+.6,(318,OY+340,1.6)),(m-.1,(322,OY+344,1.7)),(m+.35,(160,OY+342,1.65)),(s,(166,OY+342,1.6)),(s+.45,(230,OY+346,1.14)),(h,(230,OY+346,1.14)),(h+.35,(160,OY+340,1.65)),(c['start'],(152,OY+340,1.75))]));SG(v,p,1 if lit>.5 else 0,1 if lM>.5 else 0)
        LB(v,t,a+.05,w-.04,'THE SHOUT IS FOR','THESE CELLS',None,TEA);LB(v,t,w,m-.05,'THEY WAKE','THE THYROID',None,TEA);LB(v,t,m,s-.04,'BUT THE','MILK CELLS',None,PKC);LB(v,t,s,h-.04,'LIVE IN THE','SAME GLAND',None,AMB);LB(v,t,h,c['start']-.04,'THEY HEAR IT TOO','',None,PKC)
    elif t<c['comes']:
        a,k=c['start'],c['climb'];im=office(t,'work','work',1,1,.42,shout=1.,tsh=.5,prl=lp(.15,1.5,ss(t,a+.2,k+.7)));v,p=viewT(im,*W_(t,[(a,(148,OY+338,1.75)),(k-.05,(150,OY+344,1.6)),(k+.45,(196,OY+440,1.15)),(c['comes'],(200,OY+452,1.2))]));SG(v,p);meter(v,t,a+.1)
        LB(v,t,a+.04,k-.04,'SO THEY','START WORKING',None,PKC);LB(v,t,k,c['comes']-.04,'PROLACTIN','CLIMBS',None,PKC,300)
    elif t<c['ov']:
        a=c['comes'];im=lobule(t,t-a+.12);v,p=view(im,*W_(t,[(a,(150,200,1.12)),(c['ov'],(150,240,1.3))]));meter(v,t,-1);LB(v,t,a+.02,c['ov']-.04,'MILK COMES','',None,PKC)
    elif t<c['nob']:
        a=c['ov'];im=ovaries(t,t-a);v,p=view(im,*W_(t,[(a,(150,250,1.12)),(c['nob'],(150,246,1.22))]));meter(v,t,-1);LB(v,t,a+.04,c['nob']-.05,'THE OVARIES','GO QUIET',p(*PV['ov'][0]),VIO)
    elif t<c['scan']:
        a,s=c['nob'],c['some'];im=office(t,'work','work',1,1,.42,shout=1.,tsh=.5,prl=.9,trace=ss(t,s+.05,s+.55));v,p=viewT(im,*W_(t,[(a,(230,OY+318,1.12)),(s,(230,OY+314,1.14)),(s+.4,(196,OY+338,1.34)),(c['scan'],(180,OY+338,1.45))]));SG(v,p) if t>s else None;meter(v,t,-1)
        if t<s:b=card(v,t-a,"IT'S A",'BRAIN TUMOUR',84);cross(v,t-a-.36,*b);LB(v,t,a+.12,s-.04,'NOBODY GREW','A TUMOUR',None,RED)
        LB(v,t,s,c['scan']-.05,'SOMEBODY','OVERHEARD',None,AMB)
    elif t<c['tsh']-.12:
        a,s=c['scan'],c['send'];v,p=view(TBL,*W_(t,[(a,(150,250,1.12)),(c['tsh'],(150,240,1.2))]));pad(v,t-a,t-s);LB(v,t,a+.08,s-.04,'BEFORE YOU SCAN','HER HEAD',None,RED);LB(v,t,s,c['tsh']-.16,'SEND ONE','BLOOD TEST',None,TEA)
    elif t<c['give']:
        a,h,l,s=c['tsh']-.12,c['thi'],c['lows'],c['st'];im=RACK.copy()
        for i in range(14):x,y=int(VR[i,0]*W),int((VR[i,1]*H-t*12)%H);im[y:y+2,x:x+2]=(110,190,200)
        v,p=view(im,*W_(t,[(a,(150,250,1.12)),(c['give'],(158,250,1.2))]));sc=lp(.95,.72,ss(t,h-.1,h+.15));tube_(v,int(lp(135,62,ss(t,h-.1,h+.15))),int(lp(520,206,ss(t,a,a+.16))),lp(.1,.86,ss(t,a+.05,a+.6)),sc,5*math.sin(t*2.3)-4,t)
        chipr(v,t-h,112,96,150,'TSH','HIGH',(255,96,84),True);chipr(v,t-c['low'],112,164,150,'THYROID','HORMONE' if t<l else 'LOW',(110,180,255),False)
        if t>s:
            q=t-s;x,y=112,230;v[y-2:y+32,x-2:x+152]=(18,14,24);v[y:y+30,x:x+150]=(255,206,96) if int(q*7)%2 or q>.5 else (255,240,190);txt(v,(x+75,y+2),'START THERE',VT(32),(22,18,30),'ma')
        LB(v,t,a+.10,h-.05,'TSH','THE BRAIN\'S SHOUT',None,TEA);LB(v,t,h,c['low']-.04,'IF THAT IS HIGH','',None,RED);LB(v,t,c['low'],s-.04,'AND HER THYROID','HORMONE IS LOW',None,(80,140,230));LB(v,t,s,c['give']-.05,'TREAT','THE THYROID FIRST',None,AMB)
    elif t<c['stop']:
        a=c['give'];hit=a+.42;k=ss(t,hit,hit+.5);im=neck(t,.92*(1-k),lp(2,46,ss(t,hit+.1,hit+.7)),6*(t-hit) if t>hit else 0,glow=.8*k*(1-ss(t,hit+.6,hit+1.)));v,p=view(im,*W_(t,[(a,(146,250,1.12)),(c['stop'],(148,262,1.3))]));x,y=p(143,250)
        if t<hit:tabl(v,x,lp(-30,y,ss(t,a-.05,hit)**1.4),t,1.0)
        elif t<hit+.6:burst(v,x,y,t-hit)
        LB(v,t,a+.05,c['stop']-.05,'GIVE BACK',"WHAT'S MISSING",None,AMB)
    elif t<c['was']:
        a,d=c['stop'],c['prd'];off=ss(t,a+.15,a+.45);im=office(t,'idle','work' if t<d+.35 else 'sleep',lp(1,.6,off),1-ss(t,d+.35,d+.5),.40,shout=1-off,tsh=.4*(1-off),prl=.9*(1-ss(t,d+.05,d+.6)),raise_=1-ss(t,a+.2,a+.6))
        v,p=viewT(im,*W_(t,[(a,(292,220,1.35)),(d-.1,(300,240,1.25)),(d+.3,(160,OY+342,1.6)),(c['was'],(166,OY+342,1.45))]));meter(v,t,-1);LB(v,t,a+.05,d-.05,'THE SHOUTING','STOPS',None,TEA);LB(v,t,d+.05,c['down']-.05,'AND PROLACTIN','',None,PKC);LB(v,t,c['down'],c['was']-.05,'CAN COME DOWN','BY ITSELF',None,TEA)
        if t>d+.2:sign(v,p,'M','MILK',(196,62,100),1 if t<d+.45 else 0)
    else:
        a,m=c['was'],c['came'];k=ss(t,a+.3,m+.35);im=mirror(t,k,t-a,.5*ss(t,m-.2,m+.6));v,p=view(im,*W_(t,[(a,(150,244,1.12)),(m,(150,248,1.14)),(LOOP,(150,290,1.42))]));
        LB(v,t,a+.05,m-.05,'THE MILK WAS','THE MESSAGE',None,PKC,24);LB(v,t,m,LOOP-.05,'IT CAME FROM','HER NECK',None,AMB,24)
    return cuts(v,t,c,['baby','test','why','per','horm','called',c['listen']+.12,'here','brain','comes','ov','nob','scan',c['tsh']-.12,'give','stop','was',LOOP])
if __name__=='__main__':main('overheard',frame,DUR,sys.argv)
