"""one kidney filter: plain way in from upper left, knot of loops in a mint cup, tube out at lower right. The knot swells and grows lumps."""
import re
src=open('/home/claude/px/vid/kneepill/bk_filt.py').read().split("CAP=hx(")[0].replace('from body import *','from body import *\nfrom organ import *')
exec(src.replace('np.arange(-1.4,.55','np.arange(-1.4,1.0'))
from scipy.ndimage import gaussian_filter
A_='/home/claude/px/vid/latebill/a/';T_='t' in sys.argv
# mirrored left to right, cup bigger and lower
CUP=np.array([-.06,.42,-.22]);CR=1.16
AFF=spl([(1.02,2.95,-.12),(1.05,2.45,-.12),(.98,2.02,-.12),(.80,1.66,-.13),(.50,1.32,-.18),(.22,1.05,-.24)],60)
EFF=spl([(.10,1.10,-.42),(-.10,1.55,-.32),(-.45,1.95,-.28),(-.90,2.20,-.28),(-1.30,2.55,-.28),(-1.45,2.95,-.28)],60)
TUB=spl([(-.20,-.62,-.22),(-.26,-1.0,-.22),(-.62,-1.30,-.20),(-.95,-1.62,-.20),(-.85,-2.0,-.20),(-.45,-2.22,-.20),(-.22,-2.55,-.20),(-.22,-2.95,-.20)],110)
RA=.25;RT=.25
def shellp():
    inn=tubed(AFF,RA);out=tubed(AFF,RA+.09);ves=np.maximum(np.maximum(out,-inn),G[...,2]+.10)
    c=np.linalg.norm((G-CUP.astype(np.float32))*np.array([1,1.0,1],np.float32),axis=-1);ti=tubed(TUB,RT);to=tubed(TUB,RT+.13);ci=smin(c-CR,ti,.18);co=smin(c-(CR+.12),to,.18)
    hole=np.minimum(tubed(AFF[36:],RA+.03),tubed(EFF[:26],.20));cup=np.maximum(np.maximum(co,-ci),-hole);cup=np.maximum(cup,G[...,2]+.10)
    ei=tubed(EFF,.16);eo=tubed(EFF,.235);ef=np.maximum(np.maximum(eo,-ei),G[...,2]+.18);ef=np.maximum(ef,-(c-CR*.52));ves=np.maximum(ves,-(c-CR*.46));return mesh(ves),mesh(cup),mesh(ef)
def tuft(sw):
    r=np.random.default_rng(23);T=[];N=26;c=CUP*[1,1,0]+[.0,.02,-.24]
    T.append(tubed(spl([AFF[-3]+[0,0,-.04],AFF[-1]+[0,-.05,-.03],c+[.10,.2,0]],20),np.linspace(.17,.11,20)));T.append(tubed(spl([EFF[14],EFF[0]+[-.02,0,0],c+[0,.2,0]],20),np.linspace(.16,.10,20)))
    for k in range(N):
        z=1-1.45*(k+.5)/N;a=k*2.39996+1.1;q=math.sqrt(max(0,1-z*z));d=np.array([q*math.cos(a),q*math.sin(a),z]);u=np.cross(d,r.standard_normal(3));u/=np.linalg.norm(u);L=(.62+.09*r.random())*(1+.17*sw);w=.125+.04*r.random();b=np.cross(d,u);tw=.10*r.choice([-1,1])
        p=[c+u*.03]+[c+d*L*q_+u*w*math.sin(min(1,q_*1.15)*2.4)+b*tw*math.sin(q_*5) for q_ in(.4,.65,.88)]+[c+d*L*1.02]+[c+d*L*q_-u*w*math.sin(min(1,q_*1.15)*2.4)+b*tw*math.sin(q_*5+1) for q_ in(.88,.65,.4)]+[c-u*.03]
        T.append(tubed(spl(p,40),.066+.010*r.random()+.040*sw))
    f=T[0]
    for q in T[1:]:f=smin(f,q,.018+.02*sw)
    return mesh(np.maximum(f,-9.))
CAP=hx('28040c 4c0a14 761420 a0222a c43a38 de5c4c ee8068 f8a88c fdcbb0 ffe8d8 ffffff');WALL=hx('2a0610 52101c 7c202a a4383a c4544c dc7862 ec9c80 f6bea0 fcdcc4 fff0e2 ffffff')
CUPP=hx('04201e 083634 0e504c 166e66 269084 44b0a0 70ccba 9ee2d2 c8f2e6 ecfcf6 ffffff');EFP=hx('240a1a 42122c 661c40 8c2c54 ae466c c86a88 de92a6 eeb8c4 f8d8de fff0f2 ffffff');LUM=hx('2a1c02 4e3604 7a580a a87e12 d0a422 ecc644 fae078 fff2b4 fffbe0 ffffff')
VP=dict(w=360,h=600,ext=6.0,cen=(0,0,0),yaw=0,pitch=0,aon=5 if T_ else 18,aol=.6,edge=.10)
def spr(parts):
    L=[]
    for i,(m,p,s) in enumerate(parts):n='fz%d'%i;v=np.asarray(m.vertices)/40.;O._C[n]=[(n,trimesh.Trimesh(v,m.faces,process=False))];L.append((n,'.',p,s))
    V=dict(VP);return sprite(L,**dict(V,ext=V['ext']/40.,aol=V['aol']/40*100,edge=V['edge']/40*(.2367/(V['ext']/40))))
v,c,e=shellp();R=[];sws=(0,1.) if T_ else (0,.25,.5,.75,1.)
for sw in sws:
    tu=tuft(sw);n=np.asarray(tu.vertex_normals);p=np.asarray(tu.vertices);parts=[(v,WALL,'wet'),(c,CUPP,'tube'),(e,EFP,'wet'),(tu,CAP,'wet')]
    # lumps sit on the outside of the loops
    d0=spr(parts);k=(d0['pid']==3);yq,xq=np.nonzero(k);cc=CUP+[0,.02,-.25];r=np.random.default_rng(5);ch=[];PT=[]
    if sw==0:SEL=[]
    cand=r.permutation(len(yq)) if sw==0 else []
    for i in cand:
        q=np.array([yq[i],xq[i]])
        if q[0]>188 and all(np.hypot(*(q-j))>24 for j in SEL):SEL.append(q)
        if len(SEL)>=30:break
    c0=np.array([300-CUP[1]*100,180+CUP[0]*100])
    for q in SEL:
        y,x=(c0+(q-c0)*(1+.17*sw)).astype(int);w=k[y-6:y+7,x-6:x+7]
        if not w.any():continue
        yy,xx=np.nonzero(w);j=np.argmin((yy-6)**2+(xx-6)**2);P=d0['P'][y-6+yy[j],x-6+xx[j]]*40.;n_=P-cc;n_/=np.linalg.norm(n_);PT.append((P,n_))
    lum=[]
    for j,(pp,nn) in enumerate(PT):
        k=(.028+.064*sw)*(1 if j%3 else 1.25);m=trimesh.creation.icosphere(2);lum.append(trimesh.Trimesh(m.vertices*[k*1.1,k,k]+pp+nn*k*.35,m.faces,process=False))
    d1=spr(parts+[(trimesh.util.concatenate(lum),LUM,'wet')]);R.append(dict(im=d0['im'],m=d0['m'],pid=d0['pid'].astype(np.int8),iml=d1['im'],ml=(d1['pid']==4),lp=np.array([[pp[0]*100+180,300-pp[1]*100] for pp,nn in PT])));print(sw,len(PT),round(time.time()-t0,1),flush=True)
show([dict(im=q['iml'],m=q['m']) for q in R],'/home/claude/px/vid/latebill/t/f.png',(40,10,26),2)
if not T_:pickle.dump(dict(fr=R,aff=AFF,eff=EFF,tub=TUB,cup=CUP,CR=CR),open(A_+'filt.pkl','wb'))
