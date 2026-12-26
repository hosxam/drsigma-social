import sys;sys.path.insert(0,'/home/claude/px');sys.path.insert(0,'/home/claude/px/vid/twolegs')
from draw import *
from draw import _b
C,DUR=cues('twolegs',dict(sores=('two sores',0,-.06),one=('one tight',0,-.08),heals=('it heals',0,-.10),could=('it could',0,-.12),diff=('whats the',0,-.10),up=('the first',1,-.12),valv=('the valves',0,-.10),sink=('so blood',0,-.12),skin=('until the',0,-.10),sq1=('squeeze this',0,-.12),push=('you push',0,-.05),heal=('now the',0,-.12),down=('the second',1,-.12),nar=('its arteries',0,-.10),tric=('only a',0,-.10),sq2=('squeeze this',1,-.12),shut=('you shut',0,-.05),grey=('the trickle',0,.10),out=('from outside',0,-.10),both=('some legs',0,-.12),so=('so before',0,-.10),feel=('feel the',0,-.12),two=('then take',0,-.12),ank=('one at',0,-.12),arm=('one at',1,-.10),comp=('compare them',0,-.12),same=('about the',0,-.04),open=('the way down',1,-.10),wrap=('wrap it',0,-.10),less=('less than',0,-.08),no=('no tight',0,-.10),call=('call the',0,-.12),mid=('somewhere in',0,-.12),dia=('or diabetes',0,-.02),ask=('ask them',0,-.08),only=('a bandage',0,-.12),know=('you have',0,-.10),what=('what its',0,-.05)),tail=1.05)
c=C;c['loop']=DUR-.62
CK=['up','valv','sink','skin','sq1','push','heal','down','nar','tric','sq2','grey','out','both','so','feel','two','ank','arm','comp','wrap','less','no','call','mid','dia','only','know','loop']
TEA=(20,150,138);BLU_=(60,120,230);GR=(46,170,110);PU=(120,100,210);XL,XR=2,148;YS=FT-334
def fl2(t):
    """what reaches the toes of the second leg, 0..1"""
    return float(np.interp(t,[0,.3,1.0,c['one']+.7,c['could'],c['could']+.9,c['diff'],c['diff']+.4,c['sq2'],c['sq2']+.3,c['grey'],c['out'],c['out']+.3,c['no']-.05,c['no']+.02,c['call'],c['call']+.2,DUR],[.3,.3,.2,.2,.2,0,0,.3,.3,.2,0,0,.3,.3,.1,.1,.3,.3]))
gy=lambda t:.30+.70*(1-fl2(t)/.3)
def hud(v,t,on=0):
    x,y,w,h=12,22,246,50;v[y+3:y+h+3,x+3:x+w+3]=(8,6,14);v[y:y+h,x:x+w]=(20,16,34);v[y:y+2,x:x+w]=(236,226,206);txt(v,(135,y+15),'FLOW TO THE TOES',VT(32),(246,240,224),'mm')
    for j,(x0,g,col) in enumerate(((x+7,.92+.05*math.sin(t*7.5),(70,206,140)),(x+130,fl2(t),(150,140,240)))):
        a=on in(0,j+1);v[y+29:y+45,x0:x0+13]=col if a else tuple(int(e*.5) for e in col);txt(v,(x0+7,y+37),str(j+1),SK,(14,10,24),'mm');low=g<.36
        for i in range(10):
            q=x0+17+i*9;L=i<round(g*10);cc=np.array((240,70,72) if low else (250,96,96) if 0 else (244,92,84) if low else (255,120,110)) if L else np.array((52,42,70))
            if low and j and not L and g<.02 and i<3 and (t*2%1)<.5:cc=np.array((110,30,50))
            v[y+30:y+44,q:q+7]=cc if a or not L else (cc*.6).astype(int)
            if L:v[y+30:y+32,q:q+7]=np.minimum(255,cc+60)
def arrows(v,p,pts,dy,t,col=(255,206,60),s=1.):
    for i,(x,y) in enumerate(pts):a=p(x,y+6*math.sin(t*9+i)*1.);arrow(v,a[0],a[1],0,dy,s,col)
def tick(v,x,y,good=True,r=17):
    cv2.circle(v,(x,y),r+3,(14,10,24),-1);cv2.circle(v,(x,y),r,(40,196,124) if good else (232,52,60),-1);P=[(x-8,y),(x-2,y+7),(x+9,y-7)]
    if good:cv2.polylines(v,[np.array(P,np.int32)],False,(255,255,255),4)
    else:cv2.line(v,(x-7,y-7),(x+7,y+7),(255,255,255),4);cv2.line(v,(x+7,y-7),(x-7,y+7),(255,255,255),4)
def wfront():
    o=[]
    for d in T['wrap']:
        q=d['im'].astype(int);k=(np.abs(q-T['leg']['im'].astype(int)).sum(-1)>60)&d['m']&(q[...,2]>q[...,0]+8)&(q[...,0]>90);k[:138]=False;y,x=np.nonzero(k);y0=int(np.percentile(y,3));s=x[np.abs(y-y0)<8];o.append((float(s.min()),float(s.max()),y0))
    return o
WF=wfront();NW=len(T['wrap'])
def wrapped(k):return T['wrap'][int(cl(k)*(NW-1)+.5)]
def bandleg(im,t,who,k,grey=0.,so=1.,roll=True,x=None):
    """k <0 bare, 0..1 bandage climbs, with its roll running round the leg"""
    x=(XL if who==1 else XR) if x is None else x
    man(im,wrapped(k) if k>=0 else T['leg'],who,x,YS,grey,so)
    if roll and 0<=k<1:
        a,b,y=WF[int(k*(NW-1)+.5)];u=.5+.5*math.sin(t*26+who);px=lp(a-6,b+10,u);px=149-px if who==1 else px;put(im,ROLL[0]['im'],ROLL[0]['m'],x+px,YS+y+6,.30,-t*700%360)
_u=lambda d:(lambda y,x:(float(x.mean()),float(y.mean())))(*np.nonzero(d['ul'].astype(float)<.8))
ST_=_u(T['leg']);SM_=_u(MM['leg'][1]);SL=(XL+149-ST_[0],YS+ST_[1]);SR=(XR+ST_[0],YS+ST_[1])
def stage(t):
    im=STG.copy();shadow(im,66,FT+4,62,7,.7);shadow(im,234,FT+4,62,7,.7);r=np.random.default_rng(8)
    for i in range(18):x=(r.uniform(0,W)+t*r.uniform(-5,5))%W;y=(r.uniform(0,330)+t*r.uniform(3,9))%330;im[int(y),int(x)]=(250,236,226)
    return im
def ring(im,x,y,t,r=17,c=(255,240,214)):q=int(r+2*math.sin(t*10));cv2.circle(im,(int(x),int(y)),q+1,(24,12,30),4);cv2.circle(im,(int(x),int(y)),q,c,2)
def glassleg(t,who,ins,**k):
    im=(INB if who==1 else INR).copy();see(im,MM['sil'],MM[ins],who==1,tone=(130,150,240) if who==1 else (232,140,170));return im
def ghost(im,k,mir,t):
    """bandage closing round the see-through leg, seen as stripes on both edges, from the foot up"""
    sm=MM['sil']['m'];sm=sm[:,::-1] if mir else sm;d=cv2.distanceTransform(np.pad(sm.astype(np.uint8),2),cv2.DIST_L2,3)[2:-2,2:-2];q=sm&(Y_>lp(520,-20,k));f=((Y_+X_*.25*(1 if mir else -1))/26.)%1;b=q&((d<17)|(f<.14));g=ramp(np.clip(.62+.2*(f>.86)-.3*(f<.14)*(d<17)+.05*N1-.02*(17-np.minimum(d,17))*0,0,.99),hx('3c4668 66749a 929fc0 bcc6de dde3f0 f2f5fb'),.8);im[b]=g[b];z=q&(d<17)&(np.abs(f-.5)<.10);im[z]=(60,104,224)
def end0(t):
    """the exact picture the film opens on"""
    im=stage(t);bandleg(im,t,1,-1,0,1,False);bandleg(im,t,2,-1,.30,1,False);return im
def rollfloor(im,x,y,t,s=.5,rot=0):shadow(im,x+3,y+27*s*1.9,34*s*1.6,6,.6);put(im,ROLL[0]['im'],ROLL[0]['m'],x,y,s,rot)
RF=FT+4
def frame(t):
    U=lambda a,b:ss(t,a,b);on=0
    if t<c['up']:
        k=lp(0,.40,cl((t-.06)/.26)) if t<c['one'] else lp(.40,1.,U(c['one']+.02,c['one']+.62)) if t>=.06 else -1
        if t<.06:k=-1
        im=stage(t);bandleg(im,t,1,k,0,1);bandleg(im,t,2,k,gy(t),1)
        sx=sy=0
        for a in(.32,c['one']+.62):e=shake(t-a,5);sx+=e[0];sy+=e[1]
        if c['sores']<t<c['one']+.15:
            for x,y in(SL,SR):ring(im,x,y,t)
        v,p=view(im,*[m+n for m,n in zip(keys(t,[(0,(150,262,1.0)),(.3,(150,262,1.02)),(c['sores'],(150,270,1.12)),(c['sores']+.3,(150,282,1.62)),(c['one'],(150,280,1.66)),(c['one']+.35,(150,262,1.06)),(c['heals'],(150,262,1.06)),(c['heals']+.35,(82,280,1.55)),(c['could'],(76,284,1.62)),(c['could']+.35,(222,300,1.7)),(c['diff'],(228,304,1.85)),(c['diff']+.35,(150,262,1.03)),(c['up'],(130,262,1.12))]),(sx,sy,0))])
        if .32<t<.62 or 0<t-c['one']-.62<.3:
            q=t-(.32 if t<1 else c['one']+.62)
            for s_ in(72,228):
                for j in range(8):a=j*math.pi/4+.4;x,y=p(s_,330 if t<1 else 200);cv2.line(v,(int(x+math.cos(a)*(40+110*q)),int(y+math.sin(a)*(24+80*q))),(int(x+math.cos(a)*(50+150*q)),int(y+math.sin(a)*(32+110*q))),(255,250,230),2)
        if c['heals']+.4<t<c['could']+.05:tick(v,212,112);
        if t>c['could']+.3 and t<c['diff']:tick(v,58,112,False)
        on=1 if c['heals']<t<c['could'] else 2 if c['could']<t<c['diff'] else 0
        LB(v,t,.02,c['one']-.02,'TWO LEGS','TWO SORES',None,GOLD);LB(v,t,c['one'],c['heals']-.02,'ONE TIGHT','BANDAGE',None,BLU_);LB(v,t,c['heals'],c['could']-.02,'IT HEALS','THE FIRST LEG',None,GR);LB(v,t,c['could'],c['diff']-.02,'COULD COST THE','SECOND ITS FOOT',None,RED);LB(v,t,c['diff'],c['up']-.02,"WHAT'S THE",'DIFFERENCE?',None,GOLD)
    elif t<c['valv']:
        q=t-c['up'];im=glassleg(t,1,'inv')
        for n in('DEEP','SKV'):P=P2('M',n,True);tube(im,P,BLD);cells(im,P,t,15,.10,False)
        v,p=view(im,*keys(t,[(c['up'],(150,300,1.7)),(c['valv'],(180,200,1.15))]));arrows(v,p,[(88,250),(88,190),(88,130)][:1+int(q*3.2)],-1,t,(120,190,255),1.4);on=1;LB(v,t,c['up']+.03,c['valv']-.02,'LEG ONE: TROUBLE','WITH THE WAY UP',None,BLU_)
    elif t<c['sink']:
        q=t-c['valv'];im=ladder(t,390,-26*q-26*q*q,0,0,broken=1.);v,p=view(im,*keys(t,[(c['valv'],(150,250,1.2)),(c['sink'],(150,300,1.75))]));on=1
        LB(v,t,c['valv']+.03,c['sink']-.02,'VALVES IN ITS','VEINS HAVE FAILED',None,RED)
    elif t<c['skin']:
        q=t-c['sink'];im=glassleg(t,1,'inv');g=U(c['sink']+.2,c['skin']-.4)
        for n in('DEEP','SKV'):P=P2('M',n,True);w=int(4*g);tube(im,P,((9+w,(20,6,40)),(6+w,(120,24,92)),(2+w//2,(206,70,140))),.0,lp(1,.62,g));cells(im,P,t,20,-.22*(1.15-g),False,0,1)
        X=299-SM_[0];glow(im,X,SM_[1]+20,26+44*g+4*math.sin(t*8),(214,60,150),1.25*g);v,p=view(im,*keys(t,[(c['sink'],(176,180,1.16)),(c['skin'],(196,290,1.5))]));arrows(v,p,[(120,140+(t*90+j*56)%168) for j in range(3)],1,t,(236,120,196),1.2);on=1
        LB(v,t,c['sink']+.03,c['skin']-.02,'BLOOD POOLS','AT THE ANKLE',None,PUR_)
    elif t<c['sq1']:
        s=U(c['skin']-.1,c['skin']+.75);im=SOB.copy();shadow(im,150,440,130,10,.6);stool(im,424);man(im,MM['leg'][int(s*3+.5)],1,0,0,0,1.0*U(c['skin']+.50,c['skin']+.95),.9*s);X=299-SM_[0];v,p=view(im,*keys(t,[(c['skin'],(190,290,1.35)),(c['sq1'],(206,290,1.75))]));on=1
        if s<1:
            for sd in(-1,1):x,y=p(X+sd*(42+8*s),SM_[1]);arrow(v,x+sd*6*math.sin(t*12),y,sd,0,1.1,(206,120,220))
        LB(v,t,c['skin']+.03,c['sq1']-.02,'UNTIL THE SKIN','GIVES WAY',None,RED)
    elif t<c['push']:
        q=t-c['sq1'];im=ladder(t,390,60*q*q,.15+.40*U(c['sq1']+.05,c['sq1']+.5),0,broken=1.,wrapk=U(c['sq1']-.05,c['sq1']+.45));v,p=view(im,150,260,lp(1.2,1.12,ss(q,0,.6)))
        for y in(150,240,330):
            for s_ in(-1,1):a=p(150+s_*(120-12*ss(q,0,.5)),y);arrow(v,a[0],a[1],-s_,0,1.3)
        on=1;LB(v,t,c['sq1']+.03,c['push']-.02,'SQUEEZE','THIS LEG',None,BLU_)
    elif t<c['heal']:
        q=t-c['push'];im=glassleg(t,1,'inv');g=U(c['push'],c['heal']-.25)
        for n in('DEEP','SKV'):P=P2('M',n,True);tube(im,P,BLD);cells(im,P,t,20,.42,False)
        X=299-SM_[0];glow(im,X,SM_[1]+20-230*g,54-14*g,(236,90,180),1.1*(1-.6*g));ghost(im,lp(.35,1.05,cl(q/.6)),True,t);v,p=view(im,*keys(t,[(c['push'],(196,290,1.4)),(c['heal'],(176,210,1.13))]));arrows(v,p,[(96,300-(t*210+j*70)%210) for j in range(3)],-1,t,(96,226,196),1.3);on=1
        LB(v,t,c['push']+.02,c['heal']-.02,'YOU PUSH THE','BLOOD BACK UP',None,TEA)
    elif t<c['down']:
        s=U(c['heal']+.1,c['down']-.35);im=SOB.copy();shadow(im,150,440,130,10,.6);stool(im,424);man(im,MM['leg'][int((1-s)*3+.5)],1,0,0,0,1-s*.92 if s<.98 else 0,.9*(1-s*.7));X=299-SM_[0]
        if s>.05:
            for i in range(10):a=i*.628+t*2;r=22+6*math.sin(t*6+i);cv2.circle(im,(int(X+r*math.cos(a)),int(SM_[1]+r*1.1*math.sin(a))),1,(255,250,200),-1)
        v,p=view(im,*keys(t,[(c['heal'],(210,286,1.9)),(c['down'],(190,286,1.45))]));on=1
        if t>c['down']-.45:tick(v,56,118)
        LB(v,t,c['heal']+.03,c['down']-.02,'NOW THE SORE','CAN HEAL',None,GR)
    elif t<c['nar']:
        q=t-c['down'];im=glassleg(t,2,'ina')
        for n in('PTA','ATA'):cells(im,P2('M',n,False),t,8,.13,True)
        v,p=view(im,*keys(t,[(c['down'],(130,150,1.6)),(c['nar'],(130,290,1.22))]));arrows(v,p,[(196,120),(196,180),(196,240)][:1+int(q*3.2)],1,t,(255,150,120),1.4);on=2;LB(v,t,c['down']+.03,c['nar']-.02,'LEG TWO: TROUBLE','WITH THE WAY DOWN',None,RED)
    elif t<c['tric']:
        q=t-c['nar'];im=artery(t,300+30*q);v,p=view(im,*keys(t,[(c['nar'],(150,250,1.13)),(c['tric'],(150,250,1.75))]));on=2;a=p(150+15,250);LB(v,t,c['nar']+.03,c['tric']-.02,'ITS ARTERIES','ARE NARROW',None,RED)
        if q>.35:
            for s_ in(-1,1):x,y=p(150+s_*56,232);arrow(v,x+s_*5*math.sin(t*9),y,-s_,0,1.2)
    elif t<c['sq2']:
        q=t-c['tric'];im=INR.copy();see(im,FF['sil'],FF['ina'],False,tone=(232,140,170))
        for n in('PTA','ATA'):cells(im,P2('F',n,False),t,7,.16,True,r=4)
        d=FF['sil'];k=(d['toe'].astype(float)/255*.55>DM*1.0)&d['m'];im[k]=(im[k]*.6+np.array([60,60,84])*.4).astype(np.uint8)
        v,p=view(im,*keys(t,[(c['tric'],(130,200,1.3)),(c['sq2'],(186,300,1.6))]));on=2;LB(v,t,c['tric']+.03,c['sq2']-.02,'ONLY A TRICKLE','REACHES THE TOES',None,RED)
    elif t<c['grey']:
        q=t-c['sq2'];s=.35*U(c['sq2']+.05,c['sq2']+.5)+.65*U(c['shut'],c['shut']+.30);im=artery(t,360,s,band=U(c['sq2']-.05,c['sq2']+.45)*(.7+.3*s));e=shake(t-c['shut']-.28,5);v,p=view(im,150+e[0],250+e[1],lp(1.13,1.4,ss(t,c['sq2'],c['grey'])))
        for y in(170,260,350):
            for s_ in(-1,1):a=p(150+s_*(116-16*s),y);arrow(v,a[0],a[1],-s_,0,1.3)
        on=2;LB(v,t,c['sq2']+.03,c['shut']-.02,'SQUEEZE','THIS LEG',None,BLU_);LB(v,t,c['shut'],c['grey']-.01,'YOU SHUT OFF','THE TRICKLE',None,RED)
    elif t<c['out']:
        im=SOW.copy();stool(im,300);shadow(im,160,352,140,12,.6);man(im,FF['wrap'],2,0,0,lp(.35,1,U(c['grey']-.05,c['grey']+.35)),0);v,p=view(im,*keys(t,[(c['grey'],(170,280,1.35)),(c['out'],(196,300,1.75))]));on=2;LB(v,t,c['grey']+.0,c['out']-.02,'NO FLOW LEFT','FOR THE TOES',None,RED)
    elif t<c['both']:
        im=stage(t);bandleg(im,t,1,-1,0,1,False);bandleg(im,t,2,-1,.30,1,False);x=lp(80,216,.5-.5*math.cos((t-c['out'])*3.4));y=270;im2=im.copy()
        k=np.hypot(X_-x,Y_-y)<36;z=cv2.resize(im[int(y)-24:int(y)+24,max(0,int(x)-24):int(x)+24],(72,72),interpolation=0);a,b=int(x)-36,int(y)-36;R=np.hypot(*np.meshgrid(np.arange(72)-35.5,np.arange(72)-35.5))<35;im[b:b+72,a:a+72][R]=z[:, :][R];rod(im,(x+26,y+26),(x+58,y+64),9,'141a28 34405a 667894 a2b2c6 dce6ee ffffff ffffff');cv2.circle(im,(int(x),int(y)),37,(20,14,28),7);cv2.circle(im,(int(x),int(y)),37,(214,222,234),3)
        v,p=view(im,*keys(t,[(c['out'],(150,262,1.03)),(c['both'],(150,268,1.22))]))
        if t>c['both']-1.0:
            for s_ in(66,234):a=p(s_,180);txt(v,(a[0]+2,a[1]+2),'?',VT(48),(16,10,26),'mm');txt(v,a,'?',VT(48),(255,226,120),'mm')
        LB(v,t,c['out']+.03,c['both']-.02,'FROM OUTSIDE',"EASY TO BE FOOLED",None,GOLD)
    elif t<c['so']:
        im=INB.copy();k=X_*1.+(Y_-260)*.35>150;im[k]=INR[k];see(im,MM['sil'],MM['inv'],False,tone=(190,150,220));b=MM['ina'];k=b['m']&(b['im'][...,0].astype(int)>b['im'][...,2].astype(int)+60);im[k]=b['im'][k]
        for n in('DEEP','SKV'):cells(im,P2('M',n,False),t,9,-.09,False)
        for n in('PTA','ATA'):cells(im,P2('M',n,False),t,6,.12,True)
        v,p=view(im,*keys(t,[(c['both'],(130,240,1.5)),(c['so'],(140,270,1.15))]));LB(v,t,c['both']+.02,c['so']-.02,'SOME LEGS','HAVE BOTH',None,PUR_)
    elif t<c['feel']:
        q=t-c['so'];im=stage(t);bandleg(im,t,1,-1,0,1,False);bandleg(im,t,2,-1,.30,1,False);g=U(c['so'],c['so']+.35);b=U(c['so']+.75,c['so']+1.15);put(im,ROLL[0]['im'],ROLL[0]['m'],150,lp(-60,300,g)+240*b*b,.95,-60*q);v,p=view(im,150,262,lp(1.22,1.1,g))
        bx=card(v,q-.12,'SAME SORE,','SAME BANDAGE',150);cross(v,q-.66,*bx);LB(v,t,c['so']+.05,c['feel']-.02,'BEFORE THE','BANDAGE',None,GOLD)
    elif t<c['two']:
        q=t-c['feel'];g=cl(q/.30);d=PR[0 if g<.4 else 1 if g<.95 else 2+(math.sin(t*9)>.4)];im=SOW.copy();stool(im,300);shadow(im,160,352,140,12,.6);man(im,d,2,0,0,.30,0)
        if g>=.95:
            for j in range(2):r=((t*1.35+j*.5)%1);cv2.ellipse(im,(132,248),(int(10+62*r),int(6+38*r)),25,0,360,(255,int(190-90*r),int(150-60*r)),2 if r<.6 else 1)
        v,p=view(im,*keys(t,[(c['feel'],(150,220,1.2)),(c['two'],(140,235,1.5))]));on=2;LB(v,t,c['feel']+.03,c['two']-.02,'FEEL THE','PULSES',None,RED)
    elif t<c['ank']:
        q=t-c['two'];im=SCB.copy()
        for j,(x,y0,k) in enumerate(((84,250,0),(216,250,.18))):
            g=ss(q,k,k+.28);y=int(lp(-120,y0,g));pf=.5+.5*math.sin(t*7+j);hh=int(36+5*pf);q_=((np.abs(X_-x)/50)**5+(np.abs(Y_-y)/hh)**5)<1;e=1-((X_-x)/56)**2
            im[((np.abs(X_-x)/53)**5+(np.abs(Y_-y)/(hh+3))**5)<1]=(16,8,26);im[q_]=ramp(np.clip(.25+.5*np.sqrt(np.clip(e,0,1))-.10*np.sin((Y_-y)*.25+(X_-x)**2*.0009)+.05*N1-.0*X_,0,.99),hx('140a24 2a1844 44286a 623e90 8460b2 ac8cd2 d8c4ee'),.8)[q_];s=q_&(np.abs(Y_-y-(X_-x)**2*.002)<4);im[s]=(238,240,248);P=bez([(x,y+hh),(x+(20 if j else -20),y+90),(150,y+80),(150,y+150)],16).astype(np.int32);cv2.polylines(im,[P],False,(16,8,26),6);cv2.polylines(im,[P],False,(150,130,190),3)
        y=int(lp(620,420,ss(q,.2,.5)));_b(im,150,y,30,hx('140a24 2a1844 44286a 623e90 8460b2 ac8cd2 d8c4ee'),(16,8,26));v,p=view(im,150,270,1.1);[tag(v,*p(x-34,176),s) for x,s,k in((82,'ANKLE',.3),(228,'ARM',.5)) if q>k];LB(v,t,c['two']+.03,c['ank']-.02,'THEN TAKE TWO','BLOOD PRESSURES',None,TEA)
    elif t<c['arm']:
        q=t-c['ank'];im=SOW.copy();stool(im,FT-14);shadow(im,160,FT+4,62,7,.7);i=int(1.99*U(c['ank'],c['ank']+.4)+.5);x=60;man(im,T['cuff'][min(2,i)],2,x,YS,.30,0,mir=False);y=YS+T['cy'];P=bez([(x+80,y),(x+120,y+10),(x+130,y-70),(300,y-60)],14).astype(np.int32);cv2.polylines(im,[P],False,(16,8,26),5);cv2.polylines(im,[P],False,(150,130,190),2);glow(im,x+58,y+14,40*abs(math.sin(q*7)),(190,150,250),.4);v,p=view(im,*keys(t,[(c['ank'],(140,250,1.6)),(c['arm'],(134,250,1.95))]));on=2;LB(v,t,c['ank']+.02,c['arm']-.02,'ONE AT','THE ANKLE',None,PUR_)
    elif t<c['comp']:
        q=t-c['arm'];im=solo_arm(t,q);v,p=view(im,*keys(t,[(c['arm'],(130,210,1.7)),(c['comp'],(134,220,1.42))]));LB(v,t,c['arm']+.02,c['comp']-.02,'ONE AT','THE ARM',None,PUR_)
    elif t<c['wrap'] or c['less']<=t<c['no'] or c['mid']<=t<c['dia']:
        if t<c['wrap']:a=1.;q=t-c['comp'];wob=.16*math.exp(-q*2.2)*math.cos(q*9);K=[(c['comp'],(150,250,1.16)),(c['same'],(150,262,1.12)),(c['wrap'],(150,250,1.15))]
        elif t<c['no']:q=t-c['less'];a=lp(1.,.4,ss(q,0,.18));a=round(a*10)/10;wob=-.10*math.exp(-q*5)*math.cos(q*13);K=[(c['less'],(150,250,1.13)),(c['no'],(150,250,1.16))]
        else:q=t-c['mid'];a=round(lp(.4,.7,ss(q,0,.25))*10)/10;wob=.09*math.exp(-q*3)*math.sin(q*11);K=[(c['mid'],(150,250,1.16)),(c['dia'],(150,250,1.12))]
        im,L_,R_=scales(t,a,wob);v,p=view(im,*keys(t,K))
        for (x,y),s in((L_,'ANKLE'),(R_,'ARM')):w=(48 if s=='ANKLE' else 34);u=p(x,y+164);tag(v,int(cl(u[0]-w//2-8,2,VW-w-32)),u[1],s)
        if c['same']+.35<t<c['wrap']:tick(v,230,398)
        if c['less']+.3<t<c['no']:tick(v,230,398,False)
        if c['mid']<t<c['dia'] and q>.3:u=(230,398);cv2.circle(v,u,20,(14,10,24),-1);cv2.circle(v,u,17,(240,170,40),-1);txt(v,(u[0]+1,u[1]),'?',VT(32),(40,20,10),'mm')
        LB(v,t,c['comp']+.03,c['same']-.02,'COMPARE','THEM',None,TEA);LB(v,t,c['same'],c['open']-.02,'ABOUT','THE SAME?',None,GR);LB(v,t,c['open'],c['wrap']-.02,'THE WAY DOWN','IS OPEN',None,GR);LB(v,t,c['less'],c['no']-.02,'LESS THAN','HALF?',None,RED);LB(v,t,c['mid']+.03,c['dia']-.02,'SOMEWHERE','IN BETWEEN?',None,GOLD)
    elif t<c['less']:
        q=t-c['wrap'];im=stage(t);bandleg(im,t,1,cl(q/.40),0,1);bandleg(im,t,2,-1,.30,1,False);v,p=view(im,*keys(t,[(c['wrap'],(90,262,1.25)),(c['less'],(100,262,1.4))]));on=1
        if q>.38:tick(v,220,112)
        LB(v,t,c['wrap']+.01,c['less']-.02,'WRAP IT','',None,GR)
    elif t<c['call']:
        q=t-c['no'];im=SOW.copy();stool(im,FT-14);shadow(im,160,FT+4,62,7,.7);man(im,T['wrap'][-1],2,80,YS,.95,0,mir=False);e=shake(q-.22,4) if q>.22 else(0,0);v,p=view(im,150+e[0],256+e[1],lp(1.13,1.28,ss(q,0,1)));cross(v,q-.16,58,120,150,190);on=2;LB(v,t,c['no']+.03,c['call']-.02,'NO TIGHT','BANDAGE',None,RED)
    elif t<c['mid']:
        q=t-c['call'];lx=lp(-60,46,ss(q,-.1,1.0));im=door(t,ss(q,.55,1.0),lx,lx*.03);v,p=view(im,*keys(t,[(c['call'],(172,250,1.12)),(c['mid'],(168,250,1.13))]));on=2;LB(v,t,c['call']+.03,c['mid']-.02,'CALL THE VASCULAR','TEAM, URGENTLY',None,RED)
    elif t<c['only']:
        q=t-c['dia'];im=artery(t,300,0,1,cuff=.85+.15*math.sin(t*9),n=15);v,p=view(im,*keys(t,[(c['dia'],(150,260,1.45)),(c['only'],(150,260,1.13))]))
        for s_ in(-1,1):a=p(150+s_*(88+7*math.sin(t*9)),196);arrow(v,a[0],a[1],-s_,0,1.2)
        y=int(lp(-60,80,ss(q,.05,.2)));v[max(0,y+3):y+59,15:261]=(8,6,14);v[max(0,y):y+56,12:258]=(22,16,40);v[max(0,y):y+2,12:258]=(244,206,96)
        if q>.2:txt(v,(135,y+16),'STIFF ARTERIES CAN',VT(32),(255,246,220),'mm');txt(v,(135,y+40),'READ FALSELY NORMAL',VT(32),(255,214,110),'mm')
        LB(v,t,c['dia'],c['ask']-.02,'OR DIABETES?','',None,GOLD);LB(v,t,c['ask'],c['only']-.02,'ASK THEM','FIRST',None,TEA)
    elif t<c['know']:
        q=t-c['only'];im=SCB.copy();g=.5+.5*math.sin(t*6.5);x=150;s=1.55;shadow(im,x+6,446,84,12,.7);a=ROLL[0];Aw=cv2.resize(a['im'],None,fx=s*(1-.07*g),fy=s*(1+.04*g),interpolation=0);Am=cv2.resize(a['m'].astype(np.uint8),None,fx=s*(1-.07*g),fy=s*(1+.04*g),interpolation=0)>0;h,w=Am.shape;paste(im,dict(im=Aw,m=Am),x-w//2,452-h+18)
        v,p=view(im,*keys(t,[(c['only'],(150,330,1.6)),(c['know'],(150,320,1.2))]))
        for s_ in(-1,1):a=p(150+s_*(116-12*g),360);arrow(v,a[0],a[1],-s_,0,1.5)
        LB(v,t,c['only']+.03,c['know']-.02,'A BANDAGE ONLY','SQUEEZES',None,BLU_,84)
    elif t<c['loop']:
        q=t-c['know'];im=INB.copy();k=X_>=150;im[k]=INR[k];im[:,148:152]=(246,236,214)
        for who,x,ins,ns,mir in((1,XL,'inv',('DEEP','SKV'),True),(2,XR,'ina',('PTA','ATA'),False)):
            see(im,T['sil'],T[ins],mir,x,YS,(130,150,240) if who==1 else (232,140,170))
            for n in ns:
                P=P2('T',n,mir,x,YS);P=P[P[:,1]>70]
                if who==1:tube(im,P,((5,(20,6,40)),(3,(170,50,120))))
                cells(im,P,t,8,.24 if who==1 else .15,who==2,r=2)
        v,p=view(im,*keys(t,[(c['know'],(150,280,1.3)),(c['loop'],(150,262,1.02))]))
        arrows(v,p,[(48,220)],-1,t,(120,190,255),1.3);arrows(v,p,[(252,220)],1,t,(255,150,120),1.3);LB(v,t,c['know']+.03,DUR-.32,'KNOW WHAT','IT IS SQUEEZING',None,GOLD)
    else:
        im=end0(t);v,p=view(im,*keys(t,[(c['loop'],(150,262,1.02)),(DUR,(150,262,1.0))]));LB(v,t,c['know']+.03,DUR-.32,'KNOW WHAT','IT IS SQUEEZING',None,GOLD)
    hud(v,t,on);return cuts(v,t,C,CK)
def solo_arm(t,q):
    im=SOB.copy();i=min(2,int((.5+.5*math.sin(t*6))*2.99));a=ARM[i];x,y=0,110;paste(im,a,x,y);k=(Y_>=y+278);im[k]=ramp(np.clip(.6+.05*N1-.002*(Y_-y-278),0,.99),hx(YLW),.9)[k];cx,cy=a['cuff'];P=bez([(cx+16,y+cy+14),(cx+60,y+cy+60),(cx+90,y+cy+10),(300,y+cy+30)],14).astype(np.int32);cv2.polylines(im,[P],False,(16,8,26),5);cv2.polylines(im,[P],False,(150,130,190),2);return im
def tag(v,x,y,s,col=(22,16,40),fg=(240,236,250)):
    w=int(ImageDraw.Draw(Image.new('1',(1,1))).textlength(s,font=VT(32)))+14;y=int(y);x=int(x);v[y+3:y+31,x+3:x+w+3]=(8,6,14);v[y:y+28,x:x+w]=col;txt(v,(x+w//2,y+15),s,VT(32),fg,'mm')
PUR_=(130,80,200);T['cy']=int(np.mean(np.nonzero(np.abs(T['cuff'][0]['im'].astype(int)-T['leg']['im'].astype(int)).sum(-1)>60)[0]))
if __name__=='__main__':main('twolegs',frame,DUR,sys.argv)
