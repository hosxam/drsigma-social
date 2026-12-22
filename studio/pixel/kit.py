"""Shared kit: from kit import *"""
import sys,json,subprocess
import os;os.chdir("/home/claude/px");sys.path.insert(0,"/home/claude/px")
from film3 import *
RED=(224,60,70);GRN=(20,150,138);BLU=(60,130,230);GOLD=(230,160,30)
HM=HB[0][1];SA=(98,190)
def ecg2(T,m):
    if m=='flat':return .18+.02*math.sin(T*3.1)
    if m=='cpr':return .18+.30*max(0,math.sin(2*math.pi*T*1.9))**2-.12
    return ecg(T,m)
def tr(im,x0,y0,x1,y1,t,md,col,amp,span=2.2):
    w=x1-x0;p=[(x0+i,int(np.clip(round((y0+y1)/2-amp*(ecg2(t-(w-i)/w*span,md(t-(w-i)/w*span))-.18)),y0,y1))) for i in range(w)];p=[np.array(p,np.int32)]
    cv2.polylines(im,p,False,tuple(int(c*.45) for c in col),3);cv2.polylines(im,p,False,col,1)
def panel_ecg(im,t,md,bad):
    x0,y0,x1,y1=34,40,266,98;im[y0-3:y1+4,x0-3:x1+4]=(8,8,14);im[y0-2:y1+3,x0-2:x1+3]=(150,164,172);im[y0:y1+1,x0:x1+1]=(6,18,22);im[y0:y1+1:10,x0:x1+1]=(10,38,42);im[y0:y1+1,x0:x1+1:10]=(10,38,42)
    tr(im,x0+2,y0+3,x1-2,y1-3,t,md,(255,80,92) if bad else (70,240,170),25)
def scl(a,m,sx,sy,cx=135,cy=250):
    A=np.float32([[sx,0,cx-cx*sx],[0,sy,cy-cy*sy]]);s=(a.shape[1],a.shape[0]);return cv2.warpAffine(a,A,s,flags=0),cv2.warpAffine(m.astype(np.uint8),A,s,flags=0)>0
def grey(a,k):g=(a@np.array([.3,.59,.11]))[...,None];return np.clip(a*(1-k)+(g*np.array([.86,.80,.98]))*k,0,255).astype(np.uint8)
STILL=(grey(HB[4][0],.38),HB[4][1])
_Y,_X=np.mgrid[0:H,0:W].astype(float)
def heart(im,t,kind,k=0.,dx=0,dy=0):
    if kind=='beat':a,m=HB[int((((t*1.7)%1-.15)%1)*24)]
    elif kind=='fib':a,m=HF[int((t*2.6%1)*24)];dx+=int(round(1.4*math.sin(t*61)));dy+=int(round(1.2*math.sin(t*47)))
    else:a,m=STILL
    if k:a,m=scl(a,m,1+.055*k,1-.075*k)
    hput(im,a,m,dx,dy);M_=np.zeros((H,W),bool);h=min(H-38,420);M_[38:38+h,15:285]=m[:h];return M_
def pad(im,cx,cy,rot,on=0.):
    q=cv2.boxPoints(((cx,cy),(58,42),rot));q2=cv2.boxPoints(((cx,cy),(48,32),rot));k=np.zeros((H,W),np.uint8);cv2.fillPoly(k,[q.astype(np.int32)],1);k=k>0;im[k]=(im[k]*.28+np.array([238,240,236])*.72).astype(np.uint8);cv2.polylines(im,[q.astype(np.int32)],True,(30,30,44),2);cv2.polylines(im,[q2.astype(np.int32)],True,(224,60,70) if on<.5 else (90,200,255),2)
    b=np.array([(3,-11),(-6,2),(0,2),(-3,11),(7,-3),(1,-3)])+np.array([cx,cy]);cv2.fillPoly(im,[b.astype(np.int32)],(240,170,30) if on<.5 else (255,255,255));cv2.polylines(im,[b.astype(np.int32)],True,(30,30,44),1)
P1,P2=(76,168),(238,372)
def pads(im,on=0.):
    for p in(bez([(P1[0]-20,P1[1]-14),(20,130),(10,110),(-6,120)],14),bez([(P2[0]+24,P2[1]+10),(284,400),(290,430),(306,440)],14)):
        q=[np.round(p).astype(np.int32)];cv2.polylines(im,q,False,(24,24,34),5);cv2.polylines(im,q,False,(214,72,66),2)
    pad(im,*P1,-32,on);pad(im,*P2,-28,on)
def bolt(im,t,k):
    r=np.random.default_rng(int(t*30))
    for j in range(3):
        n=11;u=np.linspace(0,1,n)[:,None];p=np.array(P1)*(1-u)+np.array(P2)*u;p[1:-1]+=r.normal(0,17,(n-2,2));p=[p.astype(np.int32)];cv2.polylines(im,p,False,(60,120,255),7 if j==0 else 3);cv2.polylines(im,p,False,(235,250,255),3 if j==0 else 1)
HA,HMk=S.BK['hand']
def hands(im,d,sc=1.12,al=1.):
    A=np.float32([[sc,0,28],[0,sc,150]]);
    for ox,oy,sh in((22,-30,.82),(0,0,1.)):
        B=A.copy();s=1-.035*d;B[0,0]=B[1,1]=sc*s;B[0,2]+=ox+12*d*.5;B[1,2]+=oy+15*d;a=cv2.warpAffine(HA,B,(W,H),flags=0);m=cv2.warpAffine(HMk.astype(np.uint8),B,(W,H),flags=0)>0
        s_=np.roll(np.roll(m,int(10-6*d),0),-int(5-3*d),1);im[s_]=(im[s_]*.45).astype(np.uint8);o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;im[o]=(40,18,18);im[m]=(a[m]*sh).astype(np.uint8)
def push(t):p=(t*1.9)%1;return math.sin(math.pi*cl(p/.55))**1.3
def spark(im,M_,t,n=26):
    r=np.random.default_rng(4);ys,xs=np.nonzero(M_[190:350,60:270]);
    for i in range(n):
        j=r.integers(len(ys));x,y=xs[j]+60,ys[j]+190;p=(t*r.uniform(2.2,4.2)+r.uniform())%1
        if p<.55:cv2.circle(im,(int(x),int(y)),int(2+13*p),(255,236,120) if p<.25 else (255,150,60),1);im[y-1:y+2,x-1:x+2]=(255,255,220)
def wave(im,M_,p):
    d=np.hypot((_X-SA[0]),(_Y-SA[1])*.9);R=p*260;k=M_&(d<R)&(d>R-26)&(np.tile(B8+.5,(66,38))[:H,:W]>.35);im[k]=np.clip(im[k]*.45+np.array([255,226,90])*.62,0,255).astype(np.uint8)
def node(im,t,g=1.):
    p=(t*1.7)%1;r=int(5+4*max(0,1-p*4));cv2.circle(im,SA,r+4,(120,80,10),1);cv2.circle(im,SA,r,(30,20,10),-1);cv2.circle(im,SA,r-1,(255,214,60) if g>.5 else (120,110,110),-1);cv2.circle(im,(SA[0]-1,SA[1]-1),2,(255,255,230) if g>.5 else (170,165,165),-1)
def syringe(im,x,y,p):
    I=Image.fromarray(im);d=ImageDraw.Draw(I);ol=(26,26,38);L=128
    d.rectangle((x-46,y-1,x-8,y+1),fill=(210,220,230),outline=None);d.rectangle((x-14,y-7,x,y+7),fill=(240,170,40),outline=ol)
    d.rectangle((x,y-17,x+L,y+17),fill=(206,230,238),outline=ol);e=int(x+4+(L-10)*(1-p));d.rectangle((x+2,y-14,e,y+14),fill=(255,206,120));d.rectangle((x+2,y-14,e,y-10),fill=(255,240,200));d.rectangle((e,y-15,e+7,y+15),fill=(44,44,60))
    d.rectangle((e+7,y-4,e+L-14,y+4),fill=(236,240,244),outline=ol);d.rectangle((e+L-14,y-20,e+L-6,y+20),fill=(236,240,244),outline=ol);d.rectangle((x+L-3,y-25,x+L+3,y+25),fill=(180,205,216),outline=ol)
    for i in range(1,10):d.line((x+i*12,y-17,x+i*12,y-(8 if i%5 else 3)),fill=ol)
    im[:]=np.array(I)
def film(v):
    v=(v.astype(float)@np.array([[.36,.33,.28],[.62,.58,.48],[.12,.11,.09]])).clip(0,255).astype(np.uint8);v[:, :24]=(14,12,14);v[:,-24:]=(14,12,14);return v
def perf(v,t):
    o=int(t*60)%30
    for y in range(-30+o,VH,30):
        for x in(6,VW-18):v[max(0,y):max(0,y+16),x:x+12]=(236,230,214)
    return v
def edge(v,c):e=(BM[:VH,:VW]<.32)&((np.abs(np.arange(VW)-VW/2)>VW/2-13)[None]|(np.abs(np.arange(VH)-VH/2)>VH/2-13)[:,None]);v[e]=c;return v
def cross(v,q,x,y,w,h):
    for a,b,t0 in(((x-6,y-8),(x+w+6,y+h+8),0),((x+w+6,y-8),(x-6,y+h+8),.16)):
        k=cl((q-t0)/.1)
        if k>0:
            e=(int(lp(a[0],b[0],k)),int(lp(a[1],b[1],k)))
            for th,c in((9,(60,6,16)),(6,(226,34,52)),(2,(255,120,120))):cv2.line(v,a,e,c,th)
def card(v,q,a,b,y=150):
    w,h=238,74;x=(VW-w)//2;hh=max(3,int(h*ss(q,0,.13)));y0=y+(h-hh)//2;v[y0+4:y0+hh+4,x+4:x+w+4]=(10,8,14);v[y0-2:y0+hh+2,x-2:x+w+2]=(18,16,24);v[y0:y0+hh,x:x+w]=CREAM[y0:y0+hh,x:x+w]
    if q>.12:txt(v,(VW//2,y+20),a,VT(32),(22,18,30),'mm');txt(v,(VW//2,y+50),b,VT(32),(22,18,30),'mm')
    return x,y,w,h
def shake(q,a=9):return (a*math.exp(-q*7)*math.sin(q*70),a*.8*math.exp(-q*7)*math.cos(q*61)) if q>=0 else (0,0)
def shockfx(im,t,ts):
    q=t-ts
    if 0<=q<.2:bolt(im,t,1)
def flash(v,q):
    if 0<=q<.07:v[:]=255-(255-v)//6
    elif q<.2 and q>=0:v[:]=np.clip(v.astype(int)+int(110*(1-q/.2)),0,255)
    return v
LB=lambda v,t,a,b,s1,s2,ptr=None,acc=RED,y=366:label(v,t,a,b,s1,s2,26,y,ptr,acc)
OX=hx('0b3a66 1b78bd 4fb9ee a9e4ff f2fcff');CO=hx('2a2208 6a5710 b7951a f0d446 fff6b0');HBp=hx('3a0610 6d0f1c a81e2a d63f3f f07a66 ffb9a0');YEL=(214,176,30);CY=(50,150,220)
_b=lambda im,x,y,r,p,l:M.blob(im,x,y,r,r,p,l)
def mol(im,x,y,p,r=6,rot=0.):
    l=(8,20,40) if p is OX else (30,22,4);dx,dy=math.cos(rot)*r*.75,math.sin(rot)*r*.75;_b(im,x-dx,y-dy,r,p,l);_b(im,x+dx,y+dy,r*(1 if p is OX else .82),p,l)
def chip2(v,t,t0,val,name,col,x=73,y=38):
    if t<t0:return
    y=int(lp(-50,y,ss(t,t0,t0+.15)));w,h=124,40;v[y+3 if y>-3 else 0:max(0,y+h+3),x+3:x+w+3]=(6,6,10);v[max(0,y):max(0,y+h),x:x+w]=(12,26,32);v[max(0,y):max(0,y+2),x:x+w]=col
    if y>0:txt(v,(x+8,y+16),name,SK,(150,200,200));txt(v,(x+w-8,y+h//2+1),val,VT(32),col,'rm')

# ---------- added for the series
import pickle,fcntl
Y_,X_=_Y,_X
def asset(n):
    """pickled sprite from assets/ : dict(im,m,pid,names,P,view)"""
    return pickle.load(open(f'/home/claude/px/assets/{n}.pkl','rb'))
def apix(d,q):
    """body xyz -> sprite pixel (float x,y) for an asset dict"""
    v=d['view'];q=(np.asarray(q,float)-v['c'])@v['R'].T;return q[...,0]*v['s']+v['w']/2,v['h']/2-q[...,1]*v['s']
def put(im,a,m,x,y,sc=1.,rot=0.,al=None,tint=None):
    """paste sprite (rgb a, bool m) with its CENTRE at x,y on canvas im; nearest scaling; al<1 = dithered fade; tint=(rgb,amount). Returns pasted mask"""
    h,w=m.shape;A=cv2.getRotationMatrix2D((w/2,h/2),rot,sc);A[0,2]+=x-w/2;A[1,2]+=y-h/2;s=(im.shape[1],im.shape[0])
    aa=cv2.warpAffine(a,A,s,flags=0);mm=cv2.warpAffine(m.astype(np.uint8),A,s,flags=0)>0
    if al is not None and al<1:mm&=(np.tile(B8+.5,(H//8+1,W//8+1))[:im.shape[0],:im.shape[1]]<al)
    if tint is not None:aa=np.clip(aa*(1-tint[1])+np.array(tint[0])*tint[1],0,255).astype(np.uint8)
    im[mm]=aa[mm];return mm
def bgd(pal='0d1119 151b26 212a37 34404f',seed=1,glow=None):
    """soft dithered backdrop W x H; glow=(x,y,r) lifts light there"""
    v=.30+.10*noise(H,W,26,seed)+.10*(1-_Y/H)
    if glow:v+=.45*np.exp(-(((_X-glow[0])**2+(_Y-glow[1])**2)/(2*glow[2]**2)))
    return ramp(np.clip(v,0,.99),hx(pal),.9)
def cues(name,spec,tail=1.0):
    """spec: {cue:(phrase as transcribed lowercase no punctuation, nth occurrence, offset s)} -> writes q_<name>.json, returns (C,DUR)"""
    import cues as K;K.go(name,spec,tail);q=json.load(open(f'/home/claude/px/q_{name}.json'));return q['c'],q['dur']
def cuts(v,t,c,ks):
    """mosaic transition at each cut time (cue names or floats)"""
    for k in ks:
        d=t-(c[k] if isinstance(k,str) else k)
        if -.10<d<.13:v=mosaic(v,1-abs(d)/(.10 if d<0 else .13))
    return v
def stat(v,t,t0,val,name,col,x=73,y=38):return chip2(v,t,t0,val,name,col,x,y)
def sheet(frame,ts,out,cols=6):
    fs=[frame(float(x)) for x in ts];R=[]
    for j in range(0,len(fs),cols):r=fs[j:j+cols];r+=[r[0]*0]*(cols-len(r));R.append(np.concatenate(r,1))
    cv2.imwrite(out,np.concatenate(R,0)[...,::-1])
def main(name,frame,DUR,argv):
    """film.py still t1 t2 ... | sheet [n] | full"""
    d=f'/home/claude/px/vid/{name}/'
    if argv[1]=='still':sheet(frame,argv[2:],d+'st.png',min(6,len(argv)-2))
    elif argv[1]=='sheet':n=int(argv[2]) if len(argv)>2 else 24;sheet(frame,np.linspace(.1,DUR-.05,n),d+'sheet.png',8)
    else:
        with open('/tmp/render.lock','w') as L:
            fcntl.flock(L,fcntl.LOCK_EX);N=int(DUR*30)
            f=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{VW}x{VH}','-r','30','-i','-','-vf','scale=1080:1920:flags=neighbor','-c:v','libx264','-crf','15','-preset','veryfast','-tune','animation','-pix_fmt','yuv420p',d+'raw.tmp.mp4'],stdin=subprocess.PIPE)
            for i in range(N):f.stdin.write(frame(i/30).tobytes())
            f.stdin.close();print('ffmpeg',f.wait(),N,'frames');os.replace(d+'raw.tmp.mp4',d+'raw.mp4')
