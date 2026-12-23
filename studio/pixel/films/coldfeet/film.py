import sys;sys.path.insert(0,'/home/claude/px');sys.path.insert(0,'/home/claude/px/vid/coldfeet')
from parts import *
C,DUR=cues('coldfeet',dict(limp=('shes limp',0,-.04),but=('but her',0,-.10),norm=('normal',0,-.04),why=('why is',0,-.10),two=('two days',0,-.12),diar=('and diarrhea',0,0),less=('so theres',0,-.10),think=('think of',0,-.12),turn=('with a',0,-.02),down=('turned down',0,-.02),pinch=('pinch the',0,-.10),jet=('and the',0,-.05),her=('her body',0,-.12),it=('it pinches',0,-.10),hands=('in her',0,-.06),feet=('her feet',0,-.06),skin=('her skin',0,-.06),heart=('and her',0,-.10),so=('so the',0,-.08),touch=('but touch',0,-.10),cold=('theyre cold',0,-.04),press=('press on',0,-.12),let=('let go',0,-.02),n1=('one',0,0),n2=('two',2,0),n3=('three',0,0),n4=('four',0,0),still=('the color',0,-.08),shock=('thats shock',0,-.02),nice=('with a',1,-.04),cant=('she cant',0,-.10),drops=('and when',0,-.08),fin=('drops',0,-.06),late=('its already',0,-.06),dont=('so dont',0,-.10),ster=('sterile',0,-.12),vein=('straight into',0,-.10),fast=('as fast',0,-.06),ten=('10 to',0,-.14),twenty=('20 milliliters',0,0),kilo=('for every',0,-.02),look=('then look',0,-.12),sugar=('and check',0,-.12),warm=('her feet',2,-.12),now=('warm now',0,0),sign=('thats the',0,-.12),),tail=1.15)
c=C;LOOP=DUR-.40;TL=(70,220,170);ICE=(90,170,250);HOT=(255,120,70)
def k1(t,ks):return float(np.interp(t,[a for a,_ in ks],[b for _,b in ks]))
# ------------------------------------------------ ward shots
MX,MY=186,8
FALL=.16
def armu(t):
    q=t-FALL
    if q<0:return 0.
    if q<.36:return 4*(q/.36)**1.7
    q-=.36;return 4-1.7*math.exp(-q*3.2)*abs(math.sin(q*7.5))
def idx(u):return int(np.argmin([abs(u-x) for x in CIDX]))
def wardshot(t,u,bp=.52,night=0.,sky_=.24,mon=True,breath_=True,kind='cot',up=0,extra=None):
    im=WD.copy()
    if night>0:k=bay(H,CW)+.5<night;im[k]=WN[k]
    sky(im,sky_)
    if mon:monitor(im,MX,MY,t,bp)
    if kind=='cot':
        i=idx(u);a=COT[i]
        if breath_ and (t*1.25)%1<.45:a=COTB if i==8 else COT0B if i==0 else a
    else:
        a=UP[up]
        if up>=3 and (t*.6)%1<.45:a=UPB[up-3]
    cot(im,a)
    if kind!='cot':   # the drip is still in her hand
        x,y=UHAND[min(up,3)];q=bez([(x+5,y-3),(x-4,y+20),(x-34,y+64),(x-96,y+92),(x-150,y+150)],30)
        for w,cc in((4,(24,50,66)),(2,(196,232,240))):pl(im,q,cc,w)
        for j in range(5):z=q[int(((t*.8+j/5)%1)*29)][:2];im[int(z[1]),int(z[0])]=(60,160,230)
        b=cv2.boxPoints(((x+6,y-3),(13,8),25)).astype(np.int32);cv2.fillPoly(im,[b],(248,250,252));cv2.polylines(im,[b],True,(70,60,70),1)
    if extra:extra(im)
    if night>0:im=np.clip(im*np.array([1-.42*night,1-.34*night,1-.10*night]),0,255).astype(np.uint8)
    return im
HK=lambda t:keys(t,[(-1,(312,216,1.14)),(0,(312,216,1.15)),(FALL+.36,(308,236,1.22)),(c['but']-.05,(306,226,1.20)),(c['but']+.35,(262,120,1.60)),(c['why'],(254,110,1.85))])
def hook(t):
    q=t-FALL-.36;dx,dy=shake(q,4);cx,cy,z=HK(t);v,p=view2(wardshot(t,armu(t)),cx+dx,cy+dy,z);return v,p
# ------------------------------------------------ face
def facefr(t,i,x=0):
    im=WALL2.copy();a,m=FACE[i];y=1 if (t*1.25)%1<.45 else 0
    im[m]=a[m]
    if y:k=np.zeros_like(m);k[180:360,0:86]=True;s=np.roll(im,-1,0);im[k]=s[k]
    return im
# ------------------------------------------------ hose
MTH=(83.,284.)
def tapfr(t,op):
    """op 1 open .. .3 turned down"""
    a=(t-c['turn'])*1.6 if c['turn']<t<c['down']+.35 else (0 if t<=c['turn'] else (c['down']+.35-c['turn'])*1.6);im=TAPS[int((a/(2*math.pi/5)*6))%6].copy();x,y=GD['end'];w=5
    jet(im,x+2,y-3,lp(60,330,op),lp(-10,-300,op),520,t,lp(3,7,op),n=80,fan=.12*op,stop=500);return im
def gripfr(t,k,op):
    i=int(round(k*5));im=GB2.copy();a,m=GRIP[i];x,y=128,282
    if k<.6:jet(im,x,y,lp(40,70,op),lp(-130,-170,op),620,t,9,n=70,fan=.10,stop=400)
    im[m]=a[m]
    if k>=.6:jet(im,x+5,y-4,300,-520,560,t,4,n=60,fan=.55,dt=.018,stop=470);jet(im,x+6,y-4,330,-430,560,t+.3,3,n=60,fan=.5,dt=.018,seed=3,stop=470)
    return im
# ------------------------------------------------ heart
def heartfr(t,hz):
    im=CH.copy();im=(im*np.array([.70,.58,.95])).astype(np.uint8);a,m=HB[int((((t*hz)%1-.15)%1)*24)];hput(im,a,m);
    q=(t*hz)%1
    for j in range(2):
        r=int(100+70*((q+j*.5)%1));k=1-((q+j*.5)%1)
        if k>.25:cv2.ellipse(im,(150,262),(r,int(r*1.12)),0,205,335,(255,110,100) if k>.6 else (150,50,80),2)
    return im
def bigmon(v,t,bp,feet=None):
    """full gauge wall: big needle"""
    im=BAGBG.copy();return im
def gauges(t,bp,hz=2.6):
    im=np.zeros((H,W,3),np.uint8);im[:]=ramp2(.30+.06*noise_a,'0a1018 121c28 1c2a3a 2a3c50 3c5268').astype(np.uint8);im[38:420,16:284]=(18,22,30);im[40:418,18:282]=(188,202,210);im[40:46,18:282]=(244,250,252);im[54:404,28:272]=(5,15,21)
    for y in range(54,404,14):im[y,28:272]=(9,28,34)
    for x in range(28,272,14):im[54:404,x]=(9,28,34)
    ok=bp>.36;col=(60,240,160) if ok else (255,76,84);txt(im,(40,62),'BLOOD PRESSURE',SK,(170,214,220));dial(im,150,172,82,bp,t);on=ok or int(t*8)%2==0
    cv2.rectangle(im,(62,226),(238,270),(10,70,56) if ok else (110,14,28),-1);txt(im,(150,247),'NORMAL' if ok else 'FALLING',VT(48),(206,255,228) if ok else (255,226,226) if on else (255,90,96),'mm')
    txt(im,(40,284),'HEART',SK,(170,214,220));ecgline(im,34,296,266,356,t,hz,(255,176,70) if ok else (255,76,84),span=2.4);return im
noise_a=noise(H,W,40,5)
def digit(v,t,s,t0,x,y,col=(255,240,200)):
    q=t-t0
    if q<0:return
    k=4 if q<.07 else 3;word(v,(x,y),s,(255,255,255) if q<.05 else col,k)
def redge(v,t,f=4):
    if int(t*f)%2==0:edge(v,(224,30,50))
def ring(v,p,t,col=(255,232,130),r=22):
    a=int((t*200)%360)
    for th,cc in((5,(40,16,20)),(2,col)):
        for j in range(3):cv2.ellipse(v,p,(r,r),0,a+j*120,a+j*120+82,cc,th)
def basin(im,n):
    """bowl, towels and used nappies pile up on the floor, drawn plainly"""
    x,y=352,436
    cv2.ellipse(im,(x,y+22),(46,8),0,0,360,(8,14,20),-1);poly(im,[(x-40,y),(x+40,y),(x+28,y+24),(x-28,y+24)],(66,120,190));poly(im,[(x-40,y),(x-16,y),(x-12,y+24),(x-28,y+24)],(110,168,226));cv2.ellipse(im,(x,y),(40,9),0,0,360,(16,30,60),-1);cv2.ellipse(im,(x,y),(38,8),0,0,360,(150,200,240),2);cv2.ellipse(im,(x,y+2),(33,6),0,0,360,(196,206,150),-1)
    for i in range(n):
        bx=226+(i%3)*30+(i//3)*13;by=448-(i//3)*17;cv2.ellipse(im,(bx,by),(17,11),0,0,360,(30,34,60),-1);cv2.ellipse(im,(bx,by),(16,10),0,0,360,[(226,232,244),(206,190,232),(240,226,196)][i%3],-1);cv2.ellipse(im,(bx-4,by-4),(8,3),0,0,360,(255,255,255),-1);cv2.line(im,(bx-10,by+3),(bx+10,by+1),(150,150,180),1)
def fr0(t):
    t=float(t)
    if t<c['why']:
        v,p=hook(t);
        if t>c['norm']:
            q=(t-c['norm'])
            if int(q*7)%2==0:cv2.rectangle(v,p(MX+20,MY+76),p(MX+114,MY+101),(190,255,220),2)
        LB(v,t,.05,c['but']-.06,'SHE IS 2','AND LIMP' if t>c['limp']-.2 else '',None,RED,372 if 0 else 366);LB(v,t,c['but'],c['why']-.05,'BLOOD PRESSURE','NORMAL',None,TL);return v
    if t<c['two']:
        a=c['why'];im=facefr(t,1 if (t-a)%1.5>1.2 else 0);v,p=view(im,*keys(t,[(a,(160,250,1.36)),(c['two'],(170,250,1.16))]));hud(v,t,a-.3,.52,0,'bp');LB(v,t,a+.02,c['two']-.05,'WHY IS THAT','NO COMFORT?');return v
    if t<c['less']:
        a=c['two'];b=c['less'];u=(t-a)/(b-a);ph=.10+u*1.98;d=max(0,math.sin(ph*2*math.pi+.35));im=wardshot(t,0,mon=False,night=1-min(1,d*2.2),sky_=ph%1,extra=lambda I:basin(I,1+int(u*7)));v,p=view2(im,*keys(t,[(a,(326,258,1.13)),(b,(320,262,1.17))]))
        n='DAY 1' if u<.5 else 'DAY 2';q=(t-a) if u<.5 else t-a-(b-a)*.5;y=int(lp(-40,34,ss(q,0,.12)));w=96;y=int(lp(-40,112,ss(q,0,.12)));X0=14;v[max(0,y-1):y+35,X0-1:X0+w+1]=(18,16,24);v[max(0,y):y+34,X0:X0+w]=CREAM[:min(34,y+34),X0:X0+w];y>4 and txt(v,(X0+w//2,y+17),n,VT(32),(22,18,30),'mm')
        LB(v,t,a+.05,b-.05,'2 DAYS VOMITING' if t<c['diar'] else 'VOMITING AND','' if t<c['diar'] else 'DIARRHOEA',None,AMB,40);return v
    if t<c['think']:
        a=c['less'];b=c['think'];vol=lp(1,.42,ss(t,a+.15,b-.35));im=girl(t,0,2.0,vol);v,p=view(im,*keys(t,[(a,(150,200,1.35)),(b,(150,250,1.12))]))
        x,y,w,h=14,26,122,40;v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y-1:y+h+1,x-1:x+w+1]=(120,136,150);v[y:y+h,x:x+w]=(10,20,32);txt(v,(x+8,y+5),'BLOOD IN HER',SK,(170,210,214));n=int(round(14*lp(1,.68,ss(t,a+.15,b-.35))))
        for i in range(14):v[y+18:y+33,x+8+i*8:x+14+i*8]=(230,52,58) if i<n else (44,28,40)
        LB(v,t,a+.05,b-.05,'LESS BLOOD','TO GO AROUND');return v
    if t<c['pinch']:
        a=c['think'];op=lp(1,.12,ss(t,c['down']-.05,c['down']+.45));im=tapfr(t,op);v,p=view(im,*keys(t,[(a,(150,250,1.14)),(c['turn'],(150,240,1.18)),(c['turn']+.25,(100,170,1.75)),(c['down']+.12,(110,190,1.60)),(c['down']+.42,(170,330,1.30)),(c['pinch'],(176,340,1.36))]));LB(v,t,a+.05,c['turn']-.05,'THINK OF A','GARDEN HOSE',None,GRN);LB(v,t,c['turn'],c['pinch']-.05,'TAP','TURNED DOWN',None,GRN,366 if t<c['turn']+.0 else 366);return v
    if t<c['her']:
        a=c['pinch'];k=ss(t,a+.22,a+.55);im=gripfr(t,k,.3);dx,dy=(1.2*math.sin(t*80),1.*math.cos(t*67)) if k>.6 else (0,0);v,p=view(im,*[i+j for i,j in zip(keys(t,[(a,(130,300,1.45)),(a+.5,(136,280,1.40)),(c['jet'],(140,260,1.22)),(c['her'],(150,240,1.13))]),(dx,dy,0))]);LB(v,t,a+.02,c['jet']-.05,'PINCH THE END','',None,GRN);LB(v,t,c['jet'],c['her']-.05,'THE JET STILL','LOOKS STRONG',None,BLU);return v
    if t<c['it']:
        a=c['her'];im=girl(t,.0+.25*ss(t,c['it']-.4,c['it']),2.4,.8);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['it'],(150,232,1.30))]));LB(v,t,a+.05,c['it']-.05,'HER BODY DOES','EXACTLY THAT');return v
    if t<c['hands']:
        a=c['it'];lv=ss(t,a+.15,c['hands']-.15);im=slab(t,lv);j=1.2*math.sin(t*70)*(lv>.2);v,p=view(im,*[i+q for i,q in zip(keys(t,[(a,(150,262,1.14)),(c['hands'],(150,276,1.48))]),(j,0,0))]);LB(v,t,a+.05,c['hands']-.05,'IT PINCHES THE','SMALL VESSELS',None,AMB);return v
    if t<c['heart']:
        a=c['hands'];b=c['feet'];d=c['skin'];lv=k1(t,[(a,.15),(a+.5,.9),(b,.9),(99,1)]);im=girl(t,lv,2.6,.85)
        if t<b:K=keys(t,[(a,(66,258,3.6)),(b,(60,262,4.2))])
        elif t<d:K=keys(t,[(b,(90,470,3.4)),(d,(94,470,3.9))])
        else:K=keys(t,[(d,(150,300,1.8)),(c['heart'],(150,250,1.14))])
        v,p=view(im,*K);LB(v,t,a+.02,b-.04,'IN HER HANDS','',None,ICE);LB(v,t,b,d-.04,'HER FEET','',None,ICE,40);LB(v,t,d,c['heart']-.04,'HER SKIN','',None,ICE);return v
    if t<c['so']:
        a=c['heart'];hz=2.6;pz=.05*max(0,math.sin((t*hz%1)*math.pi*2));im=heartfr(t,hz);v,p=view(im,*[i+q for i,q in zip(keys(t,[(a,(150,240,1.5)),(c['so'],(150,256,1.18))]),(0,0,pz))]);x,y,w,h=14,24,150,46;v[y-1:y+h+1,x-1:x+w+1]=(120,136,150);v[y:y+h,x:x+w]=(8,18,26);txt(v,(x+6,y+4),'HEART',SK,(170,210,214));ecgline(v,x+4,y+10,x+w-6,y+h-3,t,hz,(255,176,70),2.6);LB(v,t,a+.05,c['so']-.05,'HER HEART RUNS','FASTER',None,RED);return v
    if t<c['touch']:
        a=c['so'];im=gauges(t,.52);v,p=view(im,*keys(t,[(a,(150,240,1.13)),(c['touch'],(150,220,1.28))]));LB(v,t,a+.05,c['touch']-.05,'SO THE NUMBER','HOLDS',None,TL);return v
    if t<c['press']:
        a=c['touch'];b=c['cold'];k=cl((t-a)/.42);i=[0,1,2,3][int(min(3,k*4))];im=foot('touch',i)
        if t>b:
            r=np.random.default_rng(3)
            for j in range(34):x=(r.uniform(0,W)+9*math.sin(t*2+j))%W;y=(r.uniform(0,H)+t*r.uniform(20,46))%H;x,y=int(x),int(y);im[max(0,y-1):y+2,x]=(244,252,255);im[y,max(0,x-1):x+2]=(244,252,255)
        v,p=view(im,*keys(t,[(a,(160,240,1.14)),(b,(150,256,1.32)),(c['press'],(146,256,1.42))]));fe=lp(.5,.06,ss(t,a+.45,b+.15));hud(v,t,a+.02,.52,fe);LB(v,t,a+.05,b-.05,'BUT TOUCH','HER FEET',None,ICE);LB(v,t,b,c['press']-.05,"THEY'RE COLD",'',None,ICE)
        if t>b:edge(v,(120,190,250))
        return v
    if t<c['shock']:
        a=c['press'];lt=c['let'];
        if t<lt+.0:k=ss(t,a+.05,a+.38);i=int(min(3,round(k*3)));im=foot('press',i)
        else:
            q=(t-lt)/.34;i=max(0,3-int(q*4));im=foot('press',i) if q<1 else foot('toe',2);s=k1(t,[(lt,1.),(c['n1'],1.),(c['n4']+.4,.74),(c['shock'],.66)]);mk=np.isin((F_['press'][i] if q<1 else F_['toe'][2])['pid'],(SKI,NAIL));patch(im,s,mk)
        v,p=view(im,*keys(t,[(a,(146,250,1.30)),(lt,(156,248,1.62)),(c['n1'],(166,262,1.46)),(c['shock'],(166,262,1.58))]));hud(v,t,a-.4,.52,.06)
        P=p(*PT)
        if t>lt+.3:ring(v,P,t,r=int(30+2*math.sin(t*6)))
        LB(v,t,a+.05,lt-.05,'PRESS ON','HER SKIN',None,AMB);LB(v,t,lt,c['n1']-.10,'LET GO','AND COUNT',None,AMB)
        for j,n in enumerate(('n1','n2','n3','n4')):
            nx=(c['n2'],c['n3'],c['n4'],c['shock']+1)[j]
            if c[n]<=t<nx:digit(v,t,str(j+1),c[n],212,322)
        for j,n in enumerate(('n1','n2','n3','n4')):
            if t>=c['n1']-.08:x=24+j*20;y=382;on=t>=c[n];w=t<c['still'];
            if t>=c['n1']-.08 and w:cv2.circle(v,(x+4,y),8,(18,14,24),-1);cv2.circle(v,(x+4,y),6,(255,206,80) if on else (70,64,84),-1);on and cv2.circle(v,(x+2,y-2),2,(255,250,220),-1)
        LB(v,t,c['still'],c['shock']-.03,'STILL NOT BACK','',None,RED);return v
    if t<c['cant']:
        a=c['shock'];b=c['nice'];im=wardshot(t,4);q=t-a;dx,dy=shake(q-.16,6);v,p=view2(im,*[i+j for i,j in zip(keys(t,[(a,(308,236,1.20)),(b,(306,226,1.20)),(b+.4,(266,170,1.36)),(c['cant'],(258,150,1.46))]),(dx,dy,0))])
        if t<b+.1:stamp(v,q-.08,'SHOCK',88,356)
        if t>b+.3:z=card(v,t-b-.32,'THE NUMBER','IS FINE',258);cross(v,t-b-.85,*z)
        LB(v,t,b,c['cant']-.05,'WITH A PERFECTLY','NICE NUMBER',None,TL);redge(v,t,3) if t<b else None;return v
    if t<c['drops']:
        a=c['cant'];im=slab(t,.92+.08*math.sin(t*30));j=1.8*math.sin(t*78);v,p=view(im,*[i+q for i,q in zip(keys(t,[(a,(150,300,1.6)),(c['drops'],(150,300,1.85))]),(j,1.2*math.cos(t*66),0))]);hud(v,t,a+.02,.52-.05*ss(t,a+.5,c['drops']),.05);LB(v,t,a+.05,c['drops']-.05,"SHE CAN'T PINCH",'FOREVER',None,AMB);return v
    if t<c['dont']:
        a=c['drops'];f=c['fin'];
        if t<f-.30:im=slab(t,1-ss(t,a+.05,f-.45));dx,dy=shake(t-a-.1,5);v,p=view(im,150+dx,286+dy,lp(1.5,1.22,ss(t,a,f-.3)));hud(v,t,a-.5,.47-.10*ss(t,a+.2,f-.3),.05)
        else:im=gauges(t,k1(t,[(f-.3,.37),(f,.30),(f+.30,.06),(99,.05)]),3.2);dx,dy=shake(t-f-.3,6);v,p=view(im,*[i+j for i,j in zip(keys(t,[(f-.3,(150,232,1.13)),(c['dont'],(150,236,1.19))]),(dx,dy,0))])
        if t>f+.2:redge(v,t,7)
        LB(v,t,a+.05,f-.04,'THE PINCH','LETS GO');LB(v,t,f,c['late']-.04,'THE PRESSURE','DROPS');stamp(v,t-c['late'],'TOO LATE' if 0 else 'LATE',135,330,k=1.25);return v
    if t<c['ster']:
        a=c['dont'];q=(t-a)/(c['ster']-a);bp=lp(.05,.52,ss(t,a+.05,a+.55));im=gauges(-t*1.5,bp,2.6);v,p=view(im,150,232,lp(1.19,1.12,q))
        if t<a+.6:
            r=np.random.default_rng(int(t*30))
            for j in range(9):y=int(r.integers(0,VH-10));h=int(r.integers(2,9));v[y:y+h]=np.roll(v[y:y+h],int(r.integers(-22,22)),1)
            for j in range(2):x=104+j*34;poly(v,[(x+32,40),(x+32,84),(x,62)],(18,14,24));poly(v,[(x+29,46),(x+29,78),(x+5,62)],(255,246,226))
        LB(v,t,a+.05,c['ster']-.05,"DON'T WAIT",'FOR IT',None,TL);return v
    if t<c['vein']:
        a=c['ster'];im=bag(t,lp(.98,.80,(t-a)/(c['vein']-a)));sw=3*math.sin(t*5)*math.exp(-(t-a)*2);v,p=view(im,*[i+j for i,j in zip(keys(t,[(a,(150,250,1.14)),(c['vein'],(146,240,1.36))]),(sw,0,0))]);LB(v,t,a+.05,c['vein']-.05,'STERILE','SALT WATER',None,BLU);return v
    if t<c['ten']:
        a=c['vein'];b=c['fast'];g=b+.42
        if t<g:im=ivhand(t,.0,1,lp(2,5,ss(t,b-.1,b+.2)));v,p=view(im,*keys(t,[(a,(190,240,1.16)),(b,(140,230,1.75)),(g,(130,226,2.0))]))
        else:im=girl(t,1,2.4,fill=lp(.5,12.6,cl((t-g)/(c['ten']-g-.05))));v,p=view(im,*keys(t,[(g,(150,220,1.5)),(c['ten'],(150,258,1.11))]))
        LB(v,t,a+.05,b-.05,'STRAIGHT INTO','THE VEIN',None,BLU);LB(v,t,b,c['ten']-.05,'AS FAST AS','IT WILL GO',None,BLU);return v
    if t<c['look']:
        a=c['ten'];ml=k1(t,[(a+.02,0),(a+.24,10),(c['twenty']-.02,10),(c['twenty']+.35,20),(99,20)]);im=kilo(t,ml);X0,_z=kiloxy(1.0)
        if ml<19.9 and ((t<a+.3) or t>c['twenty']-.05):cv2.line(im,(X0,0),(X0,kiloxy(max(.2,.14+2.*ml/20))[1]),(50,140,200),6);cv2.line(im,(X0-1,0),(X0-1,kiloxy(max(.2,.14+2.*ml/20))[1]),(220,246,255),2)
        for m in(5,10,15,20):
            x,y=kiloxy(.14+2.*m/20);im[y:y+2,x-30:x-(6 if m%10==0 else 16)]=(20,60,100)
            if m%10==0 and ml>=m-.2:cv2.rectangle(im,(x-82,y-15),(x-46,y+14),(18,16,24),-1);cv2.rectangle(im,(x-80,y-13),(x-48,y+12),(250,244,224),-1);poly(im,[(x-37,y),(x-48,y-7),(x-48,y+7)],(250,244,224));txt(im,(x-64,y),str(m),VT(32),(24,86,150),'mm')
        KX=[int(q.mean()) for q in np.nonzero(PR['kg']['part']==1)][::-1];txt(im,(KX[0]-1,KX[1]+22),'1 KG',VT(32),(255,250,220),'mm',(60,36,6))
        if t>c['kilo']:cv2.ellipse(im,(KX[0],KX[1]+16),(int(62+3*math.sin(t*9)),70),0,0,360,(255,232,130),2)
        v,p=view(im,*keys(t,[(a,(142,250,1.12)),(c['kilo'],(142,262,1.115)),(c['look'],(140,272,1.13))]));LB(v,t,a+.02,c['kilo']-.05,'10 TO 20 ML','OF SALINE' if 0 else '',None,BLU);LB(v,t,c['kilo'],c['look']-.05,'10 TO 20 ML','FOR EVERY KILO',None,BLU);return v
    if t<c['sugar']:
        a=c['look'];i=0 if t<a+.18 else 3 if t<a+.42 else 4;im=facefr(t,i);v,p=view(im,*keys(t,[(a,(160,250,1.18)),(c['sugar'],(160,250,1.36))]));LB(v,t,a+.05,c['sugar']-.05,'THEN LOOK','AT HER AGAIN',None,TL);return v
    if t<c['warm']:
        a=c['sugar'];im=ivhand(t,.6,1,2.);x,y=IV['tip'];x,y=int(x)-2,int(y)-3;q=ss(t,a+.05,a+.30);mx,my=lp(330,206,q),lp(440,352,q)
        if t>a+.22:cv2.circle(im,(x,y),5,(70,4,14),-1);cv2.circle(im,(x,y),4,(206,26,38),-1);im[y-2:y,x-2:x]=(255,170,150)
        # meter with strip
        o=(18,20,30);p0=np.array([mx-10,my-6]);
        poly(im,[(mx+22,my-26),(mx+38,my-26),(x+4+(mx-206),y+3+(my-352)),(x-6+(mx-206),y+5+(my-352))],o);poly(im,[(mx+24,my-24),(mx+36,my-24),(x+3+(mx-206),y+5+(my-352)),(x-3+(mx-206),y+6+(my-352))],(240,244,248));u=ss(t,a+.32,a+.55)
        if u>0:A_=np.array([x,y+5.]);B_=np.array([mx+30,my-24]);e=A_+(B_-A_)*u;cv2.line(im,(int(A_[0]),int(A_[1])),(int(e[0]),int(e[1])),(200,30,44),4)
        bx,by=int(mx-24),int(my-26);cv2.rectangle(im,(bx+4,by+5),(bx+100,by+134),(20,30,60),-1);cv2.rectangle(im,(bx,by),(bx+96,by+130),o,-1);cv2.rectangle(im,(bx+2,by+2),(bx+94,by+128),(44,120,150),-1);cv2.rectangle(im,(bx+2,by+2),(bx+94,by+7),(140,210,224),-1);cv2.rectangle(im,(bx+9,by+14),(bx+87,by+62),(8,20,24),-1);cv2.rectangle(im,(bx+11,by+16),(bx+85,by+60),(196,220,190),-1);txt(im,(bx+16,by+19),'SUGAR',SK,(30,50,40))
        if t>a+.55:
            for j in range(4):im[by+40:by+46,bx+20+j*16:bx+26+j*16]=(26,46,36) if j<=int((t*7)%4) else (160,186,160)
        v,p=view(im,*keys(t,[(a,(176,286,1.20)),(c['warm'],(190,300,1.36))]));LB(v,t,a+.04,c['warm']-.05,'CHECK HER SUGAR','',None,AMB,40);return v
    if t<c['sign']:
        a=c['warm'];w=ss(t,a+.05,a+.75);n=c['now']+.12
        if t<n:i=[2,1,0,3,4,3,0,1][int((t-a)*13)%8];im=foot('toe',i,w)
        else:im=foot('touch',int(min(3,(t-n)/.30*4)),1.)
        for j in range(10):
            u=(t*.9+j/10)%1;x=int(130+math.sin(j*5)*60+5*math.sin(t*5+j));y=int(330-200*u)
            if w>.4 and u<.8:cv2.line(im,(x,y),(x+int(3*math.sin(u*9)),y-9),(255,196,130),1)
        v,p=view(im,*keys(t,[(a,(146,256,1.42)),(c['sign'],(152,250,1.18))]));hud(v,t,a-.2,.52,lp(.06,.97,w));LB(v,t,a+.05,c['sign']-.05,'HER FEET','ARE WARM NOW',None,HOT);return v
    a=c['sign'];k=(t-a)/.62;up=0 if k<.2 else 1 if k<.5 else 2 if k<.85 else 3
    if up==3 and 1.05<t-a<1.18:up=4
    im=wardshot(t,0,kind='up',up=up);v,p=view2(im,*keys(t,[(a,(322,246,1.40)),(LOOP,(312,218,1.15))]));LB(v,t,a+.05,LOOP-.02,"THAT'S THE SIGN",'YOU WANTED',None,TL);return v
AMB=(236,160,40)
CK=['why','two','less','think','pinch','her','it','hands','feet','skin','heart','so','touch','press','shock','cant','drops','ster','vein','ten','look','sugar','warm','sign']
def frame(t):
    t=float(t)
    if t>=LOOP:w=(t-LOOP)/(DUR-LOOP);return mosaic(hook(lp(-.30,0,w))[0],max(0,1-(t-LOOP)/.13))
    v=fr0(t);v=cuts(v,t,C,CK+[c['fin']-.30,c['fast']+.42]);return v if t<LOOP-.1 else mosaic(v,max(0,1-(LOOP-t)/.1))
if __name__=='__main__':main('coldfeet',frame,DUR,sys.argv)
