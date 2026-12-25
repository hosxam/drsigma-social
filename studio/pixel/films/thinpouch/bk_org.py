"""his clothed belly with his own hand on it, the real colon, bones and arteries in the same frame; close-up of the pouches; the CT picture of the vessels"""
import sys
A_=sys.argv[1:]
sys.argv=sys.argv[:1]
from bath import *
import bath as BA
t0=time.time();sv=lambda n,o:(pickle.dump(o,open(HERE+f'a/{n}.pkl','wb')),print(n,round(time.time()-t0),flush=True))
ART='descending_aorta|mesenteric_artery|sigmoid_artery|Drummond|colic_artery|ileocolic_artery';BV='/home/claude/px/mesh/bv.glb'
TO=dict(w=300,h=520,ext=.70,cen=(.012,.262,.03),yaw=0,pitch=0);thin=lambda d:{a:d[a] for a in('im','m')}
def spine():
    """lumbar bodies on the real sacrum: oval drums with a waist, short side wings"""
    o=[];y,z=.150,-.006
    for i in range(7):
        h=.0270-.0008*i;gap=.0105-.0006*i;y0=y+gap;zc=z+(.006,.013,.016,.015,.010,.003,-.004)[i];R=[]
        for u in np.linspace(0,1,9):
            f=1-.13*math.sin(math.pi*u);th=np.linspace(0,2*np.pi,40,endpoint=False);R.append(np.stack([.002+.0245*f*(1-.012*i)*np.sin(th),np.full(40,y0+u*h),zc+.0168*f*np.cos(th)],1))
        R=[(R[0]-R[0].mean(0))*.01+R[0].mean(0)]+R+[(R[-1]-R[-1].mean(0))*.01+R[-1].mean(0)];o.append(loft(R));ym=y0+h*.66
        for s in(-1,1):o.append(cyl((.002+s*.018,ym,zc-.020),(.002+s*(.046-.002*abs(i-2)),ym+.006,zc-.028),.0052))
        o.append(cyl((.002,ym,zc-.022),(.002,ym-.016,zc-.050),.0055));y=y0+h
    return cat(*o)
if 'torso' in A_:
    SHB=dict(shL=(26,0,-58),elL=(-20,0,0),twL=85);BA.TH=(0,1,.1);K=reach(SHB,np.array([-.005,.185,.275]),([-20,-10,20,-90,30,30],[-30,20,10,-90,0,90],[0,-30,30,-80,40,0],[-14,-16,18,-100,60,30]),(1,-.10,0));o={}
    for n,P in(('hand',dict(SHB,**K)),('plain',dict(SHB,shR=(26,0,58),elR=(-20,0,0),twR=85))):
        f=BA._ps(P);d=sprite(himL(),deform=lambda v,n:f(v,n),aol=.10,aon=18,**TO)
        N_=np.array(d['names']+[''])[d['pid']];d['P']=d['P']+np.array([0,.905,0]);knit(d);o[n]=thin(d)
    o['colon']=thin(sprite([('colon','.','colon','haustra')],aon=20,**TO));o['pel']=thin(sprite([('pelvis','compact|sacrum|coccyx','bone','bone')],aon=14,**TO));SET('ls',spine());o['sp']=thin(sprite([('ls','.','bone','bone')],aon=12,**TO));sv('torso',o)
    bg=np.zeros((520,300,3),np.uint8)+60;q=[]
    for k in('hand','plain'):a=bg.copy();a[o[k]['m']]=o[k]['im'][o[k]['m']];q.append(a)
    a=bg.copy()
    for k in('sp','pel','colon'):a[o[k]['m']]=o[k]['im'][o[k]['m']]
    cv2.imwrite(HERE+'w/torso.png',np.concatenate(q+[a],1)[...,::-1])
if 'cta' in A_:
    c=dict(w=300,h=520,ext=.40,cen=(.022,.165,.02),yaw=8,pitch=0);SET('ls',spine());o={}
    o['bone']=thin(sprite([('pelvis','compact|sacrum|coccyx','bone','bone'),('ls','.','bone','bone')],aon=14,**c));o['colon']=thin(sprite([('colon','.','colon','haustra')],aon=14,**c));d=sprite([(BV,ART+'|iliac_artery|renal_artery','artery','tube')],aon=8,**c);o['art']=thin(d);f=d['pix'];o['tips']={n:[float(np.ravel(a)[0]) for a in f(np.asarray(m.vertices)[np.asarray(m.vertices)[:,0].argmax()])] for n,m in load(BV) if 'sigmoid_artery' in n or 'left_colic_artery' in n or 'inferior_mesenteric_artery' in n};print(o['tips']);sv('cta',o)
    a=np.zeros((520,300,3),np.uint8)+30
    for k in('bone','colon','art'):a[o[k]['m']]=o[k]['im'][o[k]['m']]
    b=np.zeros((520,300,3),np.uint8)+30
    for k in('bone','art'):b[o[k]['m']]=o[k]['im'][o[k]['m']]
    cv2.imwrite(HERE+'w/cta.png',np.concatenate([a,b],1)[...,::-1])
if 'pou' in A_:
    K=dict(w=300,h=520,ext=.20,cen=(.066,.112,.03),yaw=-14,pitch=2);D='sigmoid|descending|rectum';b=sprite([('colon',D,'colon','haustra')],aon=12,**K);R=b['view']['R'];X,m=b['P'].astype(float),b['m'];gx=np.gradient(gaussian_filter(X,(2,2,0)),axis=1);gy=np.gradient(gaussian_filter(X,(2,2,0)),axis=0);N=np.cross(gx,gy);N/=np.linalg.norm(N,axis=-1,keepdims=True)+1e-12;N=np.where((N@R[2])[...,None]<0,-N,N)
    a=b['im'].copy();a[~m]=30;v=sprite([(BV,'sigmoid_artery|Drummond|inferior_mesenteric|left_colic_artery','artery','tube')],aon=8,**K);a[v['m']]=v['im'][v['m']]
    for i in range(0,300,50):a[:,i]=(80,80,120)
    for i in range(0,520,50):a[i]=(80,80,120)
    pickle.dump((X,N,m),open(HERE+'w/pou.pkl','wb'));cv2.imwrite(HERE+'w/pou.png',cv2.resize(a[...,::-1],None,fx=2,fy=2,interpolation=0))
if 'grow' in A_:
    from scipy.interpolate import PchipInterpolator as PI
    X,N,m=pickle.load(open(HERE+'w/pou.pkl','rb'));K=dict(w=300,h=520,ext=.20,cen=(.066,.112,.03),yaw=-14,pitch=2);D='sigmoid|descending|rectum'
    PTS=[(186,196,.0070),(252,62,.0058),(214,112,.0062),(238,176,.0060),(140,268,.0066),(176,300,.0074),(120,352,.0068),(64,306,.0062),(76,360,.0056),(270,120,.0054),(205,250,.0058),(30,395,.0056)]
    Q=[]
    for x,y,r in PTS:
        if not m[y,x]:print('off',x,y);continue
        Q.append((X[y,x],N[y,x],r))
    _h=np.array([-.38,-.18,.08,.32,.60,.95,1.30,1.58,1.74,1.80]);_r=np.array([1.12,1.02,.90,.80,.86,1.0,.93,.66,.34,.0]);_u=np.linspace(0,1,10);UU=np.linspace(0,1,34);PH,PR=PI(_u,_h)(UU),PI(_u,_r)(UU)
    def pouch(p,n,r,k,seed):
        t=np.cross(n,[.3,.9,.2]);t/=np.linalg.norm(t);c=np.cross(n,t);th=np.linspace(0,2*np.pi,40,endpoint=False);g=.25+.75*k;return loft([p+n*h*r*(k if h>0 else 1)+np.outer(q*r*g*(1+.05*np.sin(th*3+seed))*np.cos(th),t)+np.outer(q*r*g*(1+.05*np.sin(th*3+seed))*np.sin(th),c) for h,q in zip(PH,PR)])
    from math import comb
    def bez(P,n):P=np.array(P);k=len(P)-1;u=np.linspace(0,1,n)[:,None];return sum(comb(k,i)*u**i*(1-u)**(k-i)*P[i] for i in range(k+1))
    def tube(P,r):
        from scipy.interpolate import CubicSpline as CS;P=np.array(P);u_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];P=CS(u_,P)(np.linspace(0,u_[-1],34));T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);nn=np.cross(T[0],[.3,.2,.9]);R=[];th=np.linspace(0,2*np.pi,12,endpoint=False)
        for p_,t_ in zip(P,T):nn=nn-t_*(nn@t_);nn/=np.linalg.norm(nn);b_=np.cross(t_,nn);R.append(p_+r*(np.outer(np.cos(th),nn)+np.outer(np.sin(th),b_)))
        return loft(R)
    def art(p,n,r,k,i):
        """a small artery that comes along the wall and is carried up over the dome"""
        up=np.array([-.55,.75,.1]);t=up-n*(up@n);t/=np.linalg.norm(t);h=r*(1.86*k+.06);w=r*(1.12*(.25+.75*k)+.12)
        return tube([p+t*r*2.7-n*r*.10,p+t*w*1.7+n*r*.12,p+t*w*1.02+n*h*.62,p+t*w*.55+n*h*1.02,p+n*h*1.06,p-t*w*.55+n*h*1.02,p-t*w*1.02+n*h*.6,p-t*w*1.05+n*r*.1],.00052)
    o=[]
    for k0 in np.linspace(0,1,10):
        ks=[min(1,max(0,k0*1.6-.6*((i*5)%len(Q))/len(Q))) for i in range(len(Q))];O._C['po']=[('po%02d'%i,pouch(p,n,r,ks[i],i*1.7)) for i,(p,n,r) in enumerate(Q)];O._C['va']=[('va%02d'%i,art(p,n,r,ks[i],i)) for i,(p,n,r) in enumerate(Q)]
        L=[('colon',D,'colon','haustra'),(BV,'sigmoid_artery|Drummond|inferior_mesenteric|left_colic_artery','artery','tube')]+([('po','.','colon','wet')] if k0>0 else [])+[('va','.','artery','tube')]
        d=sprite(L,aon=14,edge=.0022,**K);o.append(thin(d));f=d['pix']
    pt=[[float(np.ravel(a)[0]) for a in f(p+n*r*1.8)] for p,n,r in Q];sv('grow',dict(fr=o,pt=pt));print(pt);cv2.imwrite(HERE+'w/grow.png',np.concatenate([o[i]['im'] for i in(0,4,9)],1)[...,::-1])
