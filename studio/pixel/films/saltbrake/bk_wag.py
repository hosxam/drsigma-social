"""dusk on the salt flats: a wagon of salt on a steep track, posts for the rise in sodium, a doctor who pushes, then brakes"""
from base import *;from base import _ax
from scipy.optimize import minimize
SL=np.radians(13);TS=np.tan(SL);RS=rot(0,0,13)
SALT=hx('5a4a74 7a6a94 9c8cb0 bcaec8 d6cadc eae0ea f8f2f4 ffffff ffffff ffffff ffffff')
TUB=hx('041a22 08303a 0e4854 16626e 248088 38a0a2 5cbcb8 8ad4cc bce8e0 e6f8f4 ffffff');IR=hx('0c0a14 181424 262036 383048 4e445e 685c78 867a94 a89cb2 cabfd0 e8e2ea ffffff');WD=hx('200c10 3a1a1a 562c26 744234 925a44 ae7658 c89472 deb292 f0d0b4 fae8d6 ffffff')
SC_=hx('0a1c3c 122c56 1c4074 285894 3a72b0 5490c8 78aedc a0caea c8e2f4 e8f4fc ffffff')
PX0=-1.2;U=.92;S0=1.2                     # one unit pair (2 mmol/L) = U m along x
gy=lambda x:x*TS
PLS=[((-1.,5.,5.),6.,.2)]
def mvR(L,o,R=np.eye(3)):return [(trimesh.Trimesh(np.asarray(m.vertices)@R.T+np.array(o),m.faces,process=False),a,p,s,n) for m,a,p,s,n in L]
CAMP=lambda w,h:camera(0,9,100,(PX0+w/200.,1.62,0))
def track():
    P=[];x0,x1=-2.2,9.5;L=x1-x0
    g=np.random.default_rng(2)
    P.append((grid(lambda u,v:(lp(x0,x1,u),gy(lp(x0,x1,u))-.12+.05*np.sin(u*40+v*9)*np.sin(v*31)-(.5*max(0,v-.62)/.38*3.2 if v>.62 else 0),lp(-1.6,2.4,v)),160,60),None,SALT,'wall','salt'))
    P.append((cat(*[trimesh.Trimesh(np.asarray(BX(-.07,.07,-.10,-.04,-.52,.52).vertices)@RS.T+np.array([x,gy(x),0]),BX(-.07,.07,-.10,-.04,-.52,.52).faces,process=False) for x in np.arange(x0,x1,.34)]),None,WD,'x','sleep'))
    P.append((cat(*[cyl((x0,gy(x0)-.02,z),(x1,gy(x1)-.02,z),.030,12) for z in(-.34,.34)]),None,IR,'gloss','rail'));return P
def sign(x,pal):
    y=gy(x);return [(cat(cyl((x,y-.1,-.78),(x,y+2.32,-.78),.030),ball((x,y+2.34,-.78),.045)),None,WD,'x','post'),(rbox(x-.32,x+.32,y+1.70,y+2.24,-.76,-.70,.03,2),None,pal,'x','plate')]
def lathez(r0,r1,z0,z1,n=40):
    th=np.linspace(0,2*np.pi,n);return cat(*[grid(f,n,2) for f in(lambda u,v:(r1*np.cos(u*6.2832),r1*np.sin(u*6.2832),lp(z0,z1,v)),lambda u,v:(r0*np.cos(u*6.2832),r0*np.sin(u*6.2832),lp(z0,z1,v)),lambda u,v:(lp(r0,r1,v)*np.cos(u*6.2832),lp(r0,r1,v)*np.sin(u*6.2832),z1))])
def wheel(a,c,R=.20):
    L=cat(lathez(R*.80,R,-.03,.03),lathez(R*.82,R*1.12,-.03,-.015),ball((0,0,.01),(R*.26,R*.26,.05)),*[cyl((0,0,0),(R*.86*np.cos(a+q),R*.86*np.sin(a+q),0),R*.075,8) for q in np.arange(6)*np.pi/3]);v=np.asarray(L.vertices)+np.array(c);return trimesh.Trimesh(v,L.faces,process=False)
def tub():
    def f(u,v):
        a=u*2*np.pi;c,s=np.cos(a),np.sin(a);q=(abs(c)**8+abs(s)**8)**(-1/8);k=v;return np.array([c*q*lp(.40,.66,k),lp(.30,.86,k),s*q*lp(.24,.40,k)])
    return grid(f,120,14)
def wagon(x,a,br=0.,lev=0.):
    r=np.random.default_rng(3);L=[(tub(),None,TUB,'gloss','tub'),(cat(rbox(-.70,.70,.83,.90,.385,.43,.02,2),rbox(-.70,.70,.83,.90,-.43,-.385,.02,2),rbox(-.71,-.65,.83,.90,-.43,.43,.02,2),rbox(.65,.71,.83,.90,-.43,.43,.02,2),*[cyl((q*.40,.32,.245),(q*.62,.86,.405),.022,8) for q in(-1,-.35,.35,1)],rbox(-.62,.62,.22,.30,-.30,.30,.02,2)),None,IR,'gloss','hoop')]
    hp=grid(lambda u,v:(lp(-.63,.63,u),.84+.26*np.sin(np.pi*u)**.8*np.sin(np.pi*v)**.7+.015*np.sin(u*41)*np.sin(v*33),lp(-.37,.37,v)),50,30);cb=[]
    for i in range(46):
        u,v=r.uniform(.08,.92),r.uniform(.1,.95);s=r.uniform(.03,.055);m=BX(-s,s,-s,s,-s,s);cb.append(trimesh.Trimesh(np.asarray(m.vertices)@rot(*r.uniform(0,90,3)).T+np.array([lp(-.63,.63,u),.86+.26*np.sin(np.pi*u)**.8*np.sin(np.pi*v)**.7,lp(-.37,.37,v)]),m.faces,process=False))
    L.append((cat(hp,*cb),None,SALT,'x','heap'));L.append((cat(*[wheel(a,(q,.20,z)) for q in(-.38,.38) for z in(.34,-.34)]),None,IR,'gloss','wheel'))
    # brake: shoe on the rear wheel, lever at the back
    p=np.array([-.80,.34,.36]);t=p+.74*np.array([np.sin(np.radians(lev)),np.cos(np.radians(lev)),0]);L.append((cat(cyl(p,t,.022),cyl((-.80,.34,.36),(-.45,.34,.36),.02),ball(p,.045)),None,IR,'gloss','lever'));L.append((cat(cyl(t-(t-p)*.24,t,.036),ball(t,.045)),None,K['bottle'],'gloss','grip'))
    d=lp(.10,.0,br);sh=grid(lambda u,v:(-.38+(.214+d+.05*(v>.5))*np.cos(lp(2.55,3.55,u)),.20+(.214+d+.05*(v>.5))*np.sin(lp(2.55,3.55,u)),lp(.30,.40,v*2%1.0001 if v<.5 else v*2-1)),14,12);L.append((sh,None,K['bottle'],'x','shoe'))
    L.append((cat(cyl((-.72,.62,-.3),(-.72,.62,.3),.02),cyl((-.60,.62,-.3),(-.72,.62,-.3),.018),cyl((-.60,.62,.3),(-.72,.62,.3),.018)),None,IR,'gloss','bar'))
    return mvR(L,(x,gy(x),0),RS),RS@t+np.array([x,gy(x),0]),RS@np.array([-.72,.62,0])+np.array([x,gy(x),0])
_v=np.asarray(RAW['h_skinc'].vertices,float);_e=np.array([.295,.31,-.03]);_k=(_v[:,0]>.2)&(_v[:,1]<.35);_w=_v[_k];_u=(_w-_e)@_ax;um=_u.max();palm=_w[(_u>um-.12)&(_u<um-.07)].mean(0)
def reach_(base,s,tgt,x0=(-40,0,-10,-50)):
    sd='L' if s>0 else 'R';ps=lambda q:dict(base,**{'sh'+sd:(q[0],q[3]*s,q[1]*s),'el'+sd:(q[2],0,0)});L=lambda q:((poser(ps(q))(palm[None]*[s,1,1],'h_skinc')[0]-np.array(tgt))**2).sum()*100+2e-6*((q-np.array(x0))**2).sum()+1e-3*max(0,q[2])**2
    b=min((minimize(L,np.array(x,float),method='Nelder-Mead',options=dict(maxiter=1800)) for x in(x0,(-20,0,-10,-80),(-70,0,10,-30))),key=lambda r:r.fun);print('reach',round(b.fun,3));return ps(b.x)
def doc(P):return [pose('h_skinc',P,SKM,'skin','skin'),pose('h_hair',P,Q['hairp'],'hair','hair'),pose('h_brow',P,Q['hairp'],'x','brow'),pose('h_trou',P,SC_,'cloth','trou'),pose('h_boot',P,K['linen'],'x','boot'),pose('h_shirt',P,SC_,'cloth','shirt')]
FO=.925
def walker(i,x,hand,lean=20):
    a=[24,8,-24,-8][i];l=[12,34,8,4][i];r_=[8,4,12,34][i];rx=x-1.26;W=dict(root=(rx,gy(rx-.05)+FO-.05,.0),rroot=(0,90,0),waist=(lean,0,0),neck=(-6,0,0),hipL=(-a-6,0,-1),hipR=(a-6,0,1),knL=(l,0,0),knR=(r_,0,0));W=reach_(W,1,hand+np.array([0,.02,-.20]));return reach_(W,-1,hand+np.array([0,.02,.20]))
def braker(x,grip,lean):
    rx=grip[0]-.50;W=dict(root=(rx,gy(rx)+FO-.05,.36),rroot=(0,90,0),waist=(lean,0,0),neck=(6,0,0),hipL=(-30,0,-3),hipR=(8,0,3),knL=(22,0,0),knR=(4,0,0));W=reach_(W,1,grip+np.array([0,-.07,-.04]));return reach_(W,-1,grip+np.array([0,-.02,.05]))
def shoot(L,cam,w,h,aon=12):d=render(L,cam,w=w,h=h,aon=aon,aol=.4,edge=.03,pls=PLS);d['a']=lay(d,(.60,.50,.66),[(.62,.44,.30)],[1.6]);return d
def crop(d,pad=1):ys,xs=np.nonzero(d['m']);y0,y1,x0,x1=max(0,ys.min()-pad),ys.max()+1+pad,max(0,xs.min()-pad),xs.max()+1+pad;return dict(im=d['a'][y0:y1,x0:x1],m=d['m'][y0:y1,x0:x1],o=(x0,y0))
if __name__=='__main__':
    qk='q' in sys.argv;o={};Wd,Hd=900,560;c=CAMP(Wd,Hd)
    POST=[(0,4),(0,6),(0,8),(0,10)];X=lambda n:S0+n/2*U
    o['x']={n:X(n) for n in(0,2,4,6,8,10,12)}
    L=track();G=hx('04201a 083a2e 0e5644 16745c 249278 3eb094 68caae 9ae0c8 c8f2e2 eafaf4 ffffff');A_=hx('3a1c02 5e3204 8a4e08 b46e10 d8901e f0b03a fcca62 ffe092 fff0c4 fffae8 ffffff');R_=hx('2c0410 4c0a1a 741226 9c1e30 c4303c de4e4e f07a6e f8a898 fcd2c6 fff0ea ffffff')
    for n,p in((4,G),(6,G),(8,A_),(10,R_)):L+=sign(X(n),p)
    d=shoot(L,c,Wd,Hd,8 if qk else 14);im=d['a'];Y_,X__=np.mgrid[0:Hd,0:Wd].astype(float);v=np.clip(.12+.80*(Y_/Hd)**1.1+.10*vn(np.stack([X__/150,Y_/26,Y_*0],-1),1.,4),0,.99);sky=hx('1c1444 2e1c5c 4a2874 6e3888 984c90 c2648c e2867e f4ac7c fcd090 ffe8b8')[np.clip(np.floor(v*10+BBt(Hd,Wd)*.9),0,9).astype(int)]
    r=np.random.default_rng(5)
    for cx,cy,s in((90,400,120),(260,370,90),(430,330,150),(640,280,110),(820,240,160)):
        q=np.abs(X__-cx)/(s*1.25)+(cy-Y_)/ (s*.62)+.05*vn(np.stack([X__/14,Y_/14,Y_*0],-1),1.,int(cx));m=(q<1);e=np.clip(.72-.30*(X__-cx)/s+.10*vn(np.stack([X__/9,Y_/22,Y_*0],-1),1.,3),0,.99);k=hx('5c4488 7c5c9e 9e78b0 c498bc e4bcc8 f8dcd8')[np.clip(np.floor(e*6+BBt(Hd,Wd)*.8),0,5).astype(int)];sky[m]=k[m]
    im[~d['m']]=sky[~d['m']];o['pano']=im;o['plate']={n:proj(c,(X(n),gy(X(n))+1.97,-.70),Wd,Hd)[:2].tolist() for n in(4,6,8,10)}
    xw=X(2);o['push']=[];o['brake']=[];o['xw']=xw;o['scr']=proj(c,(xw,gy(xw),0),Wd,Hd)[:2].tolist()
    for i in range(1 if qk else 4):
        w,t,b=wagon(xw,-i*np.pi/12);o['push'].append(crop(shoot(w+doc(walker(i,xw,b)),c,Wd,Hd)))
    for i,(lv,ln) in enumerate(((0,8),(-14,-4),(-30,-16)) if not qk else ((-30,-16),)):
        w,t,b=wagon(xw,0,[0,.5,1][i] if not qk else 1,lv);o['brake'].append(crop(shoot(w+doc(braker(xw,t,ln)),c,Wd,Hd)))
    o['solo']=[crop(shoot(wagon(xw,-i*np.pi/12)[0],c,Wd,Hd)) for i in range(1 if qk else 4)]
    # close: rear wheel and its shoe
    cc=camera(-10,8,430,(xw-.47,gy(xw)+.26,.3));T_=track();cl=[]
    for a,b in ([(0,0),(0,1)] if qk else [(-i*np.pi/18,0) for i in range(6)]+[(-0.,q) for q in(.4,.75,1.)]):
        d=shoot(T_+wagon(xw,a,b,-30*b)[0],cc,300,520);z=d['a'];z[~d['m']]=hx('4a2874 6e3888 984c90 c2648c')[np.clip(np.floor((np.mgrid[0:520,0:300][0]/520)*4+BBt(520,300)*.9),0,3).astype(int)][~d['m']];cl.append(z)
    o['close']=cl;save('wag'+('q' if qk else ''),o)
    a=o['pano'].copy()
    def pt(s,dx,dy):
        x,y=s['o'][0]+dx,s['o'][1]+dy;h,w=s['m'].shape;q=a[y:y+h,x:x+w];q[s['m']]=s['im'][s['m']]
    pt(o['push'][0],0,0);n=3*U;pt(o['brake'][-1],int(n*100),-int(n*TS*100));shw('wag.png',a,o['close'][0],o['close'][-1],k=1.3)
