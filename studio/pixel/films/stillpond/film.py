"""stillpond: atrial fibrillation nobody felt, a clot in the still corner of the left atrium, a stroke"""
import sys;sys.path[:0]=['/home/claude/px/vid/stillpond','/home/claude/px']
from scen2 import *
from scen import _xx,_yy
from scen2 import _gp
import scen2 as S2
C,DUR=cues('stillpond',dict(raced=('it never raced',0,-.04),how=('so how',0,-.07),put=('put two',0,-.06),beat=('the beat',0,-.04),now=('now go',0,-.06),top=('the top',0,-.02),cham=('this chamber',0,-.08),hers=('hers only',0,-.05),af=('thats atrial',0,-.02),corner=('in the corner',0,-.08),pocket=('a small',0,-.02),good=('a good',0,-.06),but=('but when',0,-.06),bl=('the blood',0,-.04),sits=('sits',0,-.02),pond=('like a',0,-.08),setb=('and blood',0,-.08),can=('can set',0,-.02),clot=('so a',0,-.07),quiet=('quietly',0,-.04),slips=('then it',0,-.04),river=('into the river',0,-.07),neck=('up the',0,-.08),brain=('into the brain',0,-.04),until=('until',0,-.05),slow=('you can',0,.12),often=('and you',0,-.03),butp=('but the',0,-.08),count=('so count',0,-.07),age=('her age',0,0),bp=('her blood',0,-.01),dm=('diabetes',0,-.02),hh=('her heart',1,-.02),st=('any stroke',0,-.02),two=('two points',0,-.04),needs=('she needs',0,-.08),real=('a real',0,-.03),asp=('aspirin',0,-.08),cant=('cant do',0,0),never=('it never',1,-.08),raced2=('it never',2,-.03),fing=('but two',0,-.08),felt=('could have',0,-.02)),tail=1.05)
LOOP=C['felt']+.78                       # back to the courtyard for the last second
SLIP=.10;REW=C['put']-.42
def flow(cams,t):return keys(t,cams)
# ------------------------------------------------ 1 courtyard
CAM0=(136,226,1.42)
def LT(v,t,a,b,s1,s2,dx=106,y=40):
    """same label, set to the right so her face stays free"""
    w=np.roll(v,-dx,1);label(w,t,a,b,s1,s2,26,y,None,RED);v[:]=np.roll(w,dx,1)
def her_at(q):
    if q<0:return 'up0'
    for t0,n in((.10,'f1'),(.22,'f2'),(.36,'f3'),(1.15,'l0'),(1.62,'l2')):
        if q<t0:return n
    return 'l3' if int(q*1.6)%2 else 'l2'
def hook(t,cam=True):
    q=t-SLIP;im=garden(t,q if q>=0 else None,her_at(q),1. if q<0 else 0.)
    dx,dy=shake(q-THIT,3.)
    cx,cy,z=keys(t,[(0,CAM0),(.10,CAM0),(.50,(150,282,1.14)),(1.05,(150,284,1.13)),(1.65,(118,214,1.75)),(2.4,(112,208,1.95))]);return view(im,cx+dx,cy+dy,z)
def calm(t,up=True):
    n='upb' if (t*1.0)%1.9<.12 else ('up1' if int(t*1.5)%2 else 'up0');return garden(t,None,n,1.)
def rew(v,t):
    for y in range(0,VH,3):v[y]=(v[y]*.80).astype(np.uint8)
    y=int(60+3*math.sin(t*40))
    v[y:y+3,:]=np.clip(v[y:y+3,:].astype(int)+40,0,255)
    for j in range(2):
        x=112+j*26;P=[np.array([(x+22,206),(x,222),(x+22,238)],np.int32)];cv2.polylines(v,P,True,INK,6);cv2.fillPoly(v,P,(255,240,206))
    return v
# ------------------------------------------------ scale
BRS=hx('2c1404 5a2c08 8c5014 bc7c24 e2ac44 f8d684 fff4c8')
SBG=ramp(np.clip(.30+.09*nzf(H,W,24,8)+.34*np.exp(-(((_xx-150)/130)**2+((_yy-300)/150)**2)),0,.99),hx('071a22 0b2a32 123e46 1c565c 2c7072'),.9).astype(np.uint8)
def bar(im,a,b,w):
    a=np.array(a,float);b=np.array(b,float)
    for k,(e,c) in enumerate(((w+3,(24,10,14)),(w,tuple(int(q) for q in BRS[2])),(max(1,w-3),tuple(int(q) for q in BRS[4])))):cv2.line(im,tuple((a+[0,-k*.5]).round().astype(int)),tuple((b+[0,-k*.5]).round().astype(int)),c,e)
    cv2.line(im,tuple((a+[0,-w*.3]).round().astype(int)),tuple((b+[0,-w*.3]).round().astype(int)),tuple(int(q) for q in BRS[6]),1)
def pan(im,x,y):
    for s in(-26,26):cv2.line(im,(int(x),int(y-46)),(int(x+s),int(y)),(24,10,14),3);cv2.line(im,(int(x),int(y-46)),(int(x+s),int(y)),tuple(int(q) for q in BRS[5]),1)
    m=(((_xx-x)/33)**2+((_yy-y)/15)**2<1)&(_yy>=y);im[dil(m,5)]=(24,10,14);v=np.clip(.78-.5*(_xx-x+18)/50-.02*(_yy-y),0,.99);a=ramp(v,BRS,.8).astype(np.uint8);im[m]=a[m];cv2.ellipse(im,(int(x),int(y)),(33,3),0,0,360,(24,10,14),-1);cv2.ellipse(im,(int(x),int(y)),(31,1),0,0,360,tuple(int(q) for q in BRS[5]),-1)
def drop_(im,x,y,r=10):
    """one point: a red glass bead"""
    m=np.hypot(_xx-x,_yy-y)<r;im[dil(m)]=(26,4,12);v=np.clip(.62-.045*(_xx-x)-.055*(_yy-y),0,.99);a=ramp(v,hx('4a0814 8a1420 c8283a f0504e ff8c78 ffd2c0'),.8).astype(np.uint8);im[m]=a[m];im[int(y-r*.45):int(y-r*.45)+2,int(x-r*.45):int(x-r*.45)+3]=(255,246,238)
ROWS=[('AGE','age',1),('BLOOD PRESSURE','bp',1),('DIABETES','dm',0),('HEART','hh',0),('STROKE BEFORE','st',0)]
def scale(t):
    im=SBG.copy();a,b=C['age']+.42,C['bp']+.42;n=(t>a)+(t>b);w=ss(t,a,a+.3)*.5+ss(t,b,b+.35)*.5+.05*math.sin((t-b)*9)*math.exp(-max(0,t-b)*3)*(t>b)
    th=lp(-.20,.0,w)-0.03*math.sin(t*2.2)*(1-w*.5);X0,Y0=150,284;L=82;d=np.array([math.cos(th),math.sin(th)])
    bar(im,(X0,Y0),(X0,412),8);m=(((_xx-X0)/46)**2+((_yy-416)/11)**2<1);im[dil(m,5)]=(24,10,14);q=ramp(np.clip(.8-(_xx-X0+30)/90,0,.99),BRS,.8).astype(np.uint8);im[m]=q[m]
    l=np.array([X0,Y0])-d*L;r=np.array([X0,Y0])+d*L;l[1],r[1]=Y0-math.sin(-th)*-L*1.0,Y0+math.sin(-th)*-L*1.0
    lx,ly=X0-L*math.cos(th),Y0+L*math.sin(th);rx,ry=X0+L*math.cos(th),Y0-L*math.sin(th);bar(im,(lx,ly),(rx,ry),7);cv2.circle(im,(X0,Y0),9,(24,10,14),-1);cv2.circle(im,(X0,Y0),7,tuple(int(q) for q in BRS[4]),-1);cv2.circle(im,(X0-2,Y0-2),2,(255,250,220),-1)
    pan(im,lx,ly+52);pan(im,rx,ry+52)
    # the weight on the other side: 2
    x,y=int(rx),int(ry+50);P=np.array([(x-17,y),(x-13,y-28),(x+13,y-28),(x+17,y)],np.int32);cv2.fillPoly(im,[P],(24,10,14));P2_=np.array([(x-14,y-2),(x-11,y-26),(x+11,y-26),(x+14,y-2)],np.int32);cv2.fillPoly(im,[P2_],(206,212,226));cv2.line(im,(x-10,y-25),(x+9,y-25),(255,255,255),1);txt(im,(x+1,y-14),'2',VT(32),(24,20,40),'mm')
    for i,(k,ox) in enumerate((('age',-10),('bp',11))):
        q=(t-C[k]-.16)/.30
        if q>0:
            yy=lp(170,ly+42,cl(q)**2);xx=lp(40,lx+ox,cl(q));drop_(im,xx,yy,10)
    return im
def rows(v,t):
    t0=C['count']+.45;n=len(ROWS);y0=70;h=int(lp(4,n*25+10,ss(t,t0,t0+.2)))
    if t<t0:return
    v[y0+4:y0+h+4,20:VW-12]=(6,8,14);v[y0-2:y0+h+2,14:VW-14]=INK;v[y0:y0+h,16:VW-16]=np.array([241,235,217])
    for i,(nme,k,on) in enumerate(ROWS):
        y=y0+7+i*25
        if y+22>y0+h:break
        act=t>=C[k];cv2.rectangle(v,(24,y+2),(41,y+19),(40,34,56),2)
        if act:
            txt(v,(52,y-3),nme,VT(32),(24,20,34))
            if on:
                q=cl((t-C[k])/.14);a,b,c=(27,y+10),(32,y+16),(45,y-1)
                for w,cc in((6,INK),(3,(222,48,64))):
                    cv2.line(v,a,b,cc,w)
                    if q>.5:cv2.line(v,b,c,cc,w)
        else:cv2.line(v,(52,y+11),(52+8*len(nme),y+11),(190,180,166),2)
def tick(v,x,y,q,c=MINT,s=1.):
    if q<=0:return
    a,b,d=[(int(x+p*s),int(y+r*s)) for p,r in((0,0),(6,7),(18,-9))]
    for w,cc in((9,INK),(5,c)):
        cv2.line(v,a,b,cc,w)
        if q>.08:cv2.line(v,b,d,cc,w)
def tablet(im,x,y,r=34):
    m=((_xx-x)/r)**2+((_yy-y)/(r*.80))**2<1;s=((_xx-x)/r)**2+((_yy-y-9)/(r*.80))**2<1;im[dil(m|s,5)]=(26,20,40);v=np.clip(.95-.010*(_xx-x+10)-.012*(_yy-y),0,.99);P=hx('5a5a78 8a8aa4 b4b4c8 d6d6e2 eeeef4 ffffff');a=ramp(v-.30,P,.7).astype(np.uint8);im[s]=a[s];a=ramp(v,P,.7).astype(np.uint8);im[m]=a[m];k=m&(np.abs(_yy-y)<1.6)&(np.abs(_xx-x)<r*.8);im[k]=(136,136,160)
# ------------------------------------------------ inside pictures
def sqz(t,t0,per=.62):q=((t-t0)/per)%1;return math.sin(math.pi*cl(q/.55))**1.2 if q<.55 else 0.
def inner(t):
    """the open left heart: healthy squeeze, then hers"""
    good=t<C['hers'];im=MID.im.copy();MID.river(im,t,.55 if good else .34);fl=(t-C['cham'])*.9 if good else (C['hers']-C['cham'])*.9;MID.cells(im,t,flush=fl,still=0. if good else .4);s=sqz(t,C['cham']+.42) if good and t>C['cham']+.42 else 0.
    if good:
        k=ss(t,C['cham']+.1,C['cham']+.3)
        im=MID.warp(im,t,sq=.58*s,lv=.8*sqz(t-.30,C['cham']+.42));im=MID.pwarp(im,.35*s)
    else:im=MID.warp(im,t,shiver=1.15*ss(t,C['hers'],C['hers']+.15),lv=.9*beat(t))
    return im
def near(t,flush=0.,still=1.,dark=0.,tint=0.,fib=0.,fade=0.,sh=1.,sq=0.,cl_=None,bead=0.,n=58,rv=.34):
    im=NEAR.im.copy();NEAR.tint(im,.26+tint);NEAR.river(im,t,rv);NEAR.cells(im,t,flush,still,dark,n)
    if bead>0:beads(im,t,bead)
    if fib>0:fibrin(im,fib,fade)
    if cl_ is not None:clot(im,*cl_)
    if sq>0:im=NEAR.warp(im,t,sq=.30*sq);im=NEAR.pwarp(im,.52*sq)
    if sh>0:im=NEAR.warp(im,t,shiver=sh)
    return im
def arrows(v,p,pts,t,col=(255,236,190)):
    for i,(x,y,a) in enumerate(pts):
        q=(t*1.6+i*.33)%1;X,Y=p(x+math.cos(a)*14*q,y+math.sin(a)*14*q);d=np.array([math.cos(a),math.sin(a)]);n=np.array([-d[1],d[0]]);c=np.array([X,Y]);P=[np.array([c+d*9,c-d*5+n*8,c-d*1,c-d*5-n*8]).round().astype(np.int32)];cv2.polylines(v,P,True,INK,4);cv2.fillPoly(v,P,col)
CUT=['put','now','cham','pond','setb','river','neck','count','needs','never','fing']
MN=None
def frame(t):
    c=C
    if t<c['how']:
        v,p=hook(t);LT(v,t,.03,c['raced']-.02,'HER HEART','NEVER HURT');LB(v,t,c['raced'],c['how']-.03,'IT NEVER','RACED')
    elif t<REW:
        k=t-c['how'];v,p=viewL(face(k),150,252,lp(1.10,1.24,ss(t,c['how'],REW)));LB(v,t,c['how']+.02,REW-.03,'HOW DID IT GIVE','HER A STROKE?')
    elif t<c['put']:
        q=(t-REW)/(c['put']-REW);v,p=hook(lp(1.0,.0,q));v=rew(v,t)
    elif t<c['now']:
        im,pt=wrist(t,ss(t,c['put']+.12,c['put']+.62));z,cx,cy=[lp(a,b,ss(t,c['put'],c['beat']+.3)) for a,b in((1.12,1.5),(150,166),(262,286))];v,p=view(im,cx,cy,z);b=beat(t);x,y=p(pt[0]+2,pt[1]-2)
        if t>c['put']+.66 and b>.10:r=int(12+46*(1-b)**1.4);cv2.circle(v,(x,y),r+1,(60,8,20),4);cv2.circle(v,(x,y),r,(255,96,96),2)
        pulsebox(v,t,c['beat']-.7,x=12,w=246,y1=30)
        LB(v,t,c['put']+.03,c['beat']-.05,'PUT 2 FINGERS','ON HER WRIST');LB(v,t,c['beat']+.02,c['now']-.05,'THE BEAT HAS','NO PATTERN')
    elif t<c['cham']-.0:
        im=glass(t);cx,cy,z=keys(t,[(c['now'],(300,430,.50)),(c['now']+.35,(300,430,.54)),(c['top']+.1,(306,640,1.35)),(c['cham'],(350,612,2.6))]);v,p=viewL(im,cx,cy,z);pulsebox(v,t,0)
        if t<c['cham']-.35:x,y=p(*_gp['laa']);ring(v,x-2*z,y,t,AMB,int(12*z**.5),int(26*z**.5))
        LB(v,t,c['now']+.03,c['cham']-.05,'GO IN, TO THE TOP','OF THE HEART')
    elif t<c['corner']+.62:
        im=inner(t);cx,cy,z=keys(t,[(c['cham'],(118,262,1.36)),(c['hers'],(120,262,1.42)),(c['af']+.6,(122,262,1.50)),(c['corner'],(130,250,1.50)),(c['corner']+.62,(206,196,2.0))]);v,p=view(im,cx,cy,z);pulsebox(v,t,0)
        if t<c['hers']:tick(v,220,96,t-c['cham']-.3)
        LB(v,t,c['cham']+.03,c['hers']-.04,'THIS CHAMBER','SHOULD SQUEEZE',None,(20,150,138));LB(v,t,c['hers']+.02,c['af']-.03,'HERS ONLY','SHIVERS');LB(v,t,c['af']+.02,c['corner']-.03,'ATRIAL','FIBRILLATION');LB(v,t,c['corner']+.03,c['good']-.05,'IN ITS CORNER','A SMALL POCKET')
    elif t<c['pond']:
        good=c['good']-.1<=t<c['but'];a=c['good']-.05;s=sqz(t,a+.30,.70) if good and t>a+.30 else 0.
        fl=.10*(min(t,c['but'])-c['corner'])+(.95*(min(t,c['but'])-a) if t>a else 0);k=ss(t,c['bl']-.2,c['sits']+.15)
        im=near(t,flush=fl if t<c['but'] else fl+.10*(1-math.exp(-(t-c['but'])*3)),still=k if t>c['but'] else 0.,dark=.45*ss(t,c['sits'],c['pond']),tint=.10*k,sh=0. if good else 1.,sq=s,rv=.55 if good else .34)
        cx,cy,z=keys(t,[(c['corner']+.62,(176,232,1.22)),(c['good'],(172,232,1.16)),(c['but'],(166,238,1.14)),(c['pond'],(192,216,1.36))]);v,p=view(im,cx,cy,z);pulsebox(v,t,0);pouchbox(v,t,c['pocket']+.1,0. if t>c['sits']-.05 else 1.)
        if t<c['good']-.08:x,y=p(220,203);e=(int(82*z),int(62*z));cv2.ellipse(v,(x,y),e,22,0,360,INK,5);cv2.ellipse(v,(x,y),e,22,0,360,AMB,2)
        if good and t>a+.3:arrows(v,p,[(122,214,math.pi*.92),(70,238,math.pi*.75)],t)
        LB(v,t,c['corner']+.03,c['good']-.05,'IN ITS CORNER','A SMALL POCKET');LB(v,t,c['good']+.02,c['but']-.03,'A GOOD SQUEEZE','WASHES IT OUT',None,(20,150,138));LB(v,t,c['but']+.02,c['bl']-.03,'BUT WHEN IT','SHIVERS');LB(v,t,c['bl']+.02,c['pond']-.04,'THE BLOOD IN','THERE SITS')
    elif t<c['setb']:
        im=falaj(t);cx,cy,z=keys(t,[(c['pond'],(158,330,1.34)),(c['pond']+.75,(158,318,1.30)),(c['setb'],(150,268,1.12))]);v,p=view(im,cx,cy,z);LB(v,t,c['pond']+.02,c['setb']-.05,'LIKE A POND','BESIDE A RIVER',None,(20,150,138))
    elif t<c['river']+.0:
        k=ss(t,c['setb']+.1,c['clot']+.2);g=ss(t,c['clot']+.05,c['slips']-.1);mv=ss(t,c['slips']+.25,c['river']+.12);pos=clotroad(mv*1.0);jit=1.2*math.sin(t*23)*(t>c['slips']) if mv<.02 else 0
        cz=None
        if g>.02:cz=(pos[0]+jit,pos[1],lp(.14,.72,g)*lp(1.,.62,math.sin(math.pi*cl(mv*1.5))) if mv<.67 else lp(.72,.60,mv),lp(8,70,mv)+3*math.sin(t*2),lp(1.,1.35,math.sin(math.pi*cl(mv*1.6))) if mv<.62 else 1.)
        im=near(t,dark=lp(.45,1.,k),tint=lp(.10,.30,k),fib=k,fade=ss(t,c['clot']+.5,c['slips']),cl_=cz,n=int(lp(58,24,g)))
        cx,cy,z=keys(t,[(c['setb'],(204,206,1.62)),(c['clot'],(204,210,1.76)),(c['slips'],(196,214,1.50)),(c['slips']+.3,(156,232,1.18)),(c['river'],(130,270,1.12))]);v,p=view(im,cx,cy,z);pulsebox(v,t,0);pouchbox(v,t,0,0.)
        LB(v,t,c['setb']+.02,c['clot']-.03,'BLOOD THAT SITS','CAN SET');LB(v,t,c['clot']+.02,c['slips']-.03,'SO A CLOT GROWS','QUIETLY');LB(v,t,c['slips']+.02,c['river']-.05,'THEN IT','SLIPS OUT')
    elif t<c['neck']:
        k=(t-c['river'])/(c['neck']-c['river']);im=glass(t,.02+.96*k);x,y=GROAD(.02+.96*k);v,p=viewL(im,304,y+lp(-20,40,k),1.85);LB(v,t,c['river']+.02,c['neck']-.05,'INTO THE RIVER','')
    elif t<c['slow']:
        k=lp(0.06,KST,ss(t,c['neck']-.15,c['until']+.10)*.35+.65*cl((t-c['neck'])/(c['until']+.05-c['neck'])));s=t>c['until']+.05;P=road(min(k,KST));d=ss(t,c['until']+.35,c['slow']-.25);im=head(t,k,d,s)
        z=keys(t,[(c['neck'],(1.15,0,0)),(c['brain'],(.92,0,0)),(c['until'],(1.25,0,0)),(c['until']+.45,(1.75,0,0)),(c['slow'],(1.10,0,0))])[0];cx=lp(P[0],310,.45);cy=P[1]-lp(20,40,ss(t,c['until'],c['until']+.4))+lp(0,60,ss(t,c['until']+.6,c['slow']))
        v,p=viewL(im,cx,cy,z)
        if s:x,y=p(*ST);ring(v,x,y,t,AMB,12,30)
        LB(v,t,c['neck']+.02,c['brain']-.02,'UP THE NECK','');LB(v,t,c['brain']+.02,c['until']-.03,'INTO THE BRAIN','');LB(v,t,c['until']+.02,c['slow']-.05,'UNTIL THE PIPE','IS TOO SMALL')
    elif t<c['butp']:
        im,pt=wrist(t);v,p=view(im,160,276,lp(1.22,1.34,ss(t,c['slow'],c['butp'])));b=beat(t);x,y=p(pt[0]+2,pt[1]-2)
        if b>.10:r=int(12+46*(1-b)**1.4);cv2.circle(v,(x,y),r+1,(8,50,50),4);cv2.circle(v,(x,y),r,MINT,2)
        pulsebox(v,t,c['slow']+.05,x=12,w=246,y1=30,col=MINT);tick(v,226,46,t-c['often']-.1);LB(v,t,c['slow']+.02,c['often']-.02,'YOU CAN SLOW','HER PULSE',None,(20,150,138));LB(v,t,c['often'],c['butp']-.05,'AND YOU OFTEN','SHOULD',None,(20,150,138))
    elif t<c['count']:
        im=near(t,dark=1.,tint=.24,fib=.5+.5*ss(t,c['butp'],c['count']));cx,cy,z=keys(t,[(c['butp'],(190,232,1.25)),(c['count'],(200,226,1.42))]);v,p=view(im,cx,cy,z);pulsebox(v,t,0,col=MINT);pouchbox(v,t,0,0.)
        q=t-c['butp']-.10
        if q>0:b_=card(v,q,'TREAT THE PULSE','ONLY',282);cross(v,q-.62,*b_)
        LB(v,t,c['butp']+.02,c['count']-.05,'BUT THE POND','IS STILL THERE')
    elif t<c['needs']:
        im=scale(t);cx,cy,z=keys(t,[(c['count'],(150,276,1.10)),(c['two'],(150,280,1.10)),(c['two']+.4,(150,280,1.12))]);v,p=view(im,cx,cy,z);rows(v,t)
        if t>c['two']:
            for x,y in(p(72,338),):ring(v,x,y,t,AMB,26,44)
        LB(v,t,c['count']+.02,c['age']-.02,'COUNT HER','STROKE RISK');LB(v,t,c['two']+.02,c['needs']-.05,'2 POINTS','OR MORE?')
    elif t<c['asp']:
        k=cl((t-c['needs']-.05)/1.0);im=near(t,dark=.45*(1-k),tint=.10*(1-k),fib=1.,fade=ss(t,c['needs']+.25,c['needs']+1.05),bead=k);cx,cy,z=keys(t,[(c['needs'],(166,232,1.16)),(c['asp'],(196,216,1.42))]);v,p=view(im,cx,cy,z);pulsebox(v,t,0,col=MINT)
        LB(v,t,c['needs']+.02,c['real']-.02,'SHE NEEDS A','BLOOD THINNER',None,(20,150,138));LB(v,t,c['real'],c['asp']-.04,'A REAL ONE','',None,(20,150,138))
    elif t<c['never']:
        im=near(t,dark=1.,tint=.24,fib=1.);q=t-c['asp'];y=lp(110,236,ss(q,0,.28));tablet(im,196,y+3*math.sin(t*3));v,p=view(im,190,240,1.26);X,Y=p(196,236);k=t-c['cant']+.05
        cross(v,k,X-42,Y-36,84,76);LB(v,t,c['asp']+.02,c['never']-.05,"ASPIRIN CAN'T",'DO THIS JOB')
    elif t<c['fing']:
        im=calm(t);cx,cy,z=keys(t,[(c['never'],(134,250,1.30)),(c['fing'],(126,222,1.66))]);v,p=view(im,cx,cy,z);LB(v,t,c['never']+.02,c['raced2']-.02,'IT NEVER HURT','');LB(v,t,c['raced2'],c['fing']-.05,'IT NEVER RACED','')
    elif t<LOOP:
        im,pt=wrist(t,ss(t,c['fing']+.02,c['fing']+.32));v,p=view(im,162,282,lp(1.30,1.50,ss(t,c['fing'],LOOP)));b=beat(t);x,y=p(pt[0]+2,pt[1]-2)
        if t>c['fing']+.34 and b>.10:r=int(12+46*(1-b)**1.4);cv2.circle(v,(x,y),r+1,(60,8,20),4);cv2.circle(v,(x,y),r,(255,96,96),2)
        pulsebox(v,t,c['fing'],x=12,w=246,y1=30);LB(v,t,c['fing']+.02,LOOP-.05,'2 FINGERS COULD','HAVE FELT IT')
    else:
        q=t-LOOP;k=ss(q,0,DUR-LOOP-.05);v,p=view(calm(q-(DUR-LOOP)),lp(150,CAM0[0],k),lp(262,CAM0[1],k),lp(1.16,CAM0[2],k))
    return cuts(v,t,C,CUT+[C['corner']+.62,C['how'],REW,C['slow'],C['butp'],C['asp'],LOOP])
if __name__=='__main__':main('stillpond',frame,DUR,sys.argv)
