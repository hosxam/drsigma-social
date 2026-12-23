"""bent arm seen from the back (extensor side), real skin mesh, rolled sleeve. rest coords kept so the patch sticks to the skin. decimetres"""
from handrig import *
import handrig as HR
from geo import render,Q,hx,loft,cat,A_
import time
a_=el-B['upperarm01.L'][0];LH=np.linalg.norm(a_);a_/=LH;SH0=B['upperarm01.L'][0]
ANT=np.array([0,0,1.]);ANT-=a_*(ANT@a_);ANT/=np.linalg.norm(ANT);LATE=np.cross(a_,ANT);LATE*=np.sign(LATE@np.array([1,1,0]))
KEEP=np.zeros(len(V))
for b,w in WT.items():
    if b.endswith('.L') and any(x in b for x in('upperarm','lowerarm','wrist','metac','finger')):w=np.array(w);KEEP[w[:,0].astype(int)]+=w[:,1]
KP2=KEEP>.6;F2=F[KP2[F].all(1)]
def bent(flex,wrist=0.):
    fd=(wr-el)/np.linalg.norm(wr-el);ax=np.cross(fd,ANT);ax/=np.linalg.norm(ax);T=aff(rot(ax,np.radians(flex)),el);W=T@aff(rot(lat,np.radians(wrist)),wr)
    acc=np.zeros((len(V),3));ws=np.zeros(len(V))
    for b,w in WT.items():
        w=np.array(w);ix=w[:,0].astype(int);ww=w[:,1:2];M=None
        if b.endswith('.L'):
            if 'lowerarm' in b:M=T
            elif 'wrist' in b or 'metac' in b or 'finger' in b:M=W
        q=V[ix] if M is None else V[ix]@M[:3,:3].T+M[:3,3];acc[ix]+=q*ww;ws[ix]+=ww[:,0]
    P=V.copy();k=ws>1e-6;P[k]=acc[k]/ws[k,None];return P
def skin(flex,sub=2,**k):
    m=trimesh.Trimesh(bent(flex,**k),F2,process=False);r=trimesh.Trimesh(V,F2,process=False);m.remove_unreferenced_vertices();r.remove_unreferenced_vertices()
    for _ in range(sub):a,b=trimesh.remesh.subdivide_loop(m.vertices,m.faces,1);c,d=trimesh.remesh.subdivide_loop(r.vertices,r.faces,1);m=trimesh.Trimesh(a,b,process=False);r=trimesh.Trimesh(c,d,process=False)
    # a real elbow: push the olecranon out a little
    v=np.asarray(m.vertices).copy();rv=np.asarray(r.vertices);d=np.linalg.norm(rv-OLE,axis=1);g=np.exp(-(d/.22)**2);v+=np.asarray(m.vertex_normals)*(g*.055)[:,None];return trimesh.Trimesh(v,m.faces,process=False),rv
UP=V[KP2];k_=(np.abs((UP-el)@a_)<.10);OLE=UP[k_][np.argmin((UP[k_]-el)@ANT)]
def sleeve(m,rv,t1=.70,seed=0):
    """fabric around the upper arm, ends in a rolled cuff at fraction t1 of the upper arm"""
    v=np.asarray(m.vertices);t=(rv-SH0)@a_/LH;ph=np.arctan2((rv-SH0)@LATE,(rv-SH0)@ANT);th=np.linspace(-np.pi,np.pi,72,endpoint=False);R=[];r=np.random.default_rng(seed);A=r.uniform(0,6.28,6)
    def rad(tt):
        k=(np.abs(t-tt)<.05);p=v[k];c=SH0+a_*LH*tt;x,y=(p-c)@ANT,(p-c)@LATE;an=np.arctan2(y,x);rr=np.hypot(x,y);return np.array([rr[np.argsort(np.abs(np.angle(np.exp(1j*(an-q)))))[:4]].max() for q in th])
    ts=list(np.linspace(-.45,t1,44));
    for tt in ts:
        q=gaussian_filter(rad(max(.14,tt)),2,mode='wrap')+.085+.030*np.sin(2*th+tt*26+A[0])*np.sin(tt*31+A[1])+.016*np.sin(5*th+tt*44+A[2])+.02*max(0,tt/t1);R.append(SH0+a_*LH*tt+q[:,None]*(np.cos(th)[:,None]*ANT+np.sin(th)[:,None]*LATE))
    M=[loft(R)];q0=gaussian_filter(rad(t1),2,mode='wrap')
    for j,(o,rr) in enumerate(((.0,.085),(.075,.080))):          # two rolls
        C=[];
        for an in np.linspace(0,2*np.pi,15):
            q=q0+.085+.012*np.sin(3*th+j*2)+rr*np.sin(an)*.9;C.append(SH0+a_*(LH*(t1-.03)+o+rr*np.cos(an)*1.15+.010*np.sin(4*th+j)[:,None])+q[:,None]*(np.cos(th)[:,None]*ANT+np.sin(th)[:,None]*LATE))
        M.append(loft(C))
    return cat(*M)
def cam(th,cen,ppm,tilt=0.,roll=0.):
    d=np.cos(np.radians(th))*ANT+np.sin(np.radians(th))*LATE;up=-a_;R=np.stack([np.cross(up,d),up,d]);t,r=np.radians([tilt,roll]);R=np.array([[1,0,0],[0,np.cos(t),-np.sin(t)],[0,np.sin(t),np.cos(t)]])@R;R=np.array([[np.cos(r),-np.sin(r),0],[np.sin(r),np.cos(r),0],[0,0,1]])@R;return dict(R=R,c=np.asarray(cen)*.1,ppm=ppm)
S_=lambda m:trimesh.Trimesh(np.asarray(m.vertices)*.1,m.faces,process=False)
def shoot(m,rv,sl,cm,w,h,aon=10,skin=None,cloth=None):
    d=render([(S_(m),rv*.1,SK if skin is None else skin,'skin','skin'),(S_(sl),None,Q['jean'] if cloth is None else cloth,'cloth','slv')],cm,w,h,aon=aon,aol=.05,edge=.004,line=(34,10,20))
    d['A']=d['A'];return d
if __name__=='__main__':
    t0=time.time();print('LH',LH,'OLE',OLE,'el',el);I=[]
    for fl,th,ti in((30,180,0),(55,165,0),(55,195,0),(80,170,15),(80,200,15),(100,180,25)):
        m,rv=skin(fl,1);sl=sleeve(m,rv);d=shoot(m,rv,sl,cam(th,el,900,ti),200,340,4);a=d['im'].copy();a[~d['m']]=(200,206,190);dd=np.linalg.norm(d['A']*10-OLE,axis=-1);a[(dd<.45)&(dd>.42)&(d['pid']==0)]=(255,0,0);I.append(a)
    cv2.imwrite('/home/claude/px/vid/fourdayskin/t/e.png',cv2.resize(np.concatenate(I,1)[...,::-1],None,fx=1.6,fy=1.6,interpolation=0));print(time.time()-t0)
