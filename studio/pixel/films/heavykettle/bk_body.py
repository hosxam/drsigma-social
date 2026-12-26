"""her on the stairs, her arms that won't stay up, and the muscle map (same body, same clothes as a ghost)"""
from her_geo import *
OUT='/home/claude/px/vid/heavykettle/'
Q['terra']=hx('060e2a 0c1a46 142a66 1e3e8a 2c56aa 4272c4 6090d8 86aee6 b0ccf2 daE8fa ffffff');Q['ivory']=hx('1a2416 2c3c24 445a38 5e7850 7a956a 98b086 b4c8a2 ccdcbc e0ebd4 f1f6ea ffffff')
Q['wall']=hx('2a1420 40202e 5a2e3c 78404a 965656 b07064 c68c78 d8a890 e8c4ac f4dcc8 fcf0e4');Q['step']=hx('1a1a2a 2a2c42 3e4460 566080 7280a0 90a0ba b0bed0 ccd6e0 e2e8ec f2f4f6 ffffff');T='t' in sys.argv;AO=5 if T else 14
CH=hx('0a0a10 1a1a26 2b2b3a 3f3f52 5a5a70 7e7e94 a8a8ba')
RI,TR=.175,.29;SX=-.62
_m0=mother
def mother(P,ph=None,amp=0.):
    P2=dict(dict(sc=.95,sx=.86),**P);m=RAW['g_tun'];c=m.triangles_center;q=trimesh.Trimesh(m.vertices,m.faces[(c[:,1]>.40)&(np.abs(c[:,0])<.27)],process=False);q.remove_unreferenced_vertices();v=np.array(q.vertices,float);w=ss_(-v[:,1],-.57,-.44)*(np.abs(v[:,0])<.21);v[:,2]=-.015+(v[:,2]+.015)*(1-.42*w);v[:,0]*=1-.10*w;return _m0(P,ph,amp)+[(trimesh.Trimesh(poser(P2)(v,'g_tun'),q.faces,process=False),v,Q['terra'],'cloth','yoke')]
def stairs(n=8):
    P=[(cat(*[BX(SX+i*TR,3.,FL-.9 if i==0 else FL+(i-1)*RI,FL+i*RI,-.62,.36) for i in range(n)]),None,Q['step'],'wall','step'),(cat(*[BX(SX+i*TR-.02,SX+i*TR+.05,FL+i*RI-.03,FL+i*RI+.004,-.62,.37) for i in range(n)]),None,Q['wood'],'wood','nose'),(BX(-3,3,FL-1,3,-.75,-.62),None,Q['wall'],'wall','wall')]
    a=(SX-.9,FL-.55+.93,.25);k=RI/TR;b=(SX+2.4,a[1]+3.3*k,.25);P.append((cyl(a,b,.030),None,Q['wood'],'gloss','rail'));P.append((cat(*[cyl((SX+i*TR+.15,FL+i*RI,.25),(SX+i*TR+.15,a[1]+(i*TR+1.05)*k,.25),.013) for i in range(-1,n)]),None,Q['cream'],'x','post'));return P
CAMS=camera(-14,9,205,(-.02,.02,0))
def climb(q):
    """q 0 both feet down .. 1 the heavy step nearly made"""
    x0=SX+TR*1.5;y0=RI*2+.0;P=dict(rroot=(0,90,0),waist=(3+5*q,0,0),neck=(10+10*q,0,0),shR=(-56-6*q,0,4),elR=(-26+6*q,0,0),shL=(8-18*q,0,-10),elL=(-14,0,0),root=(x0-.17+.10*q,FL+RI+.87-.02+.055*q,.02))
    M=mother(P,.25,.55*(.35+q));fx=x0+.12;s=[ball((x0-.15,FL+RI+.036,-.07),(.12,.036,.044)),ball((x0-.15+.29*q,FL+RI+.04+(RI+.02)*ss_(np.array(q),0,.55)-.02*ss_(np.array(q),.7,1.),.10),(.12,.036,.044))]
    return render(stairs()+M+[(m,None,CH,'x','shoe') for m in s],CAMS,aon=AO,aol=.22,edge=.02)
CAMH=camera(16,4,300,(0,.60,0))
def arms(k):
    """k 1 = both hands up at her head, 0 = down"""
    L=lambda a,b:tuple(lp(x,y,k) for x,y in zip(a,b));P=dict(rroot=(0,0,0),neck=(4+6*(1-k),0,0),shL=L((-4,0,-22),(-120,0,-6)),shR=L((-4,0,22),(-120,0,6)),elL=L((-16,0,0),(-110,-60,0)),elR=L((-16,0,0),(-110,60,0)),root=(0,0,0))
    d=render(mother(P,None,0.),CAMH,aon=AO,aol=.12,edge=.02);faceit(d,1.,0.,who='fskin');z=proj(CAMH,poser(P)(np.array([[-.40,.0,.03],[.40,.0,.03]]),'h_x')*np.array([1,1,1]));return dict(im=d['im'],m=d['m'],h=[tuple(map(float,q[:2])) for q in z])
MU=hx('1e0408 3c0a10 60121a 861c22 a82c2c c44438 da6650 ea8c74 f4b29c fcd8ca ffffff')
def muscles():
    P=dict(shL=(-3,0,-4),shR=(-3,0,4),elL=(-8,0,0),elR=(-8,0,0));CM=camera(0,0,265,(0,.02,0));P.update(sc=.95,sx=.86)
    d=render(mother(P,None,0.),CM,aon=AO,aol=.15,edge=.02);faceit(d,1.,0.,who='fskin');o=dict(body=(d['im'],d['m']));f=poser(P)
    def cutm(sel,off):m=SKN;c=m.triangles_center;q=trimesh.Trimesh(m.vertices+m.vertex_normals*off,m.faces[sel(c)],process=False);q.remove_unreferenced_vertices();v=np.asarray(q.vertices,float);return v,q.faces
    A=[]
    for nm,sel in(('sh',lambda c:(np.abs(c[:,0])>.120+.9*np.clip(.50-c[:,1],0,1)*.35)&(c[:,1]>.385-.0*c[:,0])&(c[:,1]<.60)&(np.abs(c[:,0])<.262)),('hip',lambda c:(np.abs(c[:,0])>.050+.22*np.clip(c[:,1]+.06,0,1))&(np.abs(c[:,0])<armb(c[:,1])-.01)&(c[:,1]>-.27)&(c[:,1]<.175))):
        v,F=cutm(sel,-.004);A.append((trimesh.Trimesh(f(v,'h_x'),F,process=False),v,MU,'x',nm))
    d=render(A,CM,aon=AO,aol=.08,edge=.012);r=d['A'];x,y,z=np.abs(r[...,0]),r[...,1],r[...,2];sh=y>.3
    an=np.where(sh,np.arctan2(x-.215+z*.8,.62-y)*26,(x-.10+.25*np.clip(y,-.4,.1)*.35+z*.35)*230+3*np.sin(y*9));w=np.sin(an);im=d['im'].astype(float);im[w>.62]*=.66;im[w<-.72]=im[w<-.72]*1.12+16
    im[(np.abs(np.sin(an*.31+.6))<.10)&d['m']]*=.55;BB=np.tile(B8+.5,(66,38))[:520,:300];fd=np.where(sh,ss_(y,.385,.425),ss_(y,-.27,-.17)*ss_(-y,-.175,-.11))>BB;mk=d['m']&fd;im[~mk]=0;o['mus']=(np.clip(im,0,255).astype(np.uint8),mk,np.array(['sh','hip',''])[d['pid']]=='sh');return o
if __name__=='__main__':
    t=time.time();o={};N=(0,.5,1) if T else np.linspace(0,1,9);w=sys.argv[1];p=OUT+'a/body%s.pkl'%('_t' if T else '')
    if os.path.exists(p):o=pickle.load(open(p,'rb'))
    if 's' in w:o['stair']=[climb(float(q))['im'] for q in N];print('s',time.time()-t,flush=True)
    if 'h' in w:o['arms']=[arms(float(q)) for q in N];print('h',time.time()-t,flush=True)
    if 'm' in w:o['mus']=muscles();print('m',time.time()-t,flush=True)
    pickle.dump(o,open(p,'wb'))
    if T:show([(a,None) for a in o['stair']]+[(a['im'],a['m']) for a in o['arms']]+[o['mus']['body'],o['mus']['mus'][:2]],OUT+'t/body.png',k=1)
