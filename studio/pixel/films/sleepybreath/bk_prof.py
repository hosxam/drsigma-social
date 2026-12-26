"""our boy in profile as glass: real brain, windpipe and lungs (scaled to him), the breathing wire and the dome of the diaphragm"""
import sys;sys.path[:0]=['/home/claude/px/vid/sleepybreath','/home/claude/px/mesh']
import babyk as BK
from babyk import S,rotm,head,trunk,arm,flip,DOWN,noise
import organ as O
from organ import *
import re,time;from scipy.interpolate import CubicSpline;t0=time.time()
OUT='/home/claude/px/vid/sleepybreath/a/';TO='/home/claude/px/vid/sleepybreath/t/';q_='q' in sys.argv;AO=3 if q_ else 16
R=rotm(0,90,0)
def glass(w,h,cx,cy,sc,br=0.):
    s=S();s.at(R);head(s);trunk(s,1+.05*br);s.p=[q for q in s.p if q[9]!=8];arm(s,R,**DOWN);O_=s.render(w,h,cx,cy,sc,7,.55);m=O_['m']>0;N=O_['N'];f=np.clip(1-N[...,2],0,1)**1.5;l=np.clip(N@np.array([-.55,.6,.3]),0,1);P=O_['P']@R
    return dict(m=m,f=(f*m).astype(np.float32),l=(l*m).astype(np.float32),mat=O_['m'].astype(np.int8))
# units: his head radius = 1 ; organs are drawn at 1 unit = .1
BRX=[(n,m) for n,m in O._load('brain') if not re.search('ventricle|aqueduct|atrium',n)];O._C['br']=BRX
V=np.concatenate([np.asarray(m.vertices) for n,m in BRX]);print('brain',V.min(0).round(3),V.max(0).round(3));C0=(V.min(0)+V.max(0))/2
for rx in('medulla','pons'):print(rx,[(n,np.asarray(m.vertices).min(0).round(3).tolist(),np.asarray(m.vertices).max(0).round(3).tolist()) for n,m in BRX if rx in n])
ST='pons|medulla|midbrain|tegment|peduncle'
def tb(v,n=''):
    v=np.asarray(v,float);return (v-C0)*np.array([1.,1.0,.99])*1.00+np.array([0,.012,-.008])
LV=np.concatenate([np.asarray(m.vertices) for n,m in O._load('lung')]);L0,L1=LV.min(0),LV.max(0);print('lung',L0.round(3),L1.round(3));LC=(L0+L1)/2
YT,YB=-.118,-.206                                        # top and bottom of his lungs
def tl(k):
    s=(YT-YB)/(L1[1]-L0[1])
    def f(v,n=''):
        v=np.asarray(v,float);u=(v[:,1]-L0[1])/(L1[1]-L0[1]);y=YB+u*(YT-YB)-.020*k*(1-u)**1.0;e=1+.07*k*(1-u*.5);return np.stack([(v[:,0]-LC[0])*s*1.0*e,y,(v[:,2]-LC[2])*s*.92*e-.012],1)
    return f
def spl(p,n=80):p=np.array(p,float);u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];return CubicSpline(u,p)(np.linspace(0,u[-1],n))
def tube(P,r,k=12):
    T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);r=np.interp(np.linspace(0,1,len(P)),np.linspace(0,1,len(r)),r);W=[]
    for p,q,a in zip(P,T,r):n=np.cross(q,[1,.02,.01]);n/=np.linalg.norm(n);b=np.cross(q,n);th=np.linspace(0,2*np.pi,k,endpoint=False);W.append(p+a*(np.outer(np.cos(th),n)+np.outer(np.sin(th),b)))
    F=[(i*k+j,i*k+(j+1)%k,(i+1)*k+j) for i in range(len(P)-1) for j in range(k)]+[(i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(len(P)-1) for j in range(k)];m=trimesh.Trimesh(np.concatenate(W),np.array(F),process=False);return m
MB=np.concatenate([tb(m.vertices) for n,m in BRX if 'medulla' in n]);lowm=MB[MB[:,1]<MB[:,1].min()+.004].mean(0);mid=MB.mean(0);print('medulla low',lowm,'mid',mid)
CORD=spl([lowm+[0,.004,0],lowm+[0,-.014,-.004],(0,-.104,-.030),(0,-.140,-.048),(0,-.200,-.054),(0,-.262,-.048)],90)
def dia(k):
    """dome under the lungs; k=1 pulled down and flat"""
    y=YB+.022-.020*k
    def f(u,v):
        a=u*2*math.pi;r=v;h=(1-r**2.2)*(.030-.014*k);return (.068*r*math.sin(a),y-.018+h-.004*k,.056*r*math.cos(a)-.012)
    nu,nv=70,16;P=np.array([f(i/(nu-1),(j+.3)/(nv-.7)) for i in range(nu) for j in range(nv)]);F=[]
    for i in range(nu-1):
        for j in range(nv-1):a=i*nv+j;F+=[[a,a+1,a+nv],[a+1,a+nv+1,a+nv]]
    return trimesh.Trimesh(P,np.array(F),process=False)
import math
NERV=lambda k:spl([(.0,-.112,-.030),(.004,-.118,-.014),(.004,-.140,-.004),(.004,-.170,-.001),(.004,YB+.022-.020*k-.006+(.012-.010*k),-.004)],60)
DP=hx('2a0a12 501620 7c2630 a83c40 ca5a52 e27e6c f2a48c fac8b0 fee6d6 ffffff');LP_=hx('2a1024 4e1c3a 78304e a24a64 c4687c dc8a94 eeaeae f8cec6 fee8de ffffff');BP=hx('2a1026 4c1e3c 763654 9c5270 be748a d89aa4 eabec0 f6dcd8 fdf0ec ffffff');GP=hx('4a2606 7e4a0c b4781a dca436 f4cc62 fee69a fff6d0 ffffff');CP=O.P_['cart']
def pk(d):return dict(im=d['im'],m=d['m'])
def bake(w,h,cx,cy,sc,ks,aon,parts='all'):
    kw=dict(w=w,h=h,ext=h/sc/10,cen=(0,cy/10,cx/10),yaw=90,pitch=0,aon=aon);o={};O._C['cordb']=[('cordb',tube(CORD,[.0062,.0060,.0050,.0044]))]
    o['br']=pk(sprite([('br','.',BP,'brain',tb)],aol=.02,edge=.0032,**kw));d=sprite([('br',ST,GP,'smooth',tb)],aol=.02,edge=.004,**kw);o['st']=pk(d);o['cord']=pk(sprite([('cordb','.',GP,'smooth')],aol=.02,edge=.01,**kw))
    pr=lambda P:np.stack(d['pix'](np.asarray(P,float)),1).astype(np.float32);o['cp']=pr(CORD);sv=MB[MB[:,2]>np.quantile(MB[:,2],.9)].mean(0);o['sens']=pr(sv[None])[0];o['med']=pr(mid[None])[0]
    o['lu']=[];o['np']=[]
    if parts=='all':
        for k in ks:
            O._C['dia']=[('dia',dia(k))];O._C['trb']=[('trb',tube(spl([(0,-.092,.012),(0,-.112,.002),(0,-.130,-.006),(0,-.148,-.010)],40),[.0062,.0060,.0058])) ];o['lu'].append(pk(sprite([('dia','.',DP,'tube'),('trb','.',CP,'cartilage'),('lung','(segment|lingula)',LP_,'lung',tl(k))],aol=.02,edge=.006,**kw)));o['np'].append(pr(NERV(k)));print(k,round(time.time()-t0),flush=True)
    o['gl']=[glass(w,h,cx,cy,sc,k) for k in ks];return o
def comp(o,i):
    g=o['gl'][i];h,w=g['m'].shape;im=np.zeros((h,w,3))+np.array([16,20,52]);m=g['m'];im[m]=np.array([26,50,96])*(.5+.8*g['l'][m][:,None])
    for k in('cord',):im[o[k]['m']]=o[k]['im'][o[k]['m']]
    if o['lu']:l=o['lu'][i];im[l['m']]=l['im'][l['m']]
    im[o['br']['m']]=o['br']['im'][o['br']['m']]*.8;s=o['st']['m'];im[s]=o['st']['im'][s]
    f=g['f'][...,None];im=im*(1-.7*f)+np.array([150,220,255])*.7*f;im=im.clip(0,255).astype(np.uint8)
    if o['np']:cv2.polylines(im,[o['np'][i].astype(np.int32)],False,(255,220,90),2)
    cv2.circle(im,tuple(o['sens'].astype(int)),6,(120,255,230),1);return im
if __name__=='__main__':
    a=bake(300,520,.15,-.75,92,(0.,1.) if q_ else [i/7 for i in range(8)],AO)
    if not q_:pickle.dump(dict(all=a),open(OUT+'prof.pkl','wb'))
    cv2.imwrite(TO+'prof.png',np.concatenate([comp(a,0),comp(a,-1)],1)[...,::-1]);print(time.time()-t0)
