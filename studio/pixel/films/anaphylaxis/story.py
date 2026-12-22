TY=None
RU=np.random.default_rng(8).random((60,3))
MX,MY_=150,344
def ring_s(t):
    """how closed the airway is, through the whole film"""
    c=C;return keys(t,[(0,(.05,)),(c['throat'],(.05,)),(c['throat']+1.0,(.80,)),(c['look']-.05,(.80,)),(c['look'],(.10,)),(c['wide'],(.16,)),(c['air'],(.42,)),(c['press']-.25,(.80,)),(c['adr'],(.86,)),(c['sq'],(.84,)),(c['opens']+.1,(.80,)),(c['calm']-.15,(.10,)),(c['back'],(.05,)),(c['just']-.2,(.80,)),(DUR+9,(.8,))])[0]
def hook(t):
    c=C;k=lp(0,6,ss(t,.10,.34)) if t<.40 else lp(6,12,ss(t,.42,.98));i=int(round(k));im=CAFE.copy();w=ss(t,.2,.6);j=.6*math.sin(t*23)*(t>1)
    g=(lp(.16,0,ss(t,.5,.7)),lp(-.06,0,ss(t,.5,.7)));woman(im,'hook',i,blink(t,1.+.2*w) if t>1.3 else 1.+.2*w,w,0,0,.45*ss(t,1.5,c['look']),.7*ss(t,.9,2.),0,g,0,j)
    q=t-.12;x0,y0=247,214
    if q<0:pnut(im,x0,y0,-52,.92)
    elif q<.8:
        y=y0-34*q+640*q*q;x=x0-66*q;
        if y<560:pnut(im,x,y,-52+q*560,.92)
        r=np.random.default_rng(2)
        for m in range(9):vx,vy=r.uniform(-90,90),r.uniform(-120,10);fly(im,PEA,x0+vx*q,y0+vy*q+520*q*q) if q<.7 else 0
    return im
def frame(t):
    c=C;s=ring_s(t);P1_=c['look']
    if t<c['look'] or t>=LOOP:
        T=t if t<LOOP else 0.;T=max(0,T);im=hook(T);v,p=view(im,*keys(T,[(0,(172,214,1.24)),(.35,(168,224,1.22)),(1.1,(150,250,1.14)),(c['why'],(150,256,1.13)),(c['look']-.35,(150,250,1.15)),(c['look'],(140,330,2.3))]))
        if t<LOOP:
            R=86*ss(t,c['throat']-.02,c['throat']+.22)*(1+.012*math.sin(t*9));cx,cy=p(118,366);w=ss(t,c['look']-.35,c['look'])
            scope(v,lp(cx,135,w),min(lp(cy,240,w),342),R+w*130,t,s)
            u=ss(t,c['why']+.05,c['why']+.40)*(1-ss(t,c['look']-.4,c['look']-.2))
            if u>0:capsule(v,lp(330,222,u),340+3*math.sin(t*5),-.62+.10*math.sin(t*3.3),1.18)
            LB(v,t,.14,c['why']-.05,'ONE PEANUT','HER THROAT CLOSES',None,RED,34);LB(v,t,c['why'],c['look']-.12,'SO WHY NOT AN','ANTIHISTAMINE?',None,BLU,34)
            if t>c['throat'] and int(t*5)%2==0:edge(v,(224,30,50))
    elif t<c['lips']:          # inside the vessel: mast cells, then wide and leaky
        w1=ss(t,c['wide']+.05,c['wide']+.95);lk=ss(t,c['leak']-.1,c['leak']+.7);hw=lp(38,72,w1)+1.2*math.sin(t*8);im=vessel(t,hw,lp(0,10,lk),.85*lk,lk,lerp_sp(t));t0=c['burst'];kd=(0,1,2,3)
        mast(im,MX,MY_,t,t0,1.,kd,True,0,ss(t,c['mast']-.4,c['burst']-.1),tk=c['more']);mast(im,284,470,t,t0+.35,.72,kd,True,0,ss(t,c['mast'],c['burst']),seed=2,tk=c['more'])
        v,p=view(im,*keys(t,[(c['look'],(150,168,2.1)),(c['look']+.75,(150,172,1.45)),(c['mast']-.05,(150,190,1.30)),(c['mast']+.45,(150,340,1.55)),(c['burst']+.3,(150,336,1.62)),(c['histo'],(150,318,1.34)),(c['more'],(150,300,1.20)),(c['wide']-.05,(150,292,1.16)),(c['wide']+.4,(150,206,1.14)),(c['leak'],(150,222,1.18)),(c['leak']+.7,(138,266,1.62)),(c['lips'],(138,272,1.68))]))
        LB(v,t,c['look']+.1,c['mast']-.05,'LOOK INSIDE','HER BLOOD VESSELS',None,RED);LB(v,t,c['mast']+.12,c['histo']-.05,'MAST CELLS','BURST OPEN',None,GOLD);LB(v,t,c['histo']+.1,c['more']-.05,'HISTAMINE','',None,GOLD);LB(v,t,c['more'],c['wide']-.05,'AND A LOT MORE','WITH IT',None,(174,46,152));LB(v,t,c['wide']+.05,c['leak']-.05,'VESSELS GO WIDE','',None,RED);LB(v,t,c['leak'],c['lips']-.05,'AND THEY LEAK','',p(135,VC+hw+9),GOLD)
        gauge(v,s,t=t) if t>c['mast'] else 0
    elif t<c['air']:           # lips
        a=c['lips'];k=ss(t,a+.15,c['air']-.15);im=CAFE.copy();woman(im,'sw',int(round(7*k)),blink(t,1.1),1.,k,0,.62*ss(t,a,c['air']),.5+.5*k,0);v,p=view(im,*keys(t,[(a,(146,240,1.14)),(a+.35,(146,244,1.2)),(c['air'],(144,254,1.72))]));LB(v,t,a+.08,c['air']-.05,'HER LIPS SWELL','',p(150,272),RED);gauge(v,s,t=t)
    elif t<c['press']:         # airway
        a=c['air'];v,p=view(airway(t,s),*keys(t,[(a,(150,214,1.12)),(c['press'],(150,222,1.34))]));LB(v,t,a+.08,c['press']-.05,'HER AIRWAY','NARROWS',p(150,250),RED,378);gauge(v,s,t=t);edge(v,(224,30,50)) if int(t*5)%2==0 else 0
    elif t<c['anti']:          # pressure
        a=c['press'];k=ss(t,c['drops']-.35,c['drops']+.45);bp=(int(lp(118,78,k)),int(lp(72,48,k)));v,p=view(room(t,.55,bp,k>.35,k),*keys(t,[(a,(147,104,1.85)),(c['drops']+.35,(147,108,1.95)),(c['anti']-.05,(146,250,1.12))]));LB(v,t,a+.08,c['anti']-.05,'HER PRESSURE','DROPS',p(168,139),RED)
        if k>.5 and int(t*6)%2==0:edge(v,(224,30,50))
    elif t<c['itch']:          # one door
        a=c['anti'];b=c['blocks'];f=ss(t,b-.15,b+.35) if t>b-.15 else 0;im=door_scene(t,1 if t>b+.33 else 0,f);op=ss(t,b-.45,b-.15)*26
        if t<b+.5:
            y=lp(-60,72,ss(t,a+.05,a+.45));cx=150
            if op<25.5:capsule(im,cx,y,.35,1.35,op)
            r=np.random.default_rng(1)
            for i in range(20):
                q=(t-b+.35)/.8
                if 0<q<1.6:fly(im,ANTs,cx+r.uniform(-90,90)*q,y+r.uniform(-20,110)*q)
        if b+.33<t<b+.55:cv2.circle(im,(DX[0],MY-38),int(16+90*(t-b-.33)),(255,255,255),2)
        v,p=view(im,*keys(t,[(a,(150,220,1.10)),(b-.1,(150,226,1.12)),(b+.7,(100,262,1.62)),(b+1.5,(104,262,1.62)),(c['itch']-.1,(150,262,1.12))]));LB(v,t,a+.1,b-.05,'THE ANTIHISTAMINE','',None,BLU);LB(v,t,b+.1,c['itch']-.05,'BLOCKS ONE DOOR','ONLY ONE',p(DX[0],MY-30),BLU)
    elif t<c['swell']:         # itch
        a=c['itch'];v,p=view(room(t,lp(.95,.05,ss(t,a+.25,c['swell']-.15)),(78,48),True,.7),*keys(t,[(a,(150,350,1.75)),(c['swell'],(150,320,1.35))]));LB(v,t,a+.05,c['swell']-.05,'IT HELPS THE ITCH','',None,GRN,40)
    elif t<c['adr']:           # it goes on
        a=c['swell'];b=c['leak2']
        if t<b:v,p=view(airway(t,s),*keys(t,[(a,(150,214,1.5)),(b,(150,218,1.30))]));LB(v,t,a+.05,b-.05,'BUT THE SWELLING','GOES ON',p(150,262),RED,378)
        else:
            im=vessel(t,72+1.2*math.sin(t*8),10,.95,1.,.7);mast(im,MX,MY_+30,t,c['leak2']-1.,1.,(1,2,3,0),True,tk=c['leak2']-9);v,p=view(im,*keys(t,[(b,(150,232,1.30)),(c['adr'],(150,240,1.14))]));q=t-b-.08
            if q>0:z=card(v,q,'ANTIHISTAMINE','FIRST?',150);cross(v,q-.52,*z)
            LB(v,t,b+.02,c['adr']-.04,'THE LEAK GOES ON','',None,RED)
        gauge(v,s,t=t)
    elif t<c['opens']:         # adrenaline squeezes
        a=c['adr'];b=c['sq'];k=ss(t,b+.05,b+.95);im=vessel(t,lp(72,29,k)+1.0*math.sin(t*8),lp(10,0,ss(t,b+.1,b+.75)),.95*(1-.6*k),1-ss(t,b+.2,b+.8),1+.8*k);mast(im,MX,MY_+30,t,a-6,1.,(1,2,3),True,calm=1,gone=.62);hw=lp(72,29,k)
        for i in range(54):
            u1,u2,u3=RU[i];sp=.45+.35*u1;q=(t-a-.05)*sp*1.5-u2*.9
            if q>0:
                q%=1.;x=-12+324*q;y=VC+(u3*2-1)*(hw-8)+2*math.sin(t*5+i);fly(im,ADR[2 if i%3 else 1],x,y)
        if k>0:                 # arrows of force on both walls
            for x in(55,150,245):
                for sg in(-1,1):
                    y=int(VC+sg*(hw+40-10*abs(math.sin(t*6))));z=np.array([(x-9,y),(x+9,y),(x,y-sg*13)],np.int32);cv2.fillPoly(im,[z],(70,240,190));cv2.polylines(im,[z],True,(4,30,34),2)
        v,p=view(im,*keys(t,[(a,(150,168,1.62)),(b-.05,(150,170,1.48)),(b+.5,(150,196,1.16)),(c['opens'],(150,196,1.22))]));LB(v,t,a+.08,b-.05,'ADRENALINE','IS DIFFERENT',None,GRN);LB(v,t,b,c['opens']-.05,'SQUEEZES','THE VESSELS',None,GRN);gauge(v,s,t=t)
    elif t<c['calm']:
        a=c['opens'];v,p=view(airway(t,s),*keys(t,[(a,(150,214,1.34)),(c['calm'],(150,222,1.12))]));LB(v,t,a+.05,c['calm']-.05,'OPENS','THE AIRWAYS',None,GRN,378);gauge(v,s,t=t)
    elif t<c['thigh']:         # calm
        a=c['calm'];k=ss(t,a+.2,a+1.);im=TI.copy();e=BT<.6*(1-k);im[e]=TIO[e];mast(im,150,262,t,a-.85,1.32,(0,1,2,3),None,0,0,lim=.62)
        for i in range(22):
            an=i*2*math.pi/22;q=ss(t,a+.02*i,a+.55+.02*i);R=lp(230,MR*1.32+3,q);fly(im,ADR[2],150+R*math.cos(an+.6*(1-q)+.5*(t-a)),262+R*math.sin(an+.6*(1-q)+.5*(t-a)))
        if k>0:R=int(MR*1.32+12+3*math.sin(t*5));cv2.circle(im,(150,262),R,(16,60,60),4);cv2.circle(im,(150,262),R,(90,240,200),2)
        v,p=view(im,*keys(t,[(a,(150,262,1.3)),(c['thigh'],(150,262,1.14))]));LB(v,t,a+.05,c['thigh']-.05,'CALMS THE CELLS','THAT STARTED IT',None,GRN);gauge(v,s,t=t)
    elif t<c['straight']:      # outer thigh
        a=c['thigh'];b=c['straight'];x=lp(330,TG[0]+62,ss(t,a+.25,a+.75));x=lp(x,TG[0]+34,ss(t,b-.3,b-.1));v,p=view(thigh(t,x,0),*keys(t,[(a,(150,262,1.10)),(b,(172,244,1.42))]));LB(v,t,a+.08,b-.04,'OUTER THIGH','HALFWAY DOWN',p(*TG),GOLD)
    elif t<c['flat']:          # into the muscle
        a=c['straight'];pl=ss(t,c['half']-.05,c['half']+1.1);n=c['now'];dx,dy=shake(t-a-.42,5);v,p=view(section(t,ss(t,a+.05,a+.42)**.8,pl),*keys(t,[(a,(150+dx,232+dy,1.12)),(c['half'],(130+dx,236+dy,1.24)),(n,(126,236,1.30)),(c['flat'],(122,236,1.36))]))
        LB(v,t,a+.05,c['half']-.05,'STRAIGHT INTO','THE MUSCLE',p(62,250),RED);LB(v,t,c['half'],c['flat']-.04,'HALF A MILLIGRAM','FOR AN ADULT',None,GOLD);stat(v,t,c['half']+.1,'0.5 MG','DOSE',(255,206,90),73,34)
    elif t<c['send']:          # flat, five minutes, again
        a=c['flat'];b=c['not5'];g=c['again'];k=ss(t,a+.15,a+.95);im=ward(t,k,(78,48) if t<g+.4 else (int(lp(78,118,ss(t,g+.4,c['send']-.1))),int(lp(48,72,ss(t,g+.4,c['send']-.1)))),t<g+.75)
        if t>g-.15:
            q=ss(t,g-.15,g+.18);S_=np.zeros((H,W,3),np.uint8);J=im.copy();syringe(J,int(lp(300,0,1)) if False else 180,150,ss(t,g+.25,g+.8));m=(J!=im).any(-1);Mx=cv2.getRotationMatrix2D((134,150),62,.80);Mx[0,2]+=196-134;Mx[1,2]+=lp(120,TY,q)-150;JJ=cv2.warpAffine(J,Mx,(W,H),flags=0);mm=cv2.warpAffine(m.astype(np.uint8),Mx,(W,H),flags=0)>0;im[mm]=JJ[mm]
        v,p=view(im,*keys(t,[(a,(150,262,1.10)),(b-.05,(150,270,1.14)),(g,(150,262,1.10)),(g+.5,(172,262,1.32)),(c['send'],(172,262,1.36))]))
        if t>=b:
            q=ss(t,b,b+.12);sec=int(round(300*(1-cl((t-b-.1)/(g-b-.15)))));x,y=22,int(lp(166,136,ss(t,g,g+.4)));h=max(2,int(44*q));v[y-3:y+h+3,x-3:x+115]=(18,16,24);v[y:y+h,x:x+112]=(10,26,30)
            if q>.95:txt(v,(x+56,y+23),f'{sec//60}:{sec%60:02d}',VT(48),(255,186,70) if sec else ((255,74,88) if int(t*6)%2 else (255,190,190)),'mm')
        LB(v,t,a+.08,b-.05,'LAY HER FLAT','',None,GRN);LB(v,t,b,g-.05,'NOT BETTER','IN 5 MINUTES?',None,GOLD);LB(v,t,g,c['send']-.05,'GIVE IT AGAIN','',None,GOLD)
    elif t<c['just']:          # smile, then it returns
        a=c['send'];b=c['back'];e=c['hours'];im=CAFE2.copy() if False else WALL2.copy();k=ss(t,a+.2,a+.8);z=ss(t,e-.1,c['just']-.35)
        if t<b+.2:woman(im,'sm',int(round(5*k)),blink(t,.95-.12*k),1-k,0,k,0,0,0)
        else:woman(im,'sw',int(round(6*z)),blink(t,.95+.2*z),z,z,0,.62*z,z,0)
        v,p=view(im,*keys(t,[(a,(146,250,1.12)),(b-.1,(146,250,1.22)),(b+.4,(146,262,1.12)),(c['just'],(146,250,1.22))]));LB(v,t,a+.08,b-.05,'SHE SMILES?','DON\'T SEND HER YET',None,GRN) if False else LB(v,t,a+.08,b-.05,'SHE SMILES','KEEP HER HERE',None,GRN)
        if t>b:u=ss(t,b,b+.18);clock(v,230,int(lp(-60,50,u)),32,2+ss(t,b+.2,c['just']-.3)*5.);LB(v,t,b+.05,c['just']-.05,'IT CAN COME BACK','HOURS LATER',None,RED)
        gauge(v,s,t=t)
        if z>.3 and int(t*5)%2==0:edge(v,(224,30,50))
    else:v=rule(t)
    return cuts(v,t,C,['look','lips','air','press','anti','itch','swell','leak2','adr','opens','calm','thigh','straight','flat','send','just'])if t<LOOP-.12 else mosaic(v,max(0,1-abs(t-LOOP)/.13))
def lerp_sp(t):return 1.
WALL2=cv2.GaussianBlur(ROOM,(1,1),0);WALL2[232:]=ROOM[200:201];
def _w2():
    im=ramp(np.clip(.52+.02*noise(H,W,1,2)+.16*(1-_Y/360)-.12*np.abs(_X-150)/150,0,.99),hx('5a7a80 7c9ca0 9cbabc bcd4d4 d8e8e6'),.8)
    for x in range(-8,W,62):im[:,max(0,x):max(0,x+1)]=(96,128,134);im[:,max(0,x+1):max(0,x+2)]=(226,240,238)
    im[150:168]=ROOM[150:168];return im
WALL2=_w2()
def panelrow(v,y,h,col,u):
    hh=max(3,int(h*u));y0=y+(h-hh)//2;v[y0+4:y0+hh+4,18:260]=(5,6,10);v[y0-2:y0+hh+2,14:256]=(150,164,172);v[y0:y0+hh,16:254]=(10,24,30);v[y0:y0+3,16:254]=col
def rule(t):
    c=C;a=c['just'];b=c['t1'];v=(vessel(t,44,0,0,0)[20:20+VH,15:15+VW]*.5).astype(np.uint8)
    u=ss(t,a,a+.14);panelrow(v,40,126,BLU,u)
    if u>.95:
        w=room(t,.95)[272:272+80,40:40+112];w=np.roll(w,int(2*math.sin(t*22)) if t<c['ah'] else 0,1);v[47:127,22:134]=w;v[47:127,22:134][[0,-1]]=(4,10,14);v[47:127,22:134][:,[0,-1]]=(4,10,14);txt(v,(142,54),'JUST',VT(32),(226,236,236));txt(v,(142,80),'AN ITCH?',VT(32),(226,236,236))
        if t>c['ah']:q=ss(t,c['ah'],c['ah']+.12);v[131:131+int(31*q),22:248]=(20,70,150);v[131:133,22:248]=(130,190,255);txt(v,(135,147),'ANTIHISTAMINE',VT(32),(240,248,255),'mm') if q>.9 else 0
    if t>a+.35 and t<b+.1:capsule(v,135,int(lp(560,292,ss(t,a+.35,a+.75))+4*math.sin(t*4)),-.5+.22*math.sin(t*2.3),2.1)
    if t>b:
        u=ss(t,b,b+.14);panelrow(v,184,236,RED,u)
        if u>.95:
            sA=.62+.16*math.sin(t*5)
            for i,(k,nm) in enumerate((('t1','THROAT'),('t2','BREATHING'),('t3','PRESSURE'))):
                x=22+i*77;w=72;y=194
                if t<c[k]:v[y:y+96,x:x+w]=(18,36,42);continue
                if i==0:A=airway(t,sA);z=cv2.resize(A[84:344,34:266],(72,96),interpolation=0) if False else A[70:358,42:258][::3,::3];v[y:y+96,x:x+w]=z[:96,:72]
                elif i==1:v[y:y+96,x:x+w]=lungw(t)
                else:
                    v[y:y+96,x:x+w]=(6,18,22);v[y:y+96:8,x:x+w]=(10,36,40);v[y:y+96,x:x+w:8]=(10,36,40);txt(v,(x+36,y+34),'78',VT(48),(255,74,88) if int(t*5)%2 else (255,170,170),'mm');v[y+53:y+55,x+14:x+58]=(255,74,88);txt(v,(x+36,y+74),'48',VT(32),(255,74,88),'mm')
                v[y:y+96,[x,x+w-1]]=(4,10,14);v[[y,y+95],x:x+w]=(4,10,14);q=t-c[k]
                if q<.16:v[y:y+96,x:x+w]=255-(255-v[y:y+96,x:x+w])//3
            for k,s1 in((('t1','HER THROAT')),(('t2','HER BREATHING')),(('t3','HER PRESSURE'))):
                nx={'t1':'t2','t2':'t3','t3':'last'}[k]
                if c[k]<=t<(c[nx]):txt(v,(135,312),s1,VT(32),(255,214,206),'mm')
            if t>c['last']:
                q=ss(t,c['last'],c['last']+.12);h=int(62*q);v[336-0:336+h,24:246]=(16,120,104);v[336:339,24:246]=(120,255,214);z=abs(math.sin((t-c['last'])*7));v[336+h-3:336+h,24:246]=(int(120*z),255,214);txt(v,(135,312),'ANY OF THESE',VT(32),(255,214,206),'mm')
                if q>.9:txt(v,(135,368),'ADRENALINE',VT(48),(255,255,255),'mm',(4,40,40))
    return v
_L=asset('lungs');_lz=np.zeros((300,270,3),np.uint8);_lz[:]=(12,18,28);_lz[_L['m']]=_L['im'][_L['m']]
def lungw(t):
    k=1+.03*math.sin(t*9);z=cv2.warpAffine(_lz,np.float32([[k/3.55,0,36-135*k/3.55],[0,k/3.55,50-140*k/3.55]]),(72,96),flags=cv2.INTER_NEAREST,borderMode=cv2.BORDER_CONSTANT,borderValue=(12,18,28));return z

def _ty():
    a_,m=BD['body'][11];return OY[11]+int(np.nonzero(m[:,196])[0].min())+24
TY=_ty()
