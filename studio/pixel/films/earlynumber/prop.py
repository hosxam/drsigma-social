"""the blood tube, the ECG paper, the race panel, dials, small tiles"""
import sys;sys.path.insert(0,'/home/claude/px')
import sys;sys.path.insert(0,'/home/claude/px/vid/earlynumber')
from kit import *
import kit
from relief import shade,paint
_b=kit._b
def spr_(r,pal,line):
    n=int(r*2+5)|1;q=np.zeros((n,n,3),np.uint8);q[:]=(1,2,3);M.blob(q,n//2,n//2,r,r,hx(pal),line);return np.dstack([q,((q!=(1,2,3)).any(-1)*255).astype(np.uint8)])
GOLDP='5a2c04 a8660e e89e1e ffcc48 ffec9a fffbe0'
BEAD=[spr_(r,GOLDP,(50,20,2)) for r in(3.2,4.2,5.2,7.)];DRUG=[spr_(r,'06343a 0b6a68 14a890 46e8b8 b4ffe0 ffffff',(4,24,30)) for r in(3.0,4.0,5.2)]
# ------------------------------------------------ tube 90 x 300: cap, serum, gel, packed red cells
TW,TH_=90,300
def _tube():
    y,x=np.mgrid[0:TH_,0:TW].astype(float);cx_=TW/2-.5;z=np.full(y.shape,-60.);m=np.full(y.shape,-1);R=30.
    end=TH_-14.;yy=np.maximum(0,y-(end-R));body=(y>=52)&(y<=end)&(np.hypot(x-cx_,yy)<R);rr=np.sqrt(np.clip(R*R-(x-cx_)**2-yy**2,0,None));z[body]=rr[body]
    m[body]=np.where(y<96,0,np.where(y<196,1,np.where(y<212,2,3)))[body];cap=(y>=6)&(y<62)&(np.abs(x-cx_)<34);z2=np.sqrt(np.clip(34**2-(x-cx_)**2,0,None))+4+1.6*np.sin(x*1.5)*(y>16);z[cap]=z2[cap];m[cap]=4;top=(y>=6)&(y<12)&cap;z[top]-=(12-y[top])*2.5
    P=[hx('28404a 3a5a66 527a88 6e9aa8 8eb8c4 b0d2da cee6ea e6f4f6 ffffff'),hx('5a3a08 865a10 b2801e d6a434 eec254 f8d87c fce8a8 fff4d0 ffffff'),hx('6a6250 8c846e aca48c c8c2aa ded9c4 eeead8 f8f5ea ffffff ffffff'),hx('1c040a 360810 560e18 781620 9a222a b8383a d25a54 ec9484 ffd4c4'),hx('1e0a3a 321458 4a227a 64349c 7e4cba 9a6cd2 b890e4 d6bcf4 f4e8ff')]
    v=shade(z,np.full(z.shape,.7),.03*noise(TH_,TW,2,3));im=paint(v,m,P)
    for x0,w,c in((cx_-17,4,(255,255,255)),(cx_-11,1,(240,250,255)),(cx_+22,2,(210,232,240))):
        k=body&(np.abs(x-x0)<w/2+.3)&(y>66)&(y<end-26);im[k]=np.clip(im[k]*.45+np.array(c)*.55,0,255).astype(np.uint8)
    lab=(y>222)&(y<262)&(np.abs(x-cx_)<26)&body;im[lab]=np.clip(np.array([244,240,226])*(.72+.28*np.clip(1-((x-cx_+6)/30)**2,0,1))[...,None],0,255).astype(np.uint8)[lab]
    for i,w in enumerate((2,1,3,1,2,1,1,3,2,1,2)):xx=int(cx_-18+i*3.6);im[232:252,xx:xx+w]=(30,28,40)
    k=m>=0;o=cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0;im[o&~k]=(14,8,18);return im,o
TUBE,TUBEM=_tube()
def tube(n,t,seed=5):
    """n gold beads floating in the yellow serum"""
    im=TUBE.copy();r=np.random.default_rng(seed);P=[]
    for i in range(n):
        x=20+50*r.random()+2.2*math.sin(t*1.7+i*2.1);y=104+82*r.random()+2.6*math.sin(t*1.3+i*1.3);M.spr(im,BEAD[2 if n<8 else 1],x,y);P.append((x,y))
    return im,TUBEM,P
def stick(v,im,m,x,y,sc=1.,rot=0.,shadow=True):
    h,w=m.shape;A=cv2.getRotationMatrix2D((w/2,h/2),rot,sc);A[0,2]+=x-w/2;A[1,2]+=y-h/2;s=(v.shape[1],v.shape[0]);a=cv2.warpAffine(im,A,s,flags=0);k=cv2.warpAffine(m.astype(np.uint8),A,s,flags=0)>0
    if shadow:q=np.roll(np.roll(k,7,0),6,1)&~k;v[q]=(v[q]*.55).astype(np.uint8)
    o=cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0;v[o]=(14,8,18);v[k]=a[k]
def tick(v,x,y,r=13,ok=True,s=1.):
    r=int(r*s)
    if r<2:return
    c=(38,186,120) if ok else (232,52,66);cv2.circle(v,(x+2,y+3),r+2,(10,8,14),-1);cv2.circle(v,(x,y),r+2,(255,255,255),-1);cv2.circle(v,(x,y),r,c,-1);q=r/13.
    if ok:cv2.polylines(v,[np.array([(x-6*q,y),(x-1.5*q,y+5*q),(x+6.5*q,y-5*q)]).round().astype(np.int32)],False,(255,255,255),max(2,int(3*q)))
    else:cv2.line(v,(x,int(y-6*q)),(x,int(y+1*q)),(255,255,255),max(2,int(4*q)));cv2.circle(v,(x,int(y+6*q)),max(1,int(2*q)),(255,255,255),-1)
# ------------------------------------------------ the tracing
def wv(q,k):
    """one beat; k 0 normal .. 1 ST lifted. returns mV-ish height"""
    g=lambda c,s,a:a*np.exp(-((q-c)/s)**2);v=g(.14,.032,.13)-g(.275,.011,.10)+g(.305,.014,1.0)-g(.342,.013,.26*(1-k));n=g(.60,.055,.26)
    s=np.clip((q-.306)/.020,0,1);e=1-SSm(q,.56,.72);st=(.46+.17*np.sin(np.clip((q-.33)/.26,0,1)*np.pi*.80))*s*e*(q>.31)
    return v*(np.where(q>.33,1-k,1)) + n*(1-k)+st*k
SSm=lambda q,a,b:(lambda k:k*k*(3-2*k))(np.clip((q-a)/(b-a),0,1))
def paper(w,h,rows,k,off=0.,per=92.,amp=44.,glow=0.,upto=None,names=None,lw=2):
    """rows = list of baselines. off scrolls (px). glow lights the ST part red"""
    x=np.arange(w);y=np.arange(h);v=np.zeros((h,w,3),np.uint8);v[:]=np.where((np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]>.5)[...,None],(244,250,238),(236,244,228));o=int(off)
    a=((x+o)%8==0);b=((x+o)%40==0);v[:,a]=(186,220,206);v[y%8==0]=(186,220,206);v[:,b]=(112,176,160);v[y%40==0]=(112,176,160)
    for i,yb in enumerate(rows):
        q=((x+off)/per)%1;f=wv(q,k)*amp*(1.,.82,1.12)[i%3];p=np.stack([x,yb-f],1).round().astype(np.int32);n=w if upto is None else int(cl(upto,2,w));st=(q>.338)&(q<.61)&(x<n)
        if glow>0:
            for g,cc in((lw+9,(255,206,190)),(lw+5,(255,150,136))):
                j=np.flatnonzero(st)
                for s in np.split(j,np.flatnonzero(np.diff(j)>1)+1):
                    if len(s)>2:cv2.polylines(v,[p[s]],False,cc if glow>.5 else tuple(int(z*.5+120) for z in cc),g)
        cv2.polylines(v,[p[:n]],False,(24,30,56),lw)
        if k>.15:
            j=np.flatnonzero(st)
            for s in np.split(j,np.flatnonzero(np.diff(j)>1)+1):
                if len(s)>2:cv2.polylines(v,[p[s]],False,(226,30,48),lw+1)
        if n<w:cv2.circle(v,(int(p[n-1][0]),int(p[n-1][1])),lw+2,(226,30,48),-1)
        if names:txt(v,(6,int(yb-amp*1.12)),names[i],VT(32),(30,96,92))
    return v
def strip(v,im,x,y,rot=0.,sc=1.):
    """paper with a torn right edge laid on the picture; x,y centre"""
    h,w=im.shape[:2];m=np.ones((h,w),bool);e=(w-4+3*np.sin(np.arange(h)*1.1)+2*np.sin(np.arange(h)*.43)).astype(int);m&=np.arange(w)[None]<e[:,None];im=im.copy();im[-3:]=(im[-3:]*.8).astype(np.uint8);im[:2]=(255,255,250);stick(v,im,m,x,y,sc,rot)
# ------------------------------------------------ dials and the race
def dial(v,x,y,r,ang,wedge=None,wc=(255,196,90),hour=None,face=(246,250,244)):
    """ang = minute hand in turns; wedge=(a0,a1) turns"""
    x,y,r=int(x),int(y),int(r)
    for q,cc in((r+max(3,r//9)+2,(8,20,24)),(r+max(3,r//9),(54,120,112)),(r+max(2,r//18),(150,214,196)),(r+1,(16,50,52)),(r,face)):cv2.circle(v,(x,y),q,cc,-1)
    if wedge:cv2.ellipse(v,(x,y),(r-2,r-2),-90,360*wedge[0],360*wedge[1],wc,-1)
    n=60 if r>40 else 12
    for i in range(n):
        g=i*2*math.pi/n;big=i%(n//12)==0;l=r*.16 if big else r*.07;cv2.line(v,(int(round(x+math.sin(g)*(r-2))),int(round(y-math.cos(g)*(r-2)))),(int(round(x+math.sin(g)*(r-2-l))),int(round(y-math.cos(g)*(r-2-l)))),(24,44,56),max(1,r//26) if big else 1)
    for a,l,w_,cc in(((hour if hour is not None else ang/12+.3),.52,max(2,r//13),(24,44,56)),(ang,.80,max(1,r//20),(226,50,60))):cv2.line(v,(x,y),(int(round(x+math.sin(a*2*math.pi)*r*l)),int(round(y-math.cos(a*2*math.pi)*r*l))),cc,w_)
    cv2.circle(v,(x,y),max(2,r//14),(24,44,56),-1)
def race(v,t,e,tr,ang,u=1.,moon=False):
    """e,tr 0..1 : ECG and TROPONIN bars"""
    if u<=0:return
    y=int(lp(-76,26,u));h=62;x0,w=14,242;a=max(0,y);b=y+h
    if b<4:return
    v[max(0,y+3):b+3,x0+3:x0+w+3]=(6,6,10);v[max(0,y-2):b+2,x0-2:x0+w+2]=(16,18,26);v[a:b,x0:x0+w]=(10,34,38);v[a:max(0,y+2),x0:x0+w]=(92,210,180)
    if y<20:return
    dial(v,x0+30,y+31,21,ang,face=(246,250,244) if not moon else (120,136,190))
    for j,(s,k,cc) in enumerate((('ECG',e,(255,84,92)),('TROPONIN',tr,(255,200,70)))):
        yy=y+5+j*28;txt(v,(x0+63,yy-3),s,VT(32),cc if (k>.02 or j) else (120,160,160));X0=x0+(63+44 if j==0 else 63+102);X1=x0+w-8;v[yy+4:yy+22,X0:X1]=(4,16,20);n=int((X1-X0-4)*cl(k))
        if n>0:
            v[yy+6:yy+20,X0+2:X0+2+n]=cc;v[yy+6:yy+9,X0+2:X0+2+n]=tuple(min(255,q+70) for q in cc);v[yy+17:yy+20,X0+2:X0+2+n]=tuple(int(q*.62) for q in cc);v[yy+4:yy+22,X0+2+n:X0+4+n]=(255,255,240)
def tile(v,x,y,w,h,u=1.):
    hh=max(3,int(h*u));y0=y+(h-hh)//2;v[y0+4:y0+hh+4,x+4:x+w+4]=(8,10,14);v[y0-2:y0+hh+2,x-2:x+w+2]=(18,16,24);v[y0:y0+hh,x:x+w]=CREAM[y0:y0+hh,x:x+w]
if __name__=='__main__':
    v=np.zeros((VH,VW*3,3),np.uint8);v[:]=(60,110,100);a,m,_=tube(2,0.);stick(v,a,m,70,200,1.);a,m,_=tube(30,0.);stick(v,a,m,150,200,.6,12)
    strip(v,paper(240,90,[62],0.),350,60);strip(v,paper(240,90,[66],1.,glow=1.),350,170,-3);q=paper(270,240,[84,160,236],1.,0,glow=1.,names=['V2','V3','V4']);v[230:470,240:510]=q;dial(v,640,150,80,.66,(0,.66));w=v[:,540:].copy();race(w,0,.9,.1,.3);v[:,540:]=w
    cv2.imwrite('/home/claude/px/vid/earlynumber/tmp/prop.png',cv2.resize(v,None,fx=2,fy=2,interpolation=0)[...,::-1])
