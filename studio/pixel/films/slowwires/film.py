"""Ten days on the antidepressant and no change: the pump is blocked within hours, the cells need weeks. A path in tall grass."""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/slowwires']
from scen import *
C,DUR=cues('slowwires',dict(same=('and she feels',0,-.06),exact=('exactly',0,-.04),fail=('is it failing',0,-.05),look=('look at',0,-.08),gap=('gap between',0,-.02),one=('one sends',0,-.10),sero=('serotonin',0,-.02),pump=('then a',0,-.02),pulls=('pulls it',0,-.05),tab=('the tablet',1,-.08),blk=('blocks that',0,.02),hrs=('within hours',0,-.08),why=('so why',0,-.08),mood=('because a',0,-.08),tank=('a tank',0,-.02),notice=('the cells',0,-.08),slow=('they slowly',0,-.06),know=('we dont',0,-.06),weeks=('but it takes',0,-.05),grass=('its like',0,-.08),every=('do it every',0,-.08),path=('and a path',0,-.02),so10=('so 10 days',0,-.08),isnt=('isnt failure',0,.10),early=('its early',0,-.05),many=('many people',0,-.06),alone=('but dont leave',0,-.08),eon=('early on',0,-.05),rest=('some people',0,-.02),dark=('or their',0,-.03),young=('especially the',0,-.08),see=('so see',0,-.08),ask=('and ask',0,-.03),if_=('if it gets',0,-.08),call=('she calls',0,-.05),same2=('that same',0,-.02),no=('better after',0,-.42),right=('at the right',0,-.03),chg=('change the plan',0,-.04),tog=('together',0,-.03),end=('10 days in',0,-.08),keep=('keep walking',0,-.08),some=('and let',0,-.08)),tail=1.0)
c=C;LOOP=round(DUR-.50,3)
def L_(v,t,a,b,s1,s2='',ptr=None,acc=TEAL,y=366,d=.04):LB(v,t,c[a]+.03 if isinstance(a,str) else a,(c[b] if isinstance(b,str) else b)-d,s1,s2,ptr,acc,y)
F_=lambda name,ph,ox,d,ppm,sh=0,*r:(None,ox,d,ppm,WK[name][int(ph*12)%12],sh,*r)
def closing(t):
    """lid angles at the hook"""
    def f(n):
        if n>10:return 0
        s=.10+.034*n;return 100*(1-ss(t,s,s+.10))+(9*math.exp(-(t-s-.10)*22)*abs(math.sin((t-s-.1)*40)) if t>s+.1 else 0)
    return f
def hookbox(t):
    h=max(0,150*(1-((t+.06)/.24)**2)) if t<.18 else 5*math.exp(-(t-.18)*20)*abs(math.sin((t-.18)*40));tb=(10,h,t*26 if t<.18 else None) if t<.56 else None
    return boxs(t,closing(t),tb)
CX10,CY10=BX_['cells'][9]
def frame(t):
    t=float(t)
    if t<c['same'] or t>=LOOP:
        if t>=LOOP:
            u=(t-LOOP)/(DUR-LOOP);an=lambda n:0 if n>10 else 100*ss(u,.02+.05*(10-n),.5+.05*(10-n));im=boxs(t,an,(10,lp(330,140,cl((u-.35)/.65)**1.5),t*26) if u>.35 else None);z=(150,262,1.12)
        else:
            im=hookbox(t);dx,dy=shake(t-.52,3);z=keys(t,[(0,(150,262,1.12)),(.55,(150,262,1.13)),(.85,(lp(150,CX10,.6),lp(262,CY10+24,.8),1.6)),(c['same'],(lp(150,CX10,.7),lp(262,CY10+24,.9),1.85))]);z=(z[0]+dx,z[1]+dy,z[2])
            if t>.62:x,y=CX10,CY10-10;r=(t-.62)*1.4%1;cv2.ellipse(im,(int(x),int(y)),(int(52+26*r),int(29+22*r)),0,0,360,(255,240,200),2 if r<.5 else 1)
        v,p=view(im,*z)
        if t<LOOP:L_(v,t,.10,'same','TEN DAYS','ON THE TABLET')
    elif t<c['look']:
        a=c['same'];b=c['fail'];s=ss(t,c['exact'],c['exact']+.22)*(1-ss(t,b,b+.14));im=mirror(t,s,worry=lp(.45,.75,ss(t,b,b+.3)),gaze=(0,-.05) if t<b else (0,0));v,p=view(im,*keys(t,[(a,(150,250,1.10)),(b-.05,(150,244,1.13)),(b+.25,(150,232,1.36)),(c['look'],(150,226,1.46))]))
        if s>0:tagc(v,22,40,'DAY 1',(150,140,160),u=s);tagc(v,VW-22-98,40,'DAY 10',TEAL,u=s)
        L_(v,t,'same','fail','SHE FEELS','EXACTLY THE SAME',None,GOLD);L_(v,t,'fail','look','IS IT FAILING?','',None,RED)
    elif t<c['one']:
        a=c['look'];b=c['gap']+.08
        if t<b:im,_=ghost(t,ss(t,a,b));v,p=view(im,*keys(t,[(a,(158,220,1.12)),(a+.2,(162,210,1.3)),(b,(176,192,2.7))]))
        else:
            im,g=cells2(t,0,(t-b)/.9 if t<b+.9 else None);v,p=view(im,*keys(t,[(b,(150,262,1.12)),(b+.8,(146,262,1.2)),(c['one']-.12,(g[0],g[1],1.9)),(c['one'],(g[0],g[1],2.6))]));L_(v,t,b,'one','THE GAP BETWEEN','TWO BRAIN CELLS',p(*g) if t<c['one']-.4 else None,TEAL,382)
    elif t<c['tab']:
        a=c['one'];pm=c['pump']+.30;im=synapse(t,c['sero']-.02,pm);v,p=view(im,*keys(t,[(a,(140,236,1.10)),(c['sero']+.2,(136,254,1.28)),(c['pump']-.1,(150,262,1.12)),(c['pump']+.35,(204,232,1.62)),(c['tab'],(212,222,1.75))]))
        L_(v,t,'one','pump','ONE SENDS','SEROTONIN ACROSS',p(VX+6,yb(VX)+30) if t>c['sero']+.25 else None,(76,156,246),382);L_(v,t,'pump','tab','A SMALL PUMP','PULLS IT BACK',p(PX,PY+20) if t>c['pump']+.35 else None,(48,148,154),382)
    elif t<c['hrs']:
        a=c['tab'];ar=c['blk']+.14;im=pumpc(t,ar);dx,dy=shake(t-ar,5);z=keys(t,[(a,(150,262,1.12)),(ar,(150,264,1.20)),(ar+.12,(150,262,1.34)),(c['hrs'],(150,262,1.38))]);v,p=view(im,z[0]+dx,z[1]+dy,z[2]);L_(v,t,'tab','hrs','THE TABLET','BLOCKS THAT PUMP',None,GOLD,24)
    elif t<c['why']:
        a=c['hrs'];im=synapse(t,a-2.6,a-9,a-8.9,1);v,p=view(im,*keys(t,[(a,(196,236,1.40)),(c['why'],(150,262,1.14))]));hud(v,t,a,lp(.35,.92,ss(t,a+.1,c['why']-.1)),.2);clock(v,56,140,28,t,t-a-.04);L_(v,t,'hrs','why','WITHIN HOURS','',None,(76,156,246),398)
    elif t<c['mood']:
        a=c['why'];im=evening(t,a);v,p=view(im,*keys(t,[(a,(140,262,1.12)),(c['mood'],(128,232,1.36))]));hud(v,t,0,.92,.2+.012*math.sin(t*5));L_(v,t,'why','mood',"SO WHY ISN'T SHE",'BETTER TONIGHT?',None,RED)
    elif t<c['notice']:
        a=c['mood'];lv=lp(.05,.80,ss(t,a,c['tank']+.35));im=tank(t,lv);
        if lv<.78:pour(im,t,150,-10,372-315*lv)
        v,p=view(im,*keys(t,[(a,(152,240,1.10)),(c['notice'],(152,236,1.16))]));L_(v,t,'mood','notice',"A MOOD ISN'T",'A TANK YOU FILL',None,RED,382);cross(v,t-c['tank']-.40,58,70,152,250)
    elif t<c['grass']:
        a=c['notice'];s=c['slow'];w=c['weeks'];u=0 if t<s else float(np.interp(t,[s,s+.75,c['know'],w,c['grass']],[0,1.1,2.3,3.4,5.]));im,g=cells2(t,u,((t-a)%1.05)/.42*1. if t<s else None)
        v,p=view(im,*keys(t,[(a,(146,236,1.12)),(s-.1,(156,246,1.18)),(s+.4,(168,282,1.55)),(c['know'],(164,290,1.40)),(w,(150,270,1.20)),(c['grass'],(150,264,1.12))]))
        if c['know']<=t<w+.12:              # the middle of the story is still dark
            k=ss(t,c['know'],c['know']+.2)*(1-ss(t,w,w+.12));yy,xx=np.mgrid[0:VH,0:VW];fg=np.abs(yy-226+7*np.sin(xx*.05+t*2))<118;q=fg&(np.tile(B8+.5,(VH//8+1,VW//8+1))[:VH,:VW]<.72*k);v[q]=(14,10,36)
            for i in range(5):
                q0=c['know']+.10+i*.12;e=ss(t,q0,q0+.1)*k
                if e>.4:
                    x=32+i*52;y=int(226+4*math.sin(t*4+i));cv2.rectangle(v,(x-18,y-20),(x+18,y+20),(20,14,30),-1);cv2.rectangle(v,(x-16,y-18),(x+16,y+18),(250,242,224) if i in(0,4) else (70,60,120),-1)
                    if i<4:cv2.line(v,(x+20,y),(x+31,y),(250,242,224),2)
                    if i==0:spr(v,BE[12],x,y)
                    elif i==4:cv2.circle(v,(x-4,y-6),7,(134,80,180),-1);cv2.circle(v,(x+4,y+7),6,(230,132,126),-1)
                    else:txt(v,(x,y+1),'?',VT(32),(255,226,150),'mm')
        hud(v,t,0,.92,.2+.16*ss(t,s+.5,c['grass']))
        if t>=w:
            n=min(4,2+int((t-w)/.34));r=((t-w)%.34)/.34 if .34<=t-w<1.02 else 1;tagc(v,VW-124,102,f'WEEK {n}',TEAL,104,1.);
            if r<.35:cv2.rectangle(v,(VW-124,int(lp(140,112,r*2))),(VW-20,140),(224,214,196),-1)
        elif t>=s and t<c['know']:tagc(v,VW-124,102,f'WEEK {1 if t<s+.95 else 2}',TEAL,104,ss(t,s,s+.15))
        L_(v,t,'notice','slow','THE CELLS HAVE','TO NOTICE',None,GOLD);L_(v,t,'slow','know','THEY SLOWLY','ADJUST',None,GOLD);L_(v,t,'know','weeks',"WE DON'T KNOW",'EVERY STEP',None,(134,80,180));L_(v,t,'weeks','grass','BUT IT TAKES','WEEKS',None,GOLD)
    elif t<c['so10']:
        a=c['grass'];b=c['every'];e=c['so10']
        if t<b:q=t-a;im=field(t,2.+1.1*q,.10,'dawn',[F_('back',t*1.0,0,3.5-.1*q,112)]);v,p=view(im,*keys(t,[(a,(150,258,1.12)),(b,(150,266,1.24))]))
        else:
            n=int(cl((t-b)/(e-b-.25))*9.999)+1;ph=((t-b)/(e-b-.25)*10)%1;k=.05+.95*(n/10)**1.1
            im=field(t,4.4,k,'dawn',[F_('back',t*1.5,0,lp(3.0,6.2,ph) if n<10 else 3.4,112)],mix=0);f=.80+.20*math.sin(math.pi*ph)
            if n<10:im=u8(im*(f*np.array([1.,.97,1.04])))
            v,p=view(im,*keys(t,[(b,(150,266,1.12)),(e,(150,272,1.16))]));tagc(v,VW-118,28,f'DAY {n}',TEAL,98)
        motes(v,t,24) if False else None
        L_(v,t,'grass','every',"IT'S LIKE WALKING",'IN TALL GRASS',None,GOLD);L_(v,t,'every','path','DO IT','EVERY DAY',None,GOLD);L_(v,t,'path','so10','AND A PATH','APPEARS',None,TEAL)
    elif t<c['alone']:
        a=c['so10'];m_=c['many']
        if t<m_:
            im=field(t,4.4+.9*(t-a),1.,'dawn',[F_('back',t*1.1,0,3.4,112)]);v,p=view(im,*keys(t,[(a,(150,272,1.16)),(m_,(150,262,1.26))]))
            if t>=c['early']:tagc(v,VW-118,28,'DAY 10',TEAL,98,ss(t,c['early'],c['early']+.12))
            if t<c['early']+.1:x=card(v,t-a-.02,"IT DOESN'T",'WORK',40) if t<c['early'] else None;x and cross(v,t-c['isnt'],*x)
            L_(v,t,a+.03,c['early'],"10 DAYS ISN'T",'FAILURE',None,TEAL);L_(v,t,'early','many',"IT'S EARLY",'',None,GOLD)
        else:
            q=t-m_;im=field(t,6.+2.6*q,1.,'dawn',[F_('back',t*1.3,0,3.4,112)],mix=.0);w=ss(q,0,1.6);glow(im,214,140,int(60+110*w),.5+.4*w,(255,240,190),.45);v,p=view(im,*keys(t,[(m_,(150,268,1.12)),(c['alone'],(158,250,1.22))]));hud(v,t,m_,.92,lp(.36,.62,w));n=min(4,2+int(q/.55));tagc(v,14,100,f'WEEK {n}',TEAL,104);L_(v,t,'many','alone','MANY FEEL IT','WITHIN 4 WEEKS',None,TEAL)
    elif t<c['eon']:
        a=c['alone'];k=ss(t,a-.1,a+.9);im=field(t,9.+.35*(t-a),.55,'dawn',[F_('tiny',t*.7,0,7.0,46,0,1.,((50,50,90),.35*k))],wind=1+1.2*k,mix=k*1.01);v,p=view(im,*keys(t,[(a,(150,240,1.50)),(c['eon'],(150,262,1.12))]));L_(v,t,'alone','eon',"DON'T LEAVE HER",'ALONE WITH IT',None,RED)
    elif t<c['young']:
        a=c['eon'];d=c['dark'];jit=ss(t,c['rest'],c['rest']+.3)*(1-ss(t,d,d+.4));im=field(t*1.5,9.,.2,'dusk',(),wind=2.2,tall=1.3);im=u8(im*.8);her(t,im,'turn',eye=.80-.12*ss(t,d,d+.8),worry=1.,gaze=(.13*math.sin(t*7.4)*jit,-.10-.10*ss(t,d,d+.5)),tired=.9,y=int(306+1.6*math.sin(t*15)*jit));v,p=view(im,*keys(t,[(a,(150,240,1.12)),(d,(150,226,1.24)),(c['young'],(150,220,1.40))]));k=.25*ss(t,a,a+.5)+.55*ss(t,d,c['young']-.2);v=shade_in(v,k)
        L_(v,t,'rest','dark','SOME FEEL MORE','RESTLESS',None,GOLD);L_(v,t,'dark','young','OR THOUGHTS GET','DARKER',None,(134,80,180))
    elif t<c['see']:
        a=c['young'];v,p=view(young(t,t-a),*keys(t,[(a,(156,300,1.12)),(c['see'],(166,304,1.30))]));v=shade_in(v,.35);L_(v,t,'young','see','ESPECIALLY','THE YOUNG',None,(134,80,180))
    elif t<c['if_']:
        a=c['see'];im=clinic(t,t-c['ask']+.4);v,p=view(im,*keys(t,[(a,(150,262,1.10)),(c['if_'],(150,246,1.20))]));tagc(v,20,30,'2 WEEKS',TEAL,118,ss(t,a,a+.16));bubble(v,150,130,t-c['ask'],'?');L_(v,t,'see','ask','SEE HER WITHIN','2 WEEKS',None,TEAL);L_(v,t,'ask','if_','AND ASK','',None,TEAL)
    elif t<c['no']:
        a=c['if_'];b=c['call'];im=callp(t,t-a if t<b else .55+(t-b)) if t>=b else callp(t,min(.5,t-a));v,p=view(im,*keys(t,[(a,(150,170,1.5)),(b-.08,(150,172,1.56)),(b+.22,(150,246,1.10)),(c['no'],(150,246,1.13))]));L_(v,t,'if_','call','IF IT GETS DARKER','',None,(134,80,180));L_(v,t,'call','no','CALL FOR HELP','THE SAME DAY',None,RED,380)
    elif t<c['end']:
        a=c['no'];g=c['chg'];k=ss(t,g,g+.6);q=t-a;d0=lp(6.2,5.0,ss(q,0,.9));post=dict(SY['post']);w=.55*min(1,q/.9) if q<.9 else 0
        im=field(t,14.+d0*0+.0*q,1.,'noon',[(None,.75,5.3,62.,post,0),F_('back',t*1.1 if q<.9 else 0,-.30,d0,112),F_('backD',t*1.1+.4 if q<.9 else 0,.22,d0+.05,112)],fork=k,hc=3.3,cx=.55,tall=.50,hw=.42);v,p=view(im,*keys(t,[(a,(150,264,1.12)),(c['right'],(146,256,1.24)),(g,(152,260,1.16)),(c['end'],(166,256,1.16))]))
        L_(v,t,'no','right','NO BETTER AFTER','SIX WEEKS',None,GOLD);L_(v,t,'right','chg','AT THE RIGHT DOSE','',None,GOLD);L_(v,t,'chg','end','CHANGE THE PLAN,','TOGETHER',None,TEAL)
    elif t<c['keep']:
        a=c['end'];o=100*ss(t,a+.32,a+.62);im=boxs(t,lambda n:o if n==11 else 0,(11,0,None));x,y=CX10,CY10;v,p=view(im,*keys(t,[(a,(lp(150,CX10,.7),CY10+20,1.7)),(c['keep'],(CX10-10,CY10+44,2.0))]));L_(v,t,'end','keep','TEN DAYS IN','',None,GOLD)
    else:
        a=c['keep'];s=c['some'];q=t-a;j=ss(t,s-.05,s+.55)
        ox=lp(.27,0,j);F=[F_('solo' if j<1 else 'duo',t*1.1,ox,2.45,176)]
        if 0<j<1:                       # the friend steps in from the right
            D=WK['duo'][int(t*1.1*12)%12];w_=D['m'].shape[1];half=dict(im=D['im'],m=D['m']&(np.arange(w_)[None]>w_*.545));F.append((None,ox+1.3*(1-j),2.44,176,half,0))
        im=field(t,14.-1.0*q,1.,'dawn',F,hc=2.05,cx=float(xp(16.45-q)));v,p=view(im,*keys(t,[(a,(150,266,1.14)),(s,(150,264,1.16)),(LOOP,(150,232,1.34))]));L_(v,t,'keep','some','KEEP WALKING','',None,TEAL);L_(v,t,'some',LOOP,'LET SOMEONE','WALK WITH HER',None,TEAL)
    return cuts(v,t,C,['same','look','one','tab','hrs','why','mood','notice','grass','so10','alone','eon','young','see','if_','no','end','keep'])if t<LOOP-.12 else cuts(v,t,C,[LOOP])
if __name__=='__main__':main('slowwires',frame,DUR,sys.argv)
