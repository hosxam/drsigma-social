"""the pelvis from the side with the muscle hammock slung in it: real bones, bladder, womb and rectum; hammock, urethra and the canal as built meshes"""
import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
import organ as O,time,pickle
from scipy.interpolate import CubicSpline
OUT='/home/claude/px/vid/slackhammock/';t0=time.time()
lp_=lambda a,b,k:a+(b-a)*k
ss=lambda x,a,b:(lambda k:k*k*(3-2*k))(np.clip((x-a)/(b-a),0,1))
MUSC=hx('2a040c 520a16 801420 ac2230 cc3a3c e25a50 f27c68 fca288 ffc6ac ffe4d4 fff6f0');BLAD=hx('30100a 5e220e 8e3e12 bc6216 dc8a22 f2ae3a fccc62 ffe292 fff0c0 fffae6 ffffff');PIPE=hx('3a1206 6c280a a04a10 ce7418 ee9e2c fcc250 ffdc84 fff0ba fffae2 ffffff ffffff');CANAL=hx('2a0c1c 4a1a30 6c2c46 8c4460 a86078 c08092 d4a0ac e6c0c6 f2dade faf0f2 ffffff');BONE=hx('2a2230 443a4c 625668 82767e a2968f beb29e d6cab2 eae0ca f8f2e2 ffffff ffffff')
def loft(R):
    n=len(R[0]);V=np.concatenate(R);F=[]
    for j in range(len(R)-1):
        for i in range(n):a,b=j*n+i,j*n+(i+1)%n;F+=[[a,b,a+n],[b,b+n,a+n]]
    m=trimesh.Trimesh(V,np.array(F),process=False);return m
def tube(P,r,n=30,m=60,fx=1.,wob=.0):
    P=np.array(P,float);u=np.linspace(0,1,len(P));k=np.linspace(0,1,m);Q=CubicSpline(u,P)(k);T=np.gradient(Q,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);a=np.array([1.,0,0]);R=[];th=np.linspace(0,2*np.pi,n,endpoint=False);r=np.interp(k,np.linspace(0,1,len(r)),r)
    for i in range(m):b=np.cross(T[i],a);b/=np.linalg.norm(b);w=r[i]*(1+wob*np.sin(i*1.25));R.append(Q[i]+w*(np.cos(th)[:,None]*a*fx+np.sin(th)[:,None]*b))
    return loft(R)
PU,CO=np.array([.007,-.006]),np.array([-.106,.020])                       # z,y : back of the pubic bone, tip of the tailbone
NECK=np.array([-.019,.004]);PEND=np.array([-.011,-.062])
def line(u,sag):
    u=np.asarray(u,float);z=PU[0]+(CO[0]-PU[0])*u;y=PU[1]+(CO[1]-PU[1])*u-sag*np.clip(4*u*(1-u),0,1)**.8;return z,y
def hammock(grow=1.,sag=.032,th=.0050):
    R=[];n=120;tt=np.linspace(0,2*np.pi,n,endpoint=False)
    for u in np.linspace(0,max(.02,grow),110):
        w=.010+.036*np.sin(np.pi*np.clip(u,0,1))**.75;z,y=line(u,sag);z2,y2=line(u+.01,sag);d=np.array([z2-z,y2-y]);d/=np.hypot(*d);nz,ny=(-d[1],d[0]) if d[0]>0 else (d[1],-d[0]);x=w*np.sign(np.cos(tt))*np.abs(np.cos(tt))**.9;h=th*np.sign(np.sin(tt))*np.abs(np.sin(tt))**.6*(1+.30*np.cos(x/w*np.pi*7+.7*np.sin(u*5)))+.013*(x/w)**2*np.sin(np.pi*min(1,u))**.6
        R.append(np.stack([x,y+h*abs(ny),z+h*nz*np.sign(ny) if ny else z+0*h],1))
    return loft(R)
def bl(full=1.,dn=0.):
    def f(v):
        v=np.array(v,float);x,y,z=v.T;c=np.array([-.005,.030,.018]);d=v-c;s=np.array([1.0,1.0,.90]);r=np.linalg.norm(d/np.array([.030,.019,.036]),axis=1);d2=d/(r[:,None]+1e-6);k=.72*full;q=d*(1-k)+d2*np.array([1.05,1.52,.86])*k*1.0;out=q*s+np.array([-.001,.036,-.017]);w=ss(-out[:,1],-.022,-.006)[:,None]*np.exp(-((out[:,2]-NECK[0])**2+out[:,0]**2)/(2*.016**2))[:,None];out[:,1]-=.012*w[:,0];out[:,1]-=dn;return out
    return f
def ut(v):v=np.array(v,float);c=np.array([-.012,.030,-.057]);a=np.radians(8);d=(v-c)*1.18;R=np.array([[1,0,0],[0,np.cos(a),-np.sin(a)],[0,np.sin(a),np.cos(a)]]);return d@R+np.array([-.004,.082,-.036])
def rec(v):v=np.array(v,float);x,y,z=v.T;z2=-.050+(z+.050)*.72-.022*ss(y,-.04,.03);return np.stack([x*.80,y*.90+.006,z2],1)
def sbm(v,dy=0):v=np.array(v,float);v[:,1]=v[:,1]*.9+.052+dy;return v
def parts(grow=1.,sag=.032,th=.0050,ham=True,dn=0.):
    O._C['ham_']=[('ham',hammock(grow,sag,th))];O._C['pip_']=[('pipe',tube([(0,NECK[1]+.010-dn,NECK[0]),(0,NECK[1]-.012-dn*.8,NECK[0]+.001),(0,-.036,-.0145),(0,PEND[1],PEND[0])],[.0075,.0052,.0052,.0050],wob=.03))]
    O._C['can_']=[('canal',tube([(-.004,.070,-.066),(-.003,.040,-.066),(0,.006,-.058),(0,-.010,-.050),(0,-.024,-.044)],[.0085,.0070,.0055,.0050,.0045],fx=2.0,wob=0.))]
    L=[('pelvis','_R$|sacrum|coccyx',BONE,'bone'),('colon','rectum',CANAL,'haustra',rec),('can_','.',CANAL,'smooth'),('uterus','.','uterus','lobe',ut),('bladder','base1|dome|trigone',BLAD,'smooth',bl(dn=dn)),('pip_','.',PIPE,'tube')]
    if ham:L.append(('ham_','.',MUSC,'tube'))
    return L
CA=dict(w=300,h=520,ext=.285,cen=(0,.010,-.030),yaw=-64,pitch=13,aol=.025)
def shot(aon=10,cam=CA,**k):
    d=sprite(parts(**k),aon=aon,**cam);n=np.array([{'ham':1,'pipe':2,'canal':6,'VH_M_coccyx':3}.get(q,4 if 'pubis' in q else 5 if 'bladder' in q else 0) for q in d['names']]+[0]);return dict(im=d['im'],m=d['m'],id=n[d['pid']].astype(np.int8),pipe=np.array([d['pix'](p) for p in((0,NECK[1]+.004,NECK[0]),(0,-.012,NECK[0]+.002),(0,-.036,-.0145),(0,PEND[1],PEND[0]))]),line=np.array([d['pix']((0.,)+tuple(line(u,k.get('sag',.032))[::-1])) for u in np.linspace(0,1,21)]),coc=d['pix']((0,.02,-.104)),pub=d['pix']((0,.006,.025)))
if __name__=='__main__':
    if sys.argv[1]=='test':
        R=[shot(6),shot(6,ham=False),shot(6,sag=.052,th=.0026,dn=.006)];print(time.time()-t0)
    else:
        A_=11
        o=dict(off=shot(A_,ham=False),grow=[shot(A_,grow=k) for k in(.08,.20,.32,.44,.56,.68,.80,.92,1.)],tight=[shot(A_,sag=q,th=t,dn=d) for q,t,d in((.030,.0054,.002),(.025,.0062,.002),(.020,.0070,.001),(.016,.0078,.0))],slack=[shot(A_,sag=q,th=t,dn=d) for q,t,d in((.036,.0046,.003),(.042,.0040,.006),(.049,.0034,.009),(.056,.0030,.012))],train=[shot(A_,sag=lp_(.050,.026,k),th=lp_(.0030,.0066,k),dn=lp_(.008,.0,k)) for k in np.linspace(0,1,6)]);R=[o['off'],o['grow'][3],o['grow'][-1],o['tight'][-1],o['slack'][-1],o['train'][-1]];pickle.dump(o,open(OUT+'a/a3.pkl','wb'));print(time.time()-t0)
    show(R,OUT+'t/a3.png',k=1.5 if len(R)<4 else 1.2)
