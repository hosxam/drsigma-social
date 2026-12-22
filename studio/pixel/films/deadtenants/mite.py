"""Sarcoptes scabiei, adult female, ray traced. x=front, y=up (back), z=side. eight stubby legs: 1+2 forward with stalked pads, 3+4 behind with long bristles"""
import sys;sys.path.insert(0,'/home/claude/px/mesh')
import organ as O
from organ import *
HERE='/home/claude/px/vid/deadtenants/';S_=.1
PEARL=hx('2a1a24 4c3034 745044 9c7658 c09a70 d8bb8c e8d4aa f3e6c8 fbf4e2 ffffff ffffff')
LEGP=hx('1e0a08 3c160e 5e2614 823c1e a4562c c07440 d6965c e8b880 f4d6a8 fdf0d4 ffffff')
HAIRP=hx('4a2c20 6e4830 947050 b89470 d6b894 ecd8ba f8ecd8 ffffff ffffff ffffff ffffff')
def tube(P,R,n=14):
    P=np.asarray(P,float);R=np.asarray(R,float);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9;V=[];F=[];th=np.linspace(0,2*np.pi,n,endpoint=False);a0=np.array([.13,.97,.2])
    for p,r,t in zip(P,R,T):
        a=np.cross(t,a0);a/=np.linalg.norm(a)+1e-9;b=np.cross(t,a);V.append(p+r*(np.cos(th)[:,None]*a+np.sin(th)[:,None]*b))
    k=len(P);V=np.concatenate(V+[P[:1],P[-1:]])
    for j in range(k-1):
        for i in range(n):q,s=j*n+i,j*n+(i+1)%n;F+=[[q,s,q+n],[s,s+n,q+n]]
    for i in range(n):F+=[[k*n,(i+1)%n,i],[k*n+1,(k-1)*n+i,(k-1)*n+(i+1)%n]]
    m=trimesh.Trimesh(V,np.array(F),process=False);m.fix_normals();return m
def body():
    m=trimesh.creation.icosphere(subdivisions=6);v=m.vertices.copy();x,y,z=v.T
    # tortoise outline: broad, domed back, flat belly, waist groove between leg pairs 2 and 3
    w=.80*(1+.07*np.exp(-((x+.25)/.45)**2)-.05*np.exp(-((x-.18)/.10)**2));up=np.where(y>0,.60,.34)
    X=x*.94;Z=z*w*1.03;Yy=y*up
    # fine transverse striations over the back, broken by the scale patch
    ph=(X*46+3.2*np.sin(Z*2.6)*Z+1.3*np.sin(Z*7));st=.0085*np.sin(ph)*np.clip(1-np.abs(X)**6,0,1);pa=np.exp(-((X+.05)/.26)**2-(Z/.30)**2)*(y>0);st*=1-.8*pa
    gr=.03*np.exp(-((X-.20-.04*np.cos(Z*3))/.035)**2)*(y>-.2);r=1+st-gr;bk=np.clip((X+.75)/-.25,0,1)*np.exp(-(Z/.07)**2)*.03
    m.vertices=np.stack([X*(1+st*.3)-bk,Yy*r-(y<0)*.0,Z*r],1);return m
def surf(x,z):   # height of the back
    w=.80*(1+.07*np.exp(-((x+.25)/.45)**2));q=max(0,1-x*x-(z/w)**2);return .60*q**.5
def cone(p,d,l,r):p=np.array(p,float);d=np.array(d,float);d/=np.linalg.norm(d);u=np.linspace(0,1,7)[:,None];return tube(p+d*l*u,r*(1-.92*u[:,0]),8)
def spines(patch=True):
    M=[];r=np.random.default_rng(4)
    for x,z in [(.42,.30),(.42,-.30),(.50,.16),(.50,-.16),(.36,.0+.42),(.36,-.42)]:M.append(cone((x,surf(x,z)-.01,z),(-.9,.55,0),.10,.026))
    for i in range(3):
        for s in(-1,1):
            for z in(.13,.30):x=-.34-.17*i;M.append(cone((x,surf(x,s*z)-.01,s*z*(1-.12*i)),(-1,.42,s*.1),.145,.027))
    for i in range(5 if patch else 0):       # scale patch
        for j in range(-2,3):x=.12-.085*i;z=j*.085+(i%2)*.04;M.append(cone((x,surf(x,z)-.012,z),(-.8,.5,0),.055,.030))
    return trimesh.util.concatenate(M)
def bristle(p,d,l,bend,r=.013):
    u=np.linspace(0,1,16)[:,None];p=np.array(p,float);d=np.array(d,float);d/=np.linalg.norm(d);return tube(p+d*l*u+np.array(bend)*u*u,r*(1-.75*u[:,0]),6)
def legs(ph=None,curl=0.):
    """ph gait phase 0..1; curl 0..1 legs folded over the belly"""
    L=[];H_=[]
    for s in(-1,1):
        for i,(bx,bz,ang,ln) in enumerate(((.72,.30,16,.44),(.50,.52,44,.43),(-.22,.50,122,.33),(-.48,.36,150,.31))):
            g=0 if ph is None else np.sin(2*np.pi*(ph+.25*i+(.5 if s>0 else 0)));lift=0 if ph is None else max(0,np.cos(2*np.pi*(ph+.25*i+(.5 if s>0 else 0))))
            a=np.radians(ang+g*15*(-1 if i<2 else -1)-(0 if not curl else curl*(10 if i<2 else -20)));d=np.array([np.cos(a),0,s*np.sin(a)]);b=np.array([bx,-.13,s*bz]);dn=np.array([0,-1.,0]);inn=np.array([-.25*np.sign(bx),0,-s*.9])
            # joints: rise a little then come down; curled = fold under the belly
            J=[b,b+d*ln*.30+dn*(.02-.05*lift),b+d*ln*.62+dn*(.06-.10*lift),b+d*ln*.88+dn*(.15-.14*lift),b+d*ln*1.06+dn*(.24-.16*lift)]
            if curl:
                K_=[b,b+d*ln*.22+dn*.12,b+d*ln*.34+dn*.27+inn*.02,b+d*ln*.26+dn*.40+inn*.10,b+d*ln*.10+dn*.47+inn*.20];J=[p*(1-curl)+q*curl for p,q in zip(J,K_)]
            J=np.array(J);R0=np.array([.120,.100,.082,.062,.040])*(1. if i<2 else .88);P=[];R=[]
            for j in range(4):
                for u in np.linspace(0,1,9)[:-1 if j<3 else None]:P.append(J[j]*(1-u)+J[j+1]*u);R.append((R0[j]*(1-u)+R0[j+1]*u)*(1+.13*np.sin(np.pi*u)-.20*np.exp(-(u/.09)**2)))
            L.append(tube(P,R,16));e=J[4];t=J[4]-J[3];t/=np.linalg.norm(t)
            if i<2:
                u=np.linspace(0,1,8)[:,None];q=t*.7+d*.5;q/=np.linalg.norm(q);H_.append(tube(e+q*.20*u,np.full(8,.013),6));c=e+q*.20;H_.append(tube(np.array([c-q*.005,c+q*.012,c+q*.035]),[.02,.050,.034],12))
                H_+= [bristle(J[2]+np.array([0,.05,0]),d+np.array([0,.5,0]),.13,(0,0,0),.010),bristle(J[3],d*.6+np.array([0,.7,s*.3]),.12,(0,0,0),.010)]
            else:H_.append(bristle(e,d+np.array([0,-.05,0]),.72 if i==2 else .62,(-.18,-.10,s*.03)))
    for s in(-1,1):H_+=[bristle((-.93,.0,s*.10),(-1,.12,s*.12),.30,(0,-.08,0)),bristle((.90,.10,s*.16),(.8,.5,s*.4),.12,(0,0,0),.010)]
    return trimesh.util.concatenate(L),trimesh.util.concatenate(H_)
def head(bite=0.):
    M=[]
    for s in(-1,1):
        M.append(tube([(.86,-.02,s*.055),(.98,-.01,s*.065),(1.08,-.03,s*.055),(1.17,-.07-.03*bite,s*(.03+.02*bite))],[.075,.075,.055,.016],12));M.append(tube([(.84,-.05,s*.15),(.97,-.05,s*.155),(1.07,-.08,s*.12),(1.12,-.11,s*.09)],[.050,.050,.036,.015],10))
    M.append(tube([(.80,-.08,0),(.95,-.08,0),(1.06,-.10,0)],[.12,.11,.05],14));return trimesh.util.concatenate(M)
BOD=body();SPI=spines();SPS=spines(False)
def mite(ph=None,curl=0.,bite=0.,yaw=0,pitch=0,roll=0,w=300,h=240,ext=.30,spin=0.,cen=(0,0,0),aon=18,edge=.003,sm=False):
    """spin = roll about its own long axis, degrees (180 = on its back)"""
    l,hh=legs(ph,curl);a=np.radians(spin);A=np.array([[1,0,0],[0,np.cos(a),-np.sin(a)],[0,np.sin(a),np.cos(a)]])
    for k,m in(('m_b',BOD),('m_s',SPS if sm else SPI),('m_l',l),('m_h',hh),('m_g',head(bite))):O._C[k]=[(k,m)]
    f=lambda v,n:(np.asarray(v)@A.T)*S_
    d=sprite([('m_b','.',PEARL,'bone'),('m_s','.',LEGP,'cartilage'),('m_l','.',LEGP,'cartilage'),('m_h','.',HAIRP,'x'),('m_g','.',LEGP,'cartilage')],w=w,h=h,ext=ext,cen=cen,yaw=yaw,pitch=pitch,roll=roll,aon=aon,aol=.05,deform=f,edge=edge,outline=(60,28,24) if sm else (26,8,14))
    # her back is glassy: warm light shines through the edge
    return dict(im=d['im'],m=d['m'])
def pv(l,f,k=1):show(l,f,bg=(58,30,40),k=k)
if __name__=='__main__':
    import time;t=time.time()
    pv([mite(0.,yaw=0,pitch=90,aon=8),mite(.2,yaw=-28,pitch=38,aon=8),mite(.2,yaw=0,pitch=22,aon=8)],HERE+'t/m1.png');print(time.time()-t)
    pv([mite(None,.5,yaw=-28,pitch=38,spin=95,aon=8),mite(None,1.,yaw=-28,pitch=38,spin=180,aon=8),mite(None,1.,yaw=0,pitch=22,spin=180,aon=8)],HERE+'t/m2.png');print(time.time()-t)
