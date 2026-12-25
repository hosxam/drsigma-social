"""Her acid is in the bucket, so the alkali stays behind in her blood."""
import sys;sys.path[:0]=['/home/claude/px/vid/acidbucket','/home/claude/px']
from scen import *
C,DUR=cues('acidbucket',dict(beside=('beside her',0,-.05),what=('so what',0,-.08),blood1=('to her blood',0,-.10),nine=('shes nine',0,-.08),meal=('she cant keep',0,-.08),weight=('and shes losing',0,-.05),just=('this isnt',0,-.08),hyper=('its hyperemesis',0,-.06),sto=('your stomach',0,-.10),every=('and for',0,-.06),sends=('it sends',0,-.06),into=('into your',0,-.05),later=('later in',0,-.10),meet=('the two',0,-.05),cancel=('and cancel',0,-.05),but=('but her',0,-.08),stays=('so the alkali',0,-.08),after=('bucket after',0,-.08),turns=('her blood turns',0,-.08),dry=('and shes drying',0,-.08),kid=('so her',0,-.08),cling=('cling',0,-.05),price=('the price',0,-.08),potas=('potassium',0,-.05),leaves=('it leaves',0,-.08),weak=('and her muscles',0,-.08),give=('so give',0,-.08),vein=('into the vein',0,-.05),withk=('with potassium',0,-.08),guided=('guided',0,-.08),thia=('and give',0,-.08),hardly=('shes hardly',0,-.08),without=('and without',0,-.08),goes=('it goes',0,-.08),sugar=('before any',0,-.05),med=('then medicine',0,-.08),now=('now the',0,-.08),empty=('empty',0,-.05),finds=('and her blood',0,-.08),bal=('balance',0,-.05)),tail=1.05)
c=C;LOOP=DUR-.48
def lb(v,t,a,b,s1,s2='',ptr=None,acc=RED,y=366):LB(v,t,a,b-.03,s1,s2,ptr,acc,y)
def redge(v,t,k=1.):
    e=(BM[:VH,:VW]<.34*k*(.75+.25*math.sin(t*5)))&((np.abs(np.arange(VW)-VW/2)>VW/2-12)[None]|(np.abs(np.arange(VH)-VH/2)>VH/2-12)[:,None]);v[e]=(224,40,50)
SEQ=[(.42,-.2),(.70,.35),(.96,-.5),(1.22,.1),(1.50,.5),(1.76,-.25),(2.05,.2),(2.32,-.4)]
def LV(t):return keys(t,[(0,(.0,)),(.38,(.0,)),(.60,(.52,)),(c['what'],(.72,)),(c['but'],(.80,)),(c['stays'],(.90,)),(99,(.90,))])[0]
def ph(t):return keys(t,[(0,(.08,)),(c['stays']+.2,(.08,)),(c['after'],(.42,)),(c['dry'],(.90,)),(c['vein'],(.90,)),(c['thia'],(.62,)),(c['med'],(.50,)),(c['finds'],(.34,)),(c['bal']+.1,(.06,)),(99,(.06,))])[0]
def kl(t):return keys(t,[(0,(.86,)),(c['potas'],(.86,)),(c['leaves'],(.60,)),(c['weak'],(.36,)),(c['weak']+.9,(.20,)),(c['withk']+.2,(.20,)),(c['thia'],(.55,)),(c['now'],(.78,)),(99,(.90,))])[0]
def falls(q):
    """lift height of the bucket while it is being put down hard; q seconds from the start of the drop"""
    if q<0:return 1.
    if q<.20:return 1-(q/.20)**2
    if q<.34:return .10*math.sin((q-.20)/.14*math.pi)
    return 0.
def closeb(t,lv,q,seq=(),g=1.):
    im=bucket_room(BUC[0],BUC[1],t,lv,88*falls(q),g,seq,.42,1.25)
    if .20<=q<.7:
        z=(q-.20)/.5;x,y=BUC[0]['bc'][0][:2]
        for i in range(18):a=i*.349;R=70+46*z;r=int(5*(1-z)+1);cv2.circle(im,(int(x+R*math.cos(a)*1.15),int(y+R*.42*math.sin(a)-10*z)),r,(226,190,160),-1) if math.sin(a)>-.3 else None
    return im
def armi(t,k):return ARM[int(cl(round(k*6),0,6))]
def PAIRS():
    a=c['every'];s=c['sends'];return [(a+.62,12),(s+.95,9),(s+1.75,9),(s+2.5,8)]
PRS=PAIRS()
def frame(t):
    t=float(t)
    if t<1.12 or t>=LOOP:                                   # ---- the bucket is set down hard, acid drips in
        q=t+.02 if t<LOOP else t-DUR+.02-.0;lv=LV(t) if t<LOOP else 0.;h=0 if t>=LOOP else math.exp(-max(0,t-.18)*9)*(t>.18)
        if t>=LOOP:
            u=ss(t,LOOP+.08,DUR-.02);im=bucket_room(BUC[0],BUC[1],t,0.,88*u,0.,(),.42,1.25);cz=keys(t,[(LOOP,(150,262,1.30)),(DUR,(150,250,1.16))])
        else:im=closeb(t,lv,q,SEQ);cz=keys(t,[(0,(150,250,1.16)),(.2,(150,262,1.24)),(1.12,(150,250,1.42))])
        v,p=view(im,cz[0]+3*h*math.sin(t*70),cz[1]+5*h*math.cos(t*61),cz[2])
        if t<LOOP:lb(v,t,.04,c['beside']+.0 if False else 1.10,'HER BUCKET','FILLS WITH ACID',None,LIM)
    elif t<c['what']:                                       # ---- beside her bed
        a=1.12;im=bucket_room(WIDE[2 if (t+.35)%2.2<.12 else 0],WIDE[1],t,LV(t),0,1.,SEQ,.42,.55,300);dustmote(im,t);v,p=view(im,*keys(t,[(a,(134,274,1.14)),(c['what'],(130,266,1.20))]));lb(v,t,.04,c['what'],'HER BUCKET','FILLS WITH ACID',None,LIM,40)
    elif t<c['blood1']:                                     # ---- so what is that doing
        a=c['what'];im=face(t,0,blink(t,.62),1.,(.05,-.1),0.,.62,1.,1.5*math.sin(t*2.4));v,p=view(im,*keys(t,[(a,(150,226,1.16)),(c['blood1'],(148,216,1.30))]));lb(v,t,a+.02,c['blood1'],'WHAT DOES THAT','DO TO HER BLOOD?')
    elif t<c['nine']:
        a=c['blood1'];im=vessel(t,0.);v,p=view(im,*keys(t,[(a,(150,250,1.7)),(c['nine'],(150,262,1.2))]));lb(v,t,a-.6,c['nine'],'WHAT DOES THAT','DO TO HER BLOOD?')
    elif t<c['meal']:                                       # ---- nine weeks
        a=c['nine'];im=bucket_room(WIDE[0],WIDE[1],t,.62,0,1.,(),.42,.55,300);dustmote(im,t);v,p=view(im,*keys(t,[(a,(120,230,1.35)),(c['meal'],(112,216,1.75))]))
        n=1+int(cl((t-a-.12)/.075,0,8));y=int(lp(-60,28,ss(t,a,a+.16)))
        if y>=0:
            panel(v,y,56,(244,196,60));txt(v,(17,y+3),'WEEK',VT(32),(238,238,226));txt(v,(252,y+3),str(n),VT(32),(255,220,110),'ra')
            for i in range(9):x=17+i*26;v[y+34:y+48,x:x+23]=(244,196,60) if i<n else (44,46,72)
        lb(v,t,a+.02,c['meal'],'NINE WEEKS','PREGNANT',None,GOLD)
    elif t<c['weight']:                                     # ---- the plate goes away untouched
        a=c['meal'];im=CLOTH.copy();q=ss(t,a+.55,c['weight']+.05);x=150+230*q**1.4;P_(im,'plate',x,232+6*math.sin(q*3),1.12,-9*q);v,p=view(im,*keys(t,[(a,(150,236,1.42)),(a+.5,(150,238,1.22)),(c['weight'],(150,240,1.14))]));lb(v,t,a+.02,c['weight'],"SHE CAN'T KEEP",'A MEAL DOWN')
    elif t<c['just']:                                       # ---- losing weight
        a=c['weight'];im=TILE.copy();P_(im,'wsc',150,250,1.10);o=PR['wsc'];h,w=o['m'].shape;f=lambda P:np.array([(P[0]-w/2)*1.10+150,(P[1]-h/2)*1.10+250]);c0,cx_,cy_=[f(P) for P in o['dial']]
        for i in range(24):an=i*6.2832/24;d1=(cx_-c0)*math.cos(an)+(cy_-c0)*math.sin(an);p0,p1=c0+d1*.95,c0+d1*(.72 if i%6==0 else .84);cv2.line(im,tuple(int(z) for z in p0),tuple(int(z) for z in p1),(40,46,70),1)
        an=math.radians(lp(35,150,ss(t,a+.10,c['just']-.1))+3*math.sin(t*16));d1=(cx_-c0)*math.cos(an)+(cy_-c0)*math.sin(an);e=c0+d1*.86;cv2.line(im,tuple(int(z) for z in c0-d1*.2),tuple(int(z) for z in e),(210,30,50),3);cv2.circle(im,tuple(int(z) for z in c0),4,(40,20,30),-1)
        v,p=view(im,*keys(t,[(a,(150,236,1.2)),(c['just'],(150,196,2.0))]));lb(v,t,a+.02,c['just'],"SHE'S LOSING",'WEIGHT')
        x,y=214,60;dy=int(4*math.sin(t*9));P=np.array([(x-6,y-18+dy),(x+6,y-18+dy),(x+6,y+2+dy),(x+15,y+2+dy),(x,y+20+dy),(x-15,y+2+dy),(x-6,y+2+dy)],np.int32);cv2.fillPoly(v,[P],(226,40,60));cv2.polylines(v,[P],True,(20,8,20),2)
    elif t<c['hyper']:                                      # ---- not just morning sickness
        a=c['just'];im=bucket_room(WIDE[0],WIDE[1],t,.70,0,1.,(),.42,.55,300);v,p=view(im,*keys(t,[(a,(130,268,1.14)),(c['hyper'],(128,262,1.18))]));B=card(v,t-a,'JUST MORNING','SICKNESS',28);cross(v,t-a-.62,*B)
    elif t<c['sto']:                                        # ---- hyperemesis
        a=c['hyper'];im=face(t,1,blink(t,.55),1.,(0,-.15),0.,.7,1.,2*math.sin(t*2.6));v,p=view(im,*keys(t,[(a,(150,224,1.25)),(c['sto'],(150,214,1.42))]));lb(v,t,a+.02,c['sto'],"IT'S",'HYPEREMESIS');redge(v,t)
    elif t<c['every']:                                      # ---- the stomach makes acid
        a=c['sto'];im=stomach(t,lp(.18,.50,ss(t,a,c['every'])));v,p=view(im,*keys(t,[(a,(150,240,1.12)),(a+.7,(190,224,1.30)),(c['every'],(262,214,3.0))]));lb(v,t,a+.02,c['every'],'YOUR STOMACH','MAKES ACID',None,LIM)
    elif t<c['later']:                                      # ---- one drop up, one drop down
        a=c['every'];s=c['sends'];i=c['into'];im=cell(t,PRS);v,p=view(im,*keys(t,[(a,(150,190,2.0)),(a+.6,(150,176,1.62)),(s-.05,(150,160,1.55)),(s+.55,(150,240,1.42)),(i+.1,(160,330,1.62)),(c['later'],(150,262,1.14))]))
        ts=PRS[0][0];q=t-ts
        if .35<q and t<s-.06:X0,Y0=p(150,lp(192,78,ss(q,0,.75)));tag(v,X0+62,Y0-14,'ACID',(104,150,24))
        if s+.0<t<c['later']:
            u=ss(q,.10,1.15);xb=150+max(0,q-1.15)*46;X0,Y0=p(min(xb,214),lp(200,366,u));
            if t<i+.55:tag(v,X0+68 if X0<150 else X0-70,Y0-14,'ALKALI',(48,88,210))
        lb(v,t,a+.02,s,'FOR EVERY DROP','OF ACID',None,LIM,366);lb(v,t,s,i,'ONE DROP OF','ALKALI',None,BLU,366 if False else 40);lb(v,t,i,c['later'],'GOES INTO','YOUR BLOOD',None,BLU,40)
    elif t<c['but']:                                        # ---- they meet and cancel out
        a=c['later'];m=c['meet'];im=gut(t,a);v,p=view(im,*keys(t,[(a,(150,190,1.14)),(m,(130,214,1.32)),(c['cancel'],(124,250,1.62)),(c['but'],(140,300,1.24))]));hud(v,t,a+.1,ph(t));lb(v,t,a+.02,m,'LATER,','IN THE GUT',None,GOLD);lb(v,t,m,c['cancel'],'THEY MEET','AGAIN',None,GOLD);lb(v,t,c['cancel'],c['but'],'AND CANCEL OUT','',None,GRN)
    elif t<c['stays']:                                      # ---- but hers is in the bucket
        a=c['but'];im=bucket_room(BUC[0],BUC[1],t,LV(t),0,1.,[(a+.25+i*.27,(-.4,.3,-.1,.5,-.3)[i%5]) for i in range(5)],.42,1.25);v,p=view(im,*keys(t,[(a,(150,226,1.7)),(c['stays'],(150,240,1.26))]));lb(v,t,a+.02,c['stays'],'BUT HER ACID','IS IN THE BUCKET',None,LIM)
    elif t<c['after']:                                      # ---- so the alkali stays behind
        a=c['stays'];im=vessel(t,lp(.10,1.,ss(t,a,c['after'])));v,p=view(im,*keys(t,[(a,(150,250,1.14)),(c['after'],(150,262,1.36))]));sh=int(lp(0,150,ss(t,a-.12,a+.22)))
        b=bucket_room(BUC[0],BUC[1],t,.9,0,1.,(),.42,1.);bv,_=view(b,150,206,1.16);k=min(sh,150);v[:k]=bv[70:70+k] if k else v[:k];v[k:k+4]=(255,246,220);v[k+4:k+6]=(14,10,24)
        if k>140:tag(v,216,112,'ACID',(104,150,24));tag(v,44,164,'ALKALI',(48,88,210)) if t>a+.3 else None
        lb(v,t,a+.02,c['after'],'SO THE ALKALI','STAYS BEHIND',None,BLU)
    elif t<c['turns']:                                      # ---- bucket after bucket
        a=c['after'];im=DESK.copy();o=BUC[0]
        b=bucket_room(o,BUC[1],t,.9,0,1.,(),.42,1.);m=o['bk']
        for i,(x,y,s) in enumerate(((84,250,.52),(214,262,.56),(150,340,.70))):
            q=t-a-.02-i*.17
            if q>-.1:h=120*(1-cl((q+.1)/.12)**2);z=np.zeros_like(im);k=put(z,b,m,x+6,y+8+(262-240)*s,s);im[k]=(im[k]*.55).astype(np.uint8);put(im,b,m,x,y-h,s)
        v,p=view(im,*keys(t,[(a,(150,262,1.12)),(c['turns'],(150,268,1.2))]));hud(v,t,0,ph(t));lb(v,t,a+.02,c['turns'],'BUCKET','AFTER BUCKET',None,LIM)
    elif t<c['dry']:                                        # ---- the balance tips
        a=c['turns'];k=ss(t,a+.05,a+.95);w=math.exp(-max(0,t-a-.95)*3)*math.sin((t-a-.95)*12)*3 if t>a+.95 else 0;im=DESKB.copy();scale_(im,t,15*k+w,150,270,.72,4 if k<.4 else 2,int(lp(4,9,k)));v,p=view(im,*keys(t,[(a,(150,244,1.12)),(c['dry'],(156,250,1.16))]));hud(v,t,0,ph(t));lb(v,t,a+.02,c['dry'],'HER BLOOD TURNS','ALKALINE',None,BLU)
        tag(v,46,330,'ACID',(104,150,24));tag(v,214,330,'ALKALI',(48,88,210))
    elif t<c['kid']:                                        # ---- drying out
        a=c['dry'];im=face(t,1,.30,1.,(0,-.2),0.,.7,0.,0);dry(im,t,t-a);v,p=view(im,*keys(t,[(a,(146,250,1.45)),(c['kid'],(144,276,1.95))]));lb(v,t,a+.02,c['kid'],"SHE'S DRYING",'OUT',None,BLU)
    elif t<c['cling']:                                      # ---- to the kidneys
        a=c['kid'];im=kidneys(t,0.,1);v,p=view(im,*keys(t,[(a,(150,190,1.14)),(c['cling'],(226,146,2.4))]));lb(v,t,a+.02,c['cling']+.0,'SO HER KIDNEYS','',None,GOLD)
    elif t<c['leaves']:                                     # ---- cling to salt and water; the price
        a=c['cling'];b=c['price'];im=tubule(t,1.,ss(t,b,b+.2));v,p=view(im,*keys(t,[(a,(160,184,1.5)),(b-.1,(166,190,1.42)),(b+.5,(160,330,1.5)),(c['leaves'],(150,340,1.36))]));hud(v,t,0,ph(t),kl(t))
        if t<b:garrow(v,p,0,True,t,(120,240,180));garrow(v,p,1,True,t,(120,240,180))
        else:garrow(v,p,2,False,t,(230,150,255))
        lb(v,t,a+.02,b,'CLING TO','SALT AND WATER',None,GRN);lb(v,t,b,c['leaves'],'THE PRICE IS','POTASSIUM' if t>c['potas']-.35 else '',None,VIO)
    elif t<c['weak']:                                       # ---- it leaves in her urine
        a=c['leaves'];im=kidneys(t,1.);v,p=view(im,*keys(t,[(a,(150,190,1.14)),(c['weak'],(146,372,1.75))]));hud(v,t,0,ph(t),kl(t));lb(v,t,a+.02,c['weak'],'IT LEAVES','IN HER URINE',None,VIO)
    elif t<c['give']:                                       # ---- her arm sinks
        a=c['weak'];k=1-ss(t,a+.25,a+.95)+.06*math.sin(t*28)*(t<a+.5);im=flat(armi(t,k),.42,.45);o=armi(t,k);im[o['sky']]=o['skyim'][o['sky']];dustmote(im,t);v,p=view(im,*keys(t,[(a,(110,240,1.45)),(c['give'],(110,262,1.38))]));hud(v,t,0,ph(t),kl(t));lb(v,t,a+.02,c['give'],'HER MUSCLES','GO WEAK');redge(v,t)
    elif t<c['guided']:                                     # ---- 1. salt water with potassium, into the vein
        a=c['give'];b=c['vein'];w=c['withk']
        if b<=t<w:im=vessel(t,.62,ss(t,b,b+.4));v,p=view(im,*keys(t,[(b,(150,240,1.3)),(w,(150,270,1.16))]));hud(v,t,0,ph(t),kl(t));lb(v,t,b,w,'INTO THE VEIN','',None,BLU)
        else:
            im=DESKB.copy();im[Y>330]=bgd('0a1430 122248 1c3464 2a4c82 3c68a0',5,(150,190,150))[Y>330];dy=0 if t>=w else -240*(1-ss(t,a,a+.24));sw=1.6*math.sin(t*2.2);X0,Y0=140+sw,176+dy;Z=.80;cv2.line(im,(int(X0),0),(int(X0),int(Y0-112)),(190,204,220),3);P_(im,'bagK',X0,Y0,Z,sw*.5)
            txt(im,(int(X0)-4,int(Y0-30)),'SALT',VT(32),(24,60,120),'mm');txt(im,(int(X0)-4,int(Y0-9)),'WATER',VT(32),(24,60,120),'mm')
            if t>=w:
                txt(im,(int(X0)-4,int(Y0+13)),'+ K',VT(32),(130,40,190),'mm') if t>w+.25 else None
                for i in range(12):
                    q=(t*.55+i*.083)%1;x=X0+46*math.sin(i*2.3);y=Y0+80-20*q-(i%3)*14;put_s(im,KA,5,x,y) if q<ss(t,w,w+.4) and (abs(x-X0)>44 or y>Y0+34) else None
            x1=X0+18;cv2.line(im,(int(x1),int(Y0+110)),(int(x1),int(Y0+136)),(170,200,226),4);P_(im,'chamb',x1,Y0+172,.60);u=(t*2.1)%1
            put_s(im,WA,4,x1,lp(Y0+152,Y0+184,u*u));k=(np.abs(X-x1)<14)&(Y>Y0+186)&(Y<Y0+206);im[k]=np.clip(im[k]*.55+np.array([30,90,150])*.6,0,255).astype(np.uint8);q_=[np.round(bez([(x1,Y0+232),(x1+4,Y0+290),(x1-70,Y0+300),(x1-40,Y0+350),(x1+90,Y0+380)],20)).astype(np.int32)];[cv2.polylines(im,q_,False,cc,ww) for cc,ww in(((14,20,36),6),((170,214,236),4),((250,255,255),1))]
            v,p=view(im,*keys(t,[(a,(146,226,1.12)),(b,(146,220,1.16)),(w,(146,190,1.5)),(c['guided'],(146,190,1.66))]));hud(v,t,0,ph(t),kl(t)) if t>=w+9 else None;order(v,t,a+.05,1);lb(v,t,a+.02,b,'GIVE HER','SALT WATER',None,BLU);lb(v,t,w,c['guided'],'WITH POTASSIUM','IN IT',None,VIO)
    elif t<c['thia']:                                       # ---- guided by blood tests
        a=c['guided'];im=DESK.copy();P_(im,'tubes',150,300,1.05);v,p=view(im,*keys(t,[(a,(150,270,1.5)),(c['thia'],(150,262,1.16))]));hud(v,t,0,ph(t),kl(t));lb(v,t,a+.02,c['thia'],'GUIDED BY','HER BLOOD TESTS',None,GOLD)
        x=int(lp(44,226,ss(t,a+.15,c['thia']-.15)));v[118:352,x:x+2]=np.clip(v[118:352,x:x+2].astype(int)+90,0,255);
    elif t<c['hardly']:                                     # ---- 2. thiamine
        a=c['thia'];im=DESKG.copy();h=130*(1-cl((t-a)/.2)**2);P_(im,'thia',150,262-h,1.05);txt(im,(151,int(284-h)),'THIAMINE',VT(32),(120,50,10),'mm');v,p=view(im,*keys(t,[(a,(150,250,1.18)),(c['hardly'],(150,262,1.45))]));order(v,t,0,2,1);lb(v,t,a+.02,c['hardly'],'GIVE THIAMINE','',None,GOLD)
    elif t<c['without']:                                    # ---- hardly eaten
        a=c['hardly'];im=(CLOTH*.72).astype(np.uint8);P_(im,'plate',150,236,1.12);v,p=view(im,*keys(t,[(a,(150,240,1.14)),(c['without'],(150,234,1.5))]));order(v,t,0,2,1);lb(v,t,a+.02,c['without'],"SHE'S HARDLY",'EATEN',None,GOLD)
    elif t<c['goes']:                                       # ---- the brain
        a=c['without'];r=ss(t,a+.2,c['goes']-.5);im=brain(t,r);v,p=view(im,*keys(t,[(a,(160,262,1.12)),(c['goes'],(158,262,1.34))]));order(v,t,0,2,1);lb(v,t,a+.02,c['goes'],'WITHOUT IT, HER','BRAIN IS AT RISK');redge(v,t,r)
    elif t<c['med']:                                        # ---- before any sugar
        a=c['goes'];s=c['sugar'];im=PINK.copy();k=ss(t,s-.05,s+.35);xs=lp(400,220,k)+3*math.sin(t*14)*(t>s+.35)*math.exp(-(t-s-.35)*4 if t>s+.35 else 0)
        if k>0:P_(im,'sugar',xs,218,.92);txt(im,(int(xs)+2,204),'SUGAR',VT(32),(140,30,90),'mm')
        xv=lp(150,98,ss(t,s-.1,s+.25));P_(im,'thia',xv,286,.86);txt(im,(int(xv)+1,306),'THIAMINE',VT(32),(120,50,10),'mm')
        if k>.3:                                             # a barrier holds the sugar back
            u=ss(t,s+.12,s+.34);y=int(lp(120,276,u));x0,x1=164,298;im[y+3:y+21,x0+3:x1]=(im[y+3:y+21,x0+3:x1]*.5).astype(np.uint8);z=im[y:y+18,x0:x1];z[:]=np.where((((X[y:y+18,x0:x1]+Y[y:y+18,x0:x1])//13)%2==0)[...,None],(226,44,60),(250,244,236));im[y:y+2,x0:x1]=(255,200,200);im[y+16:y+18,x0:x1]=(90,20,40);im[100:400,x0-5:x0+5]=(210,216,228);im[100:400,x0+3:x0+5]=(120,126,150)
        v,p=view(im,*keys(t,[(a,(150,268,1.5)),(s-.05,(156,264,1.17)),(c['med'],(156,250,1.12))]));order(v,t,0,2,1);lb(v,t,a+.02,s,'IT GOES IN','FIRST',None,GOLD);lb(v,t,s,c['med'],'BEFORE','ANY SUGAR',None,RED)
        if t>s+.3:X0,Y0=p(98,196);tag(v,X0,Y0-22,'1ST',(206,140,24));tag(v,p(216,0)[0],68,'WAIT',(200,40,60))
    elif t<c['now']:                                        # ---- 3. medicine for the vomiting
        a=c['med'];im=DESKB.copy();h=120*(1-cl((t-a)/.18)**2);P_(im,'box',150,270-h,.94);txt(im,(143,int(246-h)),'STOPS',VT(32),(20,80,90),'mm');txt(im,(143,int(266-h)),'VOMITING',VT(32),(20,80,90),'mm');v,p=view(im,*keys(t,[(a,(150,250,1.14)),(c['now'],(146,262,1.24))]));order(v,t,0,3,2);lb(v,t,a+.02,c['now'],'THEN MEDICINE','FOR THE VOMITING',None,GRN)
    elif t<c['finds']:                                      # ---- the bucket stays empty
        a=c['now'];e=c['empty']
        if t<e-.1:im=bucket_room(WIDE[3],WIDE[4],t,0.,0,0.,(),.5,.55,300);dustmote(im,t);v,p=view(im,*keys(t,[(a,(118,300,1.14)),(e-.1,(80,404,1.9))]))
        else:im=bucket_room(BUC[0],BUC[1],t,0.,0,0.,(),.5,1.25);v,p=view(im,*keys(t,[(e-.1,(150,250,1.2)),(c['finds'],(150,226,1.6))]))
        lb(v,t,a+.02,c['finds'],'NOW THE BUCKET','STAYS EMPTY',None,GRN,40 if t<e-.1 else 366)
    else:                                                   # ---- level again
        a=c['finds'];k=1-ss(t,a+.05,c['bal']+.15);w=math.exp(-max(0,t-c['bal']-.15)*3)*math.sin((t-c['bal']-.15)*12)*3 if t>c['bal']+.15 else 0;im=DESKG.copy();scale_(im,t,15*k+w,150,270,.72,int(lp(5,2,k)),int(lp(5,9,k)));v,p=view(im,*keys(t,[(a,(156,250,1.16)),(LOOP,(150,240,1.12))]));hud(v,t,0,ph(t),kl(t));lb(v,t,a+.02,LOOP,'HER BLOOD FINDS','ITS BALANCE',None,GRN)
    return cuts(v,t,C,[1.12,'what','blood1','nine','meal','weight','just','hyper','sto','every','later','but','stays','after','turns','dry','kid','cling','leaves','weak','give','vein','withk','guided','thia','hardly','without','goes','med','now',c['empty']-.1,'finds',LOOP])
CUTL=[1.12,'what','blood1','nine','meal','weight','just','hyper','sto','every','later','but','stays','after','turns','dry','kid','cling','leaves','weak','give','vein','withk','guided','thia','hardly','without','goes','med','now','finds']
if __name__=='__main__':main('acidbucket',frame,DUR,sys.argv)
