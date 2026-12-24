"""A drug can melt the clot. Why does it stay in the box? The blood pressure holds the key."""
import sys;sys.path.insert(0,'/home/claude/px/vid/meltingpatch')
from scen import *
C,DUR=cues('meltingpatch',dict(lung=('clot in his',0,.18),why=('so why',0,-.08),watch=('watch what',0,-.08),wakes=('it wakes',0,-.08),cut=('and they cut',0,.02),shr=('the clot shrinks',0,-.05),but=('but the drug',0,-.08),tear=('everywhere small',0,-.05),small=('small tears',0,.40),use=('by useful',0,-.05),tell=('the scissors',0,-.08),letgo=('so a patch',0,-.08),brain=('and if its',0,-.08),bleed=('he bleeds',0,-.05),
    trial=('in one trial',0,-.08),strain=('the patients',0,-.08),steady=('but steady',0,-.06),without=('without the',0,-.08),two=('two in',0,-.05),witha=('with it',0,-.08),this=('this mans',0,-.06),card=('is holding',0,.12),thin=('so he gets',0,-.08),melt=('it doesnt',0,-.06),stops=('it stops',0,-.06),body=('while his',0,-.06),crash=('and if his',0,-.08),stay=('and stays',0,-.05),right=('then the right',0,-.08),now=('now the clot',0,-.08),open=('open the',0,-.08),same=('same clot',0,-.07),drug=('same drug',0,-.07),key=('the blood pressure',0,-.08)),tail=1.2)
c=C
def hud(v,t,bp,y=26,big=0.):
    """monitor strip, top right"""
    x,w,h=112,147,44;ok=bp>=95;cc=(80,246,170) if ok else (255,186,70) if bp>=88 else (255,84,92);v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y-3:y+h+3,x-3:x+w+3]=(20,16,28);v[y-2:y+h+2,x-2:x+w+2]=(168,178,190) if big<=0 else tuple(int(lp(a,b,big)) for a,b in zip((168,178,190),cc));v[y:y+h,x:x+w]=(8,22,24);v[y:y+h:7,x:x+w]=(12,34,36);txt(v,(x+6,y+5),'BLOOD PRESSURE',SK,(150,206,200))
    a=cl((bp-50)/80.,.14,1);xs=np.arange(x+5,x+80);ph=((t-(x+80-xs)*.018)*1.4)%1;yy=(y+38-20*a*np.exp(-((ph-.25)/.13)**2)-8*a*np.exp(-((ph-.52)/.12)**2)).astype(int);P=[np.stack([xs,yy],1).astype(np.int32)];cv2.polylines(v,P,False,tuple(int(q*.4) for q in cc),3);cv2.polylines(v,P,False,cc,1);txt(v,(x+w-6,y+27),str(int(round(bp))),VT(48) if 0 else VT(32),cc,'rm')
def bpf(t):return float(np.interp(t,[0,c['crash']+.25,c['crash']+.95,c['right'],c['open']+.95,c['open']+.951,DUR],[130,130,78,75,75,130,130]))+(1.4*math.sin(t*2.3) if t<c['crash'] or t>c['key'] else .8*math.sin(t*2.3))
def bpd(t):return round(bpf(t)/1.)
def daynight(v,t,q):
    x,y,w,h=11,26,92,44;n=.5+.5*math.cos(q*6.283);v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y-3:y+h+3,x-3:x+w+3]=(20,16,28);v[y-2:y+h+2,x-2:x+w+2]=(168,178,190);v[y:y+h,x:x+w]=tuple(int(lp(a,b,n)) for a,b in zip((22,22,58),(46,84,126)))
    for s,k in((0,1),(.5,0)):
        u=(q+s+.25)%1*2-.0
        if u<1:
            px,py=int(x+8+(w-16)*u),int(y+34-26*math.sin(math.pi*u));r=7
            for yy in range(max(y,py-r),min(y+h,py+r+1)):
                for xx in range(max(x,px-r),min(x+w,px+r+1)):
                    if (xx-px)**2+(yy-py)**2<=r*r+1 and (k or (xx-px-4)**2+(yy-py+3)**2>36):v[yy,xx]=(255,208,90) if k else (226,232,244)
    v[y+h-7:y+h,x:x+w]=(16,34,30)
WK=[c['wakes']+.30+.09*i for i in range(9)]
BIG.plan(c['cut']+.05,c['shr']-.05,.44,7)
SLO=Clot().plan(c['body']+.1,c['crash']+.5,.50,2)
PA=plug(3).plan(1e8,1.1e8,.0,3)
PB=plug(3).plan(c['letgo']+.02,c['letgo']+.50,.0,3);TL=c['letgo']+.46
PC_=plug(7).plan(c['tell']+.5,c['tell']+2.4,.3,2);BC=Clot().plan(c['tell']+.35,c['tell']+2.0,.5,4)
PH_=[(70,470),(120,505),(60,60)]
CT=np.array([[math.cos(a),math.sin(a)] for a in np.linspace(0,6.283,34,endpoint=False)[np.random.default_rng(2).permutation(34)]])
def clotA(t,sh=1.,wake=WK,drug=c['wakes']-.25):
    im=ARTB.copy();stream(im,t,34,RCO,52,block=(CC,RR*(sh if t<c['shr'] else sh)*(1 if t<c['cut'] else .85)));stream(im,t,int(38*ss(t,drug,drug+.35)),DRG,150,block=(CC,RR*.8),off=50);BIG.draw(im,t,sh);BIG.snippers(im,t,HOME,wake,.98)
    for i,(h,w) in enumerate(zip(HOME[:7],wake)):                     # bead lands, ring of waking
        q=(t-(w-.42))/.42
        if 0<q<1:e=q;M.spr(im,DRG[2],lp(h[0]+30*math.sin(i*2),h[0],e),lp(h[1]+130,h[1],e))
        q=t-w
        if 0<=q<.4:cv2.circle(im,(int(h[0]),int(h[1])),int(6+70*q),(150,236,255) if q<.25 else (70,120,220),2)
    return im
def clotB(t):
    """blood thinner: coats it, nothing melts, nothing joins, the body nibbles"""
    a=c['thin'];k=cl((t-SLO.t0)/(SLO.t1-SLO.t0));f=lp(1,.50,k);im=ARTB.copy();stream(im,t,40,RCO,60,block=(CC,RR*(.3+.7*f)));SLO.draw(im,t,1.,flow=80);tg=CC+CT*RR*(f*1.04+.03);stream(im,t,int(20*ss(t,a,a+.3)),THB,120,block=(CC,RR*f),off=70);arrive(im,t,a-.05,34,THB,tg,dur=.55,gap=.018)
    s=c['stops']                                                   # loose threads and cells come up, slide off the coat
    for i in range(9):
        q=(t-s-.10*i+.25)/.95
        if not 0<q<1:continue
        an=.5+.28*i;g=CC+np.array([math.cos(an)*RR[0],math.sin(an)*RR[1]])*1.12;src=np.array([g[0]*.6+60,560.]);out=g+np.array([math.cos(an)*70,math.sin(an)*40-70])
        p=lp(src,g,ss(q,0,.5)) if q<.5 else lp(g,out,((q-.5)*2)**.8);r=q*5+i;d=np.array([math.cos(r),math.sin(r)])*13;thread(im,p-d,p+d,.25);M.spr(im,RCO[i%8],p[0]+6,p[1]+7)
        if .5<q<.66:cv2.circle(im,(int(g[0]),int(g[1])),int(4+(q-.5)*90),(255,224,120),1)
    if t>c['body']-.4:SLO.snippers(im,t,[(60,440),(232,452)],[c['body']-.3,c['body']-.1],.95)
    return im
def hookhand(im,t,q0,far=1.):
    """shoots in, stops dead a finger from the latch, trembles"""
    q=t-q0;tx,ty=208,343
    if q<.34:u=cl(q/.34)**.8;x,y=lp(322,tx,u),lp(402,ty,u)
    else:z=q-.34;x=tx+9*math.exp(-z*9)*math.sin(z*44)+1.1*math.sin(t*13);y=ty+4*math.exp(-z*9)*math.cos(z*40)+.9*math.sin(t*9)
    handat(im,'reach',x,y,14)
def frame(t):
    t=float(t);p=None
    if t<c['lung']:                                                   # the hand stops
        im=boxscene(t,bpd(t));hookhand(im,t,0);dx,dy=shake(t-.34,5);v,p=view(im,*[i+j for i,j in zip(keys(t,[(0,(166,250,1.12)),(.34,(168,256,1.15)),(c['lung']-.25,(170,254,1.20)),(c['lung'],(130,240,1.5))]),(dx,dy,0))]);LB(v,t,-.6,c['lung']-.05,'THIS DRUG CAN','MELT THE CLOT',None,BLU,28)
    elif t<c['why']:
        a=c['lung'];im=mans(t,'mid');xray(im,t,MCH,58*ss(t,a+.08,a+.34)+1.5*math.sin(t*6));v,p=view(im,*keys(t,[(a,(150,240,1.12)),(c['why']-.2,(150,264,1.30)),(c['why'],(150,280,1.5))]));hud(v,t,bpd(t));LB(v,t,a+.02,c['why']-.05,'THE CLOT','IN HIS LUNG')
    elif t<c['watch']:                                                # hand draws back, the box stays shut
        a=c['why'];im=boxscene(t,bpd(t));q=ss(t,a+.35,a+1.3);handat(im,'open' if q>.4 else 'reach',lp(211,300,q)+1.2*math.sin(t*11),lp(343,420,q),14);v,p=view(im,*keys(t,[(a,(156,254,1.16)),(a+.9,(142,236,1.36)),(c['watch']-.15,(126,232,1.62)),(c['watch'],(118,226,2.1))]));LB(v,t,a+.02,c['watch']-.05,'WHY LEAVE IT','IN THE BOX?',None,GOLD,28)
    elif t<c['wakes']:
        a=c['watch'];im=lungscene(t,1.);v,p=view(im,*keys(t,[(a,(150,260,1.12)),(a+.5,(136,262,1.45)),(c['wakes']-.12,(120,264,2.4)),(c['wakes'],(118,263,3.6))]));hud(v,t,bpd(t));LB(v,t,a+.03,c['wakes']-.08,'WATCH WHAT','IT DOES',None,BLU)
    elif t<c['but']:                                                  # scissors wake, threads snap
        a=c['wakes'];u=c['cut'];s=c['shr'];sh=1-.34*ss(t,s-.05,c['but']);im=clotA(t,sh);v,p=view(im,*keys(t,[(a,(150,330,1.5)),(a+.8,(146,372,1.42)),(u-.15,(142,350,1.40)),(u+.35,(140,310,1.62)),(u+1.4,(158,250,1.66)),(s,(150,262,1.45)),(c['but'],(150,258,1.14))]));hud(v,t,bpd(t));LB(v,t,a+.03,u-.05,'IT WAKES THE',"BODY'S SCISSORS",None,BLU,300 if 0 else 366);LB(v,t,u,s-.05,'THEY CUT','THE THREADS',None,GRN);LB(v,t,s,c['but']-.05,'THE CLOT','SHRINKS',None,GRN)
    elif t<c['small']:                                                # everywhere
        a=c['but'];e=c['tear'];im=np.concatenate([GBG[:46][::-1],glassman(t,t-a+.12)[:-46]],0)
        for i,(x,y) in enumerate(TEARS):
            q=t-e-.06*i
            if q>0 and y<415:
                x,y=int(x),int(y)+46;r=int(5+16*math.exp(-q*7));cv2.circle(im,(x,y),r+1,OLI,1);cv2.circle(im,(x,y),r,(255,222,130),2);M.spr(im,DROPG,x,y)
        v,p=view(im,*keys(t,[(a,(150,236,1.6)),(a+.7,(150,216,1.12)),(e+.1,(150,216,1.13)),(c['small']-.14,(172,246,1.9)),(c['small'],(177,246,3.2))]));hud(v,t,bpd(t));LB(v,t,a+.04,e-.05,'BUT IT GOES','EVERYWHERE',None,BLU);LB(v,t,e+.02,c['small']-.05,'SMALL TEARS','',None,GOLD)
    elif t<c['tell']:
        a=c['small'];e=c['use'];im=patchscene(t,PA,0,home=PH_,wake=[1e9]*3);v,p=view(im,*keys(t,[(a,(196,262,1.9)),(a+.5,(178,262,1.60)),(c['tell'],(186,262,1.95))]));hud(v,t,bpd(t));LB(v,t,a+.02,e-.04,'HELD SHUT','',p(200,250),GOLD);LB(v,t,e,c['tell']-.05,'BY USEFUL CLOTS','',p(200,250),GOLD)
    elif t<c['letgo']:                                                # two clots, side by side
        a=c['tell'];im=ARTB.copy();stream(im,t,30,RCO,60,block=(CC,RR));stream(im,t,16,DRG,140,block=(CC,RR),off=50);BC.draw(im,t);BC.snippers(im,t,[(70,380),(120,400),(190,392),(230,350)],[a-1]*4,.98);im2=patchscene(t,PC_,0,home=[(130,330),(120,200)],wake=[a-1]*2,drug=a-1)
        z=lp(1.5,1.7,ss(t,a,c['letgo']));v1,_=view(im,182,262,z-.38);v1=np.roll(v1,int(66-((150-182)*(z-.38)+135)) if 0 else int(round(70-((150-min(182,300-135/(z-.38)))*(z-.38)+135))),1);v2,_=view(im2,170,262,z);v=v1;o=int(VW*lp(1.02,.5,ss(t,a,a+.22)));d=(np.arange(VW)[None]>=o+(np.arange(VH)[:,None]-240)*.0);sx=np.roll(v2,0,1);k=np.broadcast_to(d,(VH,VW));v[k]=np.roll(v2,int(round(202-((196-170)*z+135))),1)[k]
        if o<VW:v[:,max(0,o-3):o+3]=OLI;v[:,max(0,o-1):o+1]=(246,230,180)
        hud(v,t,bpd(t));LB(v,t,a+.03,c['letgo']-.05,"SCISSORS CAN'T",'TELL THEM APART')
    elif t<c['brain']:
        a=c['letgo'];im=patchscene(t,PB,0,tl=TL,home=[(120,330),(130,190),(110,262)],wake=[a-1]*3,drug=a-1);dx,dy=shake(t-TL,5);v,p=view(im,*[i+j for i,j in zip(keys(t,[(a,(186,262,1.95)),(TL,(190,262,1.80)),(c['brain'],(212,262,1.40))]),(dx,dy,0))]);hud(v,t,bpd(t));LB(v,t,a+.02,c['brain']-.05,'SO A PATCH','LETS GO')
    elif t<c['trial']:
        a=c['brain'];b=c['bleed'];im=headbleed(t,ss(t,b-.25,b+1.1));v,p=view(im,*keys(t,[(a,(150,240,1.12)),(b-.1,(154,216,1.5)),(c['trial'],(158,214,1.72))]));hud(v,t,bpd(t));LB(v,t,a+.03,b-.05,"IF IT'S IN",'THE BRAIN');LB(v,t,b,c['trial']-.05,'HE BLEEDS','THERE',p(*HSP))
    elif c['strain']<=t<c['without']:                                 # strained heart, steady number
        a=c['strain'];s=c['steady'];im=rvheart(t,.16+.08*math.sin(t*3));v,p=view(im,*keys(t,[(a,(144,290,1.30)),(s-.1,(142,286,1.20)),(s+.3,(150,262,1.14)),(c['without'],(150,258,1.12))]));q=.5+.5*math.sin((t-s)*7) if t>s else 0;hud(v,t,bpd(t),26,q);LB(v,t,a+.02,s-.05,'STRAINED HEARTS','',p(120,330),GOLD);LB(v,t,s,c['without']-.05,'BUT STEADY','BLOOD PRESSURE',None,GRN)
    elif t<c['this']:                                                 # 1,000 against 1,000
        v=PBG.copy();k=c['two'];w=c['witha'];t2=c['witha']+.42;na=int(np.clip((t-k-.05)/.22,0,2)) if t>k else 0;nb=int(np.clip((t-w-.12)/.034,0,20)) if t>w else 0;i0=ss(t,c['trial'],c['trial']+.35) if t<c['strain'] else 1;i1=ss(t,c['trial']+.2,c['trial']+.55) if t<c['strain'] else 1
        for y,h,n,nm,ii in((102,HITA,na,'NO DRUG',i0),(238,HITB,nb,'WITH DRUG',i1)):
            x=int(lp(290,10,ii)) if y==102 else int(lp(-290,10,ii));PV=np.zeros((VH,VW+20,3),np.uint8);z=np.zeros((134,VW,3),np.uint8);z[:]=(1,2,3);crowd(z,t,10,30,h,n);z[0:26,7:263]=(20,16,28);z[1:25,8:262]=(26,44,52);txt(z,(14,12),nm,VT(32),(226,240,232) if y==102 else (150,190,255),'lm')
            if (y==102 and t>k) or (y!=102 and t>w):txt(z,(256,12),f'{n}',VT(32),(255,110,110),'rm')
            else:txt(z,(256,12),'1,000',VT(32),(140,190,186),'rm')
            if t>c['strain'] and y!=102 and t<w:z[27:]=np.where((z[27:]!=(1,2,3)).any(-1,keepdims=True),(z[27:]*.55).astype(np.uint8),z[27:])
            off=x-10;yy=y-30;m=(z!=(1,2,3)).any(-1);xs=np.arange(VW);src=xs-off;ok=(src>=0)&(src<VW);v[yy:yy+134][:,xs[ok]]=np.where(m[:,src[ok]][...,None],z[:,src[ok]],v[yy:yy+134][:,xs[ok]])
        hud(v,t,bpd(t),20)
        if t<c['strain']:LB(v,t,c['trial']+.05,c['strain']-.05,'ONE TRIAL','',None,BLU)
        LB(v,t,c['without']+.03,k-.04,'WITHOUT THE DRUG','',None,GRN);LB(v,t,k,w-.05,'TWO IN 1,000','BLED IN THE BRAIN');LB(v,t,w,c['this']-.05,'WITH IT:','TWENTY')
    elif t<c['thin']:                                                 # his pressure holds
        a=c['this'];b=c['card'];im=mans(t,'mid');v,p=view(im,*keys(t,[(a,(150,240,1.12)),(c['thin'],(152,244,1.24))]));hud(v,t,bpd(t),26,.5+.5*math.sin(t*7));LB(v,t,a+.02,b-.03,'HIS PRESSURE','IS HOLDING TOO',None,GRN)
        if t>b:z=card(v,t-b,'BUST EVERY','CLOT',306);cross(v,t-b-.40,*z)
    elif t<c['crash']:
        a=c['thin'];m=c['melt'];s=c['stops'];b=c['body'];im=clotB(t);v,p=view(im,*keys(t,[(a,(150,320,1.12)),(m-.1,(150,276,1.18)),(s-.1,(150,268,1.30)),(s+.3,(172,300,1.42)),(b,(160,290,1.30)),(c['crash'],(150,272,1.14))]));hud(v,t,bpd(t));LB(v,t,a+.02,m-.05,'HE GETS A','BLOOD THINNER',None,GOLD);LB(v,t,m,s-.05,"IT DOESN'T",'MELT THE CLOT',None,GOLD);LB(v,t,s,b-.05,'IT STOPS IT','GROWING',None,GRN);LB(v,t,b,c['crash']-.05,'HIS BODY CLEARS','IT SLOWLY',None,GRN)
        if t>b-.05:daynight(v,t,(t-b)*1.25)
    elif t<c['right']:                                                # pressure crashes, and stays down
        a=c['crash'];s=c['stay'];q=(t-a-.30)/.85;im=mans(t,'mid',talk=False) if q<0 else mans(t,'fall',q) if q<1 else mans(t,'low');v,p=view(im,*keys(t,[(a,(150,240,1.12)),(s,(154,232,1.26)),(c['right'],(156,226,1.40))]));hud(v,t,bpd(t));LB(v,t,a+.03,s-.04,'IF HIS PRESSURE','CRASHES');LB(v,t,s,c['right']-.05,'AND STAYS DOWN','')
        if t>a+.7:edge(v,(190,30,46))
    elif t<c['now']:
        a=c['right'];d=ss(t,a+.1,a+1.15);im=rvheart(t,.15+.95*d+.05*math.sin(t*8),2.1,.9-.35*d,1-.6*d);v,p=view(im,*keys(t,[(a,(150,270,1.14)),(a+.8,(146,290,1.18)),(c['now'],(142,296,1.24))]));hud(v,t,bpd(t));LB(v,t,a+.03,c['now']-.05,'THE RIGHT SIDE','IS FAILING',p(104,330));edge(v,(190,30,46))
    elif t<c['open']:
        a=c['now'];u=t-a-.35;k=-1 if u<0 else -1+2*(1-math.exp(-u*4.2)*math.cos(u*8.5));im=balance(t,k);v,p=view(im,*keys(t,[(a,(150,236,1.12)),(c['open'],(150,232,1.17))]));hud(v,t,bpd(t));LB(v,t,a+.03,c['open']-.05,'NOW THE CLOT IS','USUALLY WORSE')
    elif t<c['same']:                                                 # open the box
        a=c['open'];l=ss(t,a+.06,a+.22);d=ss(t,a+.24,a+.62);im=boxscene(t,75,False,d,l,True)
        if t<a+.30:handat(im,'reach',194+4*l,342+4*l,14-10*l)
        else:q=ss(t,a+.36,a+.78);handat(im,'open' if q<.9 else 'grab',lp(206,150,q),lp(338,214,q),14*(1-q)+4)
        v,p=view(im,*keys(t,[(a,(156,270,1.22)),(a+.45,(150,244,1.14)),(c['same'],(138,226,1.34))]));LB(v,t,a+.03,c['same']-.05,'OPEN THE BOX','',None,GRN,28)
    elif t<c['drug']:
        a=c['same'];im=ARTB.copy();stream(im,t,40,RCO,60,block=(CC,RR));SAME.draw(im,t);v,p=view(im,*keys(t,[(a,(150,262,1.14)),(c['drug'],(150,262,1.26))]));LB(v,t,a+.02,c['drug']-.04,'SAME CLOT','')
    elif t<c['key']:
        a=c['drug'];im=boxscene(t,130);v,p=view(im,*keys(t,[(a,(120,220,2.0)),(c['key'],(122,226,1.75))]));LB(v,t,a+.02,c['key']-.04,'SAME DRUG','',None,BLU)
    else:                                                             # shut, steady; the hand comes again
        a=c['key'];im=boxscene(t if t<DUR-.4 else t-DUR,130 if t>DUR-.4 else bpd(t));x,y,w,h=[int(q) for q in(BX_['lq'][0][0]-5,BX_['lq'][0][1]-6,BX_['lq'][2][0]-BX_['lq'][0][0]+10,BX_['lq'][2][1]-BX_['lq'][0][1]+12)]
        if a+.1<t<DUR-.5:
            q=.5+.5*math.sin((t-a)*7);cv2.polylines(im,[(BX_['lq']+np.array([(-4,-4),(4,-4),(4,4),(-4,4)])).round().astype(np.int32)],True,tuple(int(lp(120,z,q)) for z in(120,255,190)),2)
        if t>DUR-.30:u=ss(t,DUR-.30,DUR);handat(im,'reach',lp(400,322,u),lp(450,402,u),14)
        v,p=view(im,*keys(t,[(a,(150,250,1.14)),(a+.6,(140,282,1.42)),(DUR-.7,(140,284,1.48)),(DUR,(166,250,1.12))]));LB(v,t,a+.02,DUR-.30,'BLOOD PRESSURE','HOLDS THE KEY',None,GRN,28)
    return cuts(v,t,C,['lung','why','watch','wakes','but','small','tell','letgo','brain','trial','strain','without','this','thin','crash','right','now','open','same','drug','key'])
SAME=Clot().plan(1e8,1.1e8,.4,1)
DROPG=ball(3.4,'4a1008 8a2a18 d06a3c f0b070 ffe8b8 ffffff',(40,10,8))
PBG=ramp(np.clip(.34+.10*noise(VH,VW,24,8)+.16*(1-np.arange(VH)[:,None]/VH)*np.ones((1,VW)),0,.99),hx('081210 0e2420 183a32 265648 3a7660'),.9).astype(np.uint8)
if __name__=='__main__':main('meltingpatch',frame,DUR,sys.argv)
