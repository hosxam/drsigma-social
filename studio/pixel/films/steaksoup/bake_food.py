"""table food: steak plate, bread plate, soup bowl (ray traced), chunks"""
import sys;sys.path.insert(0,'/home/claude/px/vid/battery')
from rend import *
from trimesh.creation import icosphere,cylinder,box
from scipy.spatial.transform import Rotation as Q
A='/home/claude/px/vid/steaksoup/a/';T='/home/claude/px/vid/steaksoup/t/'
def tr(m,R=np.eye(3),p=(0,0,0),s=1.):
    q=trimesh.Trimesh(np.asarray(m.vertices)*np.array(s)@R.T+np.array(p,float),m.faces,process=False)
    if np.linalg.det(R)*np.prod(np.broadcast_to(s,3))<0:q.invert()
    return q
CER=hx('26324a 44546e 6a7c94 94a6b8 bccad4 dce4e6 f2f4ee fffef8 ffffff')
CRUST=hx('180806 2c100a 46190e 642614 84391c a45428 c4783c e0a05c f6c88c')
FAT=hx('7a4a28 a8743c d0a05c ecc88c fae6b8 fff6de ffffff')
BONE=hx('6a5844 947e62 bca684 dccaa6 f2e6c8 fffaea ffffff')
MT=hx('240c08 421a10 66301c 8a4a2c ac6a42 cc9064 e4b48a f8d8b4')
CRB=hx('8a5424 b47c3c d6a860 eccb8a f8e2b2 fff2d2 fffbee')
CST=hx('2e1006 562208 82380e aa5618 cc7c2a e6a44c f6c97c ffe8b4')
SOUP=hx('5a1c06 8c340a b8500e dc7418 f49a30 ffbe58 ffe09a fff4cc')
TOM=hx('3a040a 6a0a10 a01618 cc2c20 ec5234 fc8a5c ffc49c')
GRN=hx('0a2410 164020 246030 38843c 5ca84c 90cc68 ccec9c')
POT=hx('5a3410 8a5a1c b8842c dcac48 f2cc70 fce6a4 fff6d0')
def flat(f,h,n=96,m=14,top=.35):
    """rounded slab, outline radius f(angle), height h, y up"""
    a=np.linspace(0,2*np.pi,n,endpoint=False);r=f(a);V=[];b=.16
    rings=[(.0,0),(.90,0),(1,.25*h),(1.01,.6*h),(.97,.86*h),(.88,h),(.6,h*1.03),(.3,h*1.03),(0.001,h*1.035)]
    for s,y in rings:V+=[(r[i]*s*np.cos(a[i]),y+.03*s*np.sin(a[i]*3+s*4)*(y>h*.5),r[i]*s*np.sin(a[i])) for i in range(n)]
    F=[]
    for j in range(len(rings)-1):
        for i in range(n):p,q=j*n+i,j*n+(i+1)%n;F+=[(p,p+n,q),(q,p+n,q+n)]
    t=trimesh.Trimesh(np.array(V),np.array(F),process=False);t.fix_normals();return t
YR=np.array([[1,0,0],[0,0,1],[0,-1,0.]])       # z-up revolve -> y up
def plate():return tr(rev([(1e-4,.10),(1.55,.10),(1.72,.14),(2.0,.30),(2.42,.40),(2.46,.37),(2.42,.33),(2.0,.20),(1.72,.03),(1.5,0),(1e-4,0)],110),rx(-90))
def bowl():
    return tr(rev([(1.80,.80),(1.88,1.02),(1.98,1.10),(2.08,1.06),(2.02,.92),(1.86,.55),(1.45,.20),(1.0,.06),(1.0,0),(1e-4,0)],110),rx(-90)),tr(rev([(1e-4,.86),(1.86,.86)],110),rx(-90)),tr(rev([(1.80,.86),(1.88,1.02),(1.98,1.10)],110),rx(-90))
PIT=40;R=nview(0,PIT);W_,H_=300,220;EXT=220/47.
def shot(P,tex,c=(0,.35,0)):return scene(P,R,c,EXT,W_,H_,aol=.9,aon=26,tex=tex,line=(22,10,14),edge=.03)
def st_out(a):
    b=1.36+.20*np.cos(a)+.16*np.cos(2*a+.5)+.09*np.cos(3*a+1.2);return b*np.where(True,1.,1.)
def decor(X,v):                                    # blue pattern round the rim
    r=np.hypot(X[...,0],X[...,2]);a=np.arctan2(X[...,2],X[...,0]);k=(np.abs(r-2.20)<.10)&(np.abs(((a*14/np.pi)%1)-.5)<.32);k|=(np.abs(r-2.36)<.025);return k
BLUEP=hx('0a1c4a 16347a 2654a8 4078cc 74a6e6 b4d4f8')
def tex_steak(kinds):
    def f(i,X,N,v):
        k=kinds[i];b=bb(*v.shape)
        if k=='plate':
            im=pal(v+.06,CER,b);d=decor(X,v)&(N@np.array([0,1.,0])>-2);z=pal(v,BLUEP,b);im[d]=z[d];j=(np.hypot(X[...,0]-.5,(X[...,2]-1.05)*1.3)+.12*vn(X,2.,4)<.72)&(X[...,1]<.16);z=pal(np.clip(v*.7+.1,0,.99),CRUST,b);im[j]=z[j];return v,im
        if k=='steak':
            x,z=X[...,0]+.25,X[...,2]+.05;top=X[...,1]>.42;n=vn(X,2.4,9);g=vn(X,9,4)*.05
            u=(x*.8+z*.6);w=(x*.8-z*.62);gr=((np.abs((u*2.6)%1-.5)<.17))&top
            im=pal(v*.92+g+.05*n+.02,CRUST,b);im[gr]=pal(v*.42-.02+g,CRUST,b)[gr]
            a=np.arctan2(z,x);r=np.hypot(x,z)/st_out(a);ft=(r>.90+.03*n)&(np.abs(((a+2.3+np.pi)%(2*np.pi))-np.pi)<1.5)&top;im[ft]=pal(v*.95+g,FAT,b)[ft]
            # T bone
            bx=x*np.cos(.35)+z*np.sin(.35);bz=-x*np.sin(.35)+z*np.cos(.35);B=((np.abs(bx-.08-.05*n)<.085)&(bz>-1.05)&(bz<.62))|((np.abs(bz+.92+.12*bx)<.10)&(np.abs(bx)<.60));B&=top;E=B&(vn(X,7,2)>-.9);im[E]=pal(v*1.05+.04,BONE,b)[E]
            sd=~top;q=pal(v*.95+.09*np.sin(X[...,0]*17+n*3)+g,MT,b);im[sd]=q[sd];return v,im
        if k=='tom':
            s=v+.0;return s,TOM
        if k=='pot':return v+.06*vn(X,5,3),POT
        if k=='grn':return v+.10*vn(X,9,3),GRN
        if k=='bread':
            im=pal(v,CST,b);return v,im
    return f
def slice_(h=.34):
    """bread slice: flat, outline of a tin loaf"""
    def f(a):
        x,y=np.cos(a),np.sin(a);sq=(np.abs(x)**5+np.abs(y)**5)**(-1/5);dome=1+.10*np.clip(y,0,1)*np.cos(x*1.6)-.09*np.exp(-((y-.18)/.10)**2);return sq*dome*.98
    return flat(f,h,120)
def tex_bread(kinds,TI):
    def f(i,X,N,v):
        k=kinds[i];b=bb(*v.shape)
        if k=='plate':return tex_steak({i:'plate'})(i,X*np.array([1,1,1])+np.array([0,1.,0])*0,N,v) if False else _pl(X,v,b)
        if k=='slice':
            Ri,p=TI[i];L=(X-np.array(p))@Ri;a=np.arctan2(L[...,2],L[...,0]);x,y=np.cos(a),np.sin(a);sq=(np.abs(x)**5+np.abs(y)**5)**(-1/5);r=np.hypot(L[...,0],L[...,2])/(sq*(1+.10*np.clip(y,0,1)*np.cos(x*1.6)-.09*np.exp(-((y-.18)/.10)**2))*.98)
            n=vn(X,9,3);n2=vn(X,17,8);im=pal(v*.95+.05+.05*n,CRB,b);po=(n2>1.05)|(n>1.45);im[po]=pal(v*.55,CRB,b)[po];cr=(r>.895+.012*n)|(L[...,1]<.02);im[cr]=pal(v*.95+.04*n,CST,b)[cr];return v,im
        if k=='roll':
            n=vn(X,3,4);im=pal(v+.05*n,CST,b);sl=np.abs(X[...,0]-1.05+.25*(X[...,2]-1.0))<.07;im[sl&(X[...,1]>.75)]=pal(v,CRB,b)[sl&(X[...,1]>.75)];se=(vn(X,20,6)>1.5)&(X[...,1]>.6);im[se]=(255,240,200);return v,im
    return f
def _pl(X,v,b):
    im=pal(v+.06,CER,b);d=decor(X,v);z=pal(v,BLUEP,b);im[d]=z[d];c=(vn(X,16,5)>1.9)&(X[...,1]<.25);im[c]=(206,150,80);return v,im
def tex_soup(i,X,N,v):
    b=bb(*v.shape);r=np.hypot(X[...,0],X[...,2]);a=np.arctan2(X[...,2],X[...,0])
    if i==1:
        n=vn(X*np.array([1,0,1]),1.6,3);sw=np.sin(r*5+a*2+n*2.);im=pal(.55+.07*n+.06*(X[...,0]<0)-.16*np.clip((r-1.55)/.3,0,1)*(X[...,2]<0)+.05*sw,SOUP,b)
        cr=(np.abs(r-.62-.28*np.sin(a+1.)-.06*n)<.055)&(a>-1.6);im[cr]=(255,246,220)
        g=np.random.default_rng(4)
        for j in range(26):
            q=g.uniform(0,6.28);R0=g.uniform(0,1.45);x0,z0,t=R0*np.cos(q),R0*np.sin(q),g.uniform(0,3.1);u=(X[...,0]-x0)*np.cos(t)+(X[...,2]-z0)*np.sin(t);w=-(X[...,0]-x0)*np.sin(t)+(X[...,2]-z0)*np.cos(t)
            if j<17:k=(u/.10)**2+(w/.05)**2<1;im[k]=GRN[4 if j%2 else 2]
            else:k=u**2+w**2<.075**2;im[k]=(214,70,30);im[k&(X[...,0]<x0)&(X[...,2]<z0)]=(252,150,90)
        gl=(np.hypot((X[...,0]+.95)/.42,(X[...,2]+.75)/.10)<1);im[gl]=(255,238,190);return v,im
    im=pal(v+.05,CER,b);k=(X[...,1]>.62)&(X[...,1]<.86)&(r>1.84)&(i==0)&(np.abs(((a*13/np.pi+X[...,1]*2)%1)-.5)<.33);im[k]=pal(v,BLUEP,b)[k];k=(np.abs(X[...,1]-.50)<.035)&(i==0);im[k]=pal(v,BLUEP,b)[k];return v,im
def chunks():
    m=icosphere(5);v=np.asarray(m.vertices);p=np.sign(v)*np.abs(v)**.55;p/=np.abs(p).max();p=p*np.array([1.,.80,.72]);p*=1+.10*vn(v,2.2,3)[:,None]+.05*vn(v,6,5)[:,None];M_=trimesh.Trimesh(p,m.faces,process=False)
    def tm(i,X,N,v):
        b=bb(*v.shape);n=vn(X,2.6,9);g=vn(X,14,4)*.05;im=pal(v+g+.08*np.sin(X[...,0]*30+4*vn(X,3,2)),MT,b);f=(np.abs(n)<.045);im[f]=pal(v*.85+g,FAT,b)[f];c=np.abs(X[...,1])>.50-.05*vn(X,4,6);z=pal(v*.9+g*1.5+.03,CRUST,b);im[c]=z[c];l=c&(np.abs((X[...,0]*1.6)%1-.5)<.14);im[l]=pal(v*.4,CRUST,b)[l];return v,im
    p2=np.sign(v)*np.abs(v)**.75;p2/=np.abs(p2).max();p2=p2*np.array([1.,.82,.74]);p2*=1+.13*vn(v,2.6,8)[:,None]+.07*vn(v,8,5)[:,None];M2=trimesh.Trimesh(p2,m.faces,process=False)
    def tb(i,X,N,v):
        b=bb(*v.shape);n=vn(X,7,3);n2=vn(X,13,8);im=pal(v+.05+.06*n,CRB,b);h=(n2>.95)|(n>1.3);im[h]=pal(v*.5,CRB,b)[h];c=X[...,1]>.42+.07*vn(X,4,6);im[c]=pal(v*.95+.04*n,CST,b)[c];return v,im
    o={}
    for nm,me,te in(('steak',M_,tm),('bread',M2,tb)):
        L=[]
        for i in range(10):
            R_=Q.from_euler('xyz',[28+18*math.sin(i/10*2*math.pi),30*math.cos(i/10*2*math.pi),i*36],degrees=True).as_matrix();d=scene([(me,MT,.25)],R_,np.zeros(3),2.7,110,110,aol=.3,aon=14,tex=te,edge=.05,line=(24,8,8));L.append((d['im'],d['m']))
        o[nm]=L
    return o
if __name__=='__main__':
    o={};g=np.random.default_rng(7)
    ste=tr(flat(st_out,.46),p=(-.25,.12,-.05));P=[(plate(),CER,.35),(ste,CRUST,.18)];K=['plate','steak']
    for x,z,r in((1.25,-.75,.27),(1.62,-.32,.24),(1.13,-1.22,.22)):P.append((tr(icosphere(4),p=(x,.12+r,z),s=r),TOM,.6));K.append('tom')
    for j in range(5):x,z=1.35+g.uniform(-.25,.25),.45+j*.17-.1;P.append((tr(icosphere(3),Q.from_euler('y',g.uniform(0,180),degrees=True).as_matrix(),p=(x-.12*j,.30+.05*(j%2),z),s=(.36,.17,.17)),POT,.3));K.append('pot')
    for j in range(9):P.append((tr(icosphere(3),p=(.9+g.uniform(-.2,.35),.20,1.35-j*.02+g.uniform(-.2,.2)),s=.12),GRN,.2));K.append('grn')
    o['steak']=shot(P,tex_steak(K))
    TI={};P=[(plate(),CER,.35)];K=['plate'];s=slice_()
    for i,(e,p) in enumerate((((4,-14,0),(-.72,.14,-.28)),((16,22,9),(.12,.36,.18)))):
        R_=Q.from_euler('xyz',e,degrees=True).as_matrix();f=np.diag([1,1,-1.]);P.append((tr(s,R_@f,p),CRB,.1));TI[i+1]=(R_@f,p);K.append('slice')
    P.append((tr(icosphere(4),p=(1.28,.42,-.95),s=(.62,.45,.55)),CST,.35));K.append('roll')
    o['bread']=shot(P,tex_bread(K,TI))
    a,b_,c_=bowl();o['soup']=shot([(a,CER,.4),(b_,SOUP,.0)],tex_soup,c=(0,.5,0))
    o['chunk']=chunks()
    pickle.dump({k:(dict(im=v['im'],m=v['m']) if 'im' in v else v) for k,v in o.items()},open(A+'food.pkl','wb'))
    q=[]
    for k in('steak','bread','soup'):z=o[k]['im'].copy();z[~o[k]['m']]=(70,60,60);q.append(z)
    y=[]
    for k in('steak','bread'):
        for i in(0,2,5,8):z,m=o['chunk'][k][i];z=z.copy();z[~m]=(70,60,60);y.append(z)
    y=np.concatenate(y,1);y=np.pad(y,((0,0),(0,20),(0,0)));cv2.imwrite(T+'food.png',cv2.resize(np.concatenate([np.concatenate(q,1),y],0)[...,::-1],None,fx=1.8,fy=1.8,interpolation=0))
