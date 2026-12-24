"""An old scar band traps a loop of bowel, twenty years on."""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/oldscar']
from scen import *
C,DUR=cues('oldscar',dict(why=('so why',0,-.07),op=('the operation',0,-.07),healed=('the skin',0,-.06),forgot=('she forgot',0,-.08),inside=('but the',0,-.07),some=('and sometimes',0,-.06),taut=('stretched',0,-.04),never=('that should',0,-.05),slide=('for 20',0,-.08),ton=('tonight',1,-.06),loop=('one loop',0,-.04),under=('underneath',0,.12),now=('now nothing',0,-.08),above=('above the',0,-.08),pile=('food and',0,-.05),swell=('and the bowels',0,-.05),below=('below it',0,-.06),muscle=('the muscle',0,-.07),door=('against',0,-.05),cramp=('thats the',0,-.08),comes=('it comes',0,-.05),goes=('it goes',0,-.05),vom=('and then',0,-.07),lax=('someone',0,.02),dont=('please',0,-.05),knot=('you cant',0,-.08),old=('an old',0,-.08),hern=('in no',0,-.05),think=('think of',0,-.08),rest=('rest the',0,-.08),tube=('a tube',0,-.08),empty=('to empty',0,-.06),fluids=('fluids',0,-.10),ct=('a ct',0,-.08),free=('often',0,-.08),slips=('slips',0,-.05),but=('but if',0,-.08),stays=('and just',0,-.05),band=('the band is',0,-.08),blood=('blood supply',0,-.05),surg=('thats surgery',0,-.08),ton2=('tonight',2,-.05),end=('this scar',0,-.08),waited=('it waited',0,-.05)),tail=1.05)
c=C;LOOP=DUR-.12;YF0=150.
PK=[(c['muscle']+.62,.72),(c['door']+.62,.86),(c['cramp']+.5,.95),(c['comes']+.42,.95),(c['vom']+.45,1.),(c['but']-.5,.0),(c['but']+.32,.92),(c['but']+1.02,.95)]
def painf(x):
    p=.05+.015*math.sin(x*9)
    for a,h in PK:
        if abs(x-a)<.9:p=max(p,h*math.exp(-((x-a)/.20)**2))
    if x>c['stays']-.1:p=max(p,(.95+.025*math.sin(x*21))*float(ss(x,c['stays']-.1,c['stays']+.22)))
    return p
twang=lambda t,a,A=9.:0. if t<a else A*math.exp(-(t-a)*4.2)
SQ=lambda t:[(lp(60,YP-34,((t-a)/.9)),.52*math.sin(math.pi*cl((t-a)/.9))**.6) for a in(c['muscle']+.02,c['door']-.02) if 0<t-a<.9]
def poser_(t):
    """which picture of her for the pain she is in"""
    p=painf(t);return 2 if p>.6 else 1 if p>.22 else 0
def edgep(v,t,k):
    if k>0:e=(BM[:VH,:VW]<.30*k)&((np.abs(np.arange(VW)-VW/2)>VW/2-9)[None]|(np.abs(np.arange(VH)-VH/2)>VH/2-9)[:,None]);v[e]=(224,40,60)
def smallrings(v,q,P,t,col=(255,226,120)):
    for x,y in P:ring(v,*q(x,y),t,16,col)
def frame(t):
    t=float(t)
    if t>=LOOP:t0=0.
    else:t0=t
    if t0<c['why']:                                        # a finger on the scar, and what is strung behind it
        T=t0;tw=.30;g=float(ss(T,tw,tw+.10));L=None
        if g>0:L=loopim(seqf('swell',min(1,.35+(T-tw)*.55)),T,glow=.9*math.exp(-(T-tw)*1.5),tw=twang(T,tw,13.),wob=.8)
        yf=lp(YF0,214,ss(T,0,.30))+(260*ss(T,tw+.05,tw+.55));dx,dy=shake(T-tw,9);im=strip(T,yf if yf<470 else None,2,g,L);v,q=view(im,*[a+b for a,b in zip(keys(T,[(0,(150,240,1.16)),(.30,(150,232,1.24)),(c['why'],(150,236,1.62))]),(dx,dy,0))])
        LB(v,t,.10,c['why']-.03,'THIS SCAR IS','20 YEARS OLD',None,GOLD)
    elif t<c['op']:                                        # tonight
        a=c['why'];m=a+.86
        if t<m:v,q=view(room(LD['wide'][0 if t<a+.42 else 1],t),*keys(t,[(a,(150,250,1.12)),(m,(130,262,1.36))]))
        else:v,q=view(room(LD['med'][2 if (t*1.5)%1<.62 else 1],t,1.,.25),*keys(t,[(m,(140,250,1.16)),(c['op'],(130,240,1.34))]));ouch(v,*q(112,398),t)
        LB(v,t,a+.02,c['op']-.04,'SO WHY IS IT','BLOCKING HER?')
    elif t<c['forgot']:                                    # it was closed neatly and it healed
        a=c['op'];h=c['healed'];st=0 if t<h+.35 else 1;mx=ss(t,h+.05,h+.35) if st==0 else ss(t,h+.55,h+.95);im=strip(t,None,st,0,None,float(mx));v,q=view(im,*keys(t,[(a,(150,250,1.14)),(h,(150,236,1.30)),(c['forgot'],(150,236,1.62))]));LB(v,t,a+.03,h-.03,'THE OPERATION','WENT WELL',None,GRNc);LB(v,t,h,c['forgot']-.04,'THE SKIN HEALED','',None,GRNc)
    elif t<c['inside']:
        a=c['forgot'];v,q=view(face(t,1.,0.,.85,(.0,0),bg=FBD),*keys(t,[(a,(150,236,1.14)),(c['inside'],(150,224,1.32))]));LB(v,t,a+.02,c['inside']-.04,'SHE FORGOT','ABOUT IT',None,GRNc)
    elif t<c['slide']:                                     # down through every layer
        a=c['inside'];s=c['some'];b=c['taut'];g=ss(t,s-.1,b-.15);tt=ss(t,b,b+.22);im=dive(t,g,tt+.0);dx,dy=shake(t-b-.12,6)
        z=keys(t,[(a,(150,96,1.75)),(s-.1,(150,300,1.25)),(b,(154,440,1.10)),(c['never'],(156,476,1.12)),(c['slide'],(158,482,1.20))]);v,q=viewL(im,z[0]+dx,z[1]+dy,z[2])
        if t>c['never']-.02:ring(v,*q(152,300),t,20,(255,226,120));ring(v,*q(176,560),t,20,(255,226,120))
        LB(v,t,a+.03,s-.03,'BUT THE INSIDE','HEALS TOO',None,GOLD);LB(v,t,s+.02,b-.03,'SOMETIMES','IT LEAVES A BAND',None,GOLD);LB(v,t,b,c['never']-.02,'STRETCHED BETWEEN','TWO PLACES');LB(v,t,c['never'],c['slide']-.04,'THAT SHOULD','NEVER TOUCH')
    elif t<c['now']:                                       # year after year it slides by, then it doesn't
        a=c['slide'];b=c['ton'];l=c['loop'];e=c['under'];yr=1+19*cl((t-a-.15)/(b-a-.45));u=((t-a)*1.05)%1
        if t<l+.02:im=loopim(LP_['slide'][int(u*16)%16],t,glow=.25*(t>b))
        else:k=ss(t,l+.02,e);im=loopim(seqf('slip',k),t,glow=.6*ss(t,e-.05,e+.05),tw=twang(t,e,9.),wob=.7)
        dx,dy=shake(t-e,9);z=keys(t,[(a,(156,220,1.16)),(b,(158,232,1.24)),(l,(158,250,1.34)),(e,(158,290,1.40)),(e+.1,(158,270,1.58)),(c['now'],(158,290,1.40))]);v,q=view(im,z[0]+dx,z[1]+dy,z[2])
        if t<b+.1:n=int(yr);calendar(v,t,n,184,34,((yr%1) if yr<20 else 0))
        LB(v,t,a+.04,b-.03,'FOR 20 YEARS','IT SLID PAST',None,GRNc);LB(v,t,b,l-.02,'TONIGHT','');LB(v,t,l,c['now']-.04,'ONE LOOP','SLIPPED UNDER')
    elif t<c['above']:                                     # in her: the real bowel
        a=c['now'];k=.55*ss(t,a+.2,c['above']);x,y=bpix((.02,.22,0));v,q=viewL(body(t,k,0,ss(t,a+.05,a+.3)),*keys(t,[(a,(240,430,.66)),(a+.5,(x,y,1.30)),(c['above'],(x,y+4,1.55))]));LB(v,t,a+.03,c['above']-.04,'NOW NOTHING','GETS THROUGH')
    elif t<c['cramp']:                                     # the pipe cut open
        a=c['above'];p=c['pile'];s=c['swell'];b=c['below'];m=c['muscle'];sq=SQ(t);pu=sum(k for y,k in sq if y>YP-110);im=pipe(t,lp(.15,1.,ss(t,p,s+.5)),lp(.30,1.,ss(t,a+.2,s+.3)),sq,1.,pu*1.6)
        z=keys(t,[(a,(150,280,1.12)),(a+.4,(150,210,1.30)),(s+.5,(150,196,1.14)),(b,(150,220,1.14)),(b+.4,(150,350,1.44)),(m,(150,350,1.50)),(m+.4,(150,222,1.14)),(c['door'],(150,240,1.22)),(c['cramp'],(150,256,1.40))]);dx,dy=shake(t-c['door']-.60,5);v,q=view(im,z[0]+dx,z[1]+dy,z[2]);pain(v,t,painf,28,m+.02)
        LB(v,t,a+.03,p-.02,'ABOVE THE BAND','');LB(v,t,p,s-.03,'FOOD AND FLUID','PILE UP');LB(v,t,s,b-.03,'THE BOWEL','SWELLS');LB(v,t,b,m-.04,'BELOW IT','ALL EMPTY',None,BLU);LB(v,t,m,c['door']-.03,'THE MUSCLE','KEEPS PUSHING',None,GOLD);LB(v,t,c['door'],c['cramp']-.04,'AGAINST','A CLOSED DOOR')
    elif t<c['lax']:                                       # what she feels
        a=c['cramp'];vo=c['vom'];p=painf(t)
        if t<vo:v,q=view(room(LD['med'][poser_(t)],t,1.,.3*p),*keys(t,[(a,(150,250,1.14)),(vo,(132,244,1.30))]))
        else:v,q=view(room(LD['vom'][1 if (t-vo)>.30 else 0],t,1.,.25),*keys(t,[(vo,(130,300,1.24)),(c['lax'],(120,316,1.46))]))
        if p>.5:ouch(v,*q(108,400) if t<vo else q(92,262),t)
        pain(v,t,painf);LB(v,t,a+.03,c['comes']-.02,"THAT'S",'THE CRAMP');LB(v,t,c['comes'],c['goes']-.02,'IT COMES','');LB(v,t,c['goes'],vo-.02,'IT GOES','',None,GRNc);LB(v,t,vo,c['lax']-.04,'AND THEN','SHE VOMITS')
    elif t<c['old']:
        a=c['lax'];d=c['dont'];k=c['knot']
        if t<k:                                            # the tempting answer
            im=TBL.copy();u=ss(t,a,a+.42);x=lp(330,150,u);bottle(im,x,282,1.5)
            if t<a+1.0:w=ss(t,a+.55,a+.95);hand(im,0,x+16+190*w,262,0,1.,'grip',(60,130))
            v,q=view(im,*keys(t,[(a,(150,250,1.12)),(d,(150,256,1.20)),(k,(150,262,1.32))]));r=card(v,t-a-.42,"IT'S",'CONSTIPATION',70);cross(v,t-d,*r);LB(v,t,d,k-.03,"PLEASE DON'T",'')
        else:
            i=1+7*cl((t-k)/.62) if t<k+.62 else 8+3*ss(t,k+.62,k+.85);im=knot(t,int(round(i)));dx,dy=shake(t-k-.66,6);z=keys(t,[(k,(150,250,1.12)),(c['old'],(150,290,1.34))]);v,q=view(im,z[0]+dx,z[1]+dy,z[2]);LB(v,t,k+.02,c['old']-.04,"YOU CAN'T PUSH",'THROUGH A KNOT')
    elif t<c['think']:
        a=c['old'];h=c['hern']
        if t<h:v,q=view(strip(t,None,2),*keys(t,[(a,(150,240,1.3)),(h,(150,236,1.6))]));LB(v,t,a+.02,h-.02,'AN OLD SCAR','',None,GOLD)
        else:
            x,y=bpix((.0,.075,0));v,q=viewL(body(t,.85,0),*keys(t,[(h,(x,y-60,1.0)),(c['think'],(x,y,1.30))]))
            for i,s in enumerate((-1,1)):
                e=t-h-.10-i*.16
                if e>0:px,py=q(*bpix((s*.066,.022,0)));ring(v,px,py,t,22,(110,236,180));tick(v,px,py,(e-.10)/.14)
            LB(v,t,h+.02,c['think']-.04,'AND NO HERNIA','IN THE GROIN?',None,GRNc,40)
    elif t<c['rest']:
        a=c['think'];v,q=view(loopim(seqf('swell',1),t,glow=.35+.55*abs(math.sin((t-a)*4.)),tw=twang(t,a+.06,7.)),*keys(t,[(a,(158,262,1.18)),(c['rest'],(150,266,1.66))]));LB(v,t,a+.02,c['rest']-.04,'THINK OF','THAT BAND',None,BLU)
    elif t<c['tube']:
        a=c['rest'];im=TBL.copy();meal(im,t);v,q=view(im,*keys(t,[(a,(150,250,1.14)),(c['tube'],(150,250,1.24))]));x,y=q(150,244);cross(v,t-a-.16,x-84,y-84,168,168);LB(v,t,a+.02,c['tube']-.03,'REST THE BOWEL','',None,GRNc)
    elif t<c['fluids']:
        a=c['tube'];e=c['empty']
        if t<e:v,q=view(face(t,.9,.5,0,(0,.0),.15,bg=FBH,tube=float(ss(t,a+.02,a+.55))),*keys(t,[(a,(150,240,1.14)),(e,(140,214,1.42))]));LB(v,t,a+.02,e-.03,'A TUBE THROUGH','THE NOSE',None,GRNc)
        else:x,y=bpix((.0,.42,0));u=ss(t,e+.1,c['fluids']-.1);v,q=viewL(body(t,lp(1.,.35,u),1.,1.,ss(t,e-.35,e+.35),float(t>e+.3)),*keys(t,[(e,(x-6,y-150,.92)),(e+.35,(x-4,y-20,.78)),(c['fluids'],(x+6,y+60,.98))]));LB(v,t,e,c['fluids']-.04,'EMPTY IT','FROM ABOVE',None,GRNc)
    elif t<c['ct']:
        a=c['fluids'];im=FBH.copy();bag(im,t,150+1.5*math.sin(t*3),64);v,q=view(im,*keys(t,[(a,(150,240,1.12)),(c['ct'],(150,226,1.26))]));LB(v,t,a+.02,c['ct']-.03,'FLUIDS','',None,BLU)
    elif t<c['free']:
        a=c['ct'];u=cl((t-a)/.55);i=int(round(1+4*u));hl=ss(t,a+.55,a+.72);im=ct(t,i,.9*hl);v,q=viewL(im,*keys(t,[(a,(280,212,.60)),(a+.55,(300,205,.90)),(c['free'],(306,196,1.16))]))
        if t<a+.55:y=int(lp(70,410,u));v[y:y+2]=(110,220,250)
        txt(v,(12,28),'CT ABDOMEN',SK,(170,200,214));LB(v,t,a+.02,c['free']-.04,'A CT SCAN','WIDE THEN FLAT' if 0 else '',None,BLU)
        if hl>.5:
            for y,n,cc in((56,'SWOLLEN',(255,170,90)),(84,'EMPTY',(100,206,255))):v[y:y+18,12:22]=cc;txt(v,(28,y-6),n,VT(32),cc)
    elif t<c['but']:                                       # it lets go
        a=c['free'];s=c['slips'];k=ss(t,s,s+.42);d=seqf('swell',.55*(1-ss(t,a,s))) if t<s else seqf('slip',1-k) if k<1 else LP_['slide'][int((t*1.05)%1*16)];im=loopim(d,t,glow=.3,tw=twang(t,s+.38,11.),wob=.8);v,q=view(im,*keys(t,[(a,(158,292,1.42)),(s,(158,280,1.42)),(c['but'],(158,214,1.18))]));LB(v,t,a+.02,s-.02,'OFTEN...','',None,GRNc);LB(v,t,s,c['but']-.04,'IT SLIPS FREE','',None,GRNc)
    elif t<c['band']:                                      # the waves run together
        a=c['but'];s=c['stays']
        if t<s:v,q=view(room(LD['med'][poser_(t)],t,1.,.3*painf(t)),*keys(t,[(a,(150,250,1.14)),(s,(136,244,1.26))]));LB(v,t,a+.02,s-.03,'IF THE PAIN STOPS','COMING IN WAVES',None,GOLD)
        else:v,q=view(face(t,.42,1.3,0,(0,0),.5,1,sweat=1.,dy=-int(1+1.2*math.sin(t*23))),*keys(t,[(s,(150,232,1.16)),(c['band'],(150,222,1.40))]));LB(v,t,s,c['band']-.04,'AND JUST STAYS','')
        pain(v,t,painf);edgep(v,t,ss(t,s,s+.3))
    elif t<c['surg']:                                      # veins first, then the loop
        a=c['band'];b=c['blood'];ve=ss(t,a+.1,b);du=ss(t,b-.25,c['surg']-.05);v,q=view(loopim(seqf('chok',ss(t,a,b+.2)),t,float(du),float(ve),float(1-ss(t,b-.1,b+.4)),glow=.3,wob=1-.8*du),*keys(t,[(a,(158,262,1.30)),(b,(156,300,1.62)),(c['surg'],(156,322,1.46))]));pain(v,t,painf);LB(v,t,a+.02,c['surg']-.04,'THE BAND CHOKES','THE BLOOD SUPPLY');edgep(v,t,1.)
    elif t<c['end']:
        a=c['surg'];l=ss(t,a+.05,a+.6);v,q=view(theatre(t,float(l)),*keys(t,[(a,(160,250,1.12)),(c['end'],(190,200,1.42))]));LB(v,t,a+.03,c['ton2']-.03,"THAT'S SURGERY",'',None,BLU);LB(v,t,c['ton2'],c['end']-.04,'TONIGHT','')
    else:
        a=c['end'];w=c['waited'];g=ss(t,w-.05,w+.15)*(1-ss(t,LOOP-.38,LOOP-.16));L=loopim(LP_['slide'][int((t*.8)%1*16)],t,glow=.5+.4*math.sin(t*6)) if g>0 else None;yf=lp(320,YF0,ss(t,a,w-.1)) if t<w else YF0+0*t;im=strip(t if t<LOOP-.3 else 0.,yf+0,2,float(g),L);v,q=view(im,*keys(t,[(a,(150,262,1.40)),(w,(150,236,1.26)),(LOOP,(150,240,1.16))]));LB(v,t,a+.02,w-.03,'THIS SCAR',"DIDN'T HURT",None,GOLD);LB(v,t,w,LOOP-.12,'IT WAITED','',None,BLU)
    return cuts(v,t,C,['why','op','forgot','inside','slide','now','above','cramp','vom','lax','knot','old','hern','think','rest','tube','empty','fluids','ct','free','but','stays','band','surg','end'])
if __name__=='__main__':main('oldscar',frame,DUR,sys.argv)
