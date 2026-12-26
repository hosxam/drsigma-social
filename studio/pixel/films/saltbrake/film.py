import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/saltbrake']
from scen import *
C,DUR=cues('saltbrake',dict(low=('dangerously',0,-.05),tue=('by tuesday',0,-.06),perf=('perfect',0,-.04),fri=('on friday',0,-.06),cant=('cant move',0,-.14),what=('what went',0,-.12),back=('go back',0,-.10),drink=('drinking',0,-.10),eat=('and barely',0,-.06),blood=('his blood',0,-.12),crept=('and water',0,-.06),skull=('the skull',0,-.10),threw=('so they',0,-.08),clever=('clever',0,-.08),undo=('but it',0,-.06),drip=('then came',0,-.12),morn=('by morning',0,-.10),fol=('and water',1,-.08),rush=('it rushed',0,-.10),shr=('they',1,-.08),stem=('and in',0,-.06),ins=('the insulation',0,-.08),order=('his brain',1,.18),never=('it never',0,-.08),sowas=('so was',0,-.12),no=('no if',0,-.02),seiz=('if low',0,-.08),strong=('he needs',0,-.10),now=('now',0,-.03),small=('small doses',0,-.10),up=('is up',0,-.05),brake=('then the',0,-.10),ten=('no more',0,-.10),drk=('for a',0,-.08),eight=('underfed',0,-.08),climb=('climbing',0,-.12),stop=('stop the',0,-.10),call=('and call',0,-.02),mon=('monday needed',0,-.10),tues=('tuesday needed',0,-.10)),tail=1.05)
c=C;PK=(214,70,96);BLU_=(40,120,220);TEAL=(20,150,138)
cam=lambda im,t,ks,sh=(0,0):(lambda K:view(im,K[0]+sh[0],K[1]+sh[1],K[2]))(keys(t,ks))
CUT=['what','back','blood','crept','skull','threw','undo','drip','morn','fol','rush','shr','stem','ins','order','never','sowas','seiz','strong','small','brake','ten','drk','eight','stop','call','mon','tues','loop'];C['loop']=DUR-.62
arrow=lambda v,a,b,col=(255,214,96):[cv2.arrowedLine(v,tuple(map(int,a)),tuple(map(int,b)),x,w,tipLength=.38) for x,w in(((20,8,24),7),(col,3))]
def frame(t):
    v=f0(t);return cuts(v,t,C,CUT)
def f0(t):
    if t<c['what'] or t>=c['loop']:                                    # ward, wall gauge
        if t>=c['loop']:t0=t-c['loop'];q=lp(.52,.50,t0);im=ward('front',t);gauge(im,90,94,q,0);v,p=cam(im,0,[(0,(140,250,1.11)),(1,(140,250,1.11))]);day(v,t,-9,'MONDAY',173,30);return v
        q=float(np.interp(t,[0,.06,.24,.32,.40,c['tue']+.10,c['tue']+.42,c['tue']+.52,c['tue']+.62,99],[.50,.46,.07,.13,.10,.10,.56,.49,.52,.52]));im=ward('front',t);gauge(im,90,94,q,jit=.008*math.sin(t*23))
        a=c['fri'];b=c['cant']
        for x,y in((97,392),(146,392)):
            for t0,h in((b+.05,62),(b+.70,44)):
                u=(t-t0)/.58
                if 0<u<1:
                    g=h*math.sin(math.pi*min(1,u*1.05));Y0=int(y);Y1=int(y-g)
                    if g>9:
                        for w_,cc in((13,(10,40,70)),(8,(150,234,255))):
                            cv2.line(im,(x,Y0),(x,Y1+6),cc,w_);cv2.fillPoly(im,[np.int32([(x-13-(w_-8)*.7,Y1+8+(w_-8)*.5),(x+13+(w_-8)*.7,Y1+8+(w_-8)*.5),(x,Y1-10-(w_-8)*.7)])],cc)
        sh=shake(t-.24,7) if t<c['tue'] else shake(t-c['tue']-.40,3);v,p=cam(im,t,[(0,(140,250,1.11)),(.5,(140,214,1.18)),(c['tue'],(140,212,1.20)),(a,(140,220,1.18)),(a+.40,(134,372,1.62)),(c['what'],(130,380,1.70))],sh)
        if t<a+.02:
            if t<c['tue']:day(v,t,-9,'MONDAY',173,30)
            else:day(v,t,c['tue'],'TUESDAY',163,30)
            tick(v,218,124,46,ss(t,c['perf'],c['perf']+.22))
        else:day(v,t,a,'FRIDAY',150,30)
        LB(v,t,.10,c['tue']-.04,'MONDAY: SODIUM','DANGEROUSLY LOW',None,RED);LB(v,t,c['tue']+.02,a-.04,'BY TUESDAY','PERFECT',None,(30,140,90));LB(v,t,b,c['what']-.04,"HE CAN'T MOVE",'HIS LEGS',None,RED)
        return v
    if t<c['back']:
        a=c['what'];im=ward('mid',t);v,p=cam(im,t,[(a,(150,262,1.30)),(c['back'],(144,232,1.62))]);LB(v,t,a+.02,c['back']-.04,'WHAT WENT','WRONG?',None,PK);return v
    if t<c['blood']:                                                   # the kitchen table
        a=c['back'];u=(t-a)/(c['blood']-a)*4.6;i=min(4,int(u));f=u-i;T_=[PR['table'][j] for j in(3,0,1,2,3,3)];im=T_[i].copy();k=BT<ss(np.float64(f),.62,.98);im[k]=T_[i+1][k];v,p=cam(im,t,[(a,(150,250,1.14)),(c['drink'],(196,262,1.62)),(c['eat']-.05,(204,262,1.74)),(c['eat']+.30,(118,276,1.66)),(c['blood'],(112,276,1.76))]);day(v,t,a+.02,'2 WEEKS AGO',56,28) if t<c['drink']+.35 else 0
        LB(v,t,c['drink'],c['eat']-.04,'HE WAS DRINKING','',None,GOLD);LB(v,t,c['eat'],c['blood']-.04,'AND BARELY','EATING',None,GOLD);return v
    if t<c['crept']:
        a=c['blood'];k=ss(t,a,c['crept']-.2);im=blood(t,34-24*k,14+94*k);v,p=cam(im,t,[(a,(150,250,1.12)),(c['crept'],(150,262,1.36))]);score(v,t,a,lp(.56,.14,k));LB(v,t,a+.02,c['crept']-.04,'HIS BLOOD FILLS','WITH WATER',None,BLU_);return v
    if t<c['skull']:
        a=c['crept'];k=ss(t,a+.15,c['skull']);s=lp(-.05,1.,k);im=vesrun(cells('wide',s),'wide',t,6,46);inside(im,'wide',t,21);flowp(im,'wide',t,False,1.,'w',84);v,p=cam(im,t,[(a,(120,300,1.55)),(c['skull'],(150,262,1.16))]);score(v,t,-9,.14);LB(v,t,a+.02,c['skull']-.04,'WATER CREEPS INTO','HIS BRAIN CELLS',None,BLU_);return v
    if t<c['threw']:                                                   # a closed box
        a=c['skull'];im=SEC['wide']['im'].copy();v,p=cam(im,t,[(a,(140,150,1.35)),(c['threw'],(142,132,1.62))],(1.2*math.sin(t*47),0));q=ss(t,a+.12,a+.45)*(1+.10*math.sin(t*16))
        for g in(200,232,262,292,325):
            e=np.array([math.cos(math.radians(g)),math.sin(math.radians(g))]);o=np.array([138,110.]);arrow(v,p(*(o+e*[52,40])),p(*(o+e*[52+22*q,40+18*q])))
        LB(v,t,a+.02,c['threw']-.04,"THE SKULL","WON'T STRETCH",None,GOLD);return v
    if t<c['undo']:                                                    # one cell throws its salts out
        a=c['threw'];b=c['clever'];k=ss(t,a+.35,b+.1);s=lp(1.,0.,k);im=vesrun(cells('near',s),'near',t,8+26*k,30);inside(im,'near',t,int(round(16-13*k)),s=s);flowp(im,'near',t,True,cl((t-a)*3)*(1-ss(t,b,b+.4)),'s',26,sp=1.25);flowp(im,'near',t+.3,True,cl((t-a-.3)*2)*(1-ss(t,b,b+.4)),'w',30,8);v,p=cam(im,t,[(a,(158,250,1.14)),(b,(150,254,1.30)),(c['undo'],(172,252,1.50))]);score(v,t,-9,.14)
        LB(v,t,a+.02,b-.04,'THEY THROW OUT','THEIR OWN SALTS',None,PK);LB(v,t,b,c['undo']-.04,'CLEVER:','NOW THEY FIT',None,TEAL);return v
    if t<c['drip']:                                                    # salts wait outside, days turn
        a=c['undo'];im=vesrun(cells('wide',0),'wide',t,30,30);inside(im,'wide',t,4);r=np.random.default_rng(2)
        for i in range(16):
            y=r.uniform(120,470);x=84+3*abs(math.sin(t*3+i*1.3))*(1+i%3);cube(im,x,y,4,t+i)
        v,p=cam(im,t,[(a,(110,240,1.62)),(c['drip'],(140,250,1.34))]);score(v,t,-9,.14)
        n=int((t-a)/.42);day(v,t,a+n*.42,'DAY %d'%(n+1),176,92) if n<4 else 0
        LB(v,t,a+.02,c['drip']-.04,'BUT IT TAKES','DAYS TO UNDO',None,PK);return v
    if t<c['morn'] or c['sowas']<=t<c['seiz']:                         # the drip
        one=t<c['morn'];a=c['drip'] if one else c['sowas'];im=DRB.copy();m=BAG['m'];sh=np.roll(np.roll(m,9,0),12,1)&~m;im[sh]=(im[sh]*.55).astype(np.uint8);im[m]=BGI[m];r=np.random.default_rng(3)
        lv=lp(118,150,ss(t,a,a+1.2)) if one else 208
        LR=(np.abs(X_-BL_[0])<BL_[2])&(np.abs(Y_-BL_[1])<BL_[3]);k=BAG['bag']&~LR&(np.abs(Y_-lv)<1.3);im[k]=(240,252,255);txt(im,(int(BL_[0]),int(BL_[1])),'SALINE',VT(32),(30,70,84),'mm')
        for i in range(70):
            x,y=r.uniform(60,240),r.uniform(max(lv+8,110),300)
            if BGE[int(y),int(x)] and not LR[int(y)-6:int(y)+7,int(x)-6:int(x)+7].any():cube(im,x,y+2*math.sin(t*2+i),4,i+t*.5)
        y=(t*2.6)%1;cy=BAG['cham'][1] if isinstance(BAG['cham'],(list,tuple)) else 360;dropw(im,150,cy-14+30*y*y,3)
        for i in range(5):yy=(t*150+i*34)%170+400;cube(im,150,yy,3,i)
        v,p=cam(im,t,[(a,(150,190,1.25)),(c['morn'],(150,300,1.42))] if one else [(a,(156,262,1.12)),(c['seiz'],(150,240,1.24))])
        if one:score(v,t,-9,.14);LB(v,t,a+.02,c['morn']-.04,'THEN CAME','THE DRIP',None,TEAL,)
        else:
            z=card(v,t-a-.02,'THE DRIP WAS','THE MISTAKE?',300);cross(v,t-c['no'],*z)
        return v
    if t<c['fol']:
        a=c['morn'];k=ss(t,a+.1,a+1.0);im=blood(t,10+100*k,40-34*k,11,95.);v,p=cam(im,t,[(a,(140,280,1.40)),(c['fol'],(160,250,1.13))],shake(t-a-.9,2));score(v,t,-9,lp(.14,.56,k));LB(v,t,a+.02,c['fol']-.04,'BY MORNING BLOOD','IS SALTY AGAIN',None,PK);return v
    if t<c['rush']:
        a=c['fol'];k=ss(t,a+.2,c['rush']);im=vesrun(cells('near',-.12*k),'near',t,56,0,120);flowp(im,'near',t,True,.55*cl((t-a)*2),'w',46,sp=.9);v,p=cam(im,t,[(a,(118,250,1.62)),(c['rush'],(140,250,1.30))]);score(v,t,-9,.56);LB(v,t,a+.02,c['rush']-.04,'WATER FOLLOWS','SALT',None,BLU_);return v
    if t<c['shr']:
        a=c['rush'];k=ss(t,a,c['shr']+.1);im=vesrun(cells('wide',-.8*k),'wide',t,54,10+40*k,140);flowp(im,'wide',t,True,1.,'w',150,sp=1.7);v,p=cam(im,t,[(a,(150,250,1.12)),(c['shr'],(140,262,1.24))]);score(v,t,-9,.56);LB(v,t,a+.02,c['shr']-.04,'IT RUSHES OUT','OF THE CELLS',None,RED);return v
    if t<c['stem']:
        a=c['shr'];k=ss(t,a-.1,a+.55);im=vesrun(cells('near',lp(-.35,-1,k)),'near',t,40,50,120);flowp(im,'near',t,True,1-k,'w',40,sp=1.6);v,p=cam(im,t,[(a,(182,250,1.34)),(c['stem'],(184,250,1.72))],shake(t-a-.2,3));score(v,t,-9,.56);LB(v,t,a+.02,c['stem']-.02,'THEY SHRIVEL','',None,RED);edge(v,(224,50,70));return v
    if t<c['ins']:                                                     # brainstem, the pons
        a=c['stem'];b=a+.34;w=t<b;S_=SEC['wide' if w else 'close'];im=S_['im'].copy();m=S_['pons'];g=.5+.5*math.sin(t*9);k=m&(BT<.55);im[k]=np.clip(im[k]*.7+np.array([130,40,20]),0,255).astype(np.uint8);e=(cv2.dilate(m.astype(np.uint8),K3)>0)&~m;im[e]=(255,214,80);X,Y=S_['c']
        v,p=cam(im,t,[(a,(150,190,1.2)),(b,(X,Y,2.3))] if w else [(b,(150,240,1.12)),(c['ins']-.12,(X,Y,1.45)),(c['ins'],(X,Y,2.4))]);score(v,t,-9,.56);LB(v,t,a+.02,c['ins']-.03,'IN THE BRAINSTEM','AT THE PONS',p(X,Y+(14 if not w else 0)),GOLD);return v
    if t<c['order']:
        a=c['ins'];k=ss(t,a+.05,c['order']-.12);im=wires(k,t,1.,lp(1.3,.42,k));r=np.random.default_rng(4)
        for i in range(26):
            q=t-a-r.uniform(.1,1.1);x,y=r.uniform(10,290),r.uniform(60,420);an=r.uniform(0,6)
            if q>0:y+=190*q*q+20*q;x+=14*math.sin(q*5+an);P=np.array([(-5,-2),(0,-4),(6,-1),(3,3),(-3,3)])@np.array([[math.cos(an+q*4),-math.sin(an+q*4)],[math.sin(an+q*4),math.cos(an+q*4)]])+[x,y];cv2.fillPoly(im,[np.int32(P)],(242,223,190));cv2.polylines(im,[np.int32(P)],True,(74,44,30),1)
        v,p=cam(im,t,[(a,(150,250,1.55)),(c['order'],(150,250,1.14))]);LB(v,t,a+.02,c['order']-.04,'THE INSULATION','COMES OFF',None,RED);return v
    if t<c['never']:                                                   # the order leaves the cortex and dies in the pons
        a=c['order'];S_=SEC['wide'];im=S_['im'].copy();X,Y=S_['c'];P=np.array(bez([(146,58),(150,96),(142,120),(X+3,Y-6)],40));q=(t-a)
        cv2.polylines(im,[np.int32(P)],False,(120,60,20),4);cv2.polylines(im,[np.int32(P)],False,(255,204,90),2);k=((X_-146)**2+(Y_-60)**2<(9+3*math.sin(t*12))**2)&(BT<.7);im[k]=(255,236,140)
        for j in range(4):
            u=(q*1.25-j*.30)
            if 0<=u<1:x,y=P[int(u*39)];cv2.circle(im,(int(x),int(y)),5,(90,30,10),-1);cv2.circle(im,(int(x),int(y)),4,(255,250,210),-1)
            elif 1<=u<1.3:x,y=P[-1];cv2.circle(im,(int(x),int(y)),int(4+34*(u-1)),(255,90,80),1)
        if q>.7:cv2.line(im,(int(X-10),int(Y+1)),(int(X+13),int(Y+1)),(40,8,16),5);cv2.line(im,(int(X-10),int(Y+1)),(int(X+13),int(Y+1)),RD,3)
        v,p=cam(im,t,[(a,(146,120,1.75)),(c['never'],(146,150,1.60))]);LB(v,t,a+.02,c['never']-.04,'HIS BRAIN STILL','GIVES THE ORDER',None,GOLD);return v
    if t<c['sowas']:
        a=c['never'];b=a+.62
        if t<b:im=wires(1.,t+.2,1.,.46);v,p=cam(im,t,[(a,(120,190,1.42)),(b,(150,270,1.42))])
        else:im=ward('front',t);v,p=cam(im,t,[(b,(118,392,1.75)),(c['sowas'],(118,384,1.95))])
        LB(v,t,a+.02,c['sowas']-.04,'IT NEVER','ARRIVES',None,RED,34);return v
    if t<c['strong']:
        a=c['seiz'];im=BBG.copy();storm(im,150,218,.98,1.,t);v,p=cam(im,t,[(a,(150,220,1.12)),(c['strong'],(150,216,1.26))],(2*math.sin(t*41),1.4*math.cos(t*37)));score(v,t,a,.14);LB(v,t,a+.02,c['strong']-.04,'LOW SODIUM CAUSES','A SEIZURE?',None,RED);return v
    if t<c['small']:                                                   # strong salt
        a=c['strong'];im=DBG.copy();q=ss(t,c['now']-.05,c['small']+.1);rot=-24
        put(im,SYR['im'],SYR['m'],lp(330,178,ss(t,a-.05,a+.25)),236,.82,rot);r=np.random.default_rng(5);e=np.array([math.cos(math.radians(24)),math.sin(math.radians(24))]);n_=np.array([-e[1],e[0]]);C0=np.array([178,236.]);w_=ss(t,c['now']-.02,c['small']+.1)
        for i in range(22):
            if t>a+.25:z=C0+e*lp(-16+100*(i/21),-16+24*(i/21),w_)+n_*r.uniform(-6,6);cube(im,z[0],z[1],4,i)
        for i in range(8):
            u=(t*2.2+i/8)%1
            if w_>0:z=C0-e*(166+60*u)+np.array([0,30*u*u]);cube(im,z[0],z[1],4,i+t*3)
        v,p=cam(im,t,[(a,(150,240,1.12)),(c['now'],(150,240,1.18)),(c['small'],(134,230,1.30))],shake(t-c['now'],3));X,Y=p(206,170);tagp(v,206,int(lp(90,112,ss(t,a+.1,a+.3))),'3% SALINE') if t>a+.15 else 0
        LB(v,t,a+.02,c['now']-.03,'HE NEEDS','STRONG SALT',None,TEAL);LB(v,t,c['now'],c['small']-.03,'NOW','',None,RED);return v
    if t<c['brake']:                                                   # small doses: push, push, push
        a=c['small'];T0=[a+.10,a+.85,c['up']-.05];n=0.2+sum(1.65*ss(t,x,x+.55) for x in T0);mv=any(x<t<x+.55 for x in T0);im=track(n,'push',int(t*8) if mv else 1);x=SC[0]+PX(n);y=SC[1]-PX(n)*TS
        v,p=viewp(im,x-36,y-92,keys(t,[(a,(1.12,)),(a+.6,(1.0,)),(c['brake'],(1.06,))])[0]);k=1-sum(ss(t,q,q+.5) for q in T0)/3;inset(v,t,k)
        for j,q in enumerate(T0):
            if t>q-.02:
                X_0=132+j*42;yy=int(lp(-30,46,ss(t,q,q+.12)));cube(v,X_0,yy,13,.0);
        LB(v,t,a+.02,c['up']-.04,'SMALL DOSES','',None,TEAL);LB(v,t,c['up'],c['brake']-.04,'UNTIL IT IS UP','BY 4 TO 6 mmol/L',None,(30,140,90));return v
    if t<c['ten']:                                                     # the shoe bites
        a=c['brake'];b=c['brake']+.42;i=int((t-a)*22)%6 if t<b-.12 else 6+min(2,int((t-b+.12)*16));im=WG['close'][i].copy()
        if t>b:
            r=np.random.default_rng(int(t*20))
            for _ in range(int(16*(1-ss(t,b,b+.5)))):x,y=99+r.uniform(-3,3),r.uniform(300,352);L=r.uniform(6,26);an=r.uniform(1.8,3.6);cv2.line(im,(int(x),int(y)),(int(x+L*math.cos(an)),int(y+L*math.sin(an))),(255,226,120),2)
        v,p=cam(im,t,[(a,(150,290,1.12)),(c['ten'],(136,316,1.42))],shake(t-b,6));LB(v,t,a+.02,c['ten']-.04,'THEN,','THE BRAKE',None,RED,34);return v
    if t<c['drk']:                                                     # 10 a day
        a=c['ten'];n=lp(5.6,7.7,1-(1-cl((t-a)/.8))**2);i=min(2,int((t-a)*5));im=track(n,'brake',i,(10,RD,ss(t,a+.1,a+.4)));x=SC[0]+PX(n);v,p=viewp(im,*keys(t,[(a,(x-84,250,1.16)),(a+.45,(x-60,240,1.10)),(a+.9,(x+34,222,1.10)),(c['drk'],(x+40,220,1.16))]));LB(v,t,a+.02,c['drk']-.04,'NO MORE THAN 10','mmol/L IN A DAY',None,RED);return v
    if t<c['eight']:
        a=c['drk'];im=PR['table'][2 if t<a+.72 else 3].copy();b=a+.70;v,p=cam(im,t,[(a,(212,250,2.0)),(b,(208,254,2.1)),(b+.22,(120,280,1.9)),(c['eight'],(112,280,2.0))]);LB(v,t,a+.02,b,'FOR A DRINKER','',None,GOLD);LB(v,t,b+.03,c['eight']-.03,'OR ANYONE','UNDERFED',None,GOLD);return v
    if t<c['stop']:                                                    # 8, then it runs away
        a=c['eight'];b=c['climb'];n=lp(5.2,5.9,ss(t,a,a+.5)) if t<b else 5.9+3.3*ss(t,b,c['stop']+.1);im=track(n,'brake' if t<b else 'solo',2 if t<b else int(t*24),(8,AM,ss(t,a+.05,a+.3)),0 if t<b else 1.,t);x=SC[0]+PX(n);y=SC[1]-PX(n)*TS;v,p=viewp(im,lp(548,x+30,ss(t,b,b+.4)),lp(238,y-86,ss(t,b,b+.4)),1.12,)
        LB(v,t,a+.02,b+.48,'FOR THEM, ONLY 8','mmol/L IN A DAY',None,GOLD);LB(v,t,b+.50,c['stop']+.02,'CLIMBING','TOO FAST?',None,RED)
        if t>b+.2:edge(v,(224,50,70))
        return v
    if t<c['call']:
        a=c['stop'];k=ss(t,a+.12,a+.42);s=PR['clamp'][int(round(k*7))];im=DRB.copy();m=s['m'];sh=np.roll(np.roll(m,9,0),12,1)&~m;im[sh]=(im[sh]*.55).astype(np.uint8);im[m]=s['im'][m]
        for i in range(9):
            yy=(i*46+(t*170 if t<a+.36 else (a+.36)*170))%470
            lim=lp(520,200+116*k,k)
            if s['tube'][min(519,int(yy)),150] and (yy<lim):cube(im,150,yy,4,i)
        v,p=cam(im,t,[(a,(150,250,1.15)),(c['call'],(150,268,1.42))],shake(t-a-.40,4));LB(v,t,a+.02,c['call']-.03,'STOP THE SALT','',None,RED);return v
    if t<c['mon']:
        a=c['call'];im=senior(t);v,p=cam(im,t,[(a,(150,230,1.14)),(c['mon'],(154,216,1.30))]);LB(v,t,a+.02,c['mon']-.04,'CALL A SENIOR','',None,TEAL);return v
    if t<c['tues']:
        a=c['mon'];n=lp(.6,3.2,ss(t,a,c['tues']+.2));im=track(n,'push',int(t*8));x=SC[0]+PX(n);y=SC[1]-PX(n)*TS;v,p=viewp(im,x-58,y-66,1.34);LB(v,t,a+.02,c['tues']-.04,'MONDAY NEEDED','A PUSH',None,(30,140,90),34);return v
    a=c['tues'];n=lp(5.2,6.4,1-(1-cl((t-a)/.6))**2);im=track(n,'brake',min(2,int((t-a)*6)),(8,AM,1.));x=SC[0]+PX(n);y=SC[1]-PX(n)*TS;v,p=viewp(im,x-78,y-74,keys(t,[(a,(1.30,)),(c['loop'],(1.16,))])[0]);LB(v,t,a+.02,c['loop']-.02,'TUESDAY NEEDED','A BRAKE',None,RED);return v
def tagp(v,x,y,s):
    w=len(s)*13+14;x0=min(VW-w-10,x-w//2);v[y+3:y+35,x0+3:x0+w+3]=(10,20,24);v[y-1:y+33,x0-1:x0+w+1]=(12,34,38);v[y:y+32,x0:x0+w]=(248,244,236);v[y:y+4,x0:x0+w]=(30,150,140);txt(v,(x0+w//2+1,y+17),s,VT(32),(20,40,50),'mm')
def inset(v,t,k):
    r=42;cx,cy=54,74;im=np.zeros((2*r+1,2*r+1,3),np.uint8);im[:]=(24,18,56);A=np.zeros((H,W,3),np.uint8);A[:]=(24,18,56);storm(A,60,60,.30,k,t,9);im=A[60-r:60+r+1,60-r:60+r+1];Y,X=np.mgrid[-r:r+1,-r:r+1];d=np.hypot(X,Y);s=v[cy-r:cy+r+1,cx-r:cx+r+1];m=d<r;s[m]=im[m];s[m&(d>r-4)]=(248,240,250);s[(d>r-5)&(d<r-3.6)]=(20,10,30);s[m&(d>r-1.4)]=(20,10,30)
BGE=cv2.erode(BAG['bag'].astype(np.uint8),np.ones((15,15)))>0;BL_=(141,202,55,48)
DRB=bgd('0a1a22 123038 1c4a50 2c6668 48867e',12,(110,190,120));_q=BAG['im'].astype(int);BGI=BAG['im'].copy()
if __name__=='__main__':main('saltbrake',frame,DUR,sys.argv)
