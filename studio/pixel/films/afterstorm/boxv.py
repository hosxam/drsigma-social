"""the box: skull, brain, blood, water, and the thing that grows"""
import sys;sys.path[:0]=['/home/claude/px/vid/afterstorm','/home/claude/px']
from kit import *
A_='/home/claude/px/vid/afterstorm/a/'
SD=pickle.load(open(A_+'sec.pkl','rb'));BB=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W]
Yg,Xg=np.mgrid[0:H,0:W].astype(np.float32)
S01=lambda x:(lambda k:k*k*(3-2*k))(np.clip(x,0,1))
LC=np.array([34.,848.]);CYb=835.
HON=hx('2c0a12 4c121a 721e24 9a302c c04838 dc6648 f0885e faaa7c fecca2');LUMPP=hx('1c1826 322c40 4c465c 6a647a 8a869a aaa8b6 cac8d0 eceaf0')
VES=[ # arteries on the brain surface: points mm (viewer right side; mirrored), width mm, order
 ([(9,776),(9,786),(14,794),(13,804)],2.6,0),([(13,804),(21,802),(28,809),(38,811),(46,818),(56,818),(63,823)],2.1,.25),([(2.2,857),(3.4,866),(2.0,875),(3.4,887)],1.9,.25),
 ([(63,823),(68.5,832),(68,843),(66,853),(60,866),(53,876)],1.5,.6),([(63,823),(68.5,814),(68.5,804),(64,794),(57,787)],1.4,.6),([(3.4,887),(10,898.5),(22,898),(33,893),(42,887)],1.3,.7),
 ([(68,843),(60,844),(56,839),(48,840)],.9,.8),([(60,866),(55,860),(50,861),(46,856)],.9,.85),([(53,876),(47,874),(44,867)],.8,.9),([(22,898),(20,889),(23,882),(20,873)],.9,.85),([(66.5,800),(58,803),(52,799),(45,803)],.9,.8),([(38,811),(36,819),(39,826),(36,833)],.9,.5),([(33,893),(33,885),(36,878)],.8,.9),([(3.4,866),(10,868),(13,874)],.8,.6)]
def mm2(P,n=30):
    from scipy.interpolate import CubicSpline
    P=np.array(P,float);u=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];return CubicSpline(u,P)(np.linspace(0,u[-1],n))
VS=[]
for P,w,o in VES:
    q=np.array(mm2(P),float)
    for s in(1,-1):VS.append((q*np.array([s,1.]),w,o))
def hijabband(d):
    """scarf round the head, painted outside the scalp"""
    from scipy.ndimage import distance_transform_edt as E
    mm=1000/d['s'];X,Y=d['X'],d['Y'];hd=(d['r']<d['ro']+7.5)|(d['lab']==1);ds=E(~hd)*mm;th=np.arctan2(Y-CYb,X);fl=noise(H,W,10,3)
    wd=14+1.6*np.sin(th*4+1)+.8*np.sin(th*9);wide=np.where(Y<800,wd+(800-Y)*.16,wd);k=(~hd)&(ds<wide)&(Y>600);v=.54+.13*np.sin(ds*.42+1.6*np.sin(th*3)+fl*.5+Y*.012)-.0030*X+.0014*(Y-820)-.16*(ds<2.2)+.04*noise(H,W,1.,5)-.012*np.clip(ds-9,0,9);im=ramp(np.clip(v,0,.99),HON,.85);return k,im
class Box:
    def __init__(s,n,scarf=True,bg='0a0818 120e26 1c1636 2a204a 3a2c60'):
        d=SD[n];s.d=d;s.s=d['s'];s.c=d['c'];s.X,s.Y=d['X'],d['Y'];s.bg=bgd(bg,4,(150,190,110));b=d['base'].copy();z=~b.any(-1)
        if scarf:
            k,im=hijabband(d);tis=(d['r']<d['ro']+7.5);low=(~tis)&(d['Y']<812);b[k]=im[k];z&=~k
            e=(cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0)&~k&z;b[e]=(20,8,14)
        s.z=z;s.base=b
        s.bg[~z]=b[~z];s.ins=d['ins'];s.g=d['g'];s.low=np.clip((800-s.Y)/10,0,1)*(np.abs(s.X)<32);s.C={};s.N=noise(H,W,1.2,8);s.N3=noise(H,W,4,9);s.rk=np.clip((d['ri']-d['r'])/(d['ro']-d['ri']+1e-6),-2,0)
    def px(s,x,y):return ((np.asarray(x)/1000-s.c[0])*s.s+150,260-(np.asarray(y)/1000-s.c[1])*s.s)
    def fwd(s,P,R,sw):
        P=np.asarray(P,float);q=P.copy();k=1+.030*sw;q=np.array([0,CYb])+(q-[0,CYb])*k;d=np.hypot(*(q-LC).T);rr=np.hypot(q[:,0],q[:,1]-CYb);ri=np.interp(np.degrees(np.arctan2(q[:,1]-CYb,q[:,0]))%360*2,np.arange(720),SD['rin']);f=S01((ri-rr)/26.)
        dd=np.sqrt(d*d+(R*1.02)**2)-d;return q+(q-LC)/np.maximum(d,1e-3)[:,None]*(dd*f)[:,None]
    def tis(s,R,sw,w):
        key=(round(R*5),round(sw*40),round(w*40))
        if key in s.C:return s.C[key]
        R,sw,w=key[0]/5,key[1]/40,key[2]/40;X,Y=s.X,s.Y;dx,dy=X-LC[0],Y-LC[1];d=np.hypot(dx,dy)+1e-3;rho=s.d['ri']-s.d['r'];f=S01(rho/26.);sd=np.sqrt(np.maximum(d*d-R*R,0));de=(d-sd)*f;sx,sy=X-dx/d*de,Y-dy/d*de;k=1+.030*sw;sx,sy=sx/k,CYb+(sy-CYb)/k
        mx=((sx/1000-s.c[0])*s.s+150-.5).astype(np.float32);my=(260-(sy/1000-s.c[1])*s.s-.5).astype(np.float32);b=cv2.remap(s.d['full'],mx,my,0,borderMode=cv2.BORDER_REPLICATE);g=cv2.remap(s.g,mx,my,1,borderMode=cv2.BORDER_REPLICATE)
        lim=np.where(s.low>.3,1.5*(1-w),5.5*(1-w)**1.9+1.5*(w<.04));wa=(g>.12+lim)&s.ins;im=s.bg.copy();im[s.ins]=b[s.ins];im[wa]=s.d['wat'][wa];e=(cv2.dilate(wa.astype(np.uint8),np.ones((3,3)))>0)&~wa&s.ins&(g>.02);im[e]=(im[e]*.45).astype(np.uint8)
        gap=s.ins&(rho<.7*(1-w)) ;im[gap]=(70,18,34)
        if len(s.C)>40:s.C.pop(next(iter(s.C)))
        s.C[key]=(im,wa);return s.C[key]
    def lump(s,im,t,R):
        if R<.6:return
        dx,dy=s.X-LC[0],s.Y-LC[1];th=np.arctan2(dy,dx);r=np.hypot(dx,dy);e=R*(1+.055*np.sin(th*3+.6)+.045*np.sin(th*5+2)+.03*np.sin(th*8)+.012*math.sin(t*5.6));u=r/e;m=(u<1)&s.ins;px_=1000/s.s
        nz=np.sqrt(np.clip(1-u*u,0,1));lob=.10*np.sin(th*5+r*.35)*np.clip(u*1.4,0,1);v=.30+.36*nz+.26*(-dx*.55+dy*.75)/np.maximum(e,.1)+lob+.07*s.N+.05*s.N3;v-=.30*np.clip((u-.86)/.14,0,1);z=ramp(np.clip(v,0,.99),LUMPP,.8);im[m]=z[m];o=(np.abs(r-e)<px_*1.1)&s.ins;im[o]=(18,10,22)
        h=(np.hypot(dx+R*.36,dy-R*.42)<R*.13)&m;im[h]=(252,250,255)
    def vessels(s,im,t,R,sw,dil=0.,lit=0.,rate=1.):
        pu=max(0,1-((t*1.25)%1)*3)*.12;mm=s.s/1000
        L=[(np.stack(s.px(*s.fwd(P,R,sw).T),1),w,o) for P,w,o in VS]
        W_=lambda w:w*mm*(.72+.95*dil+pu)
        for P,w,o in L:cv2.polylines(im,[np.round(P).astype(np.int32)],False,(52,4,14),max(2,int(round(W_(w)))+2))
        for P,w,o in L:
            n=max(1,int(round(W_(w))));cv2.polylines(im,[np.round(P).astype(np.int32)],False,(206,26,40) if lit<.5 or int(t*8)%2 else (255,70,70),n)
            if n>2:cv2.polylines(im,[np.round(P-[n*.22,n*.22]).astype(np.int32)],False,(255,112,96),max(1,n//3))
        for i,(P,w,o) in enumerate(L):
            for j in range(3):
                q=(t*.8*rate+j/3+i*.37)%1;x,y=P[int(q*(len(P)-1))];r=max(1,int(W_(w)*.36));cv2.circle(im,(int(x),int(y)),r,(255,206,190),-1)
        # the big vein along the roof of the box
        x,y=s.px(0,CYb+SD['rin'][180]-2.6);w=int((4.2+3.2*dil)*mm);T=np.array([(x-w,y-w*.45),(x+w,y-w*.45),(x,y+w)],np.int32);cv2.fillPoly(im,[T],(60,64,150));cv2.polylines(im,[T],True,(16,12,44),1);cv2.line(im,(int(x-w*.6),int(y-w*.2)),(int(x+w*.2),int(y-w*.2)),(140,150,230),1)
    def draw(s,t,R=0.,sw=0.,w=1.,dil=0.,glow=0.,lit=0,gcol=(255,60,56),ves=True,rate=1.):
        im,wa=s.tis(R,sw,w);im=im.copy()
        if lit==3:
            k=wa&(np.sin(s.Y*.35+s.X*.12-t*9)>.25);im[k]=np.minimum(255,im[k].astype(int)+70).astype(np.uint8)
        elif wa.any():k=wa&(np.sin(s.Y*.28+s.X*.10-t*4+s.N3)>.80);im[k]=np.minimum(255,im[k].astype(int)+46).astype(np.uint8)
        if ves:s.vessels(im,t,R,sw,dil,1 if lit==2 else 0,rate)
        s.lump(im,t,R)
        if lit==1:
            k=s.ins&~wa&(BB<.30+.25*math.sin(t*10));im[k]=np.minimum(255,im[k]*.6+np.array([110,84,84])).astype(np.uint8)
        if glow>0:
            r=s.d['r'];bo=(r>=s.d['ri'])&(r<s.d['ro']);k=bo&(BB<glow*.85);im[k]=np.clip(im[k]*.40+np.array(gcol)*.70,0,255).astype(np.uint8)
            h=(~s.ins)&~bo&(r<s.d['ro']+30*glow)&(BB<glow*.7*(1-(r-s.d['ro'])/(30*glow+1e-3)));im[h]=np.clip(im[h]*.6+np.array(gcol)*.42,0,255).astype(np.uint8)
            q=s.ins&(s.d['ri']-r<14*glow)&(BB<glow*.5);im[q]=np.clip(im[q]*.6+np.array(gcol)*.38,0,255).astype(np.uint8)
        return im
if __name__=='__main__':
    B=Box('big');N=Box('near');o=[B.draw(1),B.draw(1,10,.3,.55),B.draw(1,16,.7,.0),B.draw(1,18,1,0,1,.9),N.draw(1,9,.3,.5)]
    cv2.imwrite('/home/claude/px/vid/afterstorm/t/x.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=1.3,fy=1.3,interpolation=0))
