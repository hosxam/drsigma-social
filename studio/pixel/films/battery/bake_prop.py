from rend import *
from trimesh.creation import box,cylinder,icosphere,capsule
from bake_floor import tr,rbox
HON=hx('3a1404 6a2c06 9c4a0a cc7414 ec9c24 fcc044 ffdc78 fff0b8 fffbe4');GL=hx('24343c 44606a 6e8e98 9cb8c0 c6dade e6f2f4 ffffff');CRM=hx('5a4a3c 86725c b09a7e d2c0a2 ece0c8 faf4e6 ffffff');GRN=hx('08262a 0e3e42 165a5c 227a78 36988f 58b8aa 8cd6c6 c4eee2')
ST2=hx('12141e 262c3c 424e62 64748a 8898ac acbaca ccd8e2 e6eef4 ffffff')
o={}
# steel dish on a green drape
bowl=rev([(1e-4,0),(2.3,0),(2.5,.06)]+arc(2.4,.9,.75,-60,20,6)+[(3.35,1.30),(3.42,1.36),(3.36,1.42),(3.05,1.20)]+arc(2.25,.95,.72,15,-60,6)+[(2.35,.16),(1e-4,.13)],90)
R=nview(0,44);bowl=tr(bowl,rx(-90));bowl.fix_normals()
def tex(i,X,N,v):
    if i==0:
        n=vn(np.stack([X[...,0]*.35,X[...,2]*.35,0*X[...,0]],-1),1.,3);f=np.sin(X[...,0]*1.1+2.2*n+X[...,2]*.5);we=((X[...,0]*22).astype(int)+(X[...,2]*22).astype(int))%2;return v*.62+.13*f-.05+.02*we,GRN
    r=np.hypot(X[...,0],X[...,2]);a=np.arctan2(X[...,2],X[...,0]);return v-.05+.10*np.sin(a*4+r)+.06*np.sin(r*40)*(r<2.3),ST2
d=scene([(tr(box(extents=(40,.02,40)),p=(0,-.01,0)),GRN,.0),(bowl,ST2,.5)],R,(0,0,0),11.5,300,520,aol=1.5,aon=24,tex=tex,line=(10,14,20),edge=.012);o['dish']=d['im'];s=520/11.5;o['dishs']=s
# honey jar and spoon
R=nview(-6,14);P=[]
jar=rev([(1e-4,0),(1.25,0)]+arc(1.25,.2,.2,-90,0,5)+[(1.45,2.35)]+arc(1.2,2.35,.25,0,70,5)+[(1.18,2.75),(1.18,3.05),(1.10,3.05),(1.10,2.62),(1e-4,2.60)],80);jar=tr(jar,rx(-90),(-1.25,0,-.6));jar.fix_normals()
P.append((jar,HON,.7));P.append((tr(box(extents=(40,.3,8)),p=(0,-.16,0)),CRM,.15))
lid=tr(rev([(1e-4,.0),(1.25,0),(1.3,.05),(1.3,.42),(1.2,.5),(1e-4,.5)],72),rx(-70)@rz(0),(1.75,.62,-1.4));lid.fix_normals();P.append((lid,hx('30060e 5c0c18 8c1622 b8242c dc3c38 f06450 fc9478 ffc4a8'),.5))
def texj(i,X,N,v):
    if i==0:
        y=X[...,1];a=np.arctan2(X[...,2]+.6,X[...,0]+1.25);lab=(y>.55)&(y<1.95)&(np.abs(a-1.45)<.95);u=(a-1.45)*1.45;w=y-1.25
        v=v+.10*np.exp(-((a-2.3)/.18)**2)+.10*(y>2.35)
        im=pal(np.clip(v,0,.99),HON,bb(*v.shape));q=pal(np.clip(v*.75+.22,0,.99),CRM,bb(*v.shape));im[lab]=q[lab]
        def hexd(cx,cy):
            x_,y_=np.abs(u-cx),np.abs(w-cy);return np.maximum(x_*.866+y_*.5,y_)
        for cx,cy in((0,.24),(-.27,-.22),(.27,-.22)):
            h=hexd(cx,cy);k=lab&(h<.24);im[k]=(236,156,36);k=lab&(h<.24)&(h>.19);im[k]=(110,54,12);k=lab&(h<.15)&(u-cx<0)&(w>cy);im[k]=(255,216,120)
        e=(y>.50)&(y<2.0)&(np.abs(a-1.45)<1.0)&~lab;im[e]=(120,70,20);k=(y>2.45);z=pal(np.clip(v,0,.99),GL,bb(*v.shape));im[k&(bb(*v.shape)<.1)]=z[k&(bb(*v.shape)<.1)];return v,im
    if i==1:
        return v*.9-.05+.03*vn(X,2.2,4),CRM
c=(0,1.9,0);d=scene(P,R,c,9.4,300,520,aol=1.2,aon=24,tex=texj,line=(30,12,10),edge=.012);o['jar']=dict(im=d['im'],m=d['m'],pid=d['pid']);o['jars']=520/9.4
o['jpix']=(lambda q:(lambda z:(z[0]*520/9.4+150,260-z[1]*520/9.4))(R@(np.array(q,float)-np.array(c))))((-1.25,2.6,-.6))
# spoon, bowl to the left, level and tipped
sp=icosphere(5,1.);V=np.asarray(sp.vertices).copy();V[:,1]=np.where(V[:,1]>-.02,-.02-.0*V[:,1]+(-(1-np.hypot(V[:,0],V[:,2])**2)*.36+.04)*(V[:,1]>-.02),V[:,1]*.45);V=V*np.array([1.0,1.,.68]);sp=trimesh.Trimesh(V,sp.faces,process=False)
from bake_body import sweep;from scipy.interpolate import CubicSpline
hs=CubicSpline(np.linspace(0,1,5),[(.92,-.06,0),(1.5,.10,0),(2.6,.34,0),(4.2,.42,0),(6.2,.30,0)]);hd=sweep(hs,lambda u:(.13+.10*u,.07),60,16)
hp=icosphere(4,1.);hv=np.asarray(hp.vertices).copy()*np.array([.88,.17,.58]);hp=trimesh.Trimesh(hv+np.array([0,.0,0]),hp.faces,process=False)
for nm,tilt in(('sp0',0),('sp1',12),('sp2',24)):
    Q=rz(tilt)@ry(10);p=[(tr(sp,Q),ST2,.6),(tr(hd,Q),ST2,.6),(tr(hp,Q),HON,.9)];d=scene(p,nview(0,26),(1.3,0,0),5.2,300,300,aol=.6,aon=20,line=(16,16,26),edge=.02);o[nm]=dict(im=d['im'],m=d['m'],lip=(150+(-1.3+(-.98*math.cos(math.radians(tilt))))*300/5.2,150-(-.98*math.sin(math.radians(tilt)))*300/5.2*.9))
pickle.dump(o,open(D+'prop.pkl','wb'))
a=o['dish'];b=o['jar']['im'].copy();b[~o['jar']['m']]=(30,44,70);c_=[]
for n in('sp0','sp2'):
    z=o[n]['im'].copy();z[~o[n]['m']]=(30,44,70);cv2.circle(z,tuple(int(q) for q in o[n]['lip']),3,(0,255,0),1);c_.append(z)
c_=np.pad(np.concatenate(c_,1),((0,220),(0,0),(0,0)));cv2.imwrite('/tmp/bt/prop.png',np.concatenate([a,b,c_],1)[...,::-1]);print(o['jpix'])
