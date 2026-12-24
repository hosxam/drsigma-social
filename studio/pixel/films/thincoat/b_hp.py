import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
import pickle
from scipy.ndimage import gaussian_filter as gf
OUT='/home/claude/px/vid/thincoat/a/'
LI=np.array([-.5,-.62,.60]);LI/=np.linalg.norm(LI);HV=LI+np.array([0,0,1]);HV/=np.linalg.norm(HV)
HPP=hx('1c0424 3c0c50 681a86 9a30b4 c858d4 ec92ea ffd0fa fff4ff');HPL=(14,2,22)
def tube(h,w,pts,rad,pal,line,seed=0,band=None,tex=.05):
    Y,X=np.mgrid[0:h,0:w].astype(float);d,u=polyd(X,Y,pts);R=rad(u) if callable(rad) else rad+0*u
    q=np.clip(d/R,0,1);hh=np.where(d<R,np.sqrt(1-q*q)*R,0);gy,gx=np.gradient(gf(hh,.5));n=np.stack([-gx,-gy,np.ones_like(gx)*.9],-1);n/=np.linalg.norm(n,axis=-1,keepdims=True)
    v=.08+.66*np.clip(n@LI,0,1)+.45*np.clip(n@HV,0,1)**24+tex*noise(h,w,1.1,abs(seed))*.5
    if band is not None:v=band(X,Y,q,u,v)
    o=np.zeros((h,w,4),np.uint8);m=d<R;o[m,:3]=ramp(np.clip(v,0,.99),pal,.55)[m];o[m,3]=255;e=(d>=R)&(d<R+1.35);o[e,:3]=line;o[e,3]=255;return o,q,u,m
def over(a,b):k=b[...,3]>0;a=a.copy();a[k]=b[k];return a
def center(L,A,ph,turns,n=41):
    s=np.linspace(-1,1,n);env=.55+.45*np.cos(s*1.25)**.8;return s*L,A*env*np.sin(turns*math.pi*s+ph),s
def hp(h,w,cx,cy,L,R,A,a,ph,turns=2.,FL=1.2,nf=4,fw=1,win=False):
    ca,sa=math.cos(a),math.sin(a);T=lambda x,y:np.stack([cx+x*ca-y*sa,cy+x*sa+y*ca],-1)
    x,y,s=center(L,A,ph,turns);o=np.zeros((h,w,4),np.uint8);k3=np.zeros((h,w,3),np.uint8);m3=np.zeros((h,w),np.uint8)
    u=np.linspace(0,1,40)
    for j in range(nf):   # sheathed flagella, all at one end
        sp=(j-(nf-1)/2)/max(1,nf-1);fx=x[0]-u*L*FL*(1-.10*abs(sp));fy=y[0]+sp*R*1.1*(1-u)+sp*R*3.4*u+R*.75*u**.7*np.sin(u*8.5-ph*1.0+j*.9);P=[np.round(T(fx,fy)*8).astype(np.int32)]
        cv2.polylines(k3,P,False,HPL,fw+2,0,3);cv2.polylines(m3,P,False,255,fw+2,0,3)
    for j in range(nf):
        sp=(j-(nf-1)/2)/max(1,nf-1);fx=x[0]-u*L*FL*(1-.10*abs(sp));fy=y[0]+sp*R*1.1*(1-u)+sp*R*3.4*u+R*.75*u**.7*np.sin(u*8.5-ph*1.0+j*.9);P=np.round(T(fx,fy)*8).astype(np.int32)
        cv2.polylines(k3,[P],False,(214,120,224),fw,0,3);cv2.polylines(k3,[P[:16]],False,(252,196,250),max(1,fw-1),0,3);e=tuple(int(q/8) for q in P[-1])
        if fw>1:cv2.circle(k3,e,fw+2,HPL,-1);cv2.circle(m3,e,fw+2,255,-1);cv2.circle(k3,e,fw,(252,196,250),-1)
    o[...,:3]=k3;o[...,3]=m3
    pts=[tuple(p) for p in T(x,y)];rad=lambda u:R*(1-.35*np.abs(2*u-1)**5)
    def band(X,Y,q,u,v):
        c=np.cos(turns*math.pi*(2*u-1)+ph);return v+.09*c-.16*(np.abs(c+.55)<.10)*(q<.93)
    b,q,uu,m=tube(h,w,pts,rad,HPP,HPL,7,band)
    if win:
        Y,X=np.mgrid[0:h,0:w].astype(float);ins=m&(q<.74)&(uu>.10)&(uu<.90);v=.30+.10*noise(h,w,2.2,5)+.07*noise(h,w,1,8)+.22*(1-q/.74)*.6;ic=ramp(np.clip(v,0,.99),hx('200a34 38145a 54247e 7a3ca4 a462c8 d49ae8'),.8);b[ins,:3]=ic[ins]
        t2=noise(h,w,.8,12);k=ins&(t2>1.75);b[k,:3]=(236,186,244)
        # folded chromosome
        U=np.linspace(-.42,.30,150);xx=U*L*1.0;yy=np.interp(U,s,y)+R*.34*np.sin(U*46+ph*.2);P=[np.round(T(xx,yy)*8).astype(np.int32)];kk=b[...,:3].copy();cv2.polylines(kk,P,False,(24,6,44),5,0,3);cv2.polylines(kk,P,False,(120,214,232),3,0,3);cv2.polylines(kk,P,False,(214,250,252),1,0,3);b[ins,:3]=kk[ins]
        e=m&(np.abs(q-.76)<.028)&(uu>.09)&(uu<.91);b[e,:3]=(18,3,28);e=m&(np.abs(q-.82)<.025)&(uu>.09)&(uu<.91);b[e,:3]=(248,190,250)
    return over(o,b)
if __name__=='__main__':
    o={};NP=8
    o['s']=[[hp(88,88,44+6*math.cos(a),44+6*math.sin(a),17,5.2,4.6,a,p/NP*2*math.pi) for p in range(NP)] for a in np.arange(16)/16*2*math.pi]
    o['m']=[[hp(176,176,88+14*math.cos(a),88+14*math.sin(a),36,10.5,9.5,a,p/NP*2*math.pi,FL=1.15,fw=2) for p in range(NP)] for a in np.arange(16)/16*2*math.pi]
    o['h']=[hp(300,420,232,150,96,27,24,-.16,p/12*2*math.pi,FL=1.05,nf=5,fw=4) for p in range(12)]
    o['hw']=[hp(300,420,232,150,96,27,24,-.16,p/12*2*math.pi,FL=1.05,nf=5,fw=4,win=True) for p in range(12)]
    # two ordinary germs
    G=hx('0c2a2e 145254 20827e 40b4a4 86e0cc dcfff2');Y_2=hx('4a1c06 803810 bc6018 ec943a ffcc7c fff2cc')
    def rod(a,ph):
        s=np.linspace(-1,1,9);x=s*17;y=2.6*math.sin(ph)*(s*s-.4);ca,sa=math.cos(a),math.sin(a);return tube(80,80,[(40+p*ca-q*sa,40+p*sa+q*ca) for p,q in zip(x,y)],11,G,(2,14,18),3,lambda X,Y,q,u,v:v-.12*(np.abs(u-.5)<.03))[0]
    def coc(a,ph):
        z=np.zeros((80,80,4),np.uint8)
        for i,(dx,dy) in enumerate(((-9,-7),(9,-8),(-8,9),(10,8),(0,0))):
            c,s=math.cos(a),math.sin(a);x=40+dx*c-dy*s+math.sin(ph+i);y=40+dx*s+dy*c;z=over(z,tube(80,80,[(x,y),(x+.01,y)],10,Y_2,(28,8,2),i)[0])
        return z
    o['rod']=[[rod(a,p/6*2*math.pi) for p in range(6)] for a in np.arange(8)/8*2*math.pi];o['coc']=[[coc(a,p/6*2*math.pi) for p in range(6)] for a in np.arange(8)/8*2*math.pi]
    pickle.dump(o,open(OUT+'hp.pkl','wb'))
    f=lambda z:np.where(z[...,3:]>0,z[...,:3],np.array([70,96,20],np.uint8)).astype(np.uint8)
    pad=lambda z,h:np.pad(z,((0,h-z.shape[0]),(0,0),(0,0)))
    A=np.concatenate([f(o['h'][0]),f(o['hw'][3])],1);B=np.concatenate([pad(f(z),176) for z in(o['m'][0][0],o['m'][2][3],o['m'][5][1],o['s'][0][0],o['s'][3][2],o['rod'][0][0],o['coc'][0][0])],1);B=np.pad(B,((0,0),(0,A.shape[1]-B.shape[1]),(0,0)));cv2.imwrite('/home/claude/px/vid/thincoat/t/hp.png',np.concatenate([A,B],0)[...,::-1])
