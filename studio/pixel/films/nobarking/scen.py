"""places and pieces: night farm, marrow hall, gut wall with its vessel, blood vessel, hospital"""
import sys;sys.path[:0]=['/home/claude/px/vid/nobarking','/home/claude/px']
from kit import *
import kit
from scipy.ndimage import gaussian_filter
A_='/home/claude/px/vid/nobarking/a/';ld=lambda n:pickle.load(open(A_+n+'.pkl','rb'))
PR=ld('prop');X,Y=X_,Y_;BB=np.tile(B8+.5,(66,38))[:H,:W];nz=lambda s,k,ax=1.:noise(H,W,s,k,ax);u8=lambda a:np.clip(a,0,255).astype(np.uint8)
INK=(16,12,30);MINT=(70,220,190);GO=(255,190,70);HOT=(255,92,84);AQ=(110,214,240)
def spr(im,q,x,y,al=1.,mul=None,add=None,sc=None):
    a=q[...,:3];m=q[...,3]
    if sc is not None and abs(sc-1)>.02:h,w=m.shape;a=cv2.resize(q,(max(2,int(w*sc)),max(2,int(h*sc))),interpolation=0);a,m=a[...,:3],a[...,3]
    h,w=m.shape;x0,y0=int(round(x-w/2)),int(round(y-h/2));ya,yb,xa,xb=max(0,y0),min(im.shape[0],y0+h),max(0,x0),min(im.shape[1],x0+w)
    if ya>=yb or xa>=xb or al<=0:return
    s=(slice(ya-y0,yb-y0),slice(xa-x0,xb-x0));D=(slice(ya,yb),slice(xa,xb));k=m[s]>0
    if al<1:k=k&(np.tile(B8+.5,((yb-ya)//8+2,(xb-xa)//8+2))[ya%8:ya%8+yb-ya,xa%8:xa%8+xb-xa]<al)
    p=a[s][k].astype(float)
    if mul is not None:p=p*np.array(mul)
    if add is not None:p=p+np.array(add)
    im[D][k]=u8(p)
def rot_(q,an,sc=1.):
    h,w=q.shape[:2];d=int(math.hypot(h,w)*sc)+3;A=cv2.getRotationMatrix2D((w/2,h/2),an,sc);A[0,2]+=d/2-w/2;A[1,2]+=d/2-h/2;return cv2.warpAffine(q,A,(d,d),flags=0)
RT={}
def bug(kind,s,fr,an):
    an=int(round(an/15))*15%360;k=(kind,s,fr%8,an)
    if k not in RT:RT[k]=rot_(PR['b'][s][kind][fr%8],an)
    return RT[k]
def shadow(im,x,y,rx,ry,k=.55):
    e=(((X-x)/rx)**2+((Y-y)/ry)**2<1)&(BB<.8);im[e]=u8(im[e]*k)
# ------------------------------------------------ the farm by night (wide)
BW=560;_yy,_xx=np.mgrid[0:H,0:BW].astype(float);_b=np.tile(B8+.5,(66,71))[:H,:BW];fn=lambda s,k,a=1.:noise(H,BW,s,k,a);HZ=226
def _farm():
    n=fn(26,3,3.2);v=.08+.62*(_yy/HZ)**1.5+.05*n;im=ramp(np.clip(v,0,.99),hx('0a0c2c 121844 1c2a62 2a4480 40649c 6488b0 94aec0'),.9).astype(np.uint8)
    g=np.hypot(_xx-112,_yy-86);k=_b<.55*np.exp(-(g/62)**2);im[k&(_yy<HZ)]=u8(im[k&(_yy<HZ)]*.6+np.array([120,140,170])*.5);z=g<27;c=.86-.010*g-.012*(_xx-112)*.4+.06*fn(6,9);im[z]=ramp(np.clip(c,0,.99),hx('8c94b0 bcc2cc e6e4d4 fdf6dc fffdf0'),.7)[z]
    for a,b,r in((104,80,5),(120,94,7),(116,74,3)):z=np.hypot(_xx-a,_yy-b)<r;im[z]=u8(im[z]*.88)
    r=np.random.default_rng(5)
    for i in range(130):
        x,y=int(r.integers(0,BW)),int(r.integers(4,190))
        if math.hypot(x-112,y-86)>44:im[y,x]=(200,214,250) if i%3 else (255,244,214)
        if i%17==0:im[y,max(0,x-1):x+2]=(230,236,255);im[max(0,y-1):y+2,x]=(230,236,255)
    cl_=(n>.8)&(_yy<170)&(_yy>30)&(_b<.5);im[cl_]=u8(im[cl_]*.7+np.array([90,110,160])*.35)
    for A,B_,C_,p in((168,20,71,'1a2a5c 24386e 304a80 3e5c90'),(196,13,43,'121e48 1a2c5a 243c6a 30507a')):
        h=A+B_*np.sin(_xx/C_+1)+.4*B_*np.sin(_xx/19.)+3*fn(9,4,4.);k=(_yy>h)&(_yy<=HZ+12);im[k]=ramp(np.clip(.65+.12*fn(6,8)-.010*(_yy-h),0,.99),hx(p),.9)[k]
    k=_yy>HZ+4*np.sin(_xx/40.);p=np.clip((_yy-HZ)/(H-HZ),0,1);w=np.sin((np.maximum(_yy-HZ,0)**.7)*2.4+.9*fn(18,6,4.)+_xx/70);v=.34+.07*w+.10*fn(2.2,7,1.6)+.05*fn(20,9,3.)+.10*np.exp(-((_xx-150)/190)**2)*(1-p);im[k]=ramp(np.clip(v,0,.99),hx('081830 0e2a3c 163e48 205654 32705e 54906c 88b27e'),.95)[k]
    for i in range(420):                                   # tufts
        y=HZ+16+(H-HZ-20)*r.uniform()**.8;x=r.uniform(0,BW);s=1+4*(y-HZ)/300;c=[(26,74,76),(60,122,98),(112,158,120)][i%3]
        for d in(-1,0,1):cv2.line(im,(int(x),int(y)),(int(x+d*s*1.3),int(y-s*(2.2+(i%4)*.4))),c,1)
    return im
FARM=_farm();spr(FARM,PR['house'],452,196,sc=.92)
def palm(x,y,h,s):
    P_=[(x+6*math.sin(i/9*2)*s,y-h*i/9) for i in range(10)]
    for (a,b),(c,d) in zip(P_,P_[1:]):cv2.line(FARM,(int(a),int(b)),(int(c),int(d)),(8,8,26),int(7*s)+2);cv2.line(FARM,(int(a),int(b)),(int(c),int(d)),(42,46,84),int(7*s)-1);cv2.line(FARM,(int(a-2*s),int(b)),(int(c-2*s),int(d)),(84,98,140),1)
    tx,ty=P_[-1]
    for i in range(11):
        a=math.pi*(1.06-i*.112);L=46*s*(1-.12*(i%3));q=[(tx+L*u*math.cos(a),ty-L*u*math.sin(a)*.8+26*s*u*u) for u in np.linspace(0,1,14)]
        for j,((a1,b1),(c1,d1)) in enumerate(zip(q,q[1:])):
            cv2.line(FARM,(int(a1),int(b1)),(int(c1),int(d1)),(14,40,54),2)
            for g in(-1,1):cv2.line(FARM,(int(a1),int(b1)),(int(a1+g*3*s+4*s*math.cos(a)),int(b1+(9-j*.4)*s)),(24,66,74) if g>0 else (58,112,112),1)
palm(352,250,128,1.05);palm(536,262,150,1.2);palm(20,240,96,.8)
FY=346;PX=[18+i*31 for i in range(18)];HOLE={3:0,4:1,8:2,9:3,10:0,13:1}     # planks that go
def drawbug(im,x,y,s,kind,t,i,glow=True):
    """a germ strolling over the ground: bobbing, with a shadow"""
    b=abs(math.sin(t*7+i))*3.2*s/11;shadow(im,x,y+s*.95,s*1.9,s*.45);
    spr(im,bug(kind,s,int(t*10+i),8*math.sin(t*7+i)),x,y-b)
def farm(t,ox,fall=None,bugs=None,dogf=None,kennels=True):
    """ox = left edge of the 300 wide window. fall(i) 0 standing .. 1 on the ground"""
    ox=int(round(cl(ox,0,BW-W)));im=FARM[:,ox:ox+W].copy()
    k=(np.abs(X+ox-452-10)<9)&(np.abs(Y-200)<9)
    B_=[] if bugs is None else sorted(bugs(t),key=lambda q:q[1])
    for x,y,s,kd,i in B_:
        if y<FY-6:drawbug(im,x-ox,y,s,kd,t,i)
    for yy in(FY-92,FY-36):
        for a in range(0,3):spr(im,PR['rail'],a*300+140-ox,yy)
    for i,x in enumerate(PX):
        if not -30<x-ox<W+30:continue
        f=0 if fall is None else fall(i)
        if i in HOLE and f>0:
            if HOLE[i]!=2:spr(im,PR['pj'][HOLE[i]],x-ox,FY-64+.0,1.,(1,1,1))
            if f<1:spr(im,rot_(PR['pl'][i%8],-(8+80*f*f)*(1 if i%2 else -1)),x-ox+(20*f if i%2==0 else -20*f),FY-64+70*f*f)
            else:spr(im,rot_(PR['pl'][i%8],84 if i%2 else -80,.9),x-ox+(26 if i%2==0 else -22),FY+16+(i%3)*9,1.,(.8,.82,.9))
        else:spr(im,PR['pl'][i%8],x-ox,FY-64)
    if kennels:
        done_=FY-6
        for x,y,s in((356,392,.80),(490,424,.98)):
            for bx,by,s_,kd,i in B_:
                if done_<=by<y+60*s:drawbug(im,bx-ox,by,s_,kd,t,i)
            done_=y+60*s
            shadow(im,x-ox+10,y+62*s,92*s,16*s);spr(im,PR['ken'],x-ox,y,sc=s)
            q=[(x-ox+30*s+j*9*s*1.0,y+72*s+7*math.sin(j*1.1)*s) for j in range(-9,1)]
            for j,(a,b) in enumerate(q):cv2.ellipse(im,(int(a),int(b)),(int(5*s),int(3*s)),(20 if j%2 else -20),0,360,(10,10,24),3);cv2.ellipse(im,(int(a),int(b)),(int(5*s),int(3*s)),(20 if j%2 else -20),0,360,(170,180,206),1)
            spr(im,PR['col'],x-ox+56*s,y+76*s,sc=.62*s)
    for x,y,s,kd,i in B_:
        if y>=(done_ if kennels else FY-6):drawbug(im,x-ox,y,s,kd,t,i)
    if dogf:dogf(im,ox)
    r=np.random.default_rng(8)                              # fireflies of dust in the moonlight
    for i in range(14):x=(r.uniform(0,BW)+8*t*(1+i%3))%BW-ox;y=250+r.uniform(0,230)+6*math.sin(t*1.3+i);
    return im
# ------------------------------------------------ marrow: holes in the bone, packed with cells
def _marrow():
    r=np.random.default_rng(11);S_=[]
    while len(S_)<15:
        p=(r.uniform(-20,320),r.uniform(-20,540));
        if all(math.hypot(p[0]-a,(p[1]-b)*.9)>92 for a,b in S_) or r.uniform()<.0006:S_.append(p)
    n1,n2=nz(16,3),nz(16,4);d=np.sort(np.stack([np.hypot(X-a+9*n1,(Y-b+9*n2)*.92) for a,b in S_]),0);e=(d[1]-d[0])/2.;wd=11+3*nz(30,8);h=np.sqrt(np.clip(1-(e/wd)**2,0,1))*wd;bone=e<wd
    gy,gx=np.gradient(gaussian_filter(h,1.2));N=np.stack([-gx,gy,np.ones_like(gx)*.8],-1);N/=np.linalg.norm(N,axis=-1,keepdims=True);li=np.clip(N@np.array([-.48,.60,.64]),0,1);v=.14+.72*li+.06*nz(1.6,5)+.05*np.sin(e*2.2+n1*3);im=ramp(np.clip(.30-.012*np.clip(e-wd,0,30)*-1*0+.16*nz(9,6)+.10*nz(2.2,9)-.18*np.exp(-np.clip(e-wd,0,99)/7.),0,.99),hx('1e0618 380c28 58163a 7c2648 a03e56 c4606a'),.95).astype(np.uint8)
    b=ramp(np.clip(v,0,.99),hx('4a2c30 74503e a07850 c8a068 e6c68c f8e4b4 fffbe0'),.85);im[bone]=b[bone];im[np.abs(e-wd)<1.1]=(34,8,24);return im,e-wd,np.array(S_)
MAR,MDE,MS=_marrow();EMP=u8(MAR*np.array([.62,.60,.72]))
def _mcells():
    r=np.random.default_rng(3);o=[]
    for k in range(4000):
        x,y=r.uniform(4,296),r.uniform(4,516)
        if MDE[int(y),int(x)]>13 and all(math.hypot(x-a[0],y-a[1])>21 for a in o):o.append((x,y,r.uniform(),r.uniform()))
        if len(o)>105:break
    return sorted(o,key=lambda q:q[1])
MC=_mcells()
def marrow(t,k):
    """k 0 busy .. 1 empty"""
    im=MAR.copy()
    if k>0:z=BB<k;im[z]=EMP[z]
    for i,(x,y,a,b) in enumerate(MC):
        q=(k*1.25-.05-.85*b)/.20                             # its own moment to go
        x_=x+2.2*math.sin(t*2.1+i);y_=y+2.2*math.cos(t*1.7+i*2)
        if q<=0:
            if a<.36:u=(t*.55+b*3)%1;spr(im,PR['p'][12][int(ss(u,.15,.9)*8)],x_,y_)
            else:spr(im,PR['n'][11 if a<.75 else 14][int(t*7+i)%8],x_,y_)
        elif q<1:spr(im,PR['n'][11][i%8],x_,y_+4*q,1-q*.8,(1-.4*q,1-.45*q,1-.3*q));
        elif q<2.2 and i%2:spr(im,PR['hk'][i%4],x_,y_+5,1-(q-1)/1.2)
    return im
def rain(im,t,a,n=26,c=((120,56,10),(250,176,60),(255,236,170)),vy=430,seed=1):
    r=np.random.default_rng(seed)
    for i in range(n):
        x=r.uniform(6,294);y=(r.uniform(0,540)+t*vy*r.uniform(.8,1.2))%540-10;s=r.uniform(3,5.5)
        if r.uniform()>a:continue
        cv2.ellipse(im,(int(x),int(y)),(int(s+1),int(s*1.5+1)),0,0,360,INK,-1);cv2.ellipse(im,(int(x),int(y)),(int(s),int(s*1.5)),0,0,360,c[0],-1);cv2.ellipse(im,(int(x),int(y)),(max(1,int(s-1)),int(s*1.5-1)),0,0,360,c[1],-1);im[max(0,int(y-s*.6)):int(max(0,y-s*.6))+2,int(x-1):int(x+1)]=c[2]
# ------------------------------------------------ gut wall, tall world 300 x 900
TH=900;_ty,_tx=np.mgrid[0:TH,0:W].astype(float);tn=lambda s,k,a=1.:noise(TH,W,s,k,a);LT,LB_=327,492;VA,VB=640,850
def _gut():
    n=tn(20,3);v=np.where(_ty<330,.30+.14*n+.10*np.sin(_ty/17.+2.5*tn(40,5,2.))+.22*np.exp(-((_tx-70)/120)**2-((_ty-120)/150)**2),0);im=ramp(np.clip(v,0,.99),hx('0c0a2e 1a1450 30226e 4c3488 6c4c9a 9470ac'),.95).astype(np.uint8)
    k=_ty>=330;im[k]=ramp(np.clip(.34+.12*n+.08*tn(3,8),0,.99),hx('2a0a20 4a1430 6e2444 943c56 ba5e68 dc8a80'),.95)[k]
    # loose tissue below: long wavy fibres and a few resting cells
    f=np.sin(_ty/4.2+3.2*tn(26,6,2.6)+_tx/34.);z=(_ty>500)&(_ty<VA-8);im[z]=ramp(np.clip(.42+.20*f+.08*tn(2,4),0,.99),hx('3a1028 5e1e3c 8a3a52 b86068 dc8c80 f4b89c'),.9)[z]
    b=498+2.5*np.sin(_tx/23.);z=np.abs(_ty-b)<4;im[z]=ramp(np.clip(.8-.12*(_ty-b),0,.99),hx('5a2050 8c3c74 c06c98 eca4b8 ffdcd8'),.8)[z];im[np.abs(_ty-b-5)<1]=INK;im[np.abs(_ty-b+5)<1]=INK
    r=np.random.default_rng(2)
    for i in range(20):
        x,y=r.uniform(0,300),r.uniform(522,VA-24);cv2.ellipse(im,(int(x),int(y)),(15,5),r.uniform(-14,14),0,360,INK,-1);cv2.ellipse(im,(int(x),int(y)),(14,4),r.uniform(-14,14),0,360,(196,104,120),-1);cv2.ellipse(im,(int(x),int(y)),(5,3),0,0,360,(92,48,140),-1)
    z=(_ty>=VA)&(_ty<VB);u=(_ty-VA)/(VB-VA);im[z]=ramp(np.clip(.16+.42*np.sin(np.pi*np.clip(u,0,1))**.8+.07*tn(14,7,3.),0,.99),hx('2c0414 4c0a1e 74142a a02236 c43c44 de6458'),.95)[z]
    for y0,s in((VA,-1),(VB,1)):                            # flat lining cells of the vessel
        for i in range(-1,6):
            c=(int(i*62+(30 if s>0 else 8)),int(y0+s*6));cv2.ellipse(im,c,(33,9),0,0,360,INK,-1);cv2.ellipse(im,c,(31,7),0,0,360,(214,104,104),-1);cv2.ellipse(im,(c[0]-3,c[1]-2),(24,3),0,0,360,(246,156,136),-1);cv2.ellipse(im,c,(9,4),0,0,360,(70,34,120),-1);cv2.ellipse(im,(c[0]-2,c[1]-1),(4,2),0,0,360,(150,104,206),-1)
    z=_ty>VB+14;im[z]=ramp(np.clip(.30+.2*f,0,.99),hx('2a0a20 4a1430 6e2444 943c56'),.9)[z];return im
GUT=_gut();GAPS=(2,5);CXX=[17+38*i for i in range(8)]
def _bugs():
    r=np.random.default_rng(9);o=[]
    for _ in range(3000):
        x,y=r.uniform(-6,306),r.uniform(12,308)
        if all(math.hypot(x-a[0],(y-a[1])*1.1)>25 for a in o):o.append((x,y,int(r.integers(0,3)),r.uniform(0,360)))
        if len(o)>110:break
    return o
GB=_bugs()
def gutw(t,oy,gap,go=None,open_=1.):
    """gap 0 whole row .. 1 two cells gone and the rest thin. go(i)-> progress of germ i on its way down (None = not going)"""
    oy=int(round(cl(oy,0,TH-H)));im=GUT[oy:oy+H].copy()
    for i in range(16):                                     # red cells in the vessel
        x=(i*47.3+t*95*(1+.25*(i%3)))%360-30;y=VA+38+(i*61%134)-oy
        if -20<y<H+20:spr(im,PR['r'][13][int(t*8+i)%8],x,y+4*math.sin(t*2+i))
    for i,(x,y,k,a) in enumerate(GB):
        q=1. if i%2 else 1.
        yy=y+3*math.sin(t*1.6+i)-oy
        if yy>-20:spr(im,bug(k,8,int(t*8+i),a+18*math.sin(t*1.3+i)),x+4*math.sin(t*1.1+i*2),yy)
    for i,x in enumerate(CXX):
        g=i in GAPS;k=gap*(1. if g else .34+.10*(i%3));al=1.
        if g and gap>.72:al=1-ss(gap,.72,1.)
        s=PR['lin'][i%6][int(t*5+i)%4] if k<.12 else PR['ill'][i%6][min(5,int(k*5.5))]
        if al>0:spr(im,s,x,405-oy+(6*max(0,k-.5) if g else 0),al)
    if go is not None:
        for i in range(9):
            u=go(i)
            if u is None:continue
            gx=CXX[GAPS[i%2]]+(i%3-1)*3;P_=[(gx+(-46 if i%4<2 else 46),286),(gx,316),(gx,410),(gx+4,500),(gx+14*(1 if i%2 else -1),570),(gx+10,632),(gx+16,690+18*(i%4))];s=cl(u)*(len(P_)-1.001);j=int(s);f=s-j;a,b=P_[j],P_[j+1];x,y=a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f
            if u>1:x+=(u-1)*170
            spr(im,bug((0,0,1)[i%3],11,int(t*10+i),-90+10*math.sin(t*6+i) if 0.08<u<.95 else 10*math.sin(t*5+i)),x+2*math.sin(t*7+i),y-oy)
    return im
# ------------------------------------------------ inside a wide vessel
def _ves():
    c=262+10*np.sin(X/60.);d=np.abs(Y-c)/178.;v=.14+.46*np.sqrt(np.clip(1-d**2,0,1))+.06*nz(18,3,3.)+.10*np.exp(-((X-80)/110)**2-((Y-190)/80)**2);im=ramp(np.clip(v,0,.99),hx('22040e 40081a 66122a 8e1e36 b43644 d25c56'),.95).astype(np.uint8);k=d>1;im[k]=ramp(np.clip(.36+.16*np.sin(d*46+2*nz(20,5,3.))+.06*nz(2,6),0,.99),hx('2a0a20 4a1430 7a2a48 a84c5e d47c78 f0ac94'),.9)[k]
    for s in(-1,1):
        for i in range(-1,6):
            x=i*64+(26 if s>0 else 4);y=262+10*math.sin(x/60.)+s*183;p=(int(x),int(y));an=10*math.cos(x/60.)*.9
            cv2.ellipse(im,p,(34,11),an,0,360,INK,-1);cv2.ellipse(im,p,(32,9),an,0,360,(204,96,100),-1);cv2.ellipse(im,(p[0]-3,p[1]-3),(25,4),an,0,360,(244,154,136),-1);cv2.ellipse(im,p,(10,5),an,0,360,(66,32,116),-1);cv2.ellipse(im,(p[0]-2,p[1]-2),(5,2),an,0,360,(150,104,206),-1)
    return im
VES=_ves();_vr=np.random.default_rng(6);VR=[(_vr.uniform(0,380),_vr.uniform(112,412),_vr.uniform(.7,1.3)) for _ in range(34)];VG=[(_vr.uniform(0,380),_vr.uniform(130,395),_vr.uniform(.5,.9),int(_vr.integers(0,2)),_vr.uniform(-30,30)) for _ in range(20)]
VG=[g for i,g in enumerate(VG) if all(math.hypot(g[0]-h[0],g[1]-h[1])>26 for h in VG[:i])]
def vessel(t,germs=1.,one=None,ghosts=0.,drug=0.):
    im=VES.copy()
    for i,(x,y,s) in enumerate(VR):spr(im,PR['r'][13 if i%3 else 9][int(t*7+i)%8],(x+t*46*s)%380-40,y+5*math.sin(t*1.5+i))
    if ghosts>0:
        for i,(x,y) in enumerate(((58,170),(150,150),(238,196),(84,300),(172,352),(248,318),(150,250))):
            for a in range(0,360,24):
                if ghosts>=1 or (a/360.)<ghosts:cv2.ellipse(im,(x,int(y+3*math.sin(t*2+i))),(23,22),t*20+i*9,a,a+12,(255,214,220),2)
    n=len(VG)
    for i,(x,y,s,k,a) in enumerate(VG):
        q=cl((drug*1.3-i/n)/.28)
        if i/n<germs and q<1:
            x_,y_=(x+t*30*s)%380-40,y+6*math.sin(t*2.2+i);
            spr(im,bug(k,11,int(t*9+i),a+14*math.sin(t*2+i)),x_,y_,1-q,None if q==0 else (1-.3*q,1-.5*q,1-.3*q))
            if 0<q<1:cv2.circle(im,(int(x_),int(y_)),int(8+16*q),(200,240,255),1)
    if one is not None:spr(im,PR['n'][24][int(t*7)%8],one[0],one[1])
    return im
