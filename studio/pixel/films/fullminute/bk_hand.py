"""her own small hand, flat on the dotted dress, the clip on one finger (toddler hand mesh from vid/coldfeet, made chubbier)"""
import sys;AG=sys.argv[1:];sys.argv=['x'];sys.path.insert(0,'/home/claude/px/vid/coldfeet')
from foot import *
import tod
ME='/home/claude/px/vid/fullminute/'
for b in BO:
    s=b.split('.')[0]
    if s.startswith('finger'):
        L,R=(.50,.90) if s[6]!='1' else (.52,.92);d=DIRS[b][:,None];SC[b][:]=R*np.eye(3)+(L-R)*(d@d.T)
    elif s.startswith(('wrist','metac')):SC[b][:]=np.eye(3)*.70
SKN_=hx('461a14 72301e 9e4c32 c26c48 dc8e64 eeae84 f8caa2 ffe0be fff2de');LI=hx('1c0c3a 2c1656 40247a 58369c 744eba 9270d2 ae92e2 c8b4ee dfd2f7 f0e9fc');WH=hx('7a70a0 a8a0c4 cac4de e4e0f0 f6f4fc ffffff')
for k_ in(SK,tod.SKB,tod.SKA):PAL[k_]=SKN_
PAL[SUIT]=LI;PAL[CUF]=LI;PAL[TRIM]=WH;PAL[90]=LI;PAL[91]=WH;PAL[92]=hx('363a4a 6a7080 a0a6b4 d0d4dc f2f4f8 ffffff');PAL[93]=hx('0a1c4c 1c3c8c 3464c0 5c90e0 94bcf4 d0e4fc');PAL[94]=hx('020806 04100c 081a14 0c241c 123026')
RI=rot(-34,56);SI=184;fl=np.array([1,-1,1])
P=bedpose(0);P.update(uaR=wd(.9,.1,.3),laR=wd(.98,-.05,.2),haR=(wd(.98,-.06,.10),wd(.05,.98,.10)),curlR=[4,7,9,11,13])
def rb(x,y,z,r):
    m=trimesh.creation.box(extents=(2*x,2*y,2*z))
    for _ in range(4):m=m.subdivide()
    v=m.vertices;i=np.clip(v,-np.array([x-r,y-r,z-r]),np.array([x-r,y-r,z-r]));d=v-i;return i+d/(np.linalg.norm(d,axis=1,keepdims=True)+1e-9)*r,m.faces
def go(clip,aon):
    S,I=build(P,M=ML,T=(0,0,0),parts='hand',legs='R',hand_n=3);X=I['X'];J=lambda b,q=None:X(I['J'](b,q));k=J('finger3-1.R',BN['finger3-1.R'][0]);w=J('wrist.R');n=nrm(ML@(I['RW']['wrist.R']@DOR['R']));lo=min(k[1],w[1])-.17
    nx=90;x,z=np.meshgrid(np.linspace(k[0]-6,k[0]+6,nx),np.linspace(k[2]-6,k[2]+6,nx),indexing='ij');Q=np.stack([x,0*x,z],-1);G=np.stack([x,lo+.035*vn(Q+30,1.1,3)+.02*vn(Q+30,2.7,5),z],-1);S.grid(G*fl,np.concatenate([G,np.zeros((nx,nx,1))],-1),88)
    t=J('finger2-3.R');b0=J('finger2-2.R',BN['finger2-2.R'][0]);ax=nrm(t-b0);up=nrm(n-ax*(n@ax));sd=np.cross(up,ax);R=np.stack([ax,up,sd],1);c=t+ax*.0;f=lambda p:np.asarray(p)*.84@R.T+c
    if clip:
        for (ex,o,mid) in(((.27,.055,.165,.045),(.02,.150,0),92),((.27,.050,.165,.045),(.02,-.105,0),93),((.055,.15,.155,.045),(.25,.02,0),93),((.045,.05,.13,.03),(-.27,.165,0),93),((.17,.012,.115,.008),(.05,.207,0),94)):v,g=rb(*ex);S.add(f(v+np.array(o))*fl,g,np.zeros((len(v),4)),mid)
    C=k*.80+w*.20+ax*.10+RI[0]*.10;setdim(300,520);q=S.cast(R=RI,c=C*fl,aon=aon,aol=1.0*SI,scale=SI);d=shadeC(q,SI);d=shadeA(d,q,SI);pt=q['part'];v=d['v'].astype(float)/255;b=light(q['N'],q['ao'],None,.45,.18,.55);A=q['A']
    for m in(92,93,94):kk=pt==m;d['pid'][kk]=m;v[kk]=b[kk]
    kk=pt==88;u,z=A[...,0]/.46,A[...,2]/.46;r=np.floor(z);u=u+.5*(r%2);dot=np.hypot(u-np.floor(u)-.5,z-r-.5)<.20;fo=.05*np.sin(A[...,0]*5+2*vn(A[...,:3]*np.array([1,0,1]),1.1,4));d['pid'][kk]=90;d['pid'][kk&dot]=91;v[kk]=(.16+.62*q['ao']*.8+fo)[kk]
    ed=edges(q['P'],q['m'],.05*SI)&(pt>=92);d['pid'][ed]=OUTL;d['v']=(np.clip(v,0,1)*255).astype(np.uint8);im=tintT(d,0.,0.);pj=lambda p:((np.asarray(p)-C)@RI.T*SI*np.array([1,-1,1])+np.array([150,260,0]))[...,:2]
    return dict(im=im,scr=pt==94,q=pj(f([(-.12,.22,-.115),(.22,.22,-.115),(.22,.22,.115),(-.12,.22,.115)])),tip=pj(t))
AO=4 if 't' in AG else 18
a=go(True,AO);a['im0']=go(False,AO)['im'];pickle.dump(a,open(ME+'a/hand.pkl','wb'));print(a['q'],a['tip']);cv2.imwrite(ME+'t/hand.png',cv2.resize(np.concatenate([a['im0'],a['im']],1)[...,::-1],None,fx=2,fy=2,interpolation=0))
