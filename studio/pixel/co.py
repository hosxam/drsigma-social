import inspect,re
from flat import *
from flat import _X,_Y
import flat as FL
Q=json.load(open('q_co.json'));C=Q['c'];DUR=Q['dur'];N=int(DUR*30)
OX=hx('0b3a66 1b78bd 4fb9ee a9e4ff f2fcff');CO=hx('2a2208 6a5710 b7951a f0d446 fff6b0');HBp=hx('3a0610 6d0f1c a81e2a d63f3f f07a66 ffb9a0');YEL=(214,176,30);CY=(50,150,220)
_b=lambda im,x,y,r,p,l:M.blob(im,x,y,r,r,p,l)
def mol(im,x,y,p,r=6,rot=0.):
    l=(8,20,40) if p is OX else (30,22,4);dx,dy=math.cos(rot)*r*.75,math.sin(rot)*r*.75;_b(im,x-dx,y-dy,r,p,l);_b(im,x+dx,y+dy,r*(1 if p is OX else .82),p,l)
# room: the bedside without drip, pump and cannula, plus a heater
src=inspect.getsource(S.bedside);a,b=src.index('    # iv pole'),src.index('    # monitor');src=src[:a]+src[b:]
a,b=src.index('    # saline + potassium'),src.index('    # bed / blanket');src=src[:a]+src[b:]
a=src.index("    I=Image.fromarray(im);d=ImageDraw.Draw(I);tip,ent");src=src[:a]+'    return im\n'
ns=dict(S.__dict__);exec(src,ns);ROOM=ns['bedside']()
def heater(im,t,on=1.):
    I=Image.fromarray(im);d=ImageDraw.Draw(I);ol=(40,34,46);x0,y0,x1,y1=212,96,290,232
    d.rectangle((246,0,256,y0),fill=(150,140,130),outline=ol);d.line((248,0,248,y0),fill=(206,198,186))
    S.panel(d,(x0,y0,x1,y1),(120,108,104),(176,164,156),(76,66,66),ol);S.panel(d,(x0+6,y0+22,x1-6,y1-26),(38,20,18),(20,10,10),(80,40,30),ol)
    for i in range(6):
        g=.6+.4*math.sin(t*7+i*1.7);c=(int(255),int(110+70*g),int(30+30*g)) if on>.5 else (90,70,66);y=y0+30+i*10;d.rectangle((x0+10,y,x1-10,y+4),fill=c);d.line((x0+10,y,x1-10,y),fill=(255,236,170) if on>.5 else (120,100,96))
    for x in(x0+18,x0+38,x0+58):d.ellipse((x-5,y1-18,x+5,y1-8),fill=(206,196,186),outline=ol)
    d.rectangle((x0+2,y1,x0+12,y1+6),fill=ol);d.rectangle((x1-12,y1,x1-2,y1+6),fill=ol);d.line((x0+10,y0+12,x1-10,y0+12),fill=ol,width=2);d.line((x0+10,y0+17,x1-10,y0+17),fill=ol,width=2);im[:]=np.array(I)
PX_=[(58,297),(20,288)]
def probe(im,t):
    I=Image.fromarray(im);d=ImageDraw.Draw(I);ol=(26,26,40);cab=[tuple(x) for x in bez([(12,288),(-6,300),(8,380),(-8,420)],14)];d.line(cab,fill=ol,width=5);d.line(cab,fill=(110,124,150),width=2)
    q=cv2.boxPoints(((38,292),(56,34),12));q=[tuple(map(int,p)) for p in q];d.polygon(q,fill=(70,84,116),outline=ol);q2=[tuple(map(int,p)) for p in cv2.boxPoints(((36,284),(48,9),12))];d.polygon(q2,fill=(120,140,178));q3=[tuple(map(int,p)) for p in cv2.boxPoints(((48,294),(24,14),12))];d.polygon(q3,fill=(20,30,40),outline=ol)
    im[:]=np.array(I);g=.6+.4*math.sin(t*9);cv2.circle(im,(28,291),4,(int(255*g),50,40),-1);cv2.circle(im,(28,290),1,(255,220,200),-1)
def room(t,gas=0.,pale=0.,val=96,on=1.):
    im=ROOM.copy();heater(im,t,on)
    if pale>0:
        s=im[226:526].copy();skin=(s[...,0]>s[...,2].astype(int)+28)&(np.arange(226,H)[:,None]>268);g=(s.astype(float)@np.array([.3,.59,.11]))[...,None]*np.array([.94,.95,1.02]);s[skin]=np.clip(s*(1-.7*pale)+g*.7*pale,0,255).astype(np.uint8)[skin];im[226:526]=s
    probe(im,t);x0,y0,x1,y1=S.MONB;im[y0:y1+1,x0:x1+1]=(6,18,22);im[y0:y1+1:9,x0:x1+1]=(10,36,40);im[y0:y1+1,x0:x1+1:9]=(10,36,40)
    pts=np.array([(x0+3+i,int(y0+20-9*(math.exp(-(((t-i/60)*1.4)%1-.25)**2/.012)+.4*math.exp(-(((t-i/60)*1.4)%1-.55)**2/.01)))) for i in range(x1-x0-5)],np.int32);cv2.polylines(im,[pts],False,(24,90,110),3);cv2.polylines(im,[pts],False,(90,220,250),1)
    txt(im,(x0+5,y1-34),'SpO2',SK,(150,220,240));txt(im,(x1-5,y1-20),f'{val}%',VT(48),(70,240,170),'rm')
    if gas>0:
        r=np.random.default_rng(8)
        for i in range(int(46*gas)):
            sp=r.uniform(26,60);q=(t*sp/300+r.uniform())%1;x=lp(236,r.uniform(-30,120),q);y=lp(150,r.uniform(120,470),q)+8*math.sin(t*2+i);rr=int(4+10*q);k=((_X-x)**2+(_Y-y)**2<rr*rr)&(np.tile(B8+.5,(66,38))[:H,:W]<.42*(1-.5*q));im[k]=(im[k]*.35+np.array([196,186,70])*.65).astype(np.uint8)
            if i%4==0:mol(im,x,y,CO,4,t+i)
    return im
def beam(t,qmark=False):
    im=np.zeros((H,W,3),np.uint8);im[:]=ramp(np.clip(.25+.1*noise(H,W,20,4),0,.99),hx('0d1220 141b2c 1c2538 263047'),.9)
    v=np.clip(1-np.abs(_Y-262)/118,0,1);sk=ramp(np.clip(.2+.62*v**.6+.03*noise(H,W,2,5),0,.99),hx('5a2622 8c4334 b9694c dc926c f3bd96 ffdfc0'),.7);m=(np.abs(_Y-262)<112)&(_X>-1);im[m]=sk[m]
    for y0 in(150,373):im[y0:y0+2]=(60,22,24)
    L=(_Y>212)&(_Y<312);im[L]=ST[M.LUM[0]+4:M.LUM[0]+4+99][np.arange(99)%max(1,M.LUM[1]-M.LUM[0]-8)][:99].reshape(99,W,3) if False else (74,14,28);im[208:213]=(238,150,150);im[311:316]=(238,150,150);im[212]=(120,30,50);im[311]=(120,30,50)
    for i in range(16):
        x=(i*41+t*62)%(W+60)-30;y=232+(i*37)%62;M.spr(im,RB[0][int(t*2+i)%8],x,y);
    g=.5+.18*math.sin(t*8);k=(np.abs(_X-150)<26+(_Y-150)*.05)&(_Y>126)&(_Y<404);im[k]=np.clip(im[k]*(1-g*.55)+np.array([255,40,40])*g*.75,0,255).astype(np.uint8);k=(np.abs(_X-150)<6)&(_Y>126)&(_Y<404);im[k]=np.clip(im[k].astype(int)+60,0,255)
    I=Image.fromarray(im);d=ImageDraw.Draw(I);ol=(16,18,30)
    for y0,y1 in((62,132),(398,470)):S.panel(d,(38,y0,262,y1),(70,84,116),(126,146,186),(42,52,78),ol);
    d.rectangle((128,122,172,134),fill=(255,90,80),outline=ol);d.rectangle((132,124,168,127),fill=(255,220,210));d.rectangle((118,396,182,408),fill=(40,60,90),outline=ol)
    for i in range(5):d.rectangle((122+i*12,399,130+i*12,404),fill=(110,180,220) if int(t*10)%5!=i else (240,250,255))
    im=np.array(I);txt(im,(150,92),'LIGHT',SK,(200,214,240),'mm');txt(im,(150,436),'SENSOR',SK,(200,214,240),'mm');return im
SEAT=[(104,196),(196,196),(104,300),(196,300)]
def haem(t,occ,fly=()):   # occ: per seat 0 empty,1 O2,2 CO
    im=np.zeros((H,W,3),np.uint8);im[:]=ramp(np.clip(.35+.22*np.sin(_Y/60+1)+.1*noise(H,W,16,9),0,.99),hx('14040a 22070f 340b17 48101e 5c1726'),.9);r=np.random.default_rng(2)
    for i in range(9):
        x=(r.uniform(0,W)+t*r.uniform(10,26))%(W+60)-30;y=r.uniform(20,500);M.spr(im,RB[1][i%8],x,y)
    j=[(0,0),(2,-1),(-1,2),(1,1)]
    for (x,y),(a,b),i in zip(SEAT,j,range(4)):
        w=1.6*math.sin(t*1.6+i);M.blob(im,x+a,y+b+w,58,62,HBp,(30,4,12),i+3);cv2.circle(im,(int(x),int(y+w)),19,(40,6,16),-1);cv2.circle(im,(int(x),int(y+w)),19,(255,150,120),1);cv2.circle(im,(int(x),int(y+w)),3,(255,190,80),-1)
        if occ[i]:mol(im,x,y+w,OX if occ[i]==1 else CO,9,.5+i)
    for x,y,p,r_ in fly:mol(im,x,y,p,9,r_)
    return im
def vessel(t,dead):
    im=ST.copy();push=1+.45*max(0,math.sin(t*9.4))**3
    for i,r in enumerate(rb):
        x=(r['x']+t*r['v']*1.25)%(W+28)-14;M.spr(im,RB[r['l']][int(r['k']+t*1.2)%8 if r['l']==0 else r['k']],x,r['y']+1.6*math.sin(t*2+r['p']))
        if r['l']==0 and i%2==0:mol(im,x,r['y'],CO,3,i)
    im[LOW]=IA[LOW];m=LOW&(BM<dead);im[m]=ID[m];im[MK]=mem[MK];return im
def chip2(v,t,t0,val,name,col,x=73,y=38):
    if t<t0:return
    y=int(lp(-50,y,ss(t,t0,t0+.15)));w,h=124,40;v[y+3 if y>-3 else 0:max(0,y+h+3),x+3:x+w+3]=(6,6,10);v[max(0,y):max(0,y+h),x:x+w]=(12,26,32);v[max(0,y):max(0,y+2),x:x+w]=col
    if y>0:txt(v,(x+8,y+16),name,SK,(150,200,200));txt(v,(x+w-8,y+h//2+1),val,VT(32),col,'rm')
def machine(t,a):
    im=np.zeros((H,W,3),np.uint8);im[:]=ROOM[60];im[:]=ramp(np.clip(.5+.02*noise(H,W,1,3)+.15*(1-_Y/520),0,.99),hx('8fa5ab a9bdc1 c4d4d6 dde8e8'),.8);k=_Y>392;im[k]=ramp(np.clip(.6-.3*(_Y-392)/130,0,.99),hx('5d4a42 7d655a 9c8272 b89c88'),.8)[k]
    I=Image.fromarray(im);d=ImageDraw.Draw(I);ol=(30,30,42);S.panel(d,(48,96,252,400),(228,232,236),(255,255,255),(150,160,170),ol);S.panel(d,(66,118,234,236),(8,24,30),(8,24,30),(8,24,30),ol);d.rectangle((128,300,172,312),fill=(30,34,46));S.panel(d,(66,262,112,286),(60,150,140),(130,210,200),(30,96,90),ol)
    q=ss(t,a+.1,a+.7);y=int(lp(520,312,q));d.rectangle((140,y,160,y+92),fill=(214,232,238),outline=ol);d.rectangle((142,y+4,158,y+70),fill=(150,18,30));d.rectangle((143,y+4,146,y+70),fill=(214,60,60));d.rectangle((134,y+88,166,y+94),fill=(196,206,214),outline=ol)
    im=np.array(I);txt(im,(150,132),'CO-OXIMETER',SK,(130,200,200),'mm');k=cl((t-a-.8)/.7);n=int(32*k)
    if k>0:txt(im,(76,160),'COHb',VT(32),(200,214,214));txt(im,(226,176),f'{n}%',VT(48),(255,80,92) if (k<1 or int(t*5)%2) else (255,190,190),'rm');im[208:218,76:226]=(30,50,56);im[208:218,76:76+int(150*.62*k)]=(255,80,92)
    return im
def bars(t,a,b):
    im=(haem(t,OC(t))*.42).astype(np.uint8);return im
def OC(t):
    c=C;o=[1,1,1,1]
    for i,x in enumerate((c['takes'],c['takes']+.42,c['takes']+.84,c['takes']+1.2)):
        if t>=x+.3:o[i]=2
    if t>=c['pure']:
        for i in(0,3):
            if t>=c['ninety']+.5+.2*i:o[i]=1
    return o
def house(t,a):
    im=np.zeros((H,W,3),np.uint8);im[:]=ramp(np.clip(.15+.7*_Y/520,0,.99),hx('0a0f24 111a38 1b2850 2a3a68 3d5080'),.9);r=np.random.default_rng(3)
    for i in range(40):im[r.integers(10,240),r.integers(0,W)]=(230,236,255)
    im[430:]=ramp(np.clip(.4+.1*noise(H,W,3,6),0,.99),hx('0c1a1c 12282a 1a383a 244a4a'),.9)[430:]
    I=Image.fromarray(im);d=ImageDraw.Draw(I);ol=(14,12,24);d.polygon([(24,214),(150,112),(276,214)],fill=(122,52,56),outline=ol);d.polygon([(40,212),(150,122),(260,212)],fill=(158,72,70))
    for y in range(136,212,12):w=int((y-122)*1.22);d.line((150-w,y,150+w,y),fill=(122,52,56))
    S.panel(d,(44,212,256,438),(206,190,166),(240,226,202),(156,138,120),ol);d.rectangle((206,104,228,170),fill=(120,92,86),outline=ol)
    W4=[(66,232),(166,232),(66,336),(166,336)];on=[C['anyone']+.15+.4*i for i in range(4)]
    for (x,y),o in zip(W4,on):
        d.rectangle((x-4,y-4,x+72,y+72),fill=(96,78,72),outline=ol);d.rectangle((x,y,x+68,y+68),fill=(255,214,120));d.rectangle((x,y,x+68,y+20),fill=(255,234,170));cx,cy=x+34,y+40
        d.ellipse((cx-13,cy-18,cx+13,cy+10),fill=(70,48,60));d.pieslice((cx-24,cy+6,cx+24,cy+58),180,360,fill=(70,48,60));d.rectangle((x,y+68,x+68,y+72),fill=(96,78,72))
        if t>o:
            p=int(t*7)%2;
            for s in(-1,1):d.line((cx+s*15,cy-20,cx+s*(21+p*2),cy-27-p),fill=(230,40,50),width=3);d.line((cx+s*18,cy-9,cx+s*(27+p*2),cy-11),fill=(230,40,50),width=3)
            d.ellipse((cx-13,cy-18,cx+13,cy+10),outline=(230,40,50))
        d.rectangle((x+33,y,x+35,y+68),fill=(96,78,72)) if False else None
    im=np.array(I);r=np.random.default_rng(5)
    for i in range(26):
        q=(t*r.uniform(.1,.25)+r.uniform())%1;x=r.uniform(60,240)+8*math.sin(t+i);y=lp(420,236,q);k=((_X-x)**2+(_Y-y)**2<(5+7*q)**2)&(np.tile(B8+.5,(66,38))[:H,:W]<.22);im[k]=(im[k]*.4+np.array([196,186,70])*.6).astype(np.uint8)
    return im
def frame(t):
    c=C
    if t<c['look']:
        g=ss(t,0,.9)*.9+.1;im=room(t,g,ss(t,.15,1.1));v,p=view(im,*keys(t,[(0,(140,226,1.10)),(.5,(140,226,1.10)),(1.2,(146,150,1.75)),(c['why']-.1,(146,146,1.8)),(c['why']+.5,(120,262,1.32)),(c['look'],(116,266,1.38))]));LB(v,t,.7,c['why']-.05,'OXYGEN 96%','LOOKS NORMAL',p(150,118),GRN);LB(v,t,c['why'],c['look']-.05,'SO WHY IS HE','SUFFOCATING?');edge(v,(224,30,50)) if t>c['why'] and int(t*5)%2==0 else 0
    elif t<c['lets']:
        a=c['look'];im=beam(t);v,p=view(im,*keys(t,[(a,(150,262,1.10)),(c['full']-.1,(150,262,1.16)),(c['what'],(150,262,1.6)),(c['lets'],(150,262,1.7))]));LB(v,t,a+.3,c['full']-.05,'LIGHT COUNTS','FULL RED CELLS',p(150,262),CY);LB(v,t,c['full'],c['what']+.6,'FULL OF WHAT?','',p(150,262));LB(v,t,c['cant'],c['lets']-.05,'IT CAN\'T TELL','')
    elif t<c['heat']:
        a=c['lets'];o=[1 if t>c['seats']+.12*i else 0 for i in range(4)];fl=[]
        for i in range(4):
            t0=c['seats']+.12*i
            if t<t0:q=ss(t,t0-.6,t0);sx,sy=SEAT[i];fl.append((lp(sx+(-150 if i%2==0 else 150),sx,q),lp(sy-90+40*i,sy,q),OX,t*3))
        im=haem(t,o,fl);v,p=view(im,*keys(t,[(a,(150,250,2.2)),(a+.7,(150,262,1.16)),(c['heat'],(150,262,1.10))]));LB(v,t,a+.4,c['heat']-.05,'HAEMOGLOBIN','4 OXYGEN SEATS',p(*SEAT[2]),CY)
    elif t<c['takes']-.25:
        a=c['heat'];im=room(t,ss(t,a+.4,a+1.6),.8);v,p=view(im,*keys(t,[(a,(250,170,1.9)),(c['mono']-.1,(246,176,1.8)),(c['takes']-.25,(176,240,1.2))]));LB(v,t,a+.2,c['mono']-.05,'THE HEATER','IS LEAKING',p(250,150));LB(v,t,c['mono'],c['takes']-.3,'CARBON MONOXIDE','NO SMELL',None,YEL)
    elif t<c['blood']:
        o=OC(t);fl=[]
        for i,x in enumerate((c['takes'],c['takes']+.42,c['takes']+.84,c['takes']+1.2)):
            sx,sy=SEAT[i];s=-1 if i%2==0 else 1
            if t<x+.3:q=ss(t,x-.45,x+.3)**1.5;fl.append((lp(sx+s*190,sx+s*0,q),lp(sy+(120 if i<2 else -120),sy,q),CO,t*4))
            else:q=(t-x-.3)/.8;fl.append((sx-s*0+(-s)*0+s*q*150,sy-(1 if i<2 else -1)*q*170,OX,t*7)) if q<1.4 else 0
        g=c['go']
        if t>g-.5:
            for i in range(2):
                q=((t-g+.5)*1.3+i*.5)%1;sx,sy=SEAT[i];y=lp(sy-170,sy-30,q*2) if q<.5 else lp(sy-30,sy-170,q*2-1);fl.append((sx,y,OX,t*5))
        im=haem(t,o,fl);v,p=view(im,150,258,1.12);LB(v,t,c['takes']+.05,g-.35,'CO STEALS','OXYGEN\'S SEAT',p(*SEAT[2]),YEL);LB(v,t,g-.3,c['blood']-.05,'AND IT','WON\'T LET GO',p(*SEAT[3]),YEL)
    elif t<c['trust']:
        a=c['blood'];s=c['cells'];d=ss(t,s,s+1.2);im=vessel(t,d);v,p=view(im,*keys(t,[(a,(150,200,1.35)),(s-.15,(150,200,1.35)),(s+.5,(150,330,1.2)),(c['trust'],(150,336,1.25))]));chip2(v,t,a+.05,'96%','PROBE',(70,240,170));LB(v,t,a+.15,s-.05,'BLOOD LOOKS','FULL',None,GRN);LB(v,t,s,c['trust']-.05,'BUT HIS CELLS','ARE STARVING',p(150,360))
    elif t<c['pure']-.1:
        a=c['trust'];x=c['test']
        if t<x-.05:
            im=room(t,.5,.8);v,p=view(im,120,250,1.3);v=(v*.42).astype(np.uint8);z=card(v,t-a+.1,'96%','HE\'S FINE');cross(v,t-a-.75,*z)
        else:im=machine(t,x);v,p=view(im,*keys(t,[(x,(150,262,1.10)),(x+.8,(150,262,1.10)),(c['pure'],(150,216,1.32))]));LB(v,t,x+.05,c['pure']-.15,'TEST THE BLOOD','CO-OXIMETER',None,GRN)
    elif t<c['ask']:
        a=c['pure']-.1;o=OC(t);fl=[]
        for i in(0,3):
            q=(t-c['ninety']-.5-.2*i)/.8;s=-1 if i%2==0 else 1
            if 0<q<1.3:fl.append((SEAT[i][0]+s*q*160,SEAT[i][1]-q*60,CO,t*6))
        im=haem(t,o,fl)
        for i in range(12):
            q=(t*.7+i/12)%1;mol(im,(i*67)%W,lp(540,-20,q),OX,6,t+i)
        v,p=view(im,150,258,1.10)
        for y0,nm,hrs,t0,col in((30,'ROOM AIR','4.5 H',c['room'],(255,186,70)),(86,'PURE OXYGEN','90 MIN',c['ninety']-.55,(90,210,255))):
            if t<t0:continue
            u=ss(t,t0,t0+.14);h=max(2,int(46*u));y=y0+(46-h)//2;v[y-2:y+h+2,18:252]=(150,164,172);v[y:y+h,20:250]=(8,20,28)
            if u>.95:
                rate=1/2.6 if nm=='ROOM AIR' else 3/2.6;f=max(.5,1-.5*(t-t0)*rate/1.25);txt(v,(27,y0+7),nm,SK,(200,214,220));v[y0+26:y0+38,27:27+150]=(30,46,54);v[y0+26:y0+38,27:27+int(150*f)]=col;txt(v,(246,y0+24),hrs,VT(32),col,'rm')
        LB(v,t,a+.1,c['room']-.05,'PURE OXYGEN','NOW',None,CY);LB(v,t,c['room']+.1,c['ask']-.05,'TIME FOR HALF','OF IT TO LEAVE',None,CY)
    elif t<c['last']:
        a=c['ask'];im=house(t,a);v,p=view(im,*keys(t,[(a,(150,262,1.10)),(c['last'],(150,290,1.24))]));LB(v,t,a+.15,c['anyone']-.05,'ASK ONE','QUESTION',None,YEL);LB(v,t,c['anyone'],c['last']-.05,'ANYONE ELSE','WITH A HEADACHE?')
    else:
        a=c['last'];im=room(t,max(0,.35*(1-(t-a)/1.0)) if t<DUR-.4 else .1*ss(t,DUR-.4,DUR),max(0,1-(t-a)/1.0),96,0. if t<DUR-.12 else 1.);v,p=view(im,*keys(t,[(a,(146,148,1.75)),(c['true']-.1,(146,150,1.7)),(DUR-.5,(140,226,1.10))]));LB(v,t,a+.1,c['true']-.05,'96%','',p(150,118),GRN);LB(v,t,c['true'],DUR-.12,'THIS TIME','IT\'S TRUE',None,GRN)
    for k in('look','lets','heat','takes_','blood','trust','test','pure_','ask','last'):
        x=c['takes']-.25 if k=='takes_' else c['pure']-.1 if k=='pure_' else c[k];d=t-x
        if -.10<d<.13:v=mosaic(v,1-abs(d)/(.10 if d<0 else .13))
    return v
if __name__=='__main__':run(frame,N,sys.argv,'co_raw.mp4')
