"""lunch table seen twice (across at her, and through her own eyes); three things that queue at the clinic; doctor's hand with the eye light"""
from bk_hand import *
def lathe(P,n=72,at=(0,0,0)):
    P=np.array(P,float);th=np.linspace(0,2*np.pi,n,endpoint=False);V=np.concatenate([np.stack([p[0]*np.cos(th),np.full(n,p[1]),p[0]*np.sin(th)],1) for p in P])+np.array(at);F=[]
    for i in range(len(P)-1):
        for j in range(n):a,b=i*n+j,i*n+(j+1)%n;F+=[(a,a+n,b),(b,a+n,b+n)]
    return trimesh.Trimesh(V,np.array(F),process=False)
def box(c,s,r=(0,0,0)):
    m=trimesh.creation.box(s);v=m.vertices@nview(*r).T;v=v+np.array(c);m=trimesh.Trimesh(v,m.faces,process=False);V=m.vertices[m.faces].reshape(-1,3);return trimesh.Trimesh(V,np.arange(len(V)).reshape(-1,3),process=False)
CL=hx('6a6a7a 8e8e9c b0aeb4 cac8c8 dedad4 eae6de f4f1e8 faf8f2 fefdfa ffffff ffffff');BLUE=hx('081430 10244e 1a386e 285292 3a70b4 5890cc 80b0de aacdea d0e4f4 eef6fc ffffff');WPL=hx('4a4e62 6c7086 9096a8 b2b8c4 ced2d8 e2e4e6 f0f0ee f8f8f4 fefefc ffffff ffffff')
OLV=hx('10180a 1e2c10 304618 466224 5e8232 7ea046 a0bc64 c2d48a dee8b4 f2f6dc ffffff');HUM=hx('5a3a18 7e5626 a47838 c49a54 dab876 e8cf98 f2e0b8 f9eed4 fdf7ea ffffff ffffff');TOM=hx('3a0608 660c0e 961614 c02a1c dc4428 ee6a44 f89470 fcbca0 ffdcca fff0e6 ffffff');BRS=hx('2a1606 52300c 7e4e14 aa7420 cc9a34 e4bc58 f4d888 fceebc fffae4 ffffff ffffff')
TEAG=hx('3a1004 641e06 8e320a b44c12 d06a20 e48a38 f2ac60 facc92 feE6c4 fff6e6 ffffff')
def tube_(a,b,r):
    a,b=np.array(a),np.array(b);m=trimesh.creation.capsule(np.linalg.norm(b-a),r,count=[16,16]);T=trimesh.geometry.align_vectors([0,0,1],b-a);T[:3,3]=a;m.apply_transform(T);return m
def plate(at,r=.105):return lathe([(0,.004),(r*.62,.004),(r*.72,.007),(r*.96,.017),(r,.0175),(r*.98,.013),(r*.7,.0),(0,0)],96,at)
def bowl(at,r=.055,h=.040):return lathe([(0,.006),(r*.55,.008),(r*.85,h*.55),(r*.94,h),(r,h),(r*.92,h*.45),(r*.55,.002),(0,0)],72,at)
def fill(at,r,h,s=1,b=.0012):
    q=lathe([(x,h) for x in np.linspace(.0001,r,16)],60,(0,0,0));v=q.vertices;v[:,1]+=b*noise3(v,140,s)+.004*np.exp(-(np.hypot(v[:,0],v[:,2])/(r*.55))**2);return trimesh.Trimesh(v+np.array(at),q.faces[:,::-1],process=False)
def glass(at,h=.070):return lathe([(0,.004),(.018,.004),(.0215,h*.45),(.024,h),(.0255,h),(.023,h*.45),(.020,0),(0,0)],48,at)
def loaf(at,yaw,s,b=0):
    t,_=bread(b);a=nview(yaw,0,0)@nview(0,-82,0);f=lambda m:trimesh.Trimesh(m.vertices*s@a.T+np.array(at),m.faces,process=False);return f(t)
def olives(at,n,r,seed):
    g=np.random.default_rng(seed);o=[]
    for i in range(n):a=g.uniform(0,6.3);q=r*g.uniform(0,1)**.5;e=trimesh.creation.icosphere(3,.0082);e.apply_scale([1.25,1,1]);e.apply_transform(trimesh.transformations.rotation_matrix(g.uniform(0,3),[0,1,0]));e.apply_translation([at[0]+q*np.cos(a),at[1]+.006*g.uniform(0,1),at[2]+q*np.sin(a)]);o.append(e)
    return trimesh.util.concatenate(o)
def table(name,L,kw,edge=None):
    n=2;s=1.2;V=np.array([(-s,0,-.42),(s,0,-.42),(s,0,s),(-s,0,s)]) if edge is None else np.array([(-s,0,edge),(s,0,edge),(s,0,s),(-s,0,s)]);cl=trimesh.Trimesh(V,[[0,2,1],[0,3,2]],process=False);O._C['cl']=[('cl',cl)];LY=[('cl','.',CL,'x')]
    for i,(m,p,st) in enumerate(L):O._C['p%d'%i]=[('p%d'%i,m)];LY.append(('p%d'%i,'.',p,st))
    d=O.sprite(LY,aon=26,aol=.05,edge=.011,**kw);P=d['P'];x,z=P[...,0].astype(float),P[...,2].astype(float);h,w=x.shape;im=d['im'];k=d['pid']==0;S=.115;a=x/S+.13;b=z/S+.21;i,j=np.round(a),np.round(b);u,v=a-i,b-j;rr=np.hypot(u,v);th=np.arctan2(v,u);L_=(im@np.array([.3,.59,.11]))/255.;bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w]
    lf=k&(rr<.40*np.abs(np.cos(th*2))**.7)&(rr>.07);dt=k&(np.hypot(np.abs(u)-.5,np.abs(v)-.5)<.075);st=k&(rr<.055)
    for q,p,ga in((lf,OLV,.68),(dt,TOM,.62),(st,BRS,.75)):im[q]=p[np.clip(np.floor(np.clip(L_*ga,0,.99)*len(p)+bb*.8),0,len(p)-1).astype(int)][q]
    # printed plate rims
    for n_,(m,p,st_) in enumerate(L):
        if p is WPL and hasattr(m,'cc'):
            q=(d['pid']==n_+1);r=np.hypot(x-m.cc[0],z-m.cc[2])/m.cc[3];t=np.arctan2(z-m.cc[2],x-m.cc[0]);q&=(np.abs(r-.86)<.055)&(np.sin(t*18)>-.2)|(np.abs(r-.955)<.012)&q;im[q]=BLUE[np.clip(np.floor(np.clip(L_*.62,0,.99)*len(BLUE)+bb*.8),0,10).astype(int)][q]
    e=k&False;return dict(im=im,m=d['m'],pid=d['pid'].astype(np.int8),pix_=lambda q:tuple(map(float,d['pix'](np.array(q)))))
def pl(at,r):m=plate(at,r);m.cc=(*at,r);return m
if __name__=='__main__':
    w=sys.argv[1:]
    if 'table' in w:
        A=[(pl((.055,0,.02),.098),WPL,'cartilage'),(bowl((-.105,0,.0),.052),BLUE,'cartilage'),(fill((-.105,0,0),.046,.026,2),HUM,'wet'),(olives((-.107,.032,.0),4,.02,3),OLV,'wet'),(glass((-.045,0,-.045),.066),WPL,'cartilage'),(lathe([(0,.05),(.0225,.05)],40,(-.045,0,-.045)),TEAG,'wet')]
        a=table('front',A,dict(w=300,h=240,ext=240/(520/.545),cen=(0,-.005,.035),yaw=0,pitch=26),edge=-.085)
        B=[(pl((.0,0,.12),.120),WPL,'cartilage'),(loaf((.03,.022,.13),200,1.05,2),BRD,'skin'),(pl((-.21,0,-.10),.10),WPL,'cartilage'),(loaf((-.215,.022,-.11),20,.95,0),BRD,'skin'),(loaf((-.205,.032,-.085),75,.95,0),BRD,'skin'),(bowl((.0,0,-.12),.074,.046),BLUE,'cartilage'),(fill((.0,0,-.12),.066,.030,4),HUM,'wet'),(olives((.0,.036,-.12),5,.028,5),OLV,'wet'),(bowl((.21,0,-.10),.062,.040),WPL,'cartilage'),(olives((.21,.020,-.10),26,.042,6),OLV,'wet'),(glass((.185,0,.09),.075),WPL,'cartilage'),(lathe([(0,.058),(.0232,.058)],40,(.185,0,.09)),TEAG,'wet'),(glass((-.17,0,.09),.075),WPL,'cartilage'),(lathe([(0,.058),(.0232,.058)],40,(-.17,0,.09)),TEAG,'wet')]
        b=table('pov',B,dict(w=300,h=360,ext=.84,cen=(0,.02,.02),yaw=0,pitch=40),edge=-.34)
        for q in(a,b):q.pop('pix_')
        pickle.dump(dict(front=a,pov=b),open(A_+'table.pkl','wb'));show([a,b],T_+'tab.png',bg=(226,130,104),k=2)
    if 'queue' in w:
        o={}
        BT=[(lathe([(0,0),(.030,0),(.032,.003),(.032,.070),(.026,.082),(.022,.084)],72),TEAG,'cartilage'),(lathe([(0,.084),(.027,.084),(.0275,.087),(.0275,.103),(.025,.106),(0,.106)],72),WPL,'cartilage'),(lathe([(.0326,.014),(.0326,.060)],72),CL,'x')]
        US=[(box((0,.060,0),(.110,.078,.030)),WPL,'cartilage'),(box((0,.062,.0155),(.094,.060,.002)),hx('04060c 080c14 0c121c 101824 16202e 1c2838 243244 2c3c50 38485c 485a70 5a6e84'),'x'),(box((0,.012,.012),(.120,.018,.070),(0,0,0)),BLUE,'cartilage'),(box((0,.030,-.004),(.03,.03,.014)),WPL,'x'),(lathe([(0,0),(.012,0),(.014,.004),(.009,.020),(.0075,.050),(.006,.056),(0,.056)],40,(.078,.0,.02)),WPL,'cartilage')]
        gl=hx('16323c 24505c 34707c 4c929c 6cb0b8 90cad0 b2dee2 d0eef0 e8f8f8 ffffff ffffff')
        JR=[(lathe([(0,0),(.028,0),(.030,.003),(.030,.058),(.026,.064)],72),gl,'cartilage'),(lathe([(0,.064),(.030,.064),(.031,.067),(.031,.082),(.028,.085),(0,.085)],72),TOM,'cartilage'),(tube_((-.009,.020,.031),(.011,.040,.031),.0045),hx('5a0c14 861824 b02c34 d04c4c e67468 f29a88 f8bcaa fcdaca fff0e6 ffffff ffffff'),'wet')]
        for k,L in dict(st=BT,us=US,bx=JR).items():
            LY=[]
            for i,(m,p,s) in enumerate(L):O._C['q%d'%i]=[('q%d'%i,m)];LY.append(('q%d'%i,'.',p,s))
            H_=dict(st=.125,us=.125,bx=.125)[k];d=O.sprite(LY,w=216 if k=='us' else 110,h=165,ext=H_,cen=(0,.052,0),yaw=-10 if k!='us' else -16,pitch=9,aon=22,aol=.03,edge=.018);o[k]=dict(im=d['im'],m=d['m'],pid=d['pid'].astype(np.int8),P=d['P'])
        pickle.dump(o,open(A_+'queue.pkl','wb'));show(list(o.values()),T_+'q.png',bg=(60,110,110),k=3)
    if 'light' in w:
        C=({2:(30,40,24),3:(38,46,26),4:(46,50,28),5:(54,52,28),1:(24,20,26)},{2:3,3:0,4:-2,5:-5,1:-26});m,I=hand(*C);h,s,f=rgt(m,I,(.085,-.050,0),(-.86,.46,.12),(.20,.55,.80),.084,1);O._C['lh']=[('lh',h)];O._C['lv']=[('lv',s)]
        ST=lathe([(0,-.085),(.0085,-.085),(.0095,-.08),(.0085,.02),(.006,.026),(.006,.036),(0,.036)],40);HD=lathe([(0,-.006),(.017,-.006),(.018,-.003),(.018,.003),(.017,.006),(0,.006)],48);hv=HD.vertices@nview(90,0,0).T@nview(0,90,0).T;R_=nview(0,0,14)
        BK=hx('08080e 12121c 1e1e2c 2c2c3e 3c3c52 505068 6a6a84 8a8aa2 b0b0c2 d6d6e2 ffffff');O._C['st']=[('st',trimesh.Trimesh(ST.vertices@R_.T+np.array([-.018,.010,-.012]),ST.faces,process=False))];hv=np.stack([HD.vertices[:,1],HD.vertices[:,0],HD.vertices[:,2]],1);O._C['hd']=[('hd',trimesh.Trimesh((hv+np.array([0,.050,0]))@R_.T+np.array([-.018,.010,-.012]),HD.faces[:,::-1],process=False))]
        d=O.sprite([('lh','.',S2,'skin'),('lv','.',WHT,'skin'),('st','.',BK,'cartilage'),('hd','.',BRS,'cartilage')],w=260,h=240,ext=240/(520/.545),cen=(.055,.0,0),yaw=0,pitch=6,aon=18);pickle.dump(dict(im=d['im'],m=d['m'],tip=tuple(map(float,d['pix'](np.array([-.040,.058,0]))))),open(A_+'light.pkl','wb'));show([d],T_+'li.png',bg=(60,110,110),k=2)
