"""the woman (saffron scarf, green tunic), her hand going to her neck; glass version; her head cut down the middle"""
from bgeo import *
import geo,sys
HS=hx('2a1204 4a2408 70390c 98540f be7218 da9228 eeb044 f8cc74 fce2a6 fff2d2 fffcf0');TG=hx('04140e 0a2418 123826 1c5038 2a6a4a 3e8460 5a9e7a 7cb898 a4d0b6 cce6d6 eefaf2');geo.TUc=hx('1a0c08 34180e 502618 6e3822 8c4e30 a86844 c08660 d6a684 e8c6aa f4e0d0 fdf4ec')
SKW=hx('2e140e 52261a 7a4028 a05c3a c07a4e d69868 e6b486 f2cca2 fae0c0 fef0de ffffff')
PT=({1:(6,6,14),2:(18,30,16),3:(20,32,18),4:(26,40,22),5:(30,44,24)},{1:-26,2:3,3:1,4:-2,5:-5})
DOWN=({1:(10,2,8),2:(14,16,10),3:(16,20,12),4:(18,24,14),5:(20,26,16)},{1:-20,2:5,3:1,4:-3,5:-7})
KY=[(DOWN,(.165,.475,.120),(-.55,.62,-.1),(.05,-.35,.95)),(DOWN,(.148,.530,.125),(-.75,.60,-.12),(.05,-.22,.97)),(PT,(.132,.562,.118),(-.94,.30,-.16),(.02,.12,.98))]
def scene(k,aon=16,cam=None):
    i=min(1,int(k));q=k-i;A,B=KY[i],KY[i+1];lp=lambda a,b:tuple(np.array(a)*(1-q)+np.array(b)*q);m,I=hand(*mixp(A[0],B[0],q));wr,u,dd=lp(A[1],B[1]),lp(A[2],B[2]),lp(A[3],B[3]);p,f=place(m,I,wr,u,dd);h=write('h_t',p);s,_=place(sleeve(m,I,0),I,wr,u,dd);sl=write('s_t',s)
    c=dict(w=300,h=520,ext=.40,cen=(0.0,.668,0),yaw=8,pitch=0,aon=aon);c.update(cam or {});d=sprite([('skinf','.',SKW,'skin'),('hijab','.',HS,'x'),(D+'tunic.glb','.',TG,'skin',drape),(h,'.',SKW,'skin'),(sl,'.',TG,'skin')],deform=lambda v,n:hijab(v,n),**c);d['names'][2:]=['tunic','hand','sleeve'];fix(d);d['tip']=tuple(float(a) for a in d['pix'](f(I['jp'][2][3])));return d
def pk(d):return dict(im=d['im'],m=d['m'],face=d['face'],P=d['P'].astype(np.float32),hand=np.isin(np.array(d['names']+[''])[d['pid']],['hand','sleeve']),tip=d.get('tip'),view=d['view'])
def bwoman():
    o=[]
    for i in range(12):o.append(pk(scene(2*i/11)));print(i,round(time.time()-t0,1),flush=True)
    dump('woman',o);return [o[0],o[6],o[11]]
def bbust():
    """no hand, for the see-through neck"""
    d=fix(sprite([('skinf','.',SKW,'skin'),('hijab','.',HS,'x'),(D+'tunic.glb','.',TG,'skin',drape)],w=300,h=520,ext=.40,cen=(0,.668,0),yaw=8,pitch=0,aon=16,deform=lambda v,n:hijab(v,n)));dump('bust',pk(d));return [d]
def bhead():
    """profile: scarf and face as glass, the right half of the brain seen from the cut, cord, and where the pituitary hangs"""
    cam=dict(w=300,h=520,ext=.36,cen=(0,.735,-.030),yaw=90,pitch=0);g=fix(sprite([('skinf','.',SKW,'skin'),('hijab','.',HS,'x'),(D+'tunic.glb','.',TG,'skin',drape)],aon=12,deform=lambda v,n:hijab(v,n),**cam))
    s=.93;c0=np.array([0,.835,0]);t=np.array([0,.790,-.052]);T=lambda v:(np.asarray(v)-c0)*s+t
    br=sprite([('brain','_R$|chiasm','brain','brain',T)],aon=20,**dict(cam,aol=.012,edge=.003));pt=tuple(float(a) for a in br['pix'](T(np.array([[0,.8035,.019]]))[0]));dump('head',dict(g=pk(g),b=KEEP(br),pt=pt));print(pt)
    cl_=dict(w=300,h=520,ext=.093,cen=tuple(T(np.array([[0,.816,.012]]))[0]),yaw=90,pitch=0,aol=.012,edge=.004);b2=sprite([('brain','_R$|chiasm','brain','brain',T)],aon=20,**cl_);dump('base',dict(b=KEEP(b2),pt=tuple(float(a) for a in b2['pix'](T(np.array([[0,.8035,.019]]))[0]))));return [g,br,b2]
if __name__=='__main__':
    R=[]
    for k in sys.argv[1:]:R+=dict(woman=bwoman,bust=bbust,head=bhead)[k]()
    show(R,A_+'../p.png',k=1)
