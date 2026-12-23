"""the clinic bed: girl propped up under a blanket, her father beside her, drip stand"""
from car import *
Q.update(wallp=hx('1c1024 2e1c3a 442c52 5c406a 745882 8c7298 a48eae bcaac4 d4c6d8 e8dee8 f8f4f8'),lino=hx('0a1a22 10282f 183a42 244e56 34666c 4a7e82 66989a 88b2b0 aeccc8 d4e4e0 f4faf8'),blank=hx('2c0c1c 4c1830 6e2846 903e5c b25a72 cc7a8a e09ca4 eebcbe f8d8d6 fdeeec ffffff'),linen=hx('38405c 525c7a 707c98 909cb4 aeb8cc c8d0de dde4ec ecf0f5 f8fafc ffffff ffffff'))
SITB=dict(SITC,root=(0,0,0),hipL=(-84,0,-7),hipR=(-84,0,7),knL=(10,0,0),knR=(10,0,0),anL=(0,0,0),anR=(0,0,0),waist=(-14,0,0),neck=(12,0,0),shL=(-16,0,-10),shR=(-16,0,10),elL=(-44,-34,0),elR=(-44,34,0))
def cloth_over(P):
    P1=ks(P);m=cat(pose('h_trou',P1,Q['dress'],'x')[0],pose('h_boot',P1,Q['dress'],'x')[0]);I=RayMeshIntersector(m);nx,nz=90,110;x=np.linspace(-.37,.37,nx);z=np.linspace(.07,.72,nz);G=np.stack(np.meshgrid(x,z,indexing='ij'),-1);o=np.stack([G[...,0].ravel(),np.full(nx*nz,.6),G[...,1].ravel()],1);t=I.intersects_first(o,np.tile([0,-1.,0],(len(o),1)));y=np.full(len(o),-.085);h=t>=0;a,b,c=[m.vertices[m.faces[t[h]]][:,i] for i in range(3)];n=np.cross(b-a,c-a);y[h]=o[h,1]-np.einsum('ij,ij->i',o[h]-a,n)/np.where(np.abs(n[:,1])<1e-9,1e-9,n[:,1])
    y=np.clip(y.reshape(nx,nz),-.085,.062);from_=gaussian_filter(y,2.);from scipy.ndimage import grey_dilation;y=gaussian_filter(np.maximum(grey_dilation(y,(5,5)),-.085),(3,5))+.018;r=vn(np.stack([G[...,0]*9,G[...,1]*7,0*G[...,0]],-1),1.,4);y+=.007*r+.0022*np.sin(G[...,1]*46+4*r)
    e=ss_(np.abs(G[...,0]),.31,.37);y=y-e*.16;V=np.stack([G[...,0]-np.sign(G[...,0])*e*.02,y,G[...,1]],-1);i=np.arange(nx*nz).reshape(nx,nz);a,b,c,d=i[:-1,:-1].ravel(),i[:-1,1:].ravel(),i[1:,:-1].ravel(),i[1:,1:].ravel();F=np.concatenate([np.stack([a,b,c],1),np.stack([b,d,c],1)]);m=trimesh.Trimesh(V.reshape(-1,3),F,process=False)
    hem=grid(lambda u,v:(np.interp(u,np.linspace(0,1,nx),V[:,0,0]),np.interp(u,np.linspace(0,1,nx),V[:,0,1])+.012*math.sin(v*math.pi)+.004,.045+v*.05),60,6);return [(m,None,Q['blank'],'cloth','blanket'),(hem,None,Q['linen'],'cloth','hem')]
def bedm():
    o=[(rbox(-.36,.36,-.20,-.075,-.30,.80,.05,5),None,Q['linen'],'cloth','matt'),(tilt(rbox(-.36,.36,-.16,.50,-.26,-.15,.045,5),-17),None,Q['linen'],'cloth','backr'),(tilt(rbox(-.27,.27,.14,.50,-.19,-.075,.055,5),-17),None,Q['pad'],'cloth','pillow')]
    o.append((cat(rbox(-.38,.38,-.27,-.20,-.34,.84,.02,3),*[cyl((s*.41,.02,-.05),(s*.41,.02,.42),.013) for s in(-1,1)],*[cyl((s*.41,.02,z),(s*.41,-.24,z),.010) for s in(-1,1) for z in(-.05,.11,.27,.42)]),None,Q['steel'],'gloss','frame'));return o
def room2():
    zb=-.95;P=[(BX(-1.6,1.6,-.72,-.66,-1.2,1.6),None,Q['lino'],'floor','floor')];w=(.18,.86,.42,1.12);P.append((cat(BX(-1.6,w[0],-.02,1.7,zb-.08,zb),BX(w[1],1.6,-.02,1.7,zb-.08,zb),BX(w[0],w[1],-.02,w[2],zb-.08,zb),BX(w[0],w[1],w[3],1.7,zb-.08,zb)),None,Q['wallp'],'wall','wall'));P.append((BX(-1.6,1.6,-.7,-.02,zb-.08,zb),None,Q['lino'],'wall','dado'));P.append((BX(-1.6,1.6,-.045,.005,zb,zb+.02),None,Q['cream'],'x','rail'))
    P.append((cat(BX(w[0]-.04,w[0],w[2]-.04,w[3]+.04,zb-.03,zb+.02),BX(w[1],w[1]+.04,w[2]-.04,w[3]+.04,zb-.03,zb+.02),BX(w[0],w[1],w[2]-.04,w[2],zb-.03,zb+.04),BX(w[0],w[1],w[3],w[3]+.04,zb-.03,zb+.02),BX((w[0]+w[1])/2-.012,(w[0]+w[1])/2+.012,w[2],w[3],zb-.03,zb)),None,Q['cream'],'x','win'))
    r=np.random.default_rng(3);st=[]
    for x,y,s in((-.62,.62,.05),(-.40,.86,.035),(-.75,.95,.04),(-.22,.60,.03)):st.append(ball((x,y,zb+.005),(s,s,.012)))
    P.append((cat(*st),None,Q['must'],'flatc','dots'));return P
def drip(P,arm=True):
    x,z=-.31,-.44;o=[(cat(cyl((x,-.66,z),(x,1.02,z),.011),cyl((x-.10,1.02,z),(x+.10,1.02,z),.008)),None,Q['steel'],'gloss','pole')];b=rbox(x-.085,x+.085,.70,.98,z-.02,z+.04,.03,4);o.append((b,None,Q['scrub'],'gloss','bag'));o.append((cat(BX(x-.055,x+.055,.76,.90,z+.036,z+.044)),None,Q['white'],'x','lab'));o.append((cyl((x,.60,z+.01),(x,.68,z+.01),.018),None,Q['pad'],'gloss','cham'))
    if arm:
        P1=ks(P);f=poser(P1);q=lambda y,d=0.:f(np.array([[-(.355-.030*(y-.05)/.1),y,0.],]*2),'h_skinc')[0];a,b=q(.06),q(.13);o.append((cyl(a,b,.026,18),None,Q['linen'],'cloth','band'));c=(a+b)/2+np.array([0,.018,.022])
        pts=bez3([np.array([x,.60,z+.01]),np.array([x+.0,.20,z+.05]),np.array([-.40,.02,.05]),np.array([-.27,.16,.20]),c]);o.append((cat(*[cyl(p,r,.0055,8) for p,r in zip(pts[:-1],pts[1:])]),None,Q['white'],'gloss','line'))
    return o
def bez3(P,n=28):
    t=np.linspace(0,1,n)[:,None];Q_=[np.repeat(p[None],n,0) for p in P]
    while len(Q_)>1:Q_=[a*(1-t)+b*t for a,b in zip(Q_,Q_[1:])]
    return Q_[0]
BC=camera(20,13,292,(.03,.31,.05));FB_=lambda:camera(12,5,960,tuple(toworld(SITB,np.array([[0,7.05,.6]]))[0]+np.array([0,-.015,0])))
DB=dict(rroot=(0,-52,0),root=(.63,-.10,.0),hipL=(-84,0,-6),hipR=(-84,0,6),knL=(80,0,0),knR=(80,0,0),waist=(10,0,0),neck=(6,-6,0),sc=.95,sx=.93,shL=(-20,0,-8),shR=(-46,0,4),elL=(-50,-30,0),elR=(-30,10,0))
def yellow(im,d):
    nm=np.array(d['names']+['']);pn=nm[d['pid']];k=np.isin(pn,('k_face','k_body','skin'))&(d['pid']<d['names'].index('blanket'));f=im.astype(float);g=(f@np.array([.3,.59,.11]))[...,None];f[k]=(f*np.array([.84,.88,.56])+g*np.array([.20,.16,.02])+np.array([6,6,0]))[k];e=pn=='k_eye';wh=e&(f.min(-1)>120);f[wh]=np.array([250,218,92]);return f.clip(0,255).astype(np.uint8)
def girlB(P,f,jaun=False,drp=True,cam=BC,dad=True,far=True):
    ps=kidc(P,**f)+cloth_over(P)+bedm()+(drip(P) if drp else [])+(room2() if far else [])+(man(DB,'dadsh','jean') if dad else []);q=go(ps,cam,f,P,dad=dad)
    if jaun:q['im']=yellow(q['im'],q)
    return q
ST=dict(
 ok=[(dict(SITB,neck=(10,4*s,3*s)),dict(lid=l,jaw=0.,smile=.85,gaze=(.10,.02),red=.45)) for s,l in((0,-.33),(1,-.33),(-1,-.33),(0,1.))],
 ill=[(dict(SITB,neck=(18+3*s,10,13+s),waist=(-16,0,2)),dict(lid=l,jaw=0.,smile=-.25,gaze=(-.12,-.10),red=.05,up=-1)) for s,l in((0,.12),(1,.28),(1.6,1.))])
if __name__=='__main__':
    if sys.argv[1]=='t':
        o=[]
        for n,j in(('ok',0),('ill',1)):
            P,f=ST[n][j and 0]
            for c in(BC,FB_()):q=girlB(P,f,n=='ill',cam=c,drp=n=='ok',dad=c is BC,far=True);o.append((q['im'],q['m']))
        show(o,'/home/claude/px/vid/silentshield/ref/cl.png',1.6)
    else:
        o={}
        for n in('ok','ill'):
            for c,cam in(('B',BC),('F',FB_())):
                o[n+c]=[]
                for P,f in ST[n]:
                    q=girlB(P,f,n=='ill',cam=cam,drp=n=='ok',dad=cam is BC);o[n+c].append(q['im']);print(n,c,flush=True)
                o['win'+c]=~q['m']
        q=girlB(*ST['ok'][0],drp=False);o['nodrip']=[q['im']]
        for P,f in ST['ok'][1:]:o['nodrip'].append(girlB(P,f,drp=False)['im'])
        h=proj(BC,np.array([-.31,.60,-.43]));o['cham']=h[:2];dump('clinic',o)
