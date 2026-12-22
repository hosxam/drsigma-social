from geochest import *
import geochest as G_,pickle,time
from body import TAN
import organ
A_='/home/claude/px/vid/rvspray/a/';t0=time.time()
def heart_ext():
    cap={};c0=hrt.cast
    def c_(*a):r=c0(*a);cap['r']=r;cap['R']=a[1];return r
    hrt.cast=c_;o={'tilt':[],'under':[],'front':[]}
    def one(ph,pit,yaw):
        V=hrt.deform(ph);im,m=hrt.paint(V,w=270,h=420,ext=.2367,cen=(.008,.4877,.03),yaw=yaw,pitch=pit,aon=9);I,t,N,P=cap['r'];nb=N@cap['R'];mt=np.where(t>=0,hrt.M0[t],0);pos=P@cap['R']+np.array([.008,.4877,.03]);inf=np.clip((nb@np.array([.12,-.93,-.30])-.35)/.3,0,1)*np.isin(mt,(1,7,8))*np.clip((.475-pos[...,1])/.01,0,1)
        return im,m,inf.astype(np.float16),(mt==7)
    for q in np.linspace(0,1,9):o['tilt'].append(one(.1,4+q*(-44),-8+q*6));print('h',time.time()-t0,flush=True)
    for i in range(8):o['under'].append(one(i/8,-40,-2))
    pickle.dump(o,open(A_+'ext.pkl','wb'));a=[]
    for d in(o['tilt'][0],o['tilt'][4],o['tilt'][8]):x=d[0].copy();x[~d[1]]=(13,17,25);x=np.where((d[2]>.5)[...,None],(x*.5+np.array([0,120,0])).astype(np.uint8),x);a.append(x)
    cv2.imwrite('/tmp/rv/ex.png',np.concatenate(a,1)[...,::-1])
def torso():
    C=dict(w=300,h=520,ext=.60,cen=(0,.47,0),yaw=0,pitch=0);o={}
    d=sprite([('skinm','.',TAN,'skin'),('hair','.','bone','x')],aon=16,aol=.08,**C);o['skin']=dict(im=d['im'],m=d['m']);P=d['P'];M_=d['m']
    r=sprite([('cage','ribfront|stern|clav','bone','bone'),('cage','cartfront','cart','cartilage'),('cage','ribback|vert','bone','bone')],aon=8,**C);o['cage']=dict(im=r['im'],m=r['m'])
    pt=lambda x,y:(x*520/.60+150,260-(y-.47)*520/.60)
    def ics(i,x):  # body y midway between rib i and i+1 at lateral distance x, front half
        v=[]
        for j in(i,i+1):
            p,th=ribc(j);e=p[-1];k=(th>1.45);q=p[k];st=np.array([-.016,YST[j-1],0]);X_=np.r_[-q[:,0],.016];Y_=np.r_[q[:,1],st[1]];s=np.argsort(X_);v.append(np.interp(x,X_[s],Y_[s]))
        return sum(v)/2
    L={};y4=ics(4,.024);L['1']=(-.027,y4);L['2']=(.027,y4);mc=.085;y5=ics(5,mc);L['4']=(mc,y5);L['3']=((.027+mc)/2,(y4+y5)/2);L['5']=(.118,y5);L['6']=(.142,y5+.002)
    print({k:np.round(v,3) for k,v in L.items()});o['lead']={k:pt(*v) for k,v in L.items()};o['r']={k:pt(-v[0],v[1]) for k,v in L.items()}
    for n,(x,y) in list(o['lead'].items()):print(n,x,y,M_[int(y),int(min(299,x))])
    pickle.dump(o,open(A_+'torso.pkl','wb'));a=o['skin']['im'].copy();b=a.copy();k=r['m'];b[k]=b[k]//2+r['im'][k]//2
    for q in(a,b):
        for x,y in list(o['lead'].values())+list(o['r'].values()):cv2.circle(q,(int(x),int(y)),6,(255,255,255),-1)
    cv2.imwrite('/tmp/rv/to.png',np.concatenate([a,b],1)[...,::-1])
if __name__=='__main__':
    torso();heart_ext()
