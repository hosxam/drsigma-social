from lib import *
from scipy.ndimage import gaussian_filter as gf
def disc(R=.13,h=.085,dim=.42,seed=0,n=110,cell=0.,lump=1.):
    """round loaf with a dimple; cell=1 is the same profile with the clean symmetric shape of a red cell"""
    r0,k=.56,[]
    for u in np.linspace(0,1,30):r=u*r0;k.append((r,h*((1-dim)+dim*(.5-.5*np.cos(np.pi*u))**(1. if cell else .85))))
    for a in np.linspace(0,np.pi*(1. if cell else .82),40)[1:]:
        c,q=np.sin(a),np.cos(a);k.append((r0+(1-r0)*(np.sign(c)*abs(c)**.92 if a<np.pi/2 else 1-(1-abs(c))*(1. if cell else .55)),h*q if q>0 else h*q*(1. if cell else .55)))
    if cell:
        for u in np.linspace(1,0,24)[1:]:k.append((u*r0,-h*((1-dim)+dim*(.5-.5*np.cos(np.pi*u)))))
    else:k+=[(k[-1][0]*.8,k[-1][1]),(.001,k[-1][1])]
    m=lathe([(max(r,.0008)*R,y) for r,y in k],n);v=np.asarray(m.vertices).copy()
    if lump:
        a=np.arctan2(v[:,2],v[:,0]);r=np.hypot(v[:,0],v[:,2])/R;w=ss_(r,.15,.8);rg=np.random.default_rng(seed);f=sum(rg.normal(0,.017)*np.cos(j*a+rg.uniform(0,6)) for j in(2,3,4,5));v[:,0]*=1+f*w;v[:,2]*=1+f*w;v[:,1]*=1+.07*w*np.sin(3*a+seed)
        # slashes: five curved cuts round the ring
        q=((a/(2*np.pi)*5+.35*r+seed*.3)%1)-.5;c=np.exp(-(q/.055)**2)*np.exp(-((r-.60)/.26)**4)*(v[:,1]>0);v[:,1]-=h*.16*c
    return trimesh.Trimesh(v,m.faces,process=False),v
def vn_(A,f,s):return vn(A,f,s)
def spr(kind,ppm,w,R=.13,h=.085,tilt=55,yaw=0,spin=0.,seed=0,dim=.42,flour=1.,line=(26,6,10)):
    """kind crust | pale | cell | dough"""
    m,rest=disc(R,h,dim,seed,cell=1. if kind=='cell' else 0.,lump=0. if kind=='cell' else 1.);M=rot(tilt,0,0)@rot(0,np.degrees(spin),0) if True else None
    M=rot(0,yaw,0)@M;v=rest@M.T;P=[(trimesh.Trimesh(v,m.faces,process=False),rest,B[{'crust':'crust','pale':'pale','cell':'cell','dough':'flour'}[kind]],'gloss' if kind=='cell' else 'x','l')];cam=cam_(0,0,ppm,(0,0,0))
    d=render(P,cam,w=w,h=w,aon=20,aol=.06,edge=.03);A=d['A'];r=np.hypot(A[...,0],A[...,2])/R;a=np.arctan2(A[...,2],A[...,0]);top=A[...,1]>.0;n1=vn_(A,90,3+seed);n2=vn_(A,260,5);n3=vn_(A,30,8);v=d['v'].copy();sc=(rest[:,1].max());k=d['m']
    fl=np.zeros_like(v)
    sl=((a/(2*np.pi)*5+.35*r+seed*.3)%1)-.5;cut_=(np.abs(sl)<.062*(1-((r-.60)/.30)**2))&(np.abs(r-.60)<.30)&top;lip=(np.abs(sl)<.105*(1-((r-.60)/.32)**2))&(np.abs(r-.60)<.32)&top&~cut_
    if kind=='crust':
        v=v*.88-.05+.040*n1+.03*n2+.05*n3+.10*np.clip(1-r/.30,0,1)*top;v[lip]-=.13;v-=.10*np.clip((.05-A[...,1]/h)*.8,0,1)
        fl=flour*top*np.clip(.36+.42*n3+.20*n1-.4*np.clip((r-.72)/.2,0,1),0,1)*(~lip);v[(n2>1.7)&(r>.3)]-=.10
    elif kind=='pale':v=v*.86-.04+.03*n1+.02*n2+.12*np.clip(1-r/.55,0,1)*top;v[lip]-=.12;fl=flour*top*np.clip(.1+.35*n3,0,.6)*(~lip)
    elif kind=='dough':v=v*.95+.02*n1;cut_[:]=False
    else:v=v*.86-.02+.02*n3+.16*np.clip(1-r/.42,0,1);cut_[:]=False
    if kind!='dough':v=.46+(v-.46)*1.28
    im=np.zeros((w,w,3));bb=BBt(w,w);pl=P[0][2];im=pl[np.clip(np.floor(np.clip(v,0,.999)*11+bb*.8),0,10).astype(int)].astype(float)
    if kind in('crust','pale') and flour:
        q=fl>bb+.5;f=B['flour'][np.clip(np.floor(np.clip(d['v']*.95+.05,0,.999)*11+bb*.6),0,10).astype(int)];im[q]=(f*.80+im*.20)[q]
    if cut_.any():c=B['flour'][np.clip(np.floor(np.clip(d['v']*.9-.12+.05*n2,0,.999)*11+bb*.7),0,10).astype(int)]*np.array([1.,.90,.72] if kind=='crust' else [1.,.95,.84]);im[cut_]=c[cut_]
    im[d['e']]=line;o=k&~(cv2.erode(k.astype(np.uint8),np.ones((3,3)))>0);im[o]=line
    return im.astype(np.uint8),k
def sack(ppm,w,h,word='IRON',seed=0,open_=False,sag=0.):
    """burlap sack standing up, tied top (or rolled-down open top with flour showing)"""
    N=72;R_=[];rg=np.random.default_rng(seed);ph=rg.uniform(0,6,4)
    ys=np.linspace(0,1,54);HH=.36
    for y in ys:
        if open_:w_=np.interp(y,[0,.04,.2,.55,.85,1],[.82,.96,1.05,1.02,.92,.95])
        else:w_=np.interp(y,[0,.04,.2,.55,.74,.84,.875,.92,1],[.82,.97,1.06,1.0,.76,.36,.19,.40,.62])
        th=np.linspace(0,2*np.pi,N,endpoint=False);sg=lambda q:np.sign(q)*np.abs(q)**.72;f=1+.018*np.sin(5*th+ph[0]+4*y)+.014*np.sin(9*th+ph[1]-7*y)+(.10*np.sin(11*th+ph[2])*ss_(y,.62,.84) if not open_ else 0)
        R_.append(np.stack([.165*w_*sg(np.sin(th))*f+.012*np.sin(y*5+ph[3]),np.full(N,HH*y*(1-sag)+(.010*np.sin(4*th+ph[1])*ss_(y,.85,1.))),.105*w_*sg(np.cos(th))*f],1))
    m=loft(R_);P=[(m,np.asarray(m.vertices),B['burlap'],'cloth','sack')]
    if not open_:
        c=np.array([.012*np.sin(.875*5+ph[3]),HH*.872*(1-sag),0]);P.append((trimesh.Trimesh(np.asarray(lathe([(.030,-.012),(.042,-.006),(.042,.006),(.030,.012)],24).vertices)*np.array([1.,1,.7])+c,lathe([(.030,-.012),(.042,-.006),(.042,.006),(.030,.012)],24).faces,process=False),None,B['red'],'x','tie'))
    else:
        c=np.array([.012*np.sin(5+ph[3]),HH,0]);P.append((lathe([(.86,-.02),(1.0,-.03),(1.08,.0),(1.0,.022),(.88,.01)],60),None,B['burlap'],'cloth','roll'));v=np.asarray(P[-1][0].vertices)*np.array([.165,1,.115])+c;P[-1]=(trimesh.Trimesh(v,P[-1][0].faces,process=False),None,B['burlap'],'cloth','roll')
        g=grid(lambda u,q:(c[0]+.150*np.sqrt(max(0,u))*np.cos(q*2*np.pi)*1.0,HH-.012+.055*(1-u)**.8+.004*np.sin(u*30+q*19),.100*np.sqrt(max(0,u))*np.sin(q*2*np.pi)),30,60);P.append((g,None,B['flour'],'cloth','flour'))
    cam=cam_(rg.uniform(-9,9),10 if not open_ else 24,ppm,(0,.175 if not open_ else .19,0));d=render(P,cam,w=w,h=h,aon=18,aol=.10,edge=.02);A=d['A'];v=d['v'].copy();nm=np.array(d['names']+[''])[d['pid']];k=np.isin(nm,['sack','roll']);we=.05*np.sign(np.sin(A[...,1]*2*np.pi*(ppm/3.2)))*np.sign(np.sin(A[...,0]*2*np.pi*(ppm/3.2)));v[k]+=(we*.8)[k];v[k]+=.03*vn(A,30,4+seed)[k]
    im=pal_(d,v);im[d['e']]=(26,10,12);M=d['m'];o=M&~(cv2.erode(M.astype(np.uint8),np.ones((3,3)))>0);im[o]=(26,10,12);im=im.astype(np.uint8)
    q=proj(cam,np.array([[0,.155*(1-sag),.11]]),w,h)[0];big=ppm>300;F_=VT(48) if ppm>420 else VT(32) if ppm>210 else SKf
    t=np.zeros((h,w,3),np.uint8);txt(t,(int(q[0]),int(q[1])),word,F_,(255,255,255),'mm');tt=(t[...,0]>0)&(nm=='sack');im[tt]=(im[tt]*np.array([.40,.24,.26])).astype(np.uint8)
    if big:
        for y in(-34,30):yy=int(q[1]+y*ppm/430);z=(nm=='sack')&(np.abs(np.arange(h)[:,None]-yy-(((np.arange(w)[None]-q[0])/60.)**2)*-3)<1.6)&(np.abs(np.arange(w)[None]-q[0])<.10*ppm);im[z]=(im[z]*np.array([.46,.28,.30])).astype(np.uint8)
    return im,M
sys.path.insert(0,'/home/claude/px')
import kit as KT;from kit import VT,txt;SKf=KT.SK
if __name__=='__main__':
    o={}
    # shelf-size loaves (ppm of the shop) 5 variants
    o['shelf']={k:[spr(k,172,64,R=.118,h=.062,tilt=58,yaw=0,seed=i,spin=i) for i in range(5)] for k in('crust','pale')}
    # bench-size loaves, growing dough
    o['bench']={k:[spr(k,430,150,R=.13,h=.062 if k!='dough' else .055,tilt=46,seed=i,spin=i*2.) for i in range(2)] for k in('crust','pale','dough')}
    # hero, turning slowly, two skins
    o['hero']={k:[spr(k,720,250,R=.13,h=.055,tilt=60+9*np.sin(2*np.pi*i/12),yaw=10*np.cos(2*np.pi*i/12),spin=2*np.pi*i/12/1.,seed=1) for i in range(12)] for k in('crust','cell')}
    o['sack']=[sack(172,76,86,seed=i,sag=(0,.06,0.,.10)[i]) for i in range(4)];o['big']=sack(560,240,280,seed=2,open_=True);o['mid']=sack(330,140,160,seed=1)
    dump('bits',o)
    def row(l,h,bg=(60,34,28)):
        r=[]
        for a,m in l:
            q=np.zeros((h,a.shape[1],3),np.uint8);q[:]=bg;y=(h-a.shape[0])//2;s=q[y:y+a.shape[0]];s[m]=a[m];r.append(q)
        r=np.concatenate(r,1);return r[:,:1200] if r.shape[1]>1200 else np.pad(r,((0,0),(0,1200-r.shape[1]),(0,0)))
    I=[row(o['shelf']['crust']+o['shelf']['pale']+o['sack'],90),row(o['bench']['crust'][:1]+o['bench']['pale'][:1]+o['bench']['dough'][:1]+[o['hero']['crust'][0],o['hero']['crust'][4],o['hero']['cell'][0]],260),row([o['big'],o['mid']],290)]
    cv2.imwrite(ME+'t/bits.png',np.concatenate(I,0)[...,::-1])
