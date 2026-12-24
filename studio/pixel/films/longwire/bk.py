"""bakes: map | hook | box | node | tor"""
from anat import *
import time
VP=lambda p,f,s:vn(p,f,s)
_ico=trimesh.creation.icosphere(4,1.)
def bean(c,r,ax,sd,big=1.):
    v=np.asarray(_ico.vertices)*np.array(ax);n=vn(np.asarray(_ico.vertices)*.5+sd,3.,sd);v=v*(1+.10*n[:,None]);d=v[:,1:2];v=v-np.array([.18,0,0])*(np.exp(-(d/.35)**2));return trimesh.Trimesh(v*r*big+np.array(c),_ico.faces,process=False)
def side(u,off,fw=0.):
    """point beside the wire: off along the groove-to-gullet direction"""
    p=RS(u);t=RS(u,1);t/=np.linalg.norm(t);vw=np.array([math.sin(math.radians(27)),0,math.cos(math.radians(27))]);b=np.cross(t,vw);b/=np.linalg.norm(b);return p+b*off+vw*fw
# (road coordinate, side, resting radius)
UN=[(.812,-1,.0024),(.832,1,.0027),(.862,-1,.0025),(.884,1,.0025)]
NC=[(a+b)/2 for a,b in((.812,.832),(.862,.884))]
def nodes(g):
    o=[]
    for i,(u,s,r) in enumerate(UN):
        R_=r*(1+1.35*g);o.append(bean(side(u,s*(R_*.80+.0022-.0016*g),.0028+.002*g),R_,(.88,1.25,.95),i+3))
    return o
def rwire(g):return lambda u:(lambda k:(.00150*(1-.62*g*k),)*2)(sum(math.exp(-((u-a)/.011)**2) for a,_,_ in UN) if .78<u<.92 else 0)
TY=.578;TU=uy(TY);TC=ES(TU)
def tumour(k=1.):
    m=sweep(ES,lambda u:(.0083,.0071),420,60);v=np.asarray(m.vertices);y=v[:,1];w=np.exp(-np.abs((y-TY)/.0135)**2.6);u=np.array([ES(uy_) for uy_ in np.interp(y,ES(np.linspace(0,1,400))[::-1,1],np.linspace(0,1,400)[::-1])]);d=v-u;d/=np.linalg.norm(d,axis=1,keepdims=True)+1e-9
    n=vn(v,190,4)+.6*vn(v,420,7);out=np.clip(d@np.array([.80,.0,.25])+.55,0,1.2);v=v+d*((.0008+.0056*out+.0019*n)*w*k)[:,None];q=trimesh.Trimesh(v,m.faces,process=False);return q
TUM=tumour()
def ttex(ids,g=1.):
    """pale rough growth on the gullet, sick glands"""
    def f(i,X,N,v):
        if i==ids[0]:
            w=np.exp(-np.abs((X[...,1]-TY)/.0135)**2.6);n=vn(X,300,9)+.7*vn(X,700,11);out=np.clip(X[...,0]*0+(X-np.stack([np.full(X.shape[:2],TC[0]),X[...,1],np.full(X.shape[:2],TC[2])],-1))@np.array([.8,0,.25])*90+.6,0,1);k=(w*(.35+.65*out)+.10*n)>.42;b=bb(*v.shape);a=pal(np.where(k,v+.07*n-.10*(n<-.55),v),PL['eso'],b);q=pal(np.clip(v*.95+.10*n+.02,0,.99),PL['tum'],b);a=np.where(k[...,None],q,a);e=k&~(cv2.erode(k.astype(np.uint8),np.ones((3,3)))>0);a[e]=(110,30,50);sp=k&(vn(X,520,21)>.95);a[sp]=(150,48,70);return v,a.astype(np.uint8)
        if i in ids[1:]:
            j=ids.index(i)-1;q=np.clip(g*5-j*.8,0,1);n=vn(X,420,5+j);k=(n*.35+.5)<q*1.1-.05 if q>0 else np.zeros(v.shape,bool);b=bb(*v.shape);a=pal(v+.05*n,PL['node'],b);s=pal(v+.09*vn(X,800,3),PL['sick'],b);return v,np.where(k[...,None],s,a).astype(np.uint8)
        return None
    return f
PL['sick']=hx('1c0628 3e1048 6a1e66 98327e c4528e e47ca0 f8b0b8 ffe0dc');PL['node']=hx('26301c 45562c 6a7c40 929e58 b8bc78 dad89e f4f0ca')
def full(R,c,ext,w,h,g=None,tum=True,brain=False,cut=False,aon=14,lar=True,sh=True):
    A=G('bv.glb','ascending_aorta|aortic_arch|descending_aorta|left_subclavian_artery_a|left_common_carotid_artery_a|brachiocephalic_artery_a') if cut else AOR
    P=[(cat(A),PL['aor'],.4),(cat(TRC+BRO),PL['trc'],.25),(cat(TRR+BRR),PL['ring'],.3),(TUM if tum else ESO,PL['eso'],.35)]
    ids=[3 if tum else -5]
    if lar:P.append((cat(LAR),PL['lar'],.25))
    if brain:P.append((cat([m for n,m in O._load('brain') if 'atrium' not in n]),PL['brain'],.2))
    if g is not None:
        for m in nodes(max(0,(g-.4)/.6)):ids.append(len(P));P.append((m,PL['node'],.3))
    d=scene(P,R,c,ext,w,h,aol=.02,aon=aon,edge=.004 if ext<.2 else .006,shadow=sh,tex=ttex(ids,min(1,(g or 0)/.4)));d['z']=((d['X']-np.array(c))@R.T)[...,2].astype('f4');d['z'][~d['m']]=-9;d['ids']=ids
    return {k:d[k] for k in('im','m','z','pid','ids')}
def wr(S,r,R,c,ext,w,h):
    q=wire(S,r,R,c,ext,w,h);k=q['m'];uu=q['u'][k];t=S(uu,1);t/=np.linalg.norm(t,axis=1,keepdims=True);vw=np.array([0,0,1.])@R;b=np.cross(t,vw);b/=np.linalg.norm(b,axis=1,keepdims=True)+1e-9;np_=np.zeros(k.shape,'f4');N=q['N'][k]@R;np_[k]=(N*b).sum(1);lit=np.zeros(k.shape,'f4');lit[k]=np.clip(q['N'][k]@LK,0,1);ys,xs=np.nonzero(k);x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1;s=np.s_[y0:y1,x0:x1];return dict(o=(x0,y0),m=k[s],u=q['u'][s],z=q['z'][s],np=np_[s],lit=lit[s])
def ghost(R,c,ext,w,h):
    I,t,N,P=cast(G('hra/skinm.glb')[0],R,np.array(c,float),ext,w,h);k=t>=0;X=P@R+np.array(c,float);return dict(m=k,rim=np.where(k,(1-N[...,2]),0).astype('f4'),lit=np.where(k,np.clip(N@LK,0,1),0).astype('f4'),Y=X[...,1].astype('f4'))
def sv(n,d):pickle.dump(d,open(OUT+n+'.pkl','wb'),4);print(n,round(time.time()-T0),flush=True)
def look(n,d,bg=(60,30,70),k=1.):
    a=d['b']['im'].copy();a[~d['b']['m']]=bg
    for w_,cc in((d['w'],(255,220,120)),(d.get('tr'),(170,130,90))):
        if w_ is None:continue
        x,y=w_['o'];h,w=w_['m'].shape;s=np.s_[y:y+h,x:x+w];v=w_['m']&(w_['z']>d['b']['z'][s]);r=a[s];r[v]=(np.array(cc)*(.4+.6*w_['lit'][...,None]))[v]
    cv2.imwrite(TT+n+'.png',cv2.resize(a[...,::-1],None,fx=k,fy=k,interpolation=0))
VIEWS=dict(map=dict(yaw=-24,c=(.006,.672,.0),ext=.52,w=440,h=1100),hook=dict(yaw=-40,c=(.012,.566,.0),ext=.135,w=360,h=600),box=dict(yaw=-34,c=(.003,.648,.030),ext=.088,w=330,h=560),node=dict(yaw=-27,c=(.0155,.5865,-.004),ext=.090,w=330,h=560),small=dict(yaw=-24,c=(.006,.672,.0),ext=.52,w=300,h=520),tor=dict(yaw=-8,c=(.0,.60,.0),ext=.78,w=330,h=572))
def V(n):v=VIEWS[n];return dict(R=nview(v['yaw'],4),c=v['c'],ext=v['ext'],w=v['w'],h=v['h'])
PL['tum']=hx('3a1020 6c2c40 9c5a60 c48c80 e2b8a0 f6dcc4 fff4e4')
if __name__=='__main__':
    T0=time.time()
    for n in sys.argv[1:]:
        A=V(n);pr=proj(**A);rr={'map':.0019,'small':.0026,'tor':.0030}.get(n,.0015);mk=lambda S,g=None:wr(S,rwire(g) if g is not None else (lambda u:(rr,rr)),**A)
        d=dict(road=pr(RS(np.linspace(0,1,400))),pts={k:pr(q)[0] for k,q in dict(tum=TC,box=(.002,.655,.045),arch=(.014,.555,.0),end=RS(1.),hook=RS(.685)).items()},nod=np.array([pr(side(u,s*.0035))[0] for u,s,_ in UN]))
        if n=='node':
            gs=np.linspace(0,1,14);d['st']=[(full(**A,g=g,cut=True,sh=False),mk(RS,max(0,(g-.4)/.6))) for g in gs];d['b'],d['w']=d['st'][-1];sv(n,d);look('node1',d);d['b'],d['w']=d['st'][0];look('node0',d);d['b'],d['w']=d['st'][7];look('node7',d);continue
        d['b']=full(**A,g=1. if n=='tor' else (.0 if n in('map','small') else None),brain=n in('map','small'),tum=n in('map','small','tor'),aon=12)
        if n in('map','small','tor'):d['bs']=full(**A,g=1.,brain=n in('map','small'),aon=12) if n in('map','small') else None;d['g']=ghost(**A)
        d['w']=mk(RS);d['tr']=mk(TRUNK) if n in('map','small','hook') else None;sv(n,d);look(n,d)
