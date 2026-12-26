"""her room with the tiled wall; bed seen from the foot end; blanket turned back; team; belly under a hand; her standing; wheelchair"""
import sys;sys.path.insert(0,'/home/claude/px/vid/loosetile')
import ward as WM;from ward import *
from ward import _c
from tile import tile
from trimesh.ray.ray_pyembree import RayMeshIntersector as RMI
import time;t0=time.time();HERE='/home/claude/px/vid/loosetile/';Qk='q' in sys.argv;AON=4 if Qk else 11
SKW=hx('34150f 5a2a1e 7e402c a25c40 be7a54 d6966c e8b086 f4c8a2 fcdebe fff0dc ffffff');SKD=hx('200c08 3a1a12 58301f 784630 966044 b07a5a c89674 dcb294 ecccb4 f8e4d2 ffffff')
E_=dict(saf=hx('3c1c04 643206 8c4c0a b46a10 d48a1c eaa834 f6c254 fcd880 feeab0 fff6da ffffff'),jade=hx('0c2e2a 16463e 226054 327c6c 4a9886 68b2a0 8ecab8 b2ded0 d2eee4 ecfaf6 ffffff'),
 wht=hx('3c4458 5a6478 7a8496 98a2b0 b2bac6 c8ced8 dce0e6 eceef2 f8f8f8 ffffff ffffff'),ink=hx('040a24 081238 0e1c52 162a6e 223c8c 3454a8 5072c0 7898d6 a6bee8 d2e0f6 ffffff'),
 plum=hx('1a0620 300c38 481652 62246c 7c3686 964e9e b06eb6 c894cc deb8e0 f0daf0 ffffff'),och=hx('3a1e04 5e3408 864e0e ae6c16 cf8b20 e6a930 f4c44c fbd972 fdea9e fff6cc ffffee'),
 grn=hx('04241c 083a2c 0e523c 176c4e 288864 46a47e 70c09c a0d8bc c6e8d6 e4f6ec ffffff'),plas=hx('10122e 1a1e44 262c5a 343c70 444e86 58649a 7280ae 92a0c4 b6c2da dae2ee ffffff'),
 wood=hx('1e0c0a 361814 50281e 6c3a28 885036 a26a48 bc865e d2a27a e4bc98 f0d4b8 ffffff'),steel=Q['steel'],dark=hx('060814 0c1020 141a2e 1e263e 2a3450 384464 4a587a 607092 7c8cac a0aec8 ccd6e6'),grey=hx('14202c 203040 304456 445a6e 5c7488 768ea0 94aaba b2c4d0 d0dce4 e8f0f4 ffffff'))
RAW['m_slv']=shell(lambda c:isarm(c)&(c[:,1]>.105)&(c[:,1]<.60),lambda v:.010+.008*(1-ss_(v[:,1],.12,.25))-.004*ss_(v[:,1],.50,.58),10)
RAW['b_tee']=shell(lambda c:(isarm(c)&(c[:,1]>.36))|(tors(c)&(c[:,1]>-.03)&(c[:,1]<.632-.05*np.clip(c[:,2]/.1,0,1)*(np.abs(c[:,0])<.08))),lambda v:.006+.016*np.clip((.40-v[:,1])/.3,0,1),12)
def bump(v,A=.29):
    v=np.asarray(v,float).copy();k=np.clip((v[:,2]+.04)/.05,0,1);w=np.exp(-((v[:,0]/.150)**2+((v[:,1]-.175)/.152)**2))*k;v[:,2]+=A*w;return v
D0=dict(sc=.97,sx=.86,twL=0.,twR=0.)
def gown(P,dr):
    """loose ankle-length gown, one smooth shape over both legs"""
    ys=np.linspace(.36,-.80,72);th=np.linspace(0,2*np.pi,90,endpoint=False);R_=[]
    for y in ys:
        rx=np.interp(y,[-.80,-.4,0,.12,.28,.36],[.215,.215,.218,.212,.200,.15]);rz=np.interp(y,[-.80,-.4,0,.12,.28,.36],[.115,.135,.155,.158,.150,.09]);lo=ss_(np.array(y),.10,-.5);f=(.010*np.sin(th*7+y*4)+.007*np.sin(th*13-y*7))*lo;R_.append(np.stack([(rx+f)*np.sin(th),np.full(90,y),(rz+f)*np.cos(th)-.012+.012*lo],1))
    m=loft(R_);v=np.asarray(m.vertices);return (trimesh.Trimesh(poser(P)(bump(v),'b_tee'),m.faces,process=False),v,E_[dr],'cloth')
def lady(P,sk=SKW,hj='saf',dr='jade',preg=True,nm='',legs='gown'):
    P=dict(D0,**P);r=lambda q,n:q[:4]+(n+nm,);R=[r(pose('f_skin',P,sk,'skin'),'fskin'),r(pose('f_hijab',P,E_[hj],'cloth'),'hijab'),r(armcut('h_skinc',P,sk,'skin',lambda c:isarm(c)&(c[:,1]<.13)),'hand'),r(armcut('m_slv',P,E_[dr],'cloth',lambda c:c[:,1]>-9),'slv'),r(bibm(P,E_[hj],'bib'),'bib')]
    m=RAW['b_tee'];v=np.asarray(m.vertices,float)
    if legs=='gown':m=trimesh.Trimesh(m.vertices,m.faces[(m.triangles_center[:,1]>.27)|isarm(m.triangles_center)],process=False)
    R.append((trimesh.Trimesh(poser(P)(bump(v) if preg else v,'b_tee'),m.faces,process=False),v,E_[dr],'cloth','top'+nm))
    if legs=='gown':R.append(gown(P,dr)+('trou'+nm,));R.append(r(pose('h_boot',P,E_['wht'],'cloth'),'sock'))
    elif legs:R.append(r(pose('h_trou',P,E_[dr],'cloth'),'trou'));R.append(r(pose('h_boot',P,E_['ink'],'cloth'),'sock'))
    return R
staff=lambda P,hj='wht',dr='plum',sk=SKD,nm='D':lady(dict(dict(sc=.98,sx=.86),**P),sk,hj,dr,False,nm,True)
ZW=-1.30
def room():
    P=[(BX(-3,3,FL_-.05,FL_,ZW,3.),None,E_['wood'],'wood2','floor'),(BX(-3,3,FL_,1.30,ZW-.06,ZW),None,E_['wht'],'x','tilez'),(BX(-3,3,1.30,3.4,ZW-.06,ZW),None,E_['plas'],'wall','wall'),(cat(rbox(-3,3,1.27,1.34,ZW,ZW+.035,.012,2),BX(-3,3,FL_,FL_+.08,ZW,ZW+.02)),None,E_['grn'],'gloss','trim')]
    # a wall lamp each side
    for s in(-1,1):P.append((lathe([(.001,0),(.05,0),(.085,.17),(.080,.17),(.045,.01),(.001,.01)],26,None,(s*.74,.98,ZW+.13)),None,E_['och'],'x','shade'));P.append((cat(cyl((s*.74,1.0,ZW),(s*.74,1.0,ZW+.12),.012),cyl((s*.74,1.0,ZW),(s*.74,1.0,ZW+.02),.05)),None,E_['wood'],'gloss','arm'))
    return P
def bedset(ba=40):
    WM.BA=ba;W=W_-.02;m=rbox(-W,W,MT-.13,MT,-1.04,1.06,.04,5);v=back(m.vertices);k=(v[:,1]>MT-.03);v=v.copy();v[:,1]+=k*(.004*np.sin(v[:,0]*31+3*np.sin(v[:,2]*7))+.003*np.sin(v[:,2]*23+v[:,0]*9));m=trimesh.Trimesh(v,m.faces,process=False);P=[(m,None,E_['wht'],'cloth','matt')]
    P.append((cat(rbox(-W-.02,W+.02,MT-.22,MT-.15,-1.0,1.08,.012,2),rbox(-W-.03,W+.03,MT-.24,MT+.10,1.11,1.15,.018,3),rbox(-W-.03,W+.03,MT-.24,MT+.62,-1.15,-1.10,.02,3)),None,E_['wood'],'wood3','frame'))
    P.append((cat(*[cyl((sx*.36,MT-.2,sz*.92),(sx*.36,FL_+.09,sz*.92),.024) for sx in(-1,1) for sz in(-1,1)]),None,E_['steel'],'gloss','leg'));P.append((cat(*[ball((sx*.36,FL_+.055,sz*.92),(.026,.055,.055)) for sx in(-1,1) for sz in(-1,1)]),None,E_['dark'],'gloss','wheel'))
    def pill(u,v):x=lp(-.38,.38,u);z=lp(-1.02,-.56,v);e=(1-abs(2*u-1)**5)*(1-abs(2*v-1)**4);return (x,MT+.004+.10*max(0,e)**.6-.050*np.exp(-((x/.13)**2+((z+.78)/.13)**2))+.005*np.sin(x*50+z*30),z)
    p=grid(pill,70,50);P.append((trimesh.Trimesh(back(p.vertices),p.faces,process=False),None,E_['wht'],'cloth','pill'));return P
PRE=dict(root=(0,.040,-.10),rroot=(-82,0,0),hipL=(0,0,-3),hipR=(0,0,3),knL=(0,0,0),knR=(0,0,0),waist=(34,0,0),neck=(16,0,0),shL=(-4,0,-14),shR=(-4,0,14),elL=(-26,0,0),elR=(-26,0,0),**D0)
def belp(P,x,y,o=0.):f=poser(dict(D0,**P));return f(bump(np.array([[x,y,.135]]))+[0,0,o],'b_tee')[0]
_PC=None
def cached(k,f):
    global _PC;fn=A_+'pose.pkl'
    if _PC is None:_PC=pickle.load(open(fn,'rb')) if os.path.exists(fn) else {}
    if k not in _PC:_PC[k]=f();pickle.dump(_PC,open(fn,'wb'));print('pose',k,time.time()-t0,flush=True)
    return _PC[k]
def hands_on(P,yy=(.055,.300),o=(.040,.040)):
    nr=belp(P,0,.17,.1)-belp(P,0,.17,0);nr/=np.linalg.norm(nr);R0=rot(*P['rroot']) ;u=lambda q:np.array(q,float)
    a=hold2(P,belp(P,-.055,yy[0],o[0]),'R',(.9,-.05,.25),-nr);b=hold2(P,belp(P,.055,yy[1],o[1]),'L',(-.9,-.05,.1),-nr);return dict(P,**{k:a[k] for k in('shR','elR','twR')},**{k:b[k] for k in('shL','elL','twL')})
def hmap(P):
    L=[q[0] for q in lady(P) if q[4] in('top','trou','sock')];I=RMI(trimesh.util.concatenate(L));xs=np.arange(-.65,.65,.01);zs=np.arange(-1.15,1.2,.01);XX,ZZ=np.meshgrid(xs,zs);o=np.stack([XX.ravel(),np.full(XX.size,3.),ZZ.ravel()],1);loc,ir,_=I.intersects_location(o,np.tile([0,-1.,0],(len(o),1)),multiple_hits=False)
    from scipy.ndimage import maximum_filter
    HM=np.zeros(XX.size);HM[ir]=np.maximum(loc[:,1]-MT,0);HM=maximum_filter(HM.reshape(XX.shape),5);A=HM.copy()
    for _ in range(24):A=np.maximum(gaussian_filter(A,2.),HM)
    return gaussian_filter(A,1.5)+.010,xs,zs
def blanket(D,k,z0=.02):
    """k 0 lying over her legs .. 1 turned right back over the foot of the bed"""
    D,xs,zs=D;W=W_;zf=lp(z0-.02,.57,k);n=150
    def f(u,v):
        x=lp(-W-.12,W+.12,u);s=lp(z0,1.10,v)+.012*np.sin(u*9)+.10*k*(u-.5)*(1-v);up=0.
        if s<zf:
            d=zf-s;z=zf+d;up=.020+.030*min(1,d/.05)**.5+.012*np.sin(d*30+x*5)*min(1,d*5)
            if d<.05:z=zf+d*d/.05*.5
        else:z=s
        i=(min(z,1.18)+1.15)*100;j=(np.clip(x,-.6,.6)+.65)*100;i0=int(np.clip(i,0,len(zs)-2));j0=int(np.clip(j,0,len(xs)-2));a=np.clip(i-i0,0,1);b=np.clip(j-j0,0,1);h=(D[i0,j0]*(1-a)+D[i0+1,j0]*a)*(1-b)+(D[i0,j0+1]*(1-a)+D[i0+1,j0+1]*a)*b
        h=h*min(1,max(0,(1.08-z)/.06))+.020+up;h+=.006*np.sin(x*20+s*9+2.2*np.sin(s*5+x*3))+.005*np.sin(s*26+x*13+1.5*np.sin(x*9));ov=max(0,abs(x)-W+.015);h=h-3.0*ov+(.02 if up else 0)
        return (np.sign(x)*min(abs(x),W+.075+up*.4+.014*np.sin(s*24)),MT+max(h,-.46),z)
    m=grid(f,n,n);F_=np.asarray(m.faces);vj=(F_%n).max(1);st=((vj>6)&(vj<16))|((vj>22)&(vj<27));return [(trimesh.Trimesh(m.vertices,F_[~st],process=False),None,E_['ink'],'cloth','blk'),(trimesh.Trimesh(m.vertices,F_[st],process=False),None,E_['och'],'cloth','hem')],np.array(f(.80,.012))
PLS_=[((-1.6,2.3,1.6),2.4,.35),((.74,1.10,-1.0),1.05,.25)]
def tl(d,T=.21,ax=0,nm_='tilez'):
    """write the tile pattern into the overlay"""
    nm=np.array(d['names']+['']);k=nm[d['pid']]==nm_
    if not k.any():return
    if 'ovm' not in d:d['ovm']=np.zeros(k.shape,bool);d['ovc']=np.zeros(k.shape+(3,))
    X=d['X'];h,w=k.shape;s=np.clip(.30+.45*d['ac']+.10*(d['N']@LK)+.10*np.minimum(d['PL'][1],1) if d['PL'] else .5+0*d['ac'],0,1);o=tile(X[...,ax]/T+.5,X[...,1]/T+.07,s,np.tile(B8,(h//8+1,w//8+1))[:h,:w]);d['ovm']|=k;d['ovc'][k]=o[k]
def faces(d,who):
    m=np.zeros(d['pid'].shape,bool);c=np.zeros(m.shape+(3,))
    for w,kw in who:
        r2=dict(d);r2['names']=[('fskin' if n==w else 'zz' if n=='fskin' else n) for n in d['names']];paint(r2,**dict(dict(o=1.,mouth=0.,brow=.1,bd=False,gaze=0.,gy=0.),**kw),who='fskin');k=r2['ovm'];m|=k;c[k]=r2['ovc'][k]
    d['ovm'],d['ovc']=m,c
def lit(d):
    e=d['e'];L0=np.minimum(d['PL'][0]*1.35,1.3);L1=np.minimum(d['PL'][1]*1.6,1.3);a=pal_(d,.16+.64*d['v']+.24*np.minimum(L0,1)+.10*L1);a=a*(np.array([.50,.52,.64])+q8(L0)*np.array([.50,.48,.42])+q8(L1)*np.array([.62,.42,.16]));a[e]=a[e]*.1+np.array([12,8,26]);nm=np.array(d['names']+['']);p=nm[d['pid']];k=p=='shade';a[k]=np.clip(a[k]*1.2+[90,60,20],0,255);return np.clip(a,0,255).astype(np.uint8),p
def shot(ps,cam,who=(('fskin',{}),),pts=(),aon=None,wood=False,pls=None,edge=.02):
    d=render(ps,cam,aon=aon or AON,aol=.3,edge=edge,pls=pls or PLS_);faces(d,who);tl(d);im,p=lit(d);o=dict(im=im,m=d['m'],pt=[tuple(float(a) for a in proj(cam,np.array([q]))[0,:2]) for q in pts])
    if wood:
        A=d['A'];x,y,z=A[...,0],A[...,1],A[...,2];k=np.isin(p,['top','robe']);h,w=k.shape;bb=BBt(h,w);WD=hx('1a0a04 321606 4e260c 6c3a14 8c5220 a86c30 c28a46 d8a862 eac686 f8e0ae fff4d8');pk_=np.floor(x/.036);n=vn(np.stack([x,y*.10+pk_*3.1,z*.5],-1),190,4);n2=vn(np.stack([x,y*.18+pk_*1.7,z*.4],-1),70,9);g=np.minimum(x/.036-pk_,1-(x/.036-pk_));vv=d['v']+.075*n+.06*np.sin((x*60+n2*3.2+y*3)*4)+.06*np.sin(pk_*7.7)-.30*(g<.055)
        for kx,ky in((.028,.26),(-.062,.13),(.08,.30),(-.02,.36),(.05,.08)):r=np.hypot(x-kx,(y-ky)*.62);vv=np.where(r<.011,d['v']-.22+.10*np.sin(r*1500),vv)
        wd=WD[np.clip(np.floor(np.clip(vv+.05,0,.999)*11+bb*.8),0,10).astype(int)];d['ovm']=d['ovm']|k;d['ovc'][k]=wd[k];o['wd']=lit(d)[0];o['wk']=k;o['wr']=np.where(k,np.hypot(x,(y-.18)*.85),9.).astype(np.float32)
    return o
def out(n,L,keys=('im',)):
    if not Qk:pickle.dump(L,open(A_+n+'.pkl','wb'))
    R=[]
    for o in L:
        for k in keys:
            if k in o:a=o[k].copy();a[~o['m']]=(150,170,190);R.append(a)
    R=R if len(R)<9 else R[::2];cv2.imwrite(HERE+f't/{n}.png',np.concatenate(R,1)[...,::-1]);print(n,round(time.time()-t0,1),flush=True)
CF=camera(13,33,206,(.07,.10,-.02))
if __name__=='__main__':
    a=sys.argv[1];PB=cached('pre',lambda:hands_on(PRE))
    MWP=dict(root=(.80,FL_+.93,.55),rroot=(0,-105,0),waist=(58,0,0),neck=(-6,0,0),shL=(-20,0,-10),shR=(-20,0,10),elL=(-30,0,0),elR=(-30,0,0),sc=.98,sx=.86)
    if a=='hook':
        D=hmap(PRE);o=[]
        for k in((0,1.) if Qk else np.linspace(0,1,9)):
            bl,h=blanket(D,k);MW=cached(f'mw{k:.2f}',lambda:hold2(dict(MWP,root=(.70,FL_+.93,min(1.02,h[2]+.12))),h+[.02,.03,.0],'R',(-.9,-.35,-.15),(0,-1,0)));kw=dict(o=1. if k<.4 else .85,brow=-1.,mouth=.15,gy=-.002);o.append(shot(room()+bedset()+lady(PB)+bl+staff(MW),CF,(('fskin',kw),('fskinD',{})),pts=(h,(-.3,MT,.4),belp(PRE,0,.17))));print(k,time.time()-t0,flush=True)
        out('hook',o)
