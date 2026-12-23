import sys;sys.path.insert(0,'/home/claude/px/vid/fadingvolume')
import bb;from bb import *
import kid0
kid0.KA=.62;bb.HSC2=1.38;tod.HSC=1.38
_o=scb
def scb2(b,l=1.,r=1.):
    if b.startswith(('spine','root')):return np.diag([.80,.60,.90])
    if b.split('.')[0].startswith(('wrist','metac','finger')):return np.eye(3)*.72
    return _o(b,l,r)
boy.scb=scb2
PAL[HAIR]=hx('080406 120a0c 1e120f 2c1b16 40281e 5a3a2a 7a5240')
def hb3(V):
    K.WHO='boy';x,y,z=V0.T;c=V0[FB].mean(1);aa=np.degrees(np.arctan2(np.abs(c[:,0]),c[:,2]-.05));k=c[:,1]+.018*np.sin(c[:,0]*27)*(c[:,2]>.5)>np.interp(aa,*K.HL['boy']);k&=~((np.abs(c[:,0])>.80)&(c[:,1]<7.52)&(c[:,2]>-.40)&(c[:,2]<.35));k&=~((np.abs(c[:,0])>.665)&(c[:,1]<7.43)&(c[:,2]>-.2)&(c[:,2]<.85))
    q=trimesh.Trimesh(V,FB,process=False);cu=vn(V0,7.,3)+.6*vn(V0,13.,4);off=.06+.12*ss(y,7.1,8.0)+.05*cu;P=V+np.asarray(q.vertex_normals)*off[:,None];f=FB[k];u,i=np.unique(f,return_inverse=True);m=trimesh.Trimesh(P[u],i.reshape(-1,3),process=False).subdivide();w=np.asarray(m.vertices);m=trimesh.Trimesh(w+np.asarray(m.vertex_normals)*(.030*vn(w,11.,8))[:,None],m.faces,process=False);trimesh.smoothing.filter_laplacian(m,lamb=.5,iterations=2);return m
boy.hairb=hb3
CUP_=70;PHN,PHC,PHB=71,72,73
PAL.update({PHN:hx('240408 4c0a12 80141c b4242a dc4038 f46c54 fca484 ffdcc4'),PHC:hx('08080e 14141e 22222e 343442 4c4c5e 707084'),PHB:hx('1c2430 3a4656 647486 94a4b4 c2ced8 e8eef2 ffffff')})
def phones(S,I):
    """audiometry headphones: cushions over both ears, band over the crown"""
    Rh=I['RW']['head'];hh=I['HD']['head'];hp=BN['head'][0];tf=lambda v:tod.HSC*(np.asarray(v)-hp)@Rh.T+hh
    X=XE;Y=7.12;Z=-.02
    th=np.linspace(-.05,np.pi+.05,60);C=np.stack([(X+.17)*np.cos(th)*np.where(1,1,1),7.25+1.60*np.clip(np.sin(th),0,1)**.9,np.full(60,Z)],1);S.tube(tf(C)*[1,-1,1],.10*tod.HSC,72,k=14)
    a=np.linspace(.35,np.pi-.35,40);C=np.stack([(X+.10)*np.cos(a),7.25+1.52*np.sin(a)**.9,np.full(40,Z)],1)
    for dz in(-.10,0,.10):S.tube(tf(C+[0,0,dz])*[1,-1,1],.12*tod.HSC,72,k=12)
    for s in(1,-1):
        for c,r,p in((X+.10,(.16,.47,.43),72),(X+.26,(.15,.41,.37),71),(X+.40,(.05,.26,.23),73)):
            e=trimesh.creation.icosphere(4);v=np.asarray(e.vertices);v=np.sign(v)*np.abs(v)**.8*np.array(r)+np.array([s*c,Y,Z]);S.add(tf(v)*[1,-1,1],e.faces,np.c_[v,np.zeros(len(v))],p)
def fixp(a,scale):
    """colour the props"""
    return a
_sb=boy.shadeB
def shadeB2(q,scale,**k):
    d=_sb(q,scale,**k);pt=q['part'];v=d['v'].astype(float)/255;b=light(q['N'],q['ao'],None,.35,.18,.56)
    kk=q['m']&(d['pid']==255);d['pid'][kk]=SK;v[kk]=light(q['N'],q['ao'],None,.10,.20,.56)[kk]
    kk=(pt==9)&(d['pid']==OUTL)&~edges(q['P'],q['m'],.42*scale);d['pid'][kk]=SK;v[kk]=light(q['N'],q['ao'],None,.10,.20,.56)[kk]*.9
    AA=q['A'];kk=(pt==3)&(d['pid']==HAIR)&(np.abs(AA[...,0])>.80)&(AA[...,1]<7.95);d['pid'][kk]=SK;v[kk]=light(q['N'],q['ao'],None,.10,.20,.56)[kk]
    kk=np.isin(d['pid'],(K.MOU,K.TON));d['pid'][kk]=SK;v[kk]=.22
    for p in(71,72,73):kk=pt==p;d['pid'][kk]=p;v[kk]=b[kk]
    e=edges(q['P'],q['m'],.07*scale)&np.isin(pt,(71,72,73));d['pid'][e]=OUTL;d['v']=(np.clip(v,0,1)*255).astype(np.uint8);return d
boy.shadeB=shadeB2
h_=hb(kid0.head(0,0));vv=np.asarray(h_.vertices);k=np.abs(vv[:,1]-7.12)<.3;XE=.90
clean=lambda a:dict(im=a['im'],m=a['m'],pt=a['pt'])
def crop(a):
    ys,xs=np.nonzero(a['m']);y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1;h,w=a['m'].shape;return dict(im=a['im'][y0:y1,x0:x1],m=a['m'][y0:y1,x0:x1],o=(x0-w/2,y0-h/2))
RB_=rot(168,9);RF=rot(-20,8);CC=(0,2.1,.7)
if __name__=='__main__':
    q=int(sys.argv[1]);t=time.time();D={};print('XE',XE)
    def go(n,P,*a,**k):D[n]=shot(P,*a,aon=q,**k);D[n].pop('q');D[n].pop('A');D[n]=clean(D[n]);print(n,round(time.time()-t,1),flush=True)
    S0=dict(SIT);U=lambda **k:dict(S0,**k)
    TN=[0,-22,-48,-74,-96] if q>6 else [0,-96]
    for i,y in enumerate(TN):go('b%d'%i,U(head=(y,10-9*i/len(TN),0),spine=(8,-14*i/max(1,len(TN)-1),0)),RB_,36,CC,320,360)
    up=dict(uaL=(.30,-.10,.95),laL=(-.05,.35,.93),haL=((-.1,.5,.85),(.6,.6,-.4)),uaR=(-.30,-.10,.95),laR=(.05,.35,.93),haR=((.1,.5,.85),(-.6,.6,-.4)),curlL=10,curlR=10)
    for n,k,l,s in(('f0',dict(head=(0,8,0)),0,.0),('f0c',dict(head=(0,8,0)),1,.0),('f1',dict(head=(-6,-6,3),**up),0,.95),('f1c',dict(head=(-6,-6,3),**up),1,.95)):go(n,U(**k),RF,36,CC,320,360,lid=l,smile=s)
    hy=6.9
    for n,l,s,e in(('p0',0,.35,phones),('p0c',1,.35,phones)):go(n,U(head=(4,0,0)),rot(-16,3),56,(0,4.3,.4),300,480,lid=l,smile=s,extra=e);go('q'+n[1:],U(head=(4,0,0)),rot(-16,3),43,(0,4.6,.4),300,300,lid=l,smile=s,extra=e)
    if q>6 or 1:
        S,I=kid(U(head=(0,2,0)),rolled=0.);e=(V0[:,0]>.86)&(V0[:,1]>6.75)&(V0[:,1]<7.45)&(np.abs(V0[:,2])<.5);EC=I['V'][e].mean(0);print('EC',EC)
        go('ear',U(head=(0,2,0)),rot(-86,2),92,(0,EC[1]+.35,EC[2]+.45),300,520)
        go('ear2',U(head=(0,2,0)),rot(-86,2),270,(0,EC[1],EC[2]+.05),300,520)
    pickle.dump(D,open('/home/claude/px/vid/fadingvolume/a/boy%s.pkl'%('' if q>6 else 'd'),'wb'))
    r=[]
    for n in list(D):a=np.where(D[n]['m'][...,None],D[n]['im'],100).astype(np.uint8);b=np.full((520,320,3),100,np.uint8);b[:a.shape[0],:a.shape[1]]=a;r.append(b)
    while len(r)%5:r.append(r[0]*0)
    cv2.imwrite('/home/claude/px/vid/fadingvolume/p.png',np.concatenate([np.concatenate(r[i:i+5],1) for i in range(0,len(r),5)],0)[...,::-1])
