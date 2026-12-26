"""neutral body-map mannequin (smooth, featureless), its stripes, the ribs and spine inside it, and the one nerve on her LEFT (x+)"""
import sys,time;sys.path.insert(0,'/home/claude/px/vid/borrowedache')
from geochest import *
from skimage.measure import marching_cubes
O_='/home/claude/px/vid/halfbelt/';t0=time.time()
def sm(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
def dummy(arms=True):
    s=.0035;xs=np.arange(-.34,.341,s);ys=np.arange(-.02,.95,s);zs=np.arange(-.17,.175,s);X,Y,Z=np.meshgrid(xs,ys,zs,indexing='ij');Z=Z+.004
    X=X.astype(np.float32);Y=Y.astype(np.float32);Z=Z.astype(np.float32)
    w=np.interp(Y,[-.02,.08,.17,.25,.36,.47,.55,.61,.67],[.170,.172,.156,.142,.156,.170,.160,.112,.050]);d=np.interp(Y,[-.02,.08,.2,.36,.47,.56,.61,.67],[.108,.106,.100,.116,.122,.098,.076,.050])
    if not arms:w=np.interp(Y,[-.02,.08,.17,.25,.36,.47,.555,.600,.632,.66],[.170,.172,.156,.142,.156,.174,.184,.172,.105,.050])
    w=gaussian_filter(w,(0,5,0));d=gaussian_filter(d,(0,5,0));r=(np.abs(X/w)**2.5+np.abs(Z/d)**2.5)**(1/2.5);T=(r-1)*np.minimum(w,d)*.9;T=np.maximum(T,Y-.690)
    seg=lambda a,b,ra,rb:(lambda u:np.sqrt((X-a[0]-u*(b[0]-a[0]))**2+(Y-a[1]-u*(b[1]-a[1]))**2+(Z-a[2]-u*(b[2]-a[2]))**2)-(ra+(rb-ra)*u))(np.clip(((X-a[0])*(b[0]-a[0])+(Y-a[1])*(b[1]-a[1])+(Z-a[2])*(b[2]-a[2]))/sum((q-p)**2 for p,q in zip(a,b)),0,1))
    f=sm(T,seg((0,.58,-.012),(0,.72,-.004),.054,.050),.05)
    for q in(-1,1):f=f if not arms else sm(f,seg((q*.130,.566,-.008),(q*.262,.578,-.004),.050,.044),.045)
    h=(np.sqrt((X/.072)**2+((Y-.785)/.106)**2+((Z-.012)/.090)**2)-1)*.08;f=sm(f,h,.03);f=np.maximum(f,.0-Y)
    v,F,_,_=marching_cubes(gaussian_filter(f,1.),0,spacing=(s,)*3);v+=[xs[0],ys[0],zs[0]];return trimesh.Trimesh(v,F[:,::-1],process=False)
def reg_(n,L):organ._C[n]=L
D=dummy();
if D.volume<0:D=trimesh.Trimesh(D.vertices,np.asarray(D.faces)[:,::-1],process=False)
DN=dummy(False);DN=DN if DN.volume>0 else trimesh.Trimesh(DN.vertices,np.asarray(DN.faces)[:,::-1],process=False);reg_('dum',[('dum',D)]);reg_('dun',[('dun',DN)]);reg_('cage',cages())
# the nerve: out beside the spine, under rib 5, to the breastbone. mirrored copies for every level (thin)
def npath(i,s=1):
    P,th=ribc(i);P=P[4:]*np.array([-s,1,1]);P=P-np.array([0,.0085,0]);e=P[-1];st=np.array([.010*s,YST[min(i,7)-1]-.006,cage(np.array([np.pi]),max(.41,YST[min(i,7)-1]),.014)[0,2]]);
    if i<=7:u=np.linspace(0,1,14)[1:,None];P=np.concatenate([P,(1-u)**2*e+2*u*(1-u)*((e+st)/2+[0,-.006,.003])+u**2*st])
    b=np.array([[.012*s,YP[i-1]-.006,P[0,2]+.012],[.020*s,YP[i-1]-.0085,P[0,2]+.008]]);P=np.concatenate([b,P]);u=np.linspace(0,len(P)-1,110);C=np.stack([np.interp(u,range(len(P)),P[:,k]) for k in range(3)],1);return gaussian_filter(C,(4.5,0),mode='nearest')
LV=5;KB=3;NP=npath(LV);BEAD=NP[KB]
def nmesh(i,s,r=.0022,half=False):
    P=npath(i,s);P=P[:np.argmax(np.abs(P[:,0]))+6] if half else P;b=trimesh.creation.icosphere(3);b=trimesh.Trimesh(np.asarray(b.vertices)*[.0058,.0040,.0050]*np.array(1.25 if (i,s)==(LV,1) else 1.)+P[KB],b.faces,process=False)
    return [(f'nv{i}_{s}',tube(P,r,r,8)),(f'bead{i}_{s}',b)]
reg_('nvs',sum([nmesh(i,s) for i in range(1,13) for s in(1,-1) if (i,s)!=(LV,1)],[]));reg_('nv5',nmesh(LV,1,.0028))
reg_('nvh',sum([nmesh(i,s,half=True) for i in range(1,13) for s in(1,-1) if (i,s)!=(LV,1)],[]));reg_('nv5h',nmesh(LV,1,.0028,True))
reg_('sc',[('cord',tube(np.stack([0*np.arange(40.),np.linspace(.70,.20,40),np.full(40,NP[0,2]-.004)],1),.0055,.0055,12))])
POR=hx('16204a 24346a 36508a 4c6ca4 6688ba 82a2cc a0bcdc bcd2e8 d6e5f2 ecf4fa ffffff');GLD=hx('4a2604 784408 a8660a d0880c eca818 fac22c ffd64a ffe678 fff2aa fffad8 ffffff')
def px(d,P):q=(np.asarray(P,float)-d['view']['c'])@d['view']['R'].T;return np.stack([q[...,0]*d['view']['s']+d['view']['w']/2,d['view']['h']/2-q[...,1]*d['view']['s'],q[...,2]],-1).astype(np.float32)
def map_(yaw,ext,cen,pitch=3,aon=12,body='dum'):
    d=sprite([(body,'.',POR,'x')],300,520,ext=ext,cen=cen,yaw=yaw,pitch=pitch,aon=aon,edge=.02);im=d['im'];v=(im@np.array([.3,.59,.11]))/255.;return dict(im=im,m=d['m'],P=d['P'].astype(np.float16),v=v.astype(np.float16),view=d['view'])
def inn(yaw,ext,cen,pitch=3,half=False,rx='rib|cart|stern|vert',aon=12):
    K=dict(w=300,h=520,ext=ext,cen=cen,yaw=yaw,pitch=pitch);a=sprite([('cage',rx,'bone','bone'),('cage','disc','cart','cartilage'),('nvh' if half else 'nvs','.',GLD,'wet')],aon=aon,**K);b=sprite([('nv5h' if half else 'nv5','.',GLD,'wet')],aon=6,**K)
    z=lambda d:np.where(d['m'],(d['P']-d['view']['c'])@d['view']['R'].T[:,2],-9);hid=z(a)>z(b)+.0015
    return dict(im=a['im'],m=a['m'],n=(b['im'],b['m'],hid),path=px(b,NP),bead=px(b,BEAD))
if __name__=='__main__':
    T='t' in sys.argv;AO=5 if T else 14;W=(0,.44,0);o={};print('YP',YP.round(3),'bead',BEAD.round(3),'vol',D.volume)
    n=4 if T else 21;o['turn']=[map_(y,.96,W,aon=AO,body='dun') for y in np.linspace(-180,0,n)];print('turn',time.time()-t0,flush=True)
    if 'turn' in sys.argv:q=pickle.load(open(O_+'a/map.pkl','rb'));q['turn']=o['turn'];pickle.dump(q,open(O_+'a/map.pkl','wb'));sys.exit()
    o['hook']=map_(-30,.66,(.03,.455,.0),aon=AO);o['front']=map_(-8,.74,(.0,.455,.02),aon=AO);o['flank']=map_(-52,.56,(.02,.465,0),aon=AO)
    o['gF']=dict(map_(-14,.52,(.03,.50,0),aon=AO),inn=inn(-14,.52,(.03,.50,0),half=True,rx='ribback|vert',aon=AO));o['gS']=dict(map_(-34,.62,(.02,.47,0),aon=AO),inn=inn(-34,.62,(.02,.47,0),aon=AO))
    pickle.dump(o,open(O_+'a/map%s.pkl'%('T' if T else ''),'wb'));print(time.time()-t0)
    L=[]
    for q in o['turn'][::max(1,n//3)][:4]+[o['hook'],o['front'],o['flank']]:a=q['im'].copy();a[~q['m']]=(30,20,60);L.append(a)
    for k in('gF','gS'):
        q=o[k];a=(q['im']*.35).astype(np.uint8);i=q['inn'];a[i['m']]=i['im'][i['m']];a[i['n'][1]]=i['n'][0][i['n'][1]]*np.array([1,.5,.5]);L.append(a.astype(np.uint8))
    L=L[:10];cv2.imwrite(O_+'t/map.png',np.concatenate([np.concatenate(L[:5],1),np.concatenate((L[5:]+[L[0]]*5)[:5],1)],0)[...,::-1])
