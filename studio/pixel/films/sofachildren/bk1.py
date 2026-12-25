from set import *
import gc
from scipy.ndimage import gaussian_filter as gf
def save(n,o):pickle.dump(o,open(ME+f'a/{n}.pkl','wb'),4);print('saved',n,round(time.time()-t0,1),flush=True)
def look(n,L,k=2):cv2.imwrite(ME+f't/{n}.png',cv2.resize(np.concatenate(L,1)[...,::-1],None,fx=k,fy=k,interpolation=0))
QK='q' in sys.argv
AO=6 if QK else 16
def mixP(a,b,k):return mix(a,b,k)
def hook():
    o={};r=bake_room(RC,aon=8 if QK else 24);o['bg']=r['im'];o['kids']=[[sprite_(kidshot(i,RC,j/6,lid=1. if j==3 and i==2 else .05),RC) for j in range(1 if QK else 6)] for i in range(3)];print(time.time()-t0,flush=True)
    b,cb=offer(1.12,.0,waist=(23,0,0),neck=(-6,8,0));R3=np.array([.44,-.04,.02]);mid=lambda P:(ptg(P,R3)+ptg(P,R3*[-1,1,1]))/2;of=cb-mid(b);a=dict(b);a['waist']=(15,0,0);a['neck']=(-2,8,0)
    for n in('shL','shR'):a[n]=tuple(np.array(b[n])+[20,0,0])
    for n in('elL','elR'):a[n]=tuple(np.array(b[n])+[-24,0,0])
    o['man']=[]
    for k in((0,1) if QK else np.linspace(0,1,6)):P=mix(a,b,k);P['twL'],P['twR']=85,-85;o['man'].append(sprite_(rg(P,RC,extra=plate(mid(P)+of),aon=AO),RC))
    save('hook',o);q=o['bg'].copy()
    for i in range(3):q=paste(q,o['kids'][i][0])
    look('hook',[paste(q.copy(),o['man'][0]),paste(q.copy(),o['man'][-1])])
# ---------------------------------------------- hall: he shuffles
HC=camera(-4,10,158,(0,-.05,0))
def hall():
    z=-.62;P=[(BX(-3,3,FL-.09,FL,z-.2,3.5),None,Q['wood'],'x','floor'),(BX(-3,3,-.42,2.6,z-.09,z),None,Q['apr'],'wall','paper'),(BX(-3,3,FL,-.42,z-.09,z+.012),None,Q['cream'],'wall','dado'),(cat(BX(-3,3,-.45,-.40,z,z+.03),BX(-3,3,FL,FL+.10,z,z+.03)),None,Q['wood'],'wood','rail'),(BX(-3,3,FL,FL+.014,-.30,.42),None,Q['wine'],'cloth','rug'),(BX(-3,3,FL,FL+.018,-.22,.34),None,Q['must'],'cloth','rug2'),(BX(-3,3,FL,FL+.022,-.16,.28),None,Q['wine'],'cloth','rug3')]
    for x in(-.86,-.10,.66):P.append((BX(x-.02,x+.42,.42,.98,z,z+.03),None,Q['brass'],'gloss','pf'));P.append((BX(x+.02,x+.38,.46,.94,z,z+.034),None,Q['ivory'],'x','pic'))
    return P
def walkP(q,am=1.):
    s=math.sin(6.283*q);return dict(rroot=(0,82,0),root=(0,-.045+.006*abs(s),0),waist=(25,0,0),neck=(-12+1.5*s,0,0),hipL=(-16-9*s*am,0,-2),hipR=(-16+9*s*am,0,2),knL=(26+7*max(0,s),0,0),knR=(26+7*max(0,-s),0,0),anL=(-8,0,0),anR=(-8,0,0),shL=(4,0,-6),shR=(4,0,6),elL=(-62,-20,0),elR=(-62,20,0),twL=60,twR=-60)
def shuf():
    o={};d=render(hall(),HC,aon=6 if QK else 16,aol=.35,edge=.02,line=(12,10,20));im=d['im'].astype(float);nm=np.array(d['names']+[''])[d['pid']];X=d['X'];x,y,z=X[...,0],X[...,1],X[...,2];h,w=x.shape;b=bb_(h,w)+.5
    p=nm=='paper';c=.155;j=np.floor(y/c);u=((x/c+.5*(j%2))%1-.5)*c;v=(y/c%1-.5)*c;s=np.where(np.floor(x/c+.5*(j%2))%2>0,1,-1);a=u*.80+s*v*.60;bb=-s*u*.60+v*.80;im[p&((a/.018)**2+(bb/.045)**2<1)]*=np.array([.80,.80,.62]);k=nm=='pic';u=(y-.46)/.48;i_=np.floor((x+.9)/.76);im[k]=(hx('f0b070 e88868 a86088 6870a8 88b0c8 d8e8d8')[np.clip(((u+.15*np.sin(x*17+i_*2))*6+(b-.5)*.8).astype(int),0,5)])[k]
    k=np.floor(np.clip(1.2-np.hypot(x-.2,y-.5)/1.5,0,1)*6+b)/6;im=im*(np.array([.62,.60,.78])+k[...,None]*np.array([.50,.42,.20]));im[~d['m']]=(14,10,24);o['bg']=im.clip(0,255).astype(np.uint8)
    def g(d):ys,xs=np.nonzero(d['m']);a,b_,c_,e=ys.min(),ys.max()+1,xs.min(),xs.max()+1;return dict(im=(d['im']*np.array([1.,.97,.98])).clip(0,255).astype(np.uint8)[a:b_,c_:e],m=d['m'][a:b_,c_:e],o=(c_,a))
    o['w']=[g(rg(walkP(j/8,.62),HC,aon=AO)) for j in range(2 if QK else 8)];o['foot']=proj(HC,np.array([(0,FL,0),(1,FL,0)]))[:,:2];save('shuf',o);look('shuf',[paste(o['bg'].copy(),o['w'][0]),paste(o['bg'].copy(),o['w'][-1])])
# ---------------------------------------------- night: the blanket jumps
NC=camera(-14,46,196,(.03,-.40,.02))
def bed():
    o={};BY=-.52;LY=dict(rroot=(-90,0,0),root=(0,BY+.13,.02),sx=.93)
    L=lambda **k:dict(LY,**k);PO=[L(neck=(6,10,0),shL=(-6,0,-8),shR=(-6,0,8),elL=(-20,-20,0),elR=(-20,20,0),hipL=(0,0,-2),hipR=(0,0,2)),
      L(neck=(10,-22,8),shL=(-98,0,-14),elL=(-22,0,0),shR=(-34,0,22),elR=(-80,20,0),hipL=(-34,0,-6),knL=(52,0,0),hipR=(-6,0,6),knR=(8,0,0)),
      L(neck=(12,24,-8),shR=(-104,0,16),elR=(-18,0,0),shL=(-40,0,-26),elL=(-86,-20,0),hipR=(-42,0,8),knR=(60,0,0),hipL=(-4,0,-6),knL=(6,0,0)),
      L(neck=(14,-6,0),shL=(-70,0,-30),elL=(-50,0,0),shR=(-84,0,30),elR=(-44,0,0),hipL=(-26,0,-12),knL=(40,0,0),hipR=(-30,0,12),knR=(46,0,0))]
    def blanket(P):
        nx,nz=74,96;xs=np.linspace(-.66,.66,nx);zs=np.linspace(-.30,1.02,nz);v=np.concatenate([poser(P)(np.asarray(RAW[n].vertices,float),n) for n in('h_trou','h_boot','o_hem')]+[poser(P)(np.array([[0,.1,.1]]),'o_hem')]);Hh=np.full((nz,nx),BY+.0);i=np.clip(((v[:,0]+.66)/1.32*(nx-1)).round().astype(int),0,nx-1);j=np.clip(((v[:,2]+.30)/1.32*(nz-1)).round().astype(int),0,nz-1);np.maximum.at(Hh,(j,i),v[:,1]);Hh=cv2.dilate(Hh,np.ones((7,7)));Hs=gf(Hh,(3.2,3.2))+.028
        X,Z=np.meshgrid(xs,zs);Hs+=.010*np.sin(X*26+Z*9+3*np.sin(Z*5))+.006*np.sin(Z*31-X*12);ed=np.clip((np.abs(X)-.56)/.10,0,1);Hs=Hs-ed*.16;V=np.stack([X,Hs,Z],-1).reshape(-1,3);idx=np.arange(nx*nz).reshape(nz,nx);a,b,c,d=idx[:-1,:-1].ravel(),idx[:-1,1:].ravel(),idx[1:,:-1].ravel(),idx[1:,1:].ravel();m=trimesh.Trimesh(V,np.concatenate([np.stack([a,c,b],1),np.stack([b,c,d],1)]),process=False);R0=np.stack([X,Z*0,Z],-1).reshape(-1,3);return (m,R0,Q['must'],'cloth','blk')
    BG=[(BX(-3,3,FL-.09,FL,-1.6,3.5),None,Q['jean'],'x','floor'),(BX(-3,3,FL,2.6,-1.30,-1.2),None,Q['jean'],'wall','wall'),(cat(rbox(-.70,.70,FL+.12,BY-.14,-1.06,1.10,.04,4),),None,Q['wood'],'wood','bf'),(rbox(-.68,.68,BY-.16,BY,-1.04,1.08,.05,5),None,Q['white'],'cloth','mat'),(rbox(-.72,.72,FL,BY+.52,-1.16,-1.05,.05,5),None,Q['wood'],'wood','hb'),(rbox(-.42,.42,BY-.02,BY+.12,-1.00,-.60,.07,5),None,Q['pyj'],'cloth','pil'),(cat(rbox(.86,1.26,FL,-.42,-1.1,-.7,.02,3)),None,Q['wood'],'wood','tb'),(cat(cyl((1.05,-.42,-.9),(1.05,-.20,-.9),.05,20)),None,Q['aqua'],'gloss','cup'),(flat(cyl((-1.2,FL,.5),(-1.2,FL+.02,.5),.55,50)),None,Q['wine'],'cloth','rug')]
    def nt(d,k=1.):
        X=d['X'];h,w=d['m'].shape;b=bb_(h,w)+.5;q=np.floor(np.clip(1.1-np.hypot(X[...,0]+.1,X[...,2]+.15)/1.25,0,1)*6+b)/6;im=d['im'].astype(float)*(np.array([.36,.40,.66])+q[...,None]*np.array([.36,.42,.46]));im[~d['m']]=(8,8,26);return im.clip(0,255).astype(np.uint8)
    d=render(BG,NC,aon=6 if QK else 16,aol=.35,edge=.02,line=(8,8,24));o['bg']=nt(d);o['f']=[]
    PP=PO if QK else [PO[0],mix(PO[0],PO[1],.55),PO[1],mix(PO[1],PO[2],.5),PO[2],mix(PO[2],PO[3],.5),PO[3],mix(PO[3],PO[0],.6)]
    for P in PP:
        d=paintg(render([q for q in gramps(P,top='pyj',tr='pyj',spec=False) if q[4]!='h_boot']+[blanket(P)],NC,aon=AO,aol=.25,edge=.016,line=(8,8,24)),0.,smile=-.8,shirt=False);quilt(d);d['im']=nt(d);ys,xs=np.nonzero(d['m']);a,b,c,e=ys.min(),ys.max()+1,xs.min(),xs.max()+1;o['f'].append(dict(im=d['im'][a:b,c:e],m=d['m'][a:b,c:e],o=(c,a)))
    save('bed',o);look('bed',[paste(o['bg'].copy(),f) for f in o['f'][:4]])
def quilt(d):
    nm=np.array(d['names']+[''])[d['pid']];k=nm=='blk';A=d['A'];im=d['im'].astype(float);u,v=A[...,0]/.165,A[...,2]/.165;c=(np.floor(u)+np.floor(v))%2;l=(im@np.array([.3,.59,.11]))[...,None]/255
    im[k]=np.where(c[...,None]>0,l*np.array([330,120,130]),l*np.array([290,290,320]))[k];s=k&((np.abs(u-np.round(u))<.05)|(np.abs(v-np.round(v))<.05));im[s]*=.72;im[k&d['e']]=(16,10,30);d['im']=im.clip(0,255).astype(np.uint8);return d
# ---------------------------------------------- week windows
def week():
    WC_=camera(0,6,132,(0,.0,0));o={};w,h=112,104
    def ch():return [(cat(rbox(-.36,.36,-.60,-.12,-.30,.30,.08,4),rbox(-.38,.38,-.30,.62,-.38,-.20,.10,5),rbox(-.50,-.30,-.5,.10,-.30,.34,.08,4),rbox(.30,.50,-.5,.10,-.30,.34,.08,4)),None,Q['wine'],'cloth','ch')]
    B=dict(sx=.93,root=(0,-.05,-.06),hipL=(-84,0,-6),hipR=(-84,0,6),knL=(82,0,0),knR=(82,0,0))
    def news(c):
        m=grid(lambda u,v:(c[0]+(u-.5)*.50,c[1]+(v-.5)*.30,c[2]+.07*abs(u-.5)*2),18,8);return [(m,None,Q['white'],'x','news')]
    c=np.array([0,.20,.36]);S=dict(B,waist=(0,0,0),neck=(8,0,0))
    for s in(1,-1):S=reachg(S,s,c+np.array([s*.24,-.03,.0]),(-20,8,-70,-10),w=.0003)
    for n,P,ex,op in(('sharp0',S,news(c),1.),('sharp1',dict(S,neck=(-2,8,0)),news(c),1.),('lost0',dict(B,waist=(18,0,-8),neck=(24,0,-14),shL=(-14,0,-8),shR=(-14,0,8),elL=(-50,-28,0),elR=(-50,28,0)),[],1.),('lost1',dict(B,waist=(20,0,-9),neck=(28,4,-15),shL=(-14,0,-8),shR=(-14,0,8),elL=(-50,-28,0),elR=(-50,28,0)),[],0.)):
        cam=dict(WC_,c=np.array([0,.49,0]));d=paintg(render(ch()+gramps(P)+ex,cam,w,h,aon=AO,aol=.25,edge=.016,line=(18,8,18)),op)
        if ex:
            nm=np.array(d['names']+[''])[d['pid']];k=nm=='news';X=d['X'];l=k&((X[...,1]*46%1)<.42)&(np.abs(np.abs(X[...,0])-.125)<.095);d['im'][l]=(120,124,136)
        o[n]=dict(im=d['im'],m=d['m'])
    save('week',o);look('week',[np.where(q['m'][...,None],q['im'],np.uint8([250,210,140])) for q in o.values()],3)
# ---------------------------------------------- his daughter sits beside him
DC=camera(-10,16,214,(-.05,.03,-.45))
def dau():
    o={};r=bake_room(DC,aon=8 if QK else 20);o['bg']=r['im']
    M=dict(sx=.93,root=(-.36,SY+.10,-.60),rroot=(0,12,0),hipL=(-84,0,-6),hipR=(-84,0,6),knL=(80,0,0),knR=(80,0,0),waist=(6,0,0),neck=(4,14,0),shL=(-16,0,-7),shR=(-16,0,7),elL=(-52,-30,0),elR=(-52,30,0),twL=70,twR=-70)
    D=dict(root=(.34,SY+.075,-.60),rroot=(0,-20,0),hipL=(-84,0,-5),hipR=(-84,0,5),knL=(80,0,0),knR=(80,0,0),waist=(4,0,0),neck=(8,-22,0),shL=(-14,0,-8),shR=(-14,0,8),elL=(-50,-30,0),elR=(-50,30,0),twL=60,twR=-60)
    pp=dict(dict(sc=.95,sx=.86),**D);tg=ptg(M,(.30,.12,.05),'o_card')+np.array([.02,.045,.02]);from scipy.optimize import minimize as mz
    f=lambda a:900*((poser(dict(pp,shR=(a[0],0,-a[1]),elR=(a[2],-a[3],0)))(np.array([[-.44,-.05,.02]]*2),'h_skinc')[0]-tg)**2).sum()+.0003*((a-np.array((-30,-10,-40,10)))**2).sum();a=mz(f,(-30,-10,-40,10),method='Nelder-Mead',options=dict(maxiter=1500));print(a.x.round(0),a.fun);D['shR']=(a.x[0],0,-a.x[1]);D['elR']=(a.x[2],-a.x[3],0)
    o['man'],o['dau']=[],[]
    for j in range(1 if QK else 4):
        s=(0,1,0,-1)[j];o['man'].append(sprite_(quilt(rg(dict(M,neck=(4+2*s,14+3*s,0),waist=(6+.8*s,0,0)),DC,aon=AO,extra=[seatloft(dict(M),Q['must'],'blk',(.37,.875),gr=.050)])),DC));d=render(lady(dict(D,neck=(8+2*s,-22,1.5*s))),DC,aon=AO,aol=.25,edge=.016,line=(18,8,18));d=mface(d,.9,.15,(-.2,-.05));d['m']=d['pid']>=0;o['dau'].append(sprite_(d,DC))
    save('dau',o);look('dau',[paste(paste(o['bg'].copy(),o['man'][0]),o['dau'][0]),o['bg']])
if __name__=='__main__':
    for k in sys.argv[1:]:
        if k!='q':globals()[k]();gc.collect()
