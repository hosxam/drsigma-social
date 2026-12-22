from hrt import *
import os
os.chdir('/home/claude/px');from art import polyd,bez;os.chdir('/home/claude/px/mesh')
from scipy.ndimage import distance_transform_edt as edt,binary_fill_holes
from kid import CTX,CAP,COL
MED=hx('22040e 3e0818 5c0e22 7a182c 982838 b43e46 cc5a58 e27e72 f4a894 ffd8c6');PEL=hx('5c2c20 844a34 aa6c4c c88f68 deb088 eecbaa f9e2c8 fff4e4');FT=hx('5a3014 7e4a1e a26a2c c08a42 d8aa60 eac684 f6dfae fff2d4')
def kidney2(k=1.,seed=0):
    """anterior view, left kidney cut open; hilum on the left. k = pixel scale (1 -> 260x360)"""
    w,h=int(260*k),int(360*k);L=[m for n,m in load('k1.glb') if 'capsule' in n or 'hilum' in n];cap=L[1] if len(L[1].faces)>len(L[0].faces) else L[0];hil=L[0] if cap is L[1] else L[1]
    c=cap.vertices.mean(0);U,S,Vt=np.linalg.svd(cap.vertices-c,full_matrices=False);lg=Vt[0]*np.sign(Vt[0][1]);hd=hil.vertices.mean(0)-c;hd-=lg*(hd@lg);hd/=np.linalg.norm(hd);R=np.stack([-hd,lg,np.cross(-hd,lg)]);V=(cap.vertices-c)@R.T;cc=(V.max(0)+V.min(0))/2;ext=np.ptp(V[:,1])*1.08
    I,t,N,P=cast(trimesh.Trimesh(V,cap.faces,process=False),np.eye(3),np.array([cc[0],cc[1],0]),ext,w,h);sil=binary_fill_holes(t>=0);X,Y=np.meshgrid((np.arange(w)+.5)/k,(np.arange(h)+.5)/k);dc=edt(sil)/k
    sx,sy=2.6,3.2;lip=np.roll(sil,(-int(round(sy*k)),-int(round(sx*k))),(0,1));face=sil&lip&(dc>2.2);D=edt(face)/k
    P3=np.stack([X,Y,X*0],-1);n1=vn(P3,.055,3);n2=vn(P3,.22,5);n3=vn(P3,.5,6);bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w];im=np.zeros((h,w,3))
    def put(m,p,v,dz=.75):im[m]=p[np.clip(np.floor(np.clip(v,0,.999)*len(p)+bb*dz),0,len(p)-1).astype(int)][m]
    Lk=np.array([-.48,.60,.64]);Lk/=np.linalg.norm(Lk);df=np.clip(N@Lk,0,1);put(sil,CAP,.10+.45*df+.05*n1)
    lig=.10*(130-X)/130+.13*(180-Y)/180
    put(face,CTX,.50+lig+.06*n1+.07*n2+.10*np.clip(1-D/7,0,1))
    cx,cy,rx,ry=121,203,30,84
    An=np.radians([112,80,50,22,-6,-33,-60,-88]);TH=27;best=np.full((h,w),9.);who=np.full((h,w),-1);info=[]
    for i,a in enumerate(An):
        ap=np.array([cx+rx*1.0*np.cos(a),cy-ry*.80*np.sin(a)]);d=np.array([np.cos(a)*1.0,-np.sin(a)*1.12]);d/=np.linalg.norm(d)
        al=(X-ap[0])*d[0]+(Y-ap[1])*d[1];la=-(X-ap[0])*d[1]+(Y-ap[1])*d[0];ln=[50,74,60,50,48,52,62,52][i];hw=5.5+np.clip(al,0,99)*[.31,.33,.35,.36,.36,.35,.33,.31][i];q=np.abs(la)/hw+np.clip(-al/5,0,9)**2;top=(D>TH-2+9*(np.abs(la)/hw)**3+1.0*n2)&(al<ln+10-9*(np.abs(la)/hw)**2.5);m=(q<best)&top&(al>-5)&(q<1);best[m]=q[m];who[m]=i;info.append((ap,d,al,la,hw,ln))
    # cortex detail: medullary rays, interlobular vessels, glomeruli
    ga=np.arctan2(Y-cy,(X-cx)*1.0);ry_=np.sin(ga*120+n1*2);c_=face&(who<0)&(D<TH+2);im[c_&(ry_>.72)&(D>6)]=im[c_&(ry_>.72)&(D>6)]*.84
    il=np.sin(ga*46+n1*1.2);m=c_&(il>.965)&(D>5);im[m]=(176,28,34);m=c_&(il<-.972)&(D>7);im[m]=(84,70,150)
    gl=c_&(n3>.50)&(D>4);im[gl]=im[gl]*.45+np.array([150,16,26])*.55
    for i,(ap,d,al,la,hw,ln) in enumerate(info):
        m=who==i;u=la/hw;f=al/ln;st=.5*np.sin(u*17+n1*.8)+.35*np.sin(u*41+n2*1.5);v=.36+lig+.15*st+.16*(1-np.clip(f,0,1))+.03*n3-.10*(best>.80);put(m,MED,v)
        e=m&(edt(m)/k<=1.15);im[e]=(48,6,20)
        ar=m&(D<TH+3.2);im[ar]=im[ar]*.55+np.array([70,4,22])*.45
    # arcuate vessels along pyramid bases
    ed=(who>=0)&(np.abs(D-(TH-1.2-3*np.cos(np.clip(best,0,1)*1.4)))<1.0);im[ed&(np.sin(ga*30)>-.2)]=(206,40,42);im[ed&(np.sin(ga*30)<-.5)]=(92,92,184)
    e=face&(D<=1.6)&~((X<108)&(np.abs(Y-208)<44));im[e]=(244,184,152);e=sil&~face&(dc>1.2);im[e]=im[e]*.8
    # renal sinus with lobulated fat
    e2=((X-(cx-9))/(rx+7))**2+((Y-cy)/(ry*.93))**2;sinus=((e2<1)&face&(who<0))|((X<104)&(np.abs(Y-205)<30-.12*np.abs(X-90))&face);fl=np.sin(X*.55+n1*3)*np.sin(Y*.5+n2*2);put(sinus,FT,.40+lig+.20*fl+.10*n2,.6);b=sinus&(np.abs(fl)<.10);im[b]=im[b]*.72
    def tube(pts,r0,r1,p,ol=(38,8,18),clip=None,g=.35):
        d,tt=polyd(X,Y,pts);r=r0+(r1-r0)*tt;m=d<r+1.3/k*.9;m0=d<r
        if clip is not None:m&=clip;m0&=clip
        gy,gx=np.gradient(d);sd=(gx*(-.6)+gy*(-.75))*k;q=np.clip(d/np.maximum(r,.1),0,1);v=.60+.34*np.where(q>.12,-sd*0+((-gx*k)*-.0),0)
        hd_=np.clip(1-q*q,0,1)**.5;nx_,ny_=gx*k*q,gy*k*q;v=.18+.62*np.clip(-nx_*.48-ny_*.60+hd_*.64,0,1)+g*np.clip(-nx_*.30-ny_*.36+hd_*.88,0,1)**26
        im[m]=ol;put(m0,p,v,.6);return m0
    A_=hx('3a0408 640a10 921418 c02226 de4238 f26e54 ffa284 ffe0cc');V_=hx('0c1030 1a2456 2c3e82 4660aa 6886cc 92b0e2 c4d8f4 f4faff')
    for q in([(-4,186),(40,188),(70,184)],):tube(bez(q,10),7.5,6.5,A_)
    seg=[bez([(66,184),(88,170),(100,140),(118,118)],12),bez([(66,184),(96,186),(118,186),(150,176)],12),bez([(66,186),(84,206),(104,240),(120,286)],12)]
    for q in seg:tube(q,4.6,2.0,A_)
    for (a0,a1) in((118,118),(150,176),(120,286)):pass
    gaps=[(142,96),(160,136),(168,180),(168,222),(160,262),(140,300)]
    for (gx_,gy_) in gaps:
        s_=(114+.12*(gx_-114),cy+(gy_-cy)*.62);tube(bez([s_,(gx_-8,gy_),(gx_+10,cy+(gy_-cy)*1.07)],8),1.7,1.0,A_)
    # collecting system
    PV=(86,212);maj=[(108,150),(112,205),(108,258)];gr=[0,0,0,1,1,1,2,2]
    for i,(ap,d,*_) in enumerate(info):
        ct=ap-d*3;tube(np.array([ct,ct-d*8,maj[gr[i]]]),6.2,4.6,PEL,clip=None)
    for q in maj:tube(bez([q,((q[0]+PV[0])/2+4,(q[1]*.6+PV[1]*.4)),PV],10),6.4,9.5,PEL)
    tube(bez([(98,210),(82,212),(62,216),(48,240)],14),14,7,PEL);UR=bez([(56,226),(42,246),(38,290),(44,365)],20);tube(UR,7,5.2,PEL)
    for i,(ap,d,al,la,hw,ln) in enumerate(info):   # papilla tip seated in its calyx
        r=np.hypot((X-ap[0]-d[0]*1.5),(Y-ap[1]-d[1]*1.5));m=r<5.2;put(m,MED,.62+lig+.12*np.sin(la*2)-.03*r);im[(r>=5.2)&(r<6.2)&(al<2)]=(250,226,204)
    for q in([(-4,206),(34,208),(62,200),(84,186)],):tube(bez(q,12),8.0,4.2,V_)
    tube(bez([(66,200),(82,222),(94,244),(104,272)],10),3.8,1.8,V_);tube(bez([(82,187),(96,168),(108,136)],10),3.4,1.6,V_)
    # rim, capsule highlight, outline
    for dy,dx in((0,1),(1,0),(0,-1),(-1,0)):im[sil&~np.roll(sil,(dy,dx),(0,1))]=(16,3,10)
    sp=vn(P3,.09,8);m=face&(sp>.55)&(who>=0)&(n3>.1);im[m]=np.minimum(255,im[m]*1.35+18)
    M=(im.sum(-1)>0);pyr=[tuple(a[0]+a[1]*30) for a in info]
    return np.clip(im,0,255).astype(np.uint8),M,dict(tips=[tuple(a[0]) for a in info],pyr=pyr,maj=[maj[g] for g in gr],pv=PV,ur=UR)
if __name__=='__main__':
    a,M,_=kidney2(1.);a[~M]=(13,17,25);b,M,_=kidney2(.42);b[~M]=(13,17,25);b=np.pad(b,((0,360-b.shape[0]),(0,10),(0,0)));cv2.imwrite('p.png',cv2.resize(np.concatenate([a,b],1)[...,::-1],None,fx=3,fy=3,interpolation=0))
