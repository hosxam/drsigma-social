"""the patient close up, the spray, the bay, the torso with leads"""
from hs import *
import people as PP
from people import SKP,LIP,q_
BU=pk('bust');MEN=[PP.Man(d) for d in BU];HD=pk('hands');BAY=pk('bay');TO=pk('torso')
MT_=hx('7a7478 b8b0a8 e0d8c8 f6f0e2 ffffff');TNG=hx('4a1020 7a2236 a83e50 cc6470 e6908e f8c0b4')
def soft(a,k=.62):
    l=cv2.GaussianBlur(a,(0,0),5)[::3,::3].astype(float)*np.array([k,k*1.03,k*1.22]);l=np.floor((l+(RIM[:l.shape[0],:l.shape[1],None]-.5)*28)/20)*20;return np.clip(l,0,255).astype(np.uint8).repeat(3,0).repeat(3,1)[:H,:W]
FBG=soft(np.pad(cv2.resize(BAY['hurt'][0]['day'][0:260,0:120],(W,H),interpolation=cv2.INTER_AREA),((0,0),(0,0),(0,0))),.75)
def mouth(im,M_,o,t):
    """open mouth with the tongue lifted: the veins underneath are where the spray goes"""
    if o<.12:return im
    X_q,Y_q=M_.X,M_.Y;b=np.tile(B8,(66,38))[:H,:W];x=X_q/(25.5-1.5*o);a=np.clip(1-np.abs(x)**2.3,0,1);top=729.5+1.5*o*a;bot=727-26*o*a**.62;ul=6.6*a**.75*(1-.2*np.exp(-(x/.13)**2));ll=7.8*a**.7;s=np.abs(x)<1
    k=s&(Y_q<top+ul)&(Y_q>=top);im[k]=q_(np.clip(.34+.05*(Y_q-top)-.12*x,0,.99),LIP,b)[k];k=s&(Y_q<=bot)&(Y_q>bot-ll);im[k]=q_(np.clip(.64-.075*np.abs(Y_q-bot+ll*.45)-.14*x+.05*np.sin(X_q*1.9),0,.99),LIP,b)[k]
    k=s&(np.abs(Y_q-top-ul)<.45)|s&(np.abs(Y_q-bot+ll)<.45);im[k]=(im[k]*.72).astype(np.uint8)
    O=s&(Y_q<top)&(Y_q>bot);im[O]=q_(np.clip(.25+.02*(Y_q-bot),0,.99),hx('14020a 24060f 380c18 4e1420'),b)[O]
    tt=O&(Y_q>top-5.6*min(1,o*1.6))&(np.abs(x)<.86);im[tt]=q_(np.clip(.95-.35*np.abs(x)-.06*(top-Y_q),0,.99),MT_,b)[tt];im[tt&(np.abs((X_q+3.8)%7.6-3.8)<.32)]=(150,134,128)
    if o>.35:
        h=o*21;c=bot+1.5;u=X_q/(15.5+1.2*math.sin(t*5));v=(Y_q-c)/h;T=O&(np.abs(u)<1)&(v<1.0*np.clip(1-np.abs(u)**2.6,0,1)**.55)&(v>0);g=.62-.28*u-.22*v+.10*np.clip(1-np.abs(u)*4,0,1)*0;im[T]=q_(np.clip(g,0,.99),TNG,b)[T]
        e=O&(cv2.dilate(T.astype(np.uint8),np.ones((3,3)))>0)&~T;im[e]=(44,8,20)
        for sd in(-1,1):
            w=sd*(5.2+2.2*v+.5*np.sin(v*9));k=T&(np.abs(X_q-w)<1.25)&(v<.86);im[k]=(74,52,130);k=T&(np.abs(X_q-w+.5)<.4)&(v<.8);im[k]=(150,130,206)
        k=T&(np.abs(X_q-.2)<.8)&(v<.62);im[k]=(248,190,178);k=T&(np.abs(X_q-1.3)<.45)&(v<.62);im[k]=(130,40,60)
        fl=O&(Y_q<bot+4.2*a)&~T;im[fl]=q_(np.clip(.5-.2*np.abs(x),0,.99),TNG,b)[fl];lt=O&(Y_q<bot+3.0*a)&(np.abs(x)<.72);im[lt]=q_(np.clip(.8-.4*np.abs(x),0,.99),MT_,b)[lt];im[lt&(np.abs((X_q)%5.4-2.7)<.3)]=(150,134,128)
    return im
def face(t,o=0.,eye=1.,pain=.5,pale=0.,gaze=(0,0),dy=0,dx=0,brow=0.):
    i=int(round(cl(o)*3));M_=MEN[i];f=M_.face(open=(eye,eye),pup=(1.9,1.9),gaze=gaze,mouth=.02 if i else .12,brow=brow,pain=pain,pale=pale)
    f=mouth(f.copy(),M_,o,t) if i else f
    r=np.random.default_rng(6)                              # cold sweat
    if pain>.3:
        for j in range(12):
            x,y=int(r.uniform(60,240)),int(r.uniform(50,110)+(t*r.uniform(2,9)+j*3)%16);
            if M_.m[y,x]:f=f if j else f.copy();f[y-2:y+2,x-1:x+1]=(238,222,208);f[y-3,x]=(238,222,208);f[y+2,x-1:x+1]=(112,60,40);f[y-1,x-1]=(255,255,255)
    im=FBG.copy();A=np.float32([[1,0,dx],[0,1,dy]]);m=cv2.warpAffine(M_.m.astype(np.uint8),A,(W,H),flags=0,borderMode=cv2.BORDER_REPLICATE)>0;f=cv2.warpAffine(f,A,(W,H),flags=0,borderMode=cv2.BORDER_REPLICATE);q=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;im[q]=(14,8,14);im[m]=f[m];return im
UT=(150,350)
def spray(im,x,y,down=0,sc=1.,rot=0.):
    """hand with the pump; nozzle tip lands on x,y"""
    d=HD['down' if down else 'up'];a,m=d['im'],d['m'];nx,ny=d['noz'];an=math.radians(rot);ox,oy=(nx-150)*sc,(ny-150)*sc;ox,oy=ox*math.cos(an)+oy*math.sin(an),-ox*math.sin(an)+oy*math.cos(an);cx,cy=x-ox,y-oy
    put(im,a*0+np.array([8,8,18],np.uint8),cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0,cx,cy,sc,rot);put(im,a,m,cx,cy,sc,rot)
def puff(im,x,y,q,tx,ty,n=120,spread=.36):
    """fine droplets from nozzle to target; q seconds since the click"""
    if not 0<=q<.75:return
    r=np.random.default_rng(2);an=math.atan2(ty-y,tx-x);D=math.hypot(tx-x,ty-y)
    for i in range(n):
        u=(q-.004*i)/.22
        if u<0 or q>.45+.3*r.uniform():r.uniform(-1,1);r.uniform(.7,1.15);continue
        s=r.uniform(-1,1);k=r.uniform(.7,1.15);d=min(1,u)**.7*D*k*1.05;a=an+s*spread;px,py=x+math.cos(a)*d,y+math.sin(a)*d+5*max(0,u-1);z=3 if i%3 else 4;px,py=int(px),int(py)
        if 2<px<W-4 and 2<py<H-4:im[py-1:py+z-1,px-1:px+z-1]=(250,250,255) if i%4 else (186,224,250)
    for j in range(3):
        rr=int((12+80*q)*(1-.2*j));k=(np.hypot(X-lp(x,tx,.75),Y-lp(y,ty,.75))<rr)&(RIM<.62*(1-q/.6));im[k]=np.clip(im[k]*.4+np.array([236,244,255])*.6,0,255).astype(np.uint8)
def bay(t,kind,q=0.):
    if kind=='hurt':d=BAY['hurt'][int(t*7)%6]
    elif kind=='fall':d=BAY['fall'][int(cl(q)*9.99)]
    else:d=BAY['out'][[0,1,2,3,2,1][int(t*2.2)%6]]
    im=d['day'].copy();nm=list(d['names']);
    k=d['pid']==nm.index('r_light')
    if k.any():im[k]=ramp(np.clip(.7-.2*Y/H,0,.99),hx('4a2a2c 7a4430 a86838 d29248 f0bc62 fcdc90'),.9)[k]
    for i in range(24):
        x=int((i*47+9*math.sin(t*.7+i)+t*7)%W);y=int((i*83-t*9)%H);im[y,x]=(214,222,236)
    return im
STK=ball(8.5,'5a646e 8a96a2 b8c2cc dce4ea f6fafc ffffff',(16,18,28))
STR=ball(8.5,'5a1016 8c1a22 c02c34 e85650 ff9a88 ffe0d4',(24,6,12))
def chest(t,mv,glow=0.,lift=0.):
    """leads: mv 0 left side .. 1 mirrored to his right (viewer's left)"""
    s,g=TO['skin'],TO['cage'];b=.5-.5*math.cos(t*2.6);im=FBG.copy();im[s['m']]=s['im'][s['m']];k=g['m'];im[k]=(im[k]*.84+g['im'][k]*.20).clip(0,255).astype(np.uint8)
    pos={}
    for i,n in enumerate('123456'):
        x,y=TO['lead'][n];q=cl(mv*1.6-.12*(6-i)) if n in'3456' else 0;q=q*q*(3-2*q);x2=TO['r'][n][0];x1=lp(x,x2,q);y1=y-54*math.sin(math.pi*q)*(1 if n in'46' else .72);pos[n]=(x1,y1,q)
        P=np.array(bez([(x1,y1),(lp(x1,150,.3),y1+60),(lp(x1,150,.6),420),(150+(i-2.5)*9,540)],18)).round().astype(np.int32);c=[(214,70,66),(236,196,70),(80,190,110),(90,140,226),(230,140,60),(170,100,210)][i]
        cv2.polylines(im,[P+[2,2]],False,(60,28,20),3);cv2.polylines(im,[P],False,(22,20,30),4);cv2.polylines(im,[P],False,c,2)
    for n,(x1,y1,q) in pos.items():
        if q>.97 and glow>0 and n=='4':
            for j in range(2):r=9+((t*1.4+j*.5)%1)*22;cv2.circle(im,(int(x1),int(y1)),int(r),(255,240,190),1)
        if 0<q<1:cv2.ellipse(im,(int(x1)+3,int(TO['lead'][n][1])+3),(9,5),0,0,360,(70,34,24),-1)
        M.spr(im,STR if q>.97 else STK,x1,y1);cv2.circle(im,(int(x1),int(y1)),3,(40,40,54),-1);im[int(y1)-1,int(x1)-1]=(255,255,255)
    return im,pos
if __name__=='__main__':
    o=[]
    a=face(0,1.,.9,.6);spray(a,166,338,0,1.15,-6);o.append(a);a=face(.1,1.,.9,.6);puff(a,166,340,.18,*UT);spray(a,166,340,1,1.15,-6);o+=[a,face(0,0,1.,.9),face(0,.35,.4,.2,.4),chest(0,0)[0],chest(0,.45)[0],chest(0,1,1)[0]]
    cv2.imwrite('/tmp/rv/fc.png',np.concatenate(o,1)[...,::-1])
