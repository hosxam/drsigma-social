"""cream tubes (plain, no brand), one being crushed, a bandage roll"""
from ppl import *
def tube_(crush=0.):
    n=60;th=np.linspace(0,2*np.pi,n,endpoint=False);R=[]
    for y in np.linspace(0,1,70):
        f=ss_(y,.10,.95);rx=.30*(1-f)+.37*f;rz=.30*(1-f)+.022*f;yy=y*1.75+.42
        if y<.05:q=ss_(y,-.02,.05);rx*=q*.4+.6;rz*=q*.4+.6
        w=.010*np.sin(y*31+th*2)*np.sin(np.pi*y)
        if crush>0:yy=.42+(y*1.75)*(1-.62*crush);b=np.sin(y*np.pi*3.2)*crush*np.sin(np.pi*y);rx=rx*(1+.55*crush*np.sin(np.pi*y))+.05*np.abs(b);rz=rz*(1+.8*crush*np.sin(np.pi*y));w=w+.05*crush*np.sin(y*24+3*th)
        P=np.stack([(rx+w)*np.sin(th)+(.14*crush*np.sin(y*7)),np.full(n,yy),(rz+w)*np.cos(th)],1);R.append(P)
    b=loft([np.array(r) for r in R]);top=R[-1];crimp=loft([top,top+[0,.16,0]]);
    cr=[(r_,y) for r_,y in((.01,0),(.27,0),(.275,.03),(.26,.34),(.22,.36),(.12,.37),(.12,.46))];cap=loft([np.stack([r_*np.sin(th)*(1+.02*np.sign(np.sin(th*15))*(0<i<4)),np.full(n,y),r_*np.cos(th)*(1+.02*np.sign(np.sin(th*15))*(0<i<4))],1) for i,(r_,y) in enumerate(cr)]);return b,crimp,cap
C_=dict(a=hx('3a0c02 6a1c04 9a3408 c8500e ea701c f89038 ffae5c ffc884 ffe0b0 fff0d6 ffffff'),b=hx('04262e 08404c 0e5e6c 187f8c 2a9fa8 4cbcc0 7cd4d2 aae6e0 d2f4ee f0fcf8 ffffff'),c=hx('2a0820 4c1038 741c54 9c2e70 c0468a d868a2 e88cba f4b0d0 fad0e4 ffeaf4 ffffff'))
def ren(col,crush=0.,aon=14,yaw=-18,w=84,h=124):
    b,cr,cap=tube_(crush);d=go([],[(b,C_[col],'cartilage'),(cr,C_[col],'x'),(cap,WSH,'cartilage')],cen=(0,1.16,0),ext=2.62,yaw=yaw,pitch=5,w=w,h=h,aol=.4,aon=aon,edge=.03)
    # white panel with a coloured dot row: a plain cream tube
    X=d['P'];nm=np.array(d['names']+['']);k=(nm[d['pid']]=='x0')&(X[...,2]>-.05);y=(X[...,1]-.42)/(1.75*(1-.62*crush));bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w];im=d['im'];lum=(im.astype(float)@[.3,.59,.11]/255);p=k&(y>.30)&(y<.66);c=WSH[np.clip(np.floor((.38+.62*lum)*len(WSH)+bb*.6),0,len(WSH)-1).astype(int)];im[p]=c[p]
    s=k&(np.abs(y-.40)<.018)&(np.abs(X[...,0])<.20);im[s]=C_[col][3];return slim(d)
def roll_():
    n=80;V=[];th=np.linspace(0,2*np.pi*7,460);r=.12+.055*th/(2*np.pi);P=[]
    A=np.stack([r*np.cos(th),r*np.sin(th)],1);R=[]
    for z in(-.45,-.44,.44,.45):R.append(np.c_[A*(1 if abs(z)<.445 else 1),np.full(len(A),z)])
    V=np.concatenate(R);m=len(A);F=[]
    for j in range(3):
        for i in range(m-1):a,b=j*m+i,j*m+i+1;F+=[[a,b,a+m],[b,b+m,a+m]]
    e=[]                       # face: ribbon thickness
    o=np.c_[A*1.0,np.full(m,.45)];q=np.c_[np.stack([(r-.045)*np.cos(th),(r-.045)*np.sin(th)],1),np.full(m,.45)];s=np.concatenate([o,q]);f=[]
    for i in range(m-1):f+=[[i,i+1,i+m],[i+1,i+m+1,i+m]]
    return tcat([trimesh.Trimesh(V,np.array(F),process=False),trimesh.Trimesh(s,np.array(f),process=False)])
if __name__=='__main__':
    o={k:ren(k,yaw=y) for k,y in zip('abc',(-18,14,-30))};o['crush']=[ren('b',c,yaw=14) for c in np.linspace(0,1,7)]
    TE=hx('062c34 0c4a52 167078 28989a 50bcb4 8adacc b4e8da d4f4ea ecfcf6 ffffff ffffff')
    o['roll']=slim(go([],[(roll_(),TE,'tube')],cen=(0,0,0),ext=1.25,yaw=32,pitch=12,w=120,h=120,aol=.3,aon=16,edge=.02))
    pickle.dump(o,open(D+'a/props.pkl','wb'));r=[]
    for d in [o[k] for k in 'abc']+o['crush']+[o['roll']]:a=d['im'].copy();a[~d['m']]=(90,90,100);r.append(np.pad(a,((0,124-a.shape[0]),(0,2),(0,0))))
    cv2.imwrite(D+'t/pr.png',cv2.resize(np.concatenate(r,1)[...,::-1],None,fx=1.6,fy=1.6,interpolation=0))
