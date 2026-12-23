from who import *
import cplan as cp
from multiprocessing import Pool
COV=['red','sky','ylw','grass','red','sky','ylw','grape','red','grass','sky','ylw']
def room():
    F=cp.FY;z=cp.ZW;P=[(BX(-3,3,F-.09,F,z-.1,4.5),None,Q['wood'],'floor','floor'),(BX(-3,3,.55,2.6,z-.1,z),None,Q['mint'],'wall','wall'),(BX(-3,3,F,.55,z-.1,z),None,Q['teal'],'wall','dado'),(cat(BX(-3,3,.53,.58,z,z+.03),BX(-3,3,F,F+.08,z,z+.02)),None,Q['cream'],'x','rail')]
    for i,x in enumerate((-1.15,.0,1.15)):P.append((cat(BX(x-.50,x+.50,.86,.92,z,z+.05),BX(x-.50,x-.45,.86,1.9,z,z+.04),BX(x+.45,x+.50,.86,1.9,z,z+.04),BX(x-.02,x+.02,.86,1.9,z,z+.03),BX(x-.5,x+.5,1.32,1.36,z,z+.03)),None,Q['cream'],'x','wfr'));P.append((BX(x-.46,x+.46,.9,1.9,z,z+.012),None,Q['sky'],'x','pane'))
    # cubbies with boxes, a globe and a plant
    P.append((cat(BX(-1.6,1.6,.30,.34,z,z+.34),BX(-1.6,1.6,.02,.05,z,z+.34),*[BX(x-.015,x+.015,F,.32,z,z+.34) for x in np.linspace(-1.6,1.6,9)]),None,Q['birch'],'wood','cub'));r=np.random.default_rng(4)
    for i,x in enumerate(np.linspace(-1.4,1.4,8)):
        for y in(F+.02,.05):c=('red','sky','ylw','grass','grape','coral')[int(r.integers(6))];P.append((rbox(x-.15,x+.15,y,y+.17,z+.05,z+.32,.02,3),None,Q[c],'cloth','bin'))
    P.append((ball((.95,.47,z+.17),(.12,.12,.12)),None,Q['sky'],'gloss','globe'));P.append((cyl((.95,.34,z+.17),(.95,.37,z+.17),.07,20),None,Q['wood'],'x','gb'));P.append((cyl((-.95,.34,z+.17),(-.95,.46,z+.17),.08,20),None,Q['coral'],'x','pot'));lv=[]
    for i in range(16):
        a=r.uniform(0,6.28);L_=r.uniform(.14,.3);lv.append(grid(lambda u,v,a=a,L_=L_:(-.95+L_*.7*u**1.4*np.cos(a)-(v-.5)*.07*np.sin(np.pi*u)*np.sin(a),.46+L_*u*(1-.35*u),z+.17+L_*.7*u**1.4*np.sin(a)+(v-.5)*.07*np.sin(np.pi*u)*np.cos(a)),8,3))
    P.append((cat(*lv),None,Q['leaf'],'gloss','leaf'));return P
def bake_room(k):
    d=render(room(),camera(cp.CY,cp.CP,cp.P0*k,cp.CEN),300*k,520*k,aon=10,aol=.35,edge=.03,line=(20,14,34));im=d['im'].astype(float);nm=np.array(d['names']+[''])[d['pid']];A=d['A'];b=np.tile(B8+.5,(im.shape[0]//8+1,im.shape[1]//8+1))[:im.shape[0],:im.shape[1]]
    m=nm=='pane';sk=hx('dff6ff b8e6fa 8accf0 62aee2');im[m]=sk[np.clip((((A[...,1]-.9)*3.6)+b*.9).astype(int),0,3)][m];hl=m&(A[...,1]<1.08+.05*np.sin(A[...,0]*7)+.03*np.sin(A[...,0]*17));im[hl]=(96,172,130);c=m&(vn(np.stack([A[...,0]*3,A[...,1]*7,0*A[...,0]],-1),1.,3)>.35)&~hl;im[c]=(250,254,255)
    X=d['X'];fl=nm=='floor';u=X[...,0]+.5*X[...,2]+.2;w=(np.mod(u,1.15)<.72)&(np.abs(np.mod(u,1.15)-.36)>.025);im[fl&~w]*=np.array([.62,.60,.74]);im[fl&w]=im[fl&w]*1.12+np.array([18,14,4])
    a=im.clip(0,255).astype(np.uint8);a[~d['m']]=(30,24,40);cam=camera(cp.CY,cp.CP,cp.P0*k,cp.CEN)
    for s in cp.SEATS:
        p=cp.pos(*s);q=proj(cam,np.array([p+np.array(c) for c in((-.32,cp.FY,-.17),(.38,cp.FY,-.17),(.38,cp.FY,.60),(-.26,cp.FY,.60))]),300*k,520*k);z=np.zeros(a.shape[:2],np.uint8);cv2.fillPoly(z,[q[:,:2].astype(np.int32)],1);z=cv2.blur(z.astype(np.float32),(8*k|1,8*k|1))>b*.9;a[z]=(a[z]*np.array([.50,.48,.62])).astype(np.uint8)
    return a
KS=(0.,.35,.7,1.)
def poses(i):
    """state name -> (pose, lid, cry)"""
    o={}
    if i in SK_:
        yaw=24 if i==0 else (8 if i%2 else -8)
        for j,k in enumerate(KS):o['s%d'%j]=(sick(k,yaw*(1-.5*k)),(.1,.3,1.,1.)[j],(.15,.30,.40,.45)[j])
        o['s0b']=(o['s0'][0],1.,.15)
    else:
        o['d']=(dict(SITC,neck=(12,0,0)),.2,0);o['f']=(dict(SITC,neck=(-8,0,0)),0.,0);o['l']=(dict(SITC,neck=(-6,-36,0)),0.,0);o['r']=(dict(SITC,neck=(-6,36,0)),0.,0);o['fb']=(o['f'][0],1.,0)
    return o
SK_={cp.LOOK[s] for s in cp.SICK}
def one(a):
    k,i,s=a;P,lid,cry=poses(i)[s];ppm=cp.P0*k;w,h=int(ppm*1.15),int(ppm*1.40);c=camera(cp.CY,cp.CP,ppm,(0,.12,.1))
    d=shot(desk(i,bk=i not in SK_,cov=COV[i])+chair('ylw')+child2(i,P,lid,cry),c,w=w,h=h,i=i,f=dict(lid=lid,cry=0.,red=.55 if i in SK_ else .25),aon=12,edge=.024);q=pk(d)
    if i==0:q['tube']=proj(c,tubew(P),w,h)[:,:2].astype(np.float32)
    return a,{x:q[x] for x in q if x!='pl'}
if __name__=='__main__':
    J=[(k,i,s) for k in(1,2) for i in range(12) for s in poses(i)]+[(3,0,s) for s in poses(0)]
    with Pool(2) as P:o=dict(P.imap_unordered(one,J,4))
    o['room']={k:bake_room(k) for k in(1,2)};pickle.dump(o,open(ME+'a/class.pkl','wb'));print(len(o),time.time()-t0)
    a=o['room'][1].copy();cam=camera(cp.CY,cp.CP,cp.P0,cp.CEN)
    for s in cp.SEATS:
        i=cp.LOOK[s];q=o[1,i,'s1' if s in cp.SICK else 'f'];x,y=proj(cam,cp.pos(*s)+np.array([0,.12,.1]))[:2];x0=int(round(x-q['wh'][0]/2+q['o'][0]));y0=int(round(y-q['wh'][1]/2+q['o'][1]))
        for Y in range(q['m'].shape[0]):
            for X in np.flatnonzero(q['m'][Y]):
                if 0<=y0+Y<520 and 0<=x0+X<300:a[y0+Y,x0+X]=q['im'][Y,X]
    cv2.imwrite(ME+'t/c.png',np.repeat(np.repeat(a,3,0),3,1)[...,::-1])
