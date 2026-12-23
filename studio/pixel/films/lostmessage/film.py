import sys;sys.path.insert(0,'/home/claude/px');sys.path.insert(0,'/home/claude/px/vid/lostmessage')
from scen import *
C,DUR=cues('lostmessage',dict(sun=('by sunday',0,-.10),sev=('seven',0,-.05),day=('a day',0,-.02),what=('whats the',0,-.10),under=('under the',0,-.12),hang=('hangs a',0,-.05),size=('the size',0,-.05),pea=('pea',0,-.12),all=('all day',0,-.12),send=('it sends',0,-.05),kid=('the kidneys',0,-.08),keep=('keep the',0,-.12),horm=('its a',0,-.08),vaso=('vasopressin',0,-.05),arr=('when it',0,-.12),opens=('opens tiny',0,-.05),pull=('and pulls',0,-.05),blow=('but the',0,-.12),shook=('shook that',0,-.06),stop=('and the messages',0,-.10),stopd=('stopped',0,-.05),so=('so the',0,-.12),shut=('shut',0,-.10),run=('the water',1,-.05),out=('and out',0,-.10),pale=('as pale',0,-.05),salt=('the salt',0,-.12),na=('and the sodium',0,-.06),climb=('climbs',0,-.05),too=('is he',0,-.12),then=('then his',0,-.06),his=('his',3,-.10),drink=('hes drinking',0,-.10),chk=('so check',0,-.12),sug=('sugar',0,-.05),sod=('the sodium',1,-.04),strong=('and how',0,-.05),send2=('then send',0,-.12),desm=('its called',0,-.10),keepc=('and keep',0,-.12),bec=('because too',0,-.06),holds=('holds too',0,-.05),start=('it started',0,-.12),kidn=('his kidneys',0,-.10),wait=('waiting for',0,-.05)),tail=1.05)
c=C;TL=(20,150,138);HOT=(236,84,58);PUR=(130,90,220);BL=(60,150,230)
END=DUR-.72
CK=['sun','what','under','size','kid','keep','arr','blow','so','out','salt','too','then','drink','chk','send2','start','kidn',END]
IMP=.34
def U(t,a,b):return ss(t,a,b)
def hud7(v,t,n,t0):
    """count of full jugs"""
    if t<t0:return
    y=int(lp(-60,28,ss(t,t0,t0+.15)));x,w,h=172,84,46
    if y<0:return
    v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y-1:y+h+1,x-1:x+w+1]=(12,10,20);v[y:y+h,x:x+w]=(24,28,52);v[y:y+3,x:x+w]=(252,232,120);txt(v,(x+w//2,y+26),f'{n} L',VT(48),(255,244,170),'mm')
def cal(v,t,t0,d,x=14,y=28):
    if t<t0:return
    y=int(lp(-60,y,ss(t,t0,t0+.15)));w,h=68,52
    if y<0:return
    v[y+3:y+h+3,x+3:x+w+3]=(8,6,12);v[y-1:y+h+1,x-1:x+w+1]=(18,14,24);v[y:y+h,x:x+w]=(246,240,224);v[y:y+15,x:x+w]=(214,48,58);v[y:y+2,x:x+w]=(255,130,120)
    for a in(14,w-16):v[y-4:y+7,x+a:x+a+3]=(230,230,238)
    txt(v,(x+w//2+1,y+34),d,VT(32),(24,20,34),'mm')
def tagb(v,x,y,s,col):
    w=int(VT(32).getlength(s))+14;x=int(cl(x,14+w//2,VW-14-w//2));x0=x-w//2;v[y+3:y+33,x0+3:x0+w+3]=(6,6,10);v[y:y+30,x0:x0+w]=(16,18,34);v[y:y+2,x0:x0+w]=col;txt(v,(x+1,y+16),s,VT(32),(246,240,226),'mm')
def burst(im,x,y,q,n=11):
    if not 0<=q<.36:return
    for i in range(n):
        a=pi+pi*i/(n-1);r0=20+46*ss(q,0,.2);r1=r0+20*(1-ss(q,.05,.34));p=[(int(x+r*cos(a)*1.25),int(y+r*sin(a)*.7)) for r in(r0,r1)];cv2.line(im,*p,(60,16,30),4);cv2.line(im,*p,(255,246,190) if i%2 else (255,150,80),2)
    r=np.random.default_rng(3)
    for i in range(22):
        a=r.uniform(pi,2*pi);s=r.uniform(60,190);X=int(x+cos(a)*s*q);Y=int(y+sin(a)*s*q*.8+260*q*q)
        if 2<X<W-3 and 2<Y<H-3:im[Y:Y+3,X:X+3]=(255,250,230)
FL_=352                                              # helmet centre when it rests on the floor
def helpath(t):
    """x,y,angle,scale of the falling helmet; t=0 is the first frame"""
    if t<IMP:u=(t+.16)/(IMP+.16);return 224-46*u,95+(FL_-95)*u**2,-40+200*u,.62+.32*u
    q=t-IMP
    if q<.42:u=q/.42;return 178-40*u,FL_-62*4*u*(1-u),160+130*u,.94
    q-=.42
    if q<.24:u=q/.24;return 138-16*u,FL_-17*4*u*(1-u),290+50*u,.94
    q-=.24;return 122-14*(1-math.exp(-q*3)),FL_+2,340+20*(1-math.exp(-q*4))+5*sin(q*9)*math.exp(-q*3),.94
def helmsh(im,x,y,sc):
    h=max(0,FL_-y);rx=46-h*.09;shadow(im,x+8,FL_+38,max(14,rx),max(4,rx*.18),.62)
def frame(t):
    bl=(t%2.9)<.12
    if t<c['sun']:
        im=hallW(t);x,y,a,s=helpath(t);helmsh(im,x,y,s);helm(im,x,y,a,s);burst(im,178,FL_+34,t-IMP);sx,sy=shake(t-IMP,8);v,p=view(im,*[i+j for i,j in zip(keys(t,[(0,(150,262,1.13)),(IMP,(150,268,1.16)),(c['sun'],(140,290,1.42))]),(sx,sy,0))])
        cal(v,t,.05,'FRI');LB(v,t,.12,c['sun'],'HE HIT HIS HEAD','',None,RED,392 if 0 else 366)
    elif t<c['what']:
        a=c['sun']+.10;b=c['day']+.12;n=(t-a)/(b-a)*7;L=[cl(n-i) for i in range(7)];im=hallW(t,'restb' if bl else 'rest',L);k=int(cl(n,0,7)+1e-6);f=cl(n,0,6.6)
        v,p=view(im,*keys(t,[(a,(96,150,1.9)),(a+.25,(100,152,1.9)),(b,(200,160,1.75)),(b+.35,(150,215,1.13))]));cal(v,t,-1,'SUN');hud7(v,t,k,c['sun']+.05);LB(v,t,c['sev']-.35,c['what'],'PASSING 7 LITRES','OF URINE A DAY',None,GOLD,366)
        for i in range(7):
            q=t-(a+(i+1)*(b-a)/7)
            if 0<=q<.2:x,y=p(HL['jxW'][i][0],HL['jxW'][i][1]-52);r=int(5+24*q/.2);cv2.circle(v,(x,y+20),r,(255,250,190),2) if 0<x<VW else None
    elif t<c['under']:
        im=hallB(t,'upb' if bl else 'up');v,p=view(im,*keys(t,[(c['what'],(150,214,1.14)),(c['under'],(150,186,1.42))]));LB(v,t,c['what']+.02,c['under'],"WHAT'S THE",'CONNECTION?',None,RED,366)
    elif t<c['size']:
        im=BGN.copy();k=BW['m'];s=np.roll(np.roll(k,12,0),10,1)&~k;im[s]=(im[s]*.5).astype(np.uint8);dy=int(round(3*sin(t*2.2)));lay(im,BW,0,dy);im[ringout(np.roll(k,dy,0))]=(20,4,20);x,y=BRP_
        glow(im,x,y+dy,24+5*sin(t*9),(255,150,120),.55*U(t,c['hang']-.3,c['hang']));lay(im,dict(im=BW['im'],m=BGM),0,dy)
        for j in range(2):
            z=(t*1.1+j/2)%1;d=np.hypot(X_-x,Y_-y-dy);q=(np.abs(d-(10+34*z))<1.4)&(DM<(1-z));im[q&(t>c['hang']-.1)]=(255,220,160)
        v,p=view(im,*keys(t,[(c['under'],(144,270,1.12)),(c['hang']-.15,(146,276,1.25)),(c['size'],(x+4,y+24,2.9))]));LB(v,t,c['under']+.05,c['hang']+.0,'UNDER THE BRAIN','',None,TL,366);LB(v,t,c['hang']+.02,c['size'],'HANGS A GLAND','',p(x,y+dy) if t>c['hang']+.1 else None,RED,366)
    elif t<c['all']:
        im,q=near(t,2.2*sin(t*2.6),sl=False);k=U(t,c['size']-.0,c['size']+.28);e=0
        px,py=203,lp(60,GY+2,k)-14*abs(sin(max(0,t-c['size']-.28)*11))*math.exp(-max(0,t-c['size']-.28)*6);disp(im,PEA,px,py,1.,0,shade=5)
        if t>c['size']+.4:
            for X0 in(GX,203):
                w_=25;cv2.line(im,(int(X0-w_),int(GY+30)),(int(X0+w_),int(GY+30)),(255,246,200),1);[cv2.line(im,(int(X0+s*w_),int(GY+27)),(int(X0+s*w_),int(GY+33)),(255,246,200),1) for s in(-1,1)]
        v,p=view(im,*keys(t,[(c['size'],(166,GY+34,1.55)),(c['all'],(168,GY+30,1.70))]));LB(v,t,c['size']+.02,c['all'],'THE SIZE','OF A PEA',None,GOLD,366)
    elif t<c['kid']:
        a=c['all'];sp=.40;ph=((t-a-.12)%sp)/sp;op=1-ss(ph,.15,.6) if t>a+.12 else ss(t,a,a+.12);im,q=near(t,1.6*sin(t*2.6),op=op);letters(im,t,q,a+.12,c['kid'],sp);v,p=view(im,*keys(t,[(a,(146,240,1.4)),(c['send'],(150,252,1.25)),(c['kid'],(160,256,1.22))]));LB(v,t,a+.05,c['kid'],'ALL DAY IT SENDS','ONE MESSAGE',None,TL,34 if 0 else 24)
    elif t<c['keep']:
        im=body(t,c['kid']-.25);v,p=view(im,*keys(t,[(c['kid'],(150,210,1.45)),(c['keep']-.35,(150,300,1.45)),(c['keep'],(150,330,1.7))]));LB(v,t,c['kid']+.03,c['keep'],'TO THE KIDNEYS','',None,TL,24)
    elif t<c['arr']:
        a=c['keep'];im=blood(t*2.2,'salt',.1);b=c['horm'];o=ss(t,a+.05,a+.25)*(1-ss(t,b+.05,b+.25));wx,wy=150+4*sin(t*2.1),262+5*sin(t*2.7);r=3*sin(t*1.9);bigenv(im,wx,wy,o,r);v,p=view(im,*keys(t,[(a,(150,240,1.34)),(b,(150,240,1.42)),(c['vaso'],(150,250,1.30)),(c['arr'],(150,256,1.44))]));LB(v,t,b+.10,c['vaso']-.02,"IT'S A HORMONE",'',None,TL,366);LB(v,t,c['vaso'],c['arr'],'VASOPRESSIN','',None,RED,366)
    elif t<c['blow']:
        a=c['arr'];hk=a+.62
        if t<hk:
            im=kidney(t,U(t,a+.10,a+.5));k=(t-a)/.62
            for i in range(4):
                u=cl(k*1.5-i*.18);P=[(45,-20),(45,150),(47,272),(92,264),(142,240),(190,240)];w_=u*4.999;b_=int(w_);z=[lp(P[b_][q_],P[b_+1][q_],w_-b_) for q_ in(0,1)]
                if 0<u<1:disp(im,EV[False]['m'],z[0],z[1],1.1,14*sin(t*9+i),shade=2)
            v,p=view(im,*keys(t,[(a,(150,250,1.14)),(hk,(KCX[0],KCX[1],2.6))]))
        else:
            ta=[c['opens']-.42+.10*abs(j-2)+.05*j for j in range(6)];o=[ss(t,x+.22,x+.50) for x in ta];im=tube(t,o,min(ta)+.5,None,[1.*(t>x+.1) for x in ta],.42,12-3*U(t,c['pull'],c['blow']),4+12*U(t,c['pull'],c['blow']),[(j,False,ta[j]) for j in range(6)]);v,p=view(im,*keys(t,[(hk,(222,300,1.9)),(c['opens'],(170,300,1.9)),(c['pull']-.1,(140,290,1.7)),(c['pull']+.4,(160,280,1.2)),(c['blow'],(170,270,1.16))]))
        LB(v,t,a+.05,c['opens']-.02,'WHEN IT ARRIVES','',None,TL,366);LB(v,t,c['opens'],c['pull']-.02,'THE KIDNEY OPENS','TINY GATES',None,TL,366);LB(v,t,c['pull'],c['blow'],'WATER GOES BACK','INTO THE BLOOD',None,BL,366)
    elif t<c['so']:
        a=c['blow'];h1=c['shook']
        if t<h1:
            q=t-a;im=hallW(t);x,y,g,s=helpath(max(0,.12+q*1.0));helmsh(im,x,y,s);helm(im,x,y,g,s);burst(im,178,FL_+34,.12+q-IMP);sx,sy=shake(.12+q-IMP,8);v,p=view(im,160+sx,290+sy,1.5);v=flash(v,.12+q-IMP)
            LB(v,t,a+.02,c['stop']-.02,'THE BLOW SHOOK','THAT GLAND',None,RED,366)
        else:
            q=t-h1;sw=16*math.exp(-q*2.6)*sin(q*26);dm=U(t,h1+.5,c['stopd']);op=(1-U(t,c['stopd']-.1,c['stopd']+.05))*(.5+.5*sin(q*30)*(q<.8));im,z=near(t,sw,dm,op);letters(im,t,z,h1-1.2,h1+.05,.40)
            if q<.5:
                for j in range(3):d=np.hypot(X_-GX,Y_-GY);k=(np.abs(d-(20+260*(q-.07*j)))<3-j)&(DM<1-q*1.8)&(q>.07*j);im[k]=(255,220,170)
            # one last letter that never leaves
            if t>c['stopd']+.0:disp(im,EV[False]['m'],z[0]-6,z[1]+14+3*U(t,c['stopd'],c['stopd']+.2),1.,-14,1-.9*U(t,c['stopd']+.1,c['so']),tint=((70,66,100),.5))
            sx,sy=shake(q,9);v,p=view(im,*[i+j for i,j in zip(keys(t,[(h1,(134,220,1.75)),(c['stop'],(138,226,1.55)),(c['stopd'],(132,216,1.8)),(c['so'],(130,210,1.95))]),(sx,sy,0))]);LB(v,t,a+.02,c['stop']-.02,'THE BLOW SHOOK','THAT GLAND',None,RED,366);LB(v,t,c['stop'],c['so'],'THE MESSAGES','STOPPED',None,RED,366)
    elif t<c['out']:
        a=c['so'];o=1-ss(t,a+.15,c['shut']+.10);R_=U(t,c['shut']+.1,c['run']+.4);im=tube(t,(o,)*6,a-9,a+.2,(0,)*6,.35+.65*R_,12+4*R_,8*(1-R_));v,p=view(im,*keys(t,[(a,(150,250,1.7)),(c['shut']+.1,(130,250,2.0)),(c['run']+.3,(120,240,1.35)),(c['out'],(110,280,1.25))]));sx=shake(t-c['shut']-.08,4)[0]
        if sx:v=np.roll(v,int(sx),1)
        gauge(v,t,c['run'],.50+.04*R_) if t>c['run'] else None;LB(v,t,a+.04,c['run']-.02,'SO THE GATES','STAY SHUT',None,RED,366);LB(v,t,c['run'],c['out'],'WATER RUNS','STRAIGHT PAST',None,BL,366)
    elif t<c['salt']:
        a=c['out'];im=CNT.copy();lv=cl(.15+.70*(t-a)/(c['salt']-a));jugd(im,HL['jugL'],92,378,lv*.95,t,3,PALE)
        wy=glassw(im,224,374,cl(.1+.72*(t-a)/(c['salt']-a)),t);tap(im,224,214,t,1,wy);v,p=view(im,*keys(t,[(a,(112,290,1.45)),(c['pale'],(150,262,1.14)),(c['salt'],(150,268,1.2))]));tagb(v,*p(78,392),'URINE',GOLD) if 0 else None;LB(v,t,a+.03,c['pale']-.02,'AND OUT','',None,BL,24);LB(v,t,c['pale'],c['salt'],'AS PALE AS','TAP WATER',None,BL,24)
        if t>c['pale']+.1:X1,Y1=p(92,388);tagb(v,X1,Y1,'HIS URINE',(240,226,110));X1,Y1=p(224,388);tagb(v,X1,Y1,'TAP',(120,200,240))
    elif t<c['too']:
        a=c['salt'];k=(t-a)/(c['too']-a);im=tube(t,(0,)*6,None,None,(0,)*6,1.,14+18*k,5*(1-k));v,p=view(im,*keys(t,[(a,(214,270,1.55)),(c['na'],(224,262,1.75)),(c['too'],(224,250,1.9))]));gauge(v,t,-9,.54+.34*U(t,a+.2,c['too']+.1));LB(v,t,a+.03,c['na']-.02,'THE SALT','STAYS BEHIND',None,GOLD,366);LB(v,t,c['na'],c['too'],'SODIUM CLIMBS','',None,RED,366)
        if t>c['climb']:edge(v,(200,40,56)) if int(t*7)%2 else None
    elif t<c['then']:
        im=hallB(t,'drink');bub(im,t);v,p=view(im,*keys(t,[(c['too'],(150,214,1.13)),(c['then'],(142,196,1.24))]));card(v,t-c['too']-.05,"HE'S DRINKING",'TOO MUCH?',340)
    elif t<c['drink']:
        h=c['his'];im=blood(t,'thin',U(t,c['then']-.3,h));v,p=view(im,150,250,1.14);k=ss(t,h,h+.2)
        gauge(v,t,c['then'],lp(.46,.14,U(t,c['then']+.1,h-.3))) if t<h else gauge(v,t,-9,lp(.14,.88,U(t,h,h+.35)))
        if k>0:
            w,_=view(blood(t,'salt',U(t,h,h+.8)),150,250,1.14);e=np.arange(VW)[None]+(np.arange(VH)[:,None]-240)*.12>VW-(VW*.5)*k;g=np.roll(e,3,1)|e;s=np.roll(e,-4,1);G=v[:84].copy();v[e]=w[e];v[s&~e]=(250,244,226);v[:84][:, :]=G if 0 else v[:84];gauge(v,t,-9,lp(.14,.88,U(t,h,h+.35)))
        if t<h:
            LB(v,t,c['then']+.03,h-.02,'THEN HIS BLOOD','WOULD BE WATERY',None,BL,366)
        else:
            if t>h+.12:tagb(v,62,96,'IF SO',(120,180,255));tagb(v,206,96,'HIS',(255,96,96))
            if t>h+.25:cross(v,t-h-.25,24,150,82,190)
            LB(v,t,h+.05,c['drink'],'HIS IS GETTING','SALTIER',None,RED,366)
    elif t<c['chk']:
        im=hallB(t,'drink');bub(im,t);v,p=view(im,*keys(t,[(c['drink'],(138,190,1.40)),(c['chk'],(150,205,1.22))]));LB(v,t,c['drink']+.02,c['chk'],'HE DRINKS','TO KEEP UP',None,TL,366)
    elif t<c['send2']:
        im=CNT.copy();a=c['chk'];tubeb(im,86,372,t,ss(t,a-.12,a+.12));cup(im,206,374,t,ss(t,c['strong']-.1,c['strong']+.2));v,p=view(im,*keys(t,[(a,(110,290,1.45)),(c['strong']-.1,(118,286,1.35)),(c['strong']+.3,(150,270,1.14)),(c['send2'],(150,272,1.17))]));clip(v,t,[(c['sug'],'SUGAR'),(c['sod'],'SODIUM'),(c['strong']+.15,'URINE STRENGTH')],a+.02)
    elif t<c['start']:
        a=c['send2'];ld_=c['desm']+.62;kc=c['keepc'];ta=[ld_+.08*abs(j-2) for j in range(6)]
        if t<c['desm']:
            im=blood(t*2.2,'salt',.9);k=ss(t,a,a+.35);bigenv(im,lp(-120,150,k)+3*sin(t*2),lp(330,250,k)+4*sin(t*2.7),0,lp(-26,0,k)+3*sin(t*2),True);v,p=view(im,*keys(t,[(a,(150,250,1.2)),(c['desm'],(150,250,1.45))]));gauge(v,t,-9,.88);LB(v,t,a+.05,c['desm'],'SEND THE MESSAGE','YOURSELF',None,TL,366)
        else:
            o=[ss(t,x+.10,x+.36) for x in ta];over=U(t,c['bec'],c['holds']+.4);ease=U(t,ld_+.4,c['bec']);val=lp(.88,.50,ease);xt=[(j,True,ta[j]) for j in range(6)]
            im=tube(t,o,ld_+.3,None,[1.*(t>x+.1) for x in ta],.7-.35*ease,30-18*ease,4+12*ease+95*over,xt)
            if over>0:                                     # extra letters crowd in: too much of it
                for i in range(int(16*over+.5)):x=232+56*flaot(i,.3);y=540-(flaot(i,.61)*580+(t-c['bec'])*70)%580;disp(im,EV[True]['m'],x,y,1.,14*sin(t*5+i),shade=2)
            v,p=view(im,*keys(t,[(c['desm'],(214,290,1.8)),(ld_,(196,290,1.75)),(ld_+.5,(150,286,1.5)),(kc,(160,270,1.2)),(c['bec'],(168,262,1.2)),(c['holds'],(214,262,1.5)),(c['start'],(216,262,1.6))]));gauge(v,t,-9,val,lp(.50,.13,over) if over>0 else None)
            LB(v,t,c['desm']+.02,kc-.02,'DESMOPRESSIN','',None,(20,170,110),366);LB(v,t,kc,c['bec']-.02,'KEEP CHECKING','THE SODIUM',None,GOLD,366);LB(v,t,c['bec'],c['start'],'TOO MUCH HOLDS','TOO MUCH WATER',None,BL,366)
    elif t<c['kidn']:
        a=c['start'];im=hallB(t,'restb' if bl else 'rest');v,p=view(im,*keys(t,[(a,(150,190,1.5)),(c['kidn'],(150,170,1.72))]));r=int(74*ss(t,a+.05,a+.3))
        if r>4:
            x,y=p(150,116);y=max(y,100);yy,xx=np.mgrid[0:VH,0:VW];m=np.hypot(xx-x,yy-y)<r;s=BGN.copy();lay(s,MED['b']);lay(s,MED['g']);g=MED['g']['m'];gy,gx=np.nonzero(g);glow(s,gx.mean(),gy.mean(),30+4*sin(t*12),(255,120,90),.7);lay(s,MED['g']);w,_=view(s,146,272,1.1);w=np.roll(np.roll(w,y-VH//2,0),x-VW//2,1);cv2.circle(v,(x+3,y+4),r+4,(10,6,16),-1);v[m]=w[m];cv2.circle(v,(x,y),r+2,(20,14,30),5);cv2.circle(v,(x,y),r+2,(246,240,224),2)
        LB(v,t,a+.03,c['kidn'],'IT STARTED','WITH HIS HEAD',None,RED,366)
    elif t<END:
        a=c['kidn'];im=kidney(t);ka=.5+.5*sin(t*6);arr=ss(t,c['wait']+.25,END-.08);sx,sy=172,262;slot(im,sx,sy,.5+.5*sin(t*13) if t<c['wait']+.3 else 1.,72,34);glow(im,sx,sy,60,(255,226,150),.18+.12*ka,KM);slot(im,sx,sy,abs(sin(t*6.5)) if t<c['wait']+.3 else 1.,72,34)
        v,p=view(im,*keys(t,[(a,(160,262,1.25)),(END,(170,262,1.62))]));LB(v,t,a+.02,c['wait']-.02,'HIS KIDNEYS ARE','JUST WAITING',None,TL,366);LB(v,t,c['wait'],END,'WAITING FOR','THE POST',None,TL,366)
    else:
        q=t-END;im=hallW(t);dr=DUR-.17-t;x,y=HL['hookW'];
        if dr>0:sw=7*sin(q*7);helm(im,x+2+sw*.4,y+20,sw-40+2,.62)
        else:u=-dr/.17;helm(im,x-6*u,y+20+28*u*u,-40-12*u,.62)
        v,p=view(im,*keys(t,[(END,(200,170,1.6)),(DUR-.1,(150,262,1.13))]))
    return cuts(v,t,C,CK)
# ------------------------------------------------------------------ props only the film needs
g_=BW['names'].index('pg');BGM=BW['pid']==g_;_y,_x=np.nonzero(BGM);BRP_=(float(_x.mean()),float(_y.mean()))
def _pea():
    n=26;yy,xx=np.mgrid[-n:n+1,-n:n+1].astype(float);r=np.hypot(xx,yy)/24;m=r<1;v=.52-.36*(xx*.6+yy*.8)/24-.10*r**3+.04*noise(53,53,2,4);im=ramp(np.clip(v,0,.99),hx('0c2a10 1a4e1c 2e7c2a 4aa83a 7ccc50 b6ea7c ecffc4'),.8).astype(np.uint8);im[np.hypot(xx+9,yy+11)<4]=(250,255,230);im[m&(r>.95)]=(8,26,10);e=(np.hypot(xx-8,yy-10)<4);im[e&(DM[:53,:53]<.5)]=(26,78,28);return dict(im=im,m=m)
PEA=_pea()
def bigenv(im,x,y,o,rot=0.,green=False):
    e=EV[green]['x'];h,w=e['m'].shape;cn=np.zeros((h+150,w+30,3),np.uint8);cm=np.zeros(cn.shape[:2],bool);oy=120
    if o>0:
        ph=int(108*o);px,pw=22,w-14;y0=oy+14-ph;cn[y0:oy+60,px:px+pw]=(252,248,232);cm[y0:oy+60,px:px+pw]=True;cn[y0:y0+1,px:px+pw]=cn[y0:oy+60,px:px+1]=cn[y0:oy+60,px+pw-1:px+pw]=(30,20,30)
        if ph>44:txt(cn,(px+pw//2,y0+28),'KEEP',VT(48),(24,60,140),'mm')
        if ph>86:txt(cn,(px+pw//2,y0+72),'THE WATER',VT(32),(24,60,140),'mm')
    cn[oy:oy+h,15:15+w]=e['im'];cm[oy:oy+h,15:15+w]=True
    if o>0:                                      # flap folded up behind, dark mouth
        yy,xx=np.mgrid[0:h,0:w].astype(float);k=(yy<h*.62*(1-np.abs(xx-w/2)/(w/2)))&(yy<h*.62*o);R=cn[oy:oy+h,15:15+w];R[k]=(108,84,66) if not green else (10,70,50);q=k&(np.abs(xx-w/2)<(w-14)/2)&(ph>10);R[q]=(236,230,210)
    disp(im,dict(im=cn,m=cm),x,y,1.,rot,anchor=(cn.shape[1]/2,oy+h/2),shade=7)
def bub(im,t):
    L=HL['drinkB']['L'];k=L>1.0;ys,xs=np.nonzero(k)
    if len(xs)==0:return
    r=np.random.default_rng(5)
    for i in range(9):
        q=(t*1.5+r.uniform())%1;j=r.integers(len(xs));x,y=int(xs[j]-10*q),int(ys[j]-6*q)
        if k[y,x]:im[y-1:y+2,x-1:x+2]=(220,246,255);im[y,x]=(120,190,230)
def tubeb(im,x,yb,t,k):
    """blood tube standing in a small rack"""
    dy=int(-260*(1-k));y=yb-168+dy
    im[yb-54:yb+2,x-46:x+47]=(24,12,18);im[yb-52:yb,x-44:x+45]=ramp(np.clip(np.repeat(np.linspace(.8,.35,52)[:,None],89,1)+.05*np.sin(np.arange(52)*.9)[:,None],0,.99),PALW,.7)
    a,b=max(0,y),yb-12+dy
    if b>4:
        q=lambda y0,y1,p,v=.62,al=None,w=18:cylr(im,x-w,x+w,max(0,y0),max(0,y1),p,v,al)
        im[a:b+1,x-20:x+20]=(24,14,28);q(y+26,b,GLP,.72);q(y+58,b-3,hx('2a0410 5a0a1a 9a1626 cc3236 ee6a58 ffb49c'),.60,None,15);q(y+54,y+59,hx('6a1020 b83038 f08070'),.6,None,15);q(y,y+30,hx('4a3a06 8a6a10 c8a020 f0cc48 fff0a0'),.62,None,20);im[max(0,y+30):max(0,y+32),x-20:x+20]=(24,14,28);R=im[max(0,y+72):max(0,y+112),x-15:x+15];R[:]=(246,242,230)
        for i in range(4):
            yy=y+80+i*7
            if yy>0:im[yy:yy+2,x-10:x+10-5*(i%2)]=(120,124,150)
    im[yb-30:yb,x-44:x+45]=ramp(np.clip(np.repeat(np.linspace(.86,.42,30)[:,None],89,1)+.06*np.sin(np.arange(89)*.25)[None],0,.99),PALW,.7);im[yb-31,x-44:x+45]=(255,232,190)
def cup(im,x,yb,t,k):
    if k<=0:return
    dx=int(170*(1-k));x=x+dx;x0,x1=x-46,x+46;h=96
    if x0>=W-2:return
    def cy_(a,b,y0,y1,p,v=.62,al=None):
        if a>=W:return
        t_=np.zeros((H,W+240,3),np.uint8);t_[:,:W]=im;cylr(t_,a,b,y0,y1,p,v,al);im[:]=t_[:,:W]
    cy_(x0-2,x1+2,yb-h-2,yb+2,hx('14182a 14182a'),.5);cy_(x0,x1,yb-h,yb,GLP,.74);cy_(x0+3,x1-3,yb-66,yb-4,PALE,.66);cy_(x0+3,x1-3,yb-68,yb-65,hx('e8f6e0 fffff4'),.6);cy_(x0-6,x1+6,yb-h-24,yb-h,hx('14182a 14182a'),.5);cy_(x0-4,x1+4,yb-h-22,yb-h-2,hx('7a3a08 b86414 e89428 fcc054 ffe8a0'),.64)
    for i in range(5):
        y=yb-20-i*13;im[y:y+1,min(W-1,x0+8):min(W-1,x0+(20 if i%2 else 14))]=(40,80,96)
def clip(v,t,items,t0):
    y0=int(lp(-120,26,ss(t,t0,t0+.18)));x,w,h=14,242,112
    if y0<0:return
    v[y0+4:y0+h+4,x+4:x+w+4]=(6,8,14);v[y0-2:y0+h+2,x-2:x+w+2]=(16,14,24);v[y0:y0+h,x:x+w]=CREAM[y0:y0+h,x:x+w]
    for i,(ti,s) in enumerate(items):
        y=y0+8+i*34;v[y+3:y+25,x+9:x+31]=(40,34,50);v[y+5:y+23,x+11:x+29]=(255,253,244)
        if t>ti:
            txt(v,(x+40,y+15),s[:int((t-ti)*46)],VT(32),(24,20,34),'lm');q=cl((t-ti-.12)/.12)
            if q>0:P=np.array([(x+12,y+13),(x+18,y+20),(x+32,y+2)]);cv2.polylines(v,[P[:2 if q<.5 else 3].astype(np.int32)],False,(16,150,110),4)
if __name__=='__main__':main('lostmessage',frame,DUR,sys.argv)
