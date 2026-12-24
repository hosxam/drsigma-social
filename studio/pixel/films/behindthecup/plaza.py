"""the city square at first light: rose stone, long violet shadows. seen from a raised angle, and from street level"""
import sys;sys.path[:0]=['/home/claude/px/vid/behindthecup','/home/claude/px']
from wbase import *
import wbase as WB
ME='/home/claude/px/vid/behindthecup/'
ROSE=hx('2a1838 482648 6e3c5a 965870 bc7a86 d89c9c ecbeb2 fadccc')
CREM=hx('3a2844 5e4462 86687e ac8e98 ccb2b0 e4d0c4 f4e6d8 fffaf0')
LIL=hx('1c1440 322460 4e3c84 6e5aa6 9280c2 b4a6d8 d2caea eeeafa')
FACA=hx('2e1838 502a4c 7c4460 a86476 cc8a8c e6ae9e f6d2b8 fff0dc');FACB=hx('1e2048 343a6a 525c90 7684b0 9cacca c0ccdc dee4ea fafaf6');FACC=hx('3a1c30 6a3040 985048 c47a54 e2a468 f4c884 fde4ac fff6d8')
ROOF=hx('1a0c28 341a3e 562a4e 7c4058 a45a62 c67a6e e0a080 f6c8a0');GLS=hx('141438 26306a 4a5e9c 86a0c8 f8d49a ffedc0');BLO=hx('3a1038 641c50 962e68 c44c7e e47696 f6a2b0 fccccc fff0ea');GRN_=hx('06201c 0c342c 164e3c 246a4c 3a885e 5ea674 8cc492 c4e2b8')
WB.LEAF[:]=GRN_;WB.WOODP[:]=hx('180a18 301426 4e2234 703644 945058 b67270 d49a8c f0c8b0')
W0,H0=300,520;HZ=(30,270,120,436)     # paved square x0,x1,y0,y1
def house(q,x,y,w,d,h,p,sd=0,aw=None):
    r=np.random.default_rng(sd);sh=h*1.0
    q.shade([(x+w,y-h-d+4),(x+w+sh,y-d+10),(x+w+sh,y+sh*.40),(x+sh*.5,y+sh*.40),(x,y)],.52)
    q.rect(x,y-h,x+w,y,lambda X,Y:.72-.20*(X-x)/w-.12*(Y-y+h)/h+.05*q_n(q,X,Y,2)-.22*(Y<y-h+2)-.10*(np.abs(Y-y+h*.55)<.7),p)
    q.rect(x-1.5,y-h-d,x+w+1.5,y-h,lambda X,Y:.60-.16*(X-x)/w-.18*(((Y-y)%3.4)<.9)-.08*(((X+((Y-y)//3.4%2)*2)%4)<.7)+.05*q_n(q,X,Y,2),ROOF)
    q.rect(x-1.5,y-h-d*.55,x+w+1.5,y-h-d*.55+1.4,.92,ROOF,False);q.rect(x+w*.7,y-h-d*.9,x+w*.7+5,y-h-d*.45,.62,p);q.rect(x+w*.7+1,y-h-d*.9,x+w*.7+4,y-h-d*.9+1.6,.05,p,False)
    n=max(2,int(w//11));s=w/n
    for i in range(n):
        c=x+s*(i+.5);lit=r.random()<.45
        q.rect(c-2.3,y-h*.90,c+2.3,y-h*.62,lambda X,Y:(.80 if lit else .34)+.18*(X<c)-.3*(np.abs(X-c)<.4),GLS)
        if aw is None:q.rect(c-2.6,y-h*.44,c+2.6,y,lambda X,Y:.14+.10*(X<c),GLS);q.ell(c,y-h*.44,2.6,2.6,.2,GLS,True,y-h*.42)
    if aw is not None:
        q.rect(x+2,y-h*.40,x+w-2,y,lambda X,Y:.72+.2*q_n(q,X,Y,1)-.6*((X-x)%(w/3)<1.),GLS)
        q.shade([(x,y),(x+w,y),(x+w+9,y+9),(x+5,y+9)],.5);z=q.box(x-2,y-h*.58,x+w+2,y-h*.22);X,Y=q.X[z],q.Y[z];sc=1.3*np.sin((X-x)*1.57);k0=(X>x-2)&(X<x+w+2)&(Y>y-h*.56)&(Y<y-h*.26+sc+1);q.line(z,k0,(26,10,34));k0=(X>x-1)&(X<x+w+1)&(Y>y-h*.55)&(Y<y-h*.27+sc);k=((X-x)//4%2)>0;f=np.where(Y>y-h*.34,.74,1.)
        for a,b in((k,aw),(~k,(255,240,222))):m=k0&a;q.im[z][m]=(np.array(b)[None]*f[m][:,None]).astype(np.uint8)
def lamp(q,x,y,h=30):
    q.shade([(x,y),(x+h*1.05,y+h*.40),(x+h*1.05+2,y+h*.40),(x+2,y)],.5);q.rect(x-.7,y-h,x+.7,y,.45,LIL);q.rect(x-2,y-2,x+2,y,.35,LIL);q.ell(x,y-h-2.4,2.6,2.9,ball,hx('b07838 e0a850 ffd880 fff2c0 ffffff'))
def cafe(q,x,y,c=(70,60,150)):
    for dx,dy in((-6,1),(6,1.5)):q.rect(x+dx-1.8,y+dy-4,x+dx+1.8,y+dy,.42,LIL)
    q.shade([(x-6,y),(x+6,y),(x+13,y+5),(x+1,y+5)],.55);q.rect(x-.7,y-5,x+.7,y+1,.4,LIL);q.ell(x,y-5.4,5.4,2.6,lambda u,w:.78-.2*u,CREM);q.rect(x-2,y-7.6,x-.2,y-5.6,.7,hx('743004 cc7008 f8b424 ffde78'));q.rect(x+1.2,y-7,x+2.8,y-5.2,.7,hx('743004 cc7008 f8b424 ffde78'))
def planter(q,x,y,sd=0,p=None):tree(q,x,y,9.5,sd,p if p is not None else BLO);q.rect(x-5,y-4,x+5,y+1,lambda X,Y:.66-.05*(X-x),CREM)
def paint(S):
    q=P(S);X,Y=q.X,q.Y;z=(slice(0,q.h),slice(0,q.w));one=np.ones(X.shape,bool);x0,x1,y0,y1=HZ
    # street cobbles
    r_=np.floor(Y/5.2);ix=np.floor((X+(r_%2)*4)/8);fx,fy=(X+(r_%2)*4)/8-ix,Y/5.2-r_;e=max(.8,q.e);v=.40+.10*((((ix*7+r_*13)%5)/4)-.5)+.10*q.nz(0)+.04*q.nz(2,2)-.14*((fx*8<e)|(fy*5.2<e));q.fill(z,one,v,LIL)
    # paved square: big diagonal slabs in two stones, a pale ring in the middle
    sq=(X>x0)&(X<x1)&(Y>y0)&(Y<y1);yy=(Y-y0)/.80;a,b=(X-150+yy-198)/22,(X-150-yy+198)/22;ia,ib=np.floor(a),np.floor(b);fa,fb=a-ia,b-ib;g=1.0*max(.9,q.e)/22*1.3;chk=((ia+ib)%2)==0;j=(((ia*5+ib*11)%7)/6-.5)*.10;gl=(fa<g)|(fb<g);hi=((fa>g)&(fa<2.4*g))|((fb>g)&(fb<2.4*g))
    v=.60+j+.11*q.nz(0,1.2)+.05*q.nz(2,2)-.17*gl+.08*hi-.09*(X-x0)/240-.06*(Y-y0)/316;q.fill(z,sq&chk,v+.02,ROSE);q.fill(z,sq&~chk,v-.02,CREM)
    rr=np.hypot(X-150,yy-198)
    for R0,R1,p in((96,101,CREM),(103,105,ROSE)):q.fill(z,sq&(rr>R0)&(rr<R1),.80-.12*(X-x0)/240-.10*((np.arctan2(yy-198,X-150)*20)%1<.08),p)
    bd=(X>x0-6)&(X<x1+6)&(Y>y0-5)&(Y<y1+6)&~sq;q.fill(z,bd,.82-.2*(X-x0)/240-.2*(((X+Y)%12)<1.1)-.35*(Y>y1+4),CREM);q.fill(z,bd&((np.abs(X-x0)<1)|(np.abs(Y-y0)<1)),.3,ROSE)
    PA=[FACA,FACB,FACC]
    for i,(x,y,w,d,h,p) in enumerate(((-20,60,56,22,30,1),(40,56,48,22,28,0),(92,60,58,24,32,2),(154,56,46,22,28,1),(204,60,54,22,30,0),(262,58,56,22,30,2))):house(q,x,y,w,d,h,PA[p],i+3)
    for i,(x,y,w,d,h,p,aw) in enumerate(((-24,108,50,20,30,0,None),(28,106,58,20,30,2,(226,70,84)),(88,106,44,20,28,1,None),(134,106,62,20,31,0,(60,72,170)),(198,106,44,20,28,2,None),(244,106,62,20,30,1,(20,140,140)))):house(q,x,y,w,d,h,PA[p],i+13,aw)
    for x,y,c in((44,119,0),(70,121,0),(152,119,0),(178,121,0),(258,119,0),(284,122,0)):cafe(q,x,y)
    for i,(x,y) in enumerate(((16,150),(284,160),(14,232),(287,246),(15,314),(286,330),(16,396),(285,410))):planter(q,x,y,i,BLO if i%3 else GRN_)
    for x,y in((24,190),(277,204),(24,356),(277,370)):lamp(q,x,y)
    for i,(x,y,w,d,h,p) in enumerate(((-16,500,58,22,26,2),(46,506,44,22,26,1),(204,504,50,22,26,0),(258,500,58,22,26,1))):house(q,x,y,w,d,h,PA[p],i+33)
    for i,x in enumerate((104,128,172,196)):planter(q,x,470+4*(i%2),i+20,GRN_ if i%2 else BLO)
    return q.im
# ------------------------------------------------ street level backdrop, 440 x 560
SW,SH_=440,560;GY=352
def street():
    S=1.;q=P(S,SW,SH_);X,Y=q.X,q.Y;z=(slice(0,q.h),slice(0,q.w));one=np.ones(X.shape,bool)
    v=1-np.clip(Y/300,0,1);sk=hx('fff0c8 ffdcae ffc09c f8a094 de7f98 b266a0 8054a0 5a4894');q.fill(z,one,np.clip(v*.95+.06*q.nz(0,1.),0,.99),sk)
    q.ell(96,196,26,26,.95,hx('ffd890 ffeab4 fff8dc ffffff'),False)
    for k,(p,b,sd) in enumerate(((hx('d890a0 e8a8a8 f6c4b0'),236,1),(hx('a86c94 c4849c dca0a4'),262,2))):
        r=np.random.default_rng(sd);x=-8
        while x<SW:w=int(r.integers(22,46));h=int(r.integers(20,70));q.rect(x,b-h,x+w,GY,lambda X,Y:.75-.5*(X-x)/w,p,False);x+=w-2
    PA=[FACA,FACB,FACC]
    for i,(x,w,h,p,aw) in enumerate(((-30,92,196,1,None),(62,8,150,0,None),(206,84,176,2,(226,70,84)),(290,74,210,0,(60,72,170)),(364,86,184,1,(20,140,140)))):
        if w<20:continue
        y=GY;q.rect(x,y-h,x+w,y,lambda X,Y:.66-.20*(X-x)/w-.08*(Y-y+h)/h+.05*q_n(q,X,Y,1)+.03*q_n(q,X,Y,2),PA[p]);q.rect(x-3,y-h-7,x+w+3,y-h,lambda X,Y:.85-.2*(X-x)/w-.3*(Y>y-h-2),PA[p])
        n=3 if w<80 else 4;s=w/n
        for a in range(2 if h<200 else 3):
            yb=y-h+22+a*42
            for j in range(n):
                c=x+s*(j+.5);lit=((i*3+j*5+a*7)%4)==0;q.rect(c-6,yb,c+6,yb+24,lambda X,Y:(.80 if lit else .36)+.16*((X-c)+(Y-yb)*.4<0)-.3*(np.abs(X-c)<.8)-.3*(np.abs(Y-yb-10)<.8),GLS);q.rect(c-8,yb+25,c+8,yb+28,.8,PA[p])
        if aw:
            q.rect(x+5,y-52,x+w-5,y,lambda X,Y:.70+.16*q_n(q,X,Y,1)-.5*(((X-x)%(w/3))<2)-.2*(Y>y-10),GLS)
            zz=q.box(x-4,y-76,x+w+4,y-44);XX,YY=q.X[zz],q.Y[zz];sc=2.4*np.abs(np.sin((XX-x)*.392));m0=(XX>x-3-(YY-y+76)*.10)&(XX<x+w+3+(YY-y+76)*.10)&(YY>y-74)&(YY<y-50+sc);q.line(zz,cv2.dilate(m0.astype(np.uint8),np.ones((3,3)))>0,(26,10,34));kk=((XX-x)//8%2)>0;f=np.where(YY>y-56,.72,1-.004*(YY-y+74))
            for a,b in((kk,aw),(~kk,(255,240,222))):m=m0&a;q.im[zz][m]=(np.array(b)[None]*f[m][:,None]).astype(np.uint8)
        else:
            for j in range(n):c=x+s*(j+.5);q.rect(c-8,y-46,c+8,y,.16,GLS);q.ell(c,y-46,8,9,.2,GLS,True,y-45)
    # floor in perspective
    d=np.maximum(Y-GY,.5);u=(X-250)/(d+34)*34;w=1200/(d+34);k=Y>GY;c1=((np.floor(u/11)+np.floor(w/2.4))%2)==0;e=(np.abs((u/11)%1-.5)>.47)|(np.abs((w/2.4)%1-.5)>.46);v=.52+.10*q.nz(0,1.)+.05*q.nz(2,1.5)-.12*e+.12*np.exp(-((X-120)/110)**2);q.fill(z,k&c1,v,ROSE);q.fill(z,k&~c1,v,CREM);q.line(z,(Y>GY-1)&(Y<GY+3),(70,36,72))
    for x in(30,196,400):
        q.shade([(x,GY+16),(x+110,GY+52),(x+128,GY+46),(x+10,GY+12)],.62)
        q.rect(x-2,GY-60,x+2,GY+12,.42,hx('1a0c1c 341a2c 562e40 7c4a56 a86e6e'));q.rect(x-14,GY+4,x+14,GY+20,lambda X,Y:.72-.02*(X-x),CREM)
        for dx,dy,r in((0,-96,24),(-20,-78,20),(20,-76,20),(0,-66,20),(-8,-104,14),(12,-98,15)):q.ell(x+dx,GY+dy,r,r*.88,lambda u,w:ball(u,w)+.18*np.sin(u*11+x)*np.cos(w*12+u*4),BLO)
    return q.im
def soft(a,k):
    h,w=a.shape[:2];b=cv2.GaussianBlur(a,(0,0),k);bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w][...,None];return np.clip(np.floor(b/14+bb*.9+.5)*14,0,255).astype(np.uint8)
if __name__=='__main__':
    o={S:paint(S) for S in(1.,2.,4.)};s=street();o.update(st=s,s1=soft(s,2.2),s2=soft(s,5.));pickle.dump(o,open(ME+'a/world.pkl','wb'),4)
    a=np.repeat(np.repeat(o[1.],2,0),2,1);b=np.concatenate([s,o['s1']],1);h=max(a.shape[0],b.shape[0]);cv2.imwrite(ME+'t/plaza.png',np.concatenate([np.pad(i,((0,h-i.shape[0]),(0,0),(0,0))) for i in(a,b,o[4.][500:1540,300:1000])],1)[...,::-1])
