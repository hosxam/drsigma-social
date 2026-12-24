"""sunlit apricot clinic: she lies on a couch (clothed, scarf on, emerald sheet over the belly), the doctor in white; 'pov' = looking up along the sheet, 16 places of the baby under it"""
import sys;sys.path.insert(0,'/home/claude/px/vid/somersault')
from ward import *
import ward as WD
from scipy.ndimage import gaussian_filter
A_='/home/claude/px/vid/somersault/a/';HERE='/home/claude/px/vid/somersault/'
EM=hx('02140f 05261c 0a3c2c 11553e 1b7052 2f8d69 55ab85 8accaa b4e0c8 d8f0e0 f4fcf6')
APR=hx('2a1010 4a1e18 6e3222 92482c b46238 ce7e4a e29a62 f0b67e f8cc9a fde2bc fff4de');TER=hx('200c10 3c1618 5c2420 7c3426 9c4a30 b8623e cc7c54 de9a72 ecb896 f6d6bc fff0e0')
WHT=hx('2a3450 445070 646f8e 8890aa a8b0c4 c4cad8 dadee8 ebeef4 f7f9fc ffffff ffffff');ROSE=hx('2a0a1e 4c1430 742444 9a3a5a ba5672 d2768c e298a6 eeb8c0 f6d4d6 fceaea ffffff');SKYB=hx('0e1a3c 182a58 26407a 38589a 5074b4 6e90c8 90acd8 b0c6e6 cedcf0 e8f0fa ffffff');NVY=V_['navy']
WOOD=hx('1a0a0c 2e1414 48221c 643426 824a34 9e6446 b8805c ce9e78 e2bc9a f2dac0 fcf0e2');LEAF=hx('04140c 082414 103a1e 1a542a 2a703a 42904c 64ae64 90c884 bade aa d8eec8 f0fae4'.replace('bade aa','badeaa'));LIN=WHT
V_.update(wine=SKYB,apri=APR,dado=WHT,cur=EM,floor=TER,coral=ROSE);PL_['linen']=PL_['linen'];PL_['peri']=hx('3a3020 5c4e34 7e6e4c a08e68 beac86 d4c4a2 e6d8bc f2e8d2 faf4e6 ffffff ffffff')
PF=dict(PRP,rroot=(-85,0,0),waist=(12,0,0),neck=(16,-20,2),hipL=(-4,0,-3),hipR=(-4,0,3),shR=(6,0,16),elR=(-14,0,0),shL=(6,0,-16),elL=(-14,0,0),twL=-100.,twR=100.)
WD.BA=14
def low(P):q=dict(dict(sc=.97,sx=.88),**P);return [pose('h_trou',q,SKYB,'cloth'),pose('h_boot',q,WHT,'x')]
BC=np.array([0.,-.235])            # x,z of the top of the belly
def hump(x,z,ph=None,amp=.095,pr=()):
    """height of the sheet over the mattress plane"""
    e=np.sqrt((x/.275)**2+((z-BC[1])/.27)**2);h=.46*np.clip(1-e**2.6,0,1)**.50
    body=np.interp(z,[-.62,-.45,-.1,.2,.6,.95,1.08],[.37,.36,.30,.20,.17,.15,.10]);bw=np.interp(z,[-.6,-.1,.3,1.],[.23,.24,.21,.17]);b=body*np.clip(1-np.abs(x/bw)**3.2,0,1)**.55
    s=.05;H_=s*np.log(np.exp(h/s)+np.exp(b/s)+1e-9)-s*.0;H_=np.maximum(H_,0)
    if ph is not None:
        c,s_=math.cos(ph),math.sin(ph)
        for r,w,a in((.115,.050,1.),(-.105,.060,.95)):
            bx=BC[0]+r*c;bz=BC[1]-r*s_;H_=H_+amp*a*np.exp(-(((x-bx)**2+(z-bz)**2)/(2*w**2))**1.3)
        # the curve of the back between them
        u=(x-BC[0])*c-(z-BC[1])*s_;t=(x-BC[0])*s_+(z-BC[1])*c;H_=H_+amp*.42*np.exp(-((t-.055)/.045)**2)*np.exp(-(u/.10)**4)
    for px_,pz_,d_ in pr:H_=H_-d_*np.exp(-((x-px_)**2+(z-pz_)**2)/(2*.05**2))
    return H_
def sheet_(ph=None,pr=(),z0=-.50):
    nu,nv=230,260;x=np.linspace(-.66,.66,nu);z=np.linspace(z0,1.0,nv);X_,Z_=np.meshgrid(x,z,indexing='ij');w=.44;Hh=hump(X_,Z_,ph,pr=pr);side=np.clip(np.abs(X_)-w,0,1)
    fo=.007*np.sin(Z_*34+3*np.sin(X_*7))*np.clip((np.abs(X_)-.16)/.2,0,1)+.004*np.sin(X_*40+Z_*18)*np.clip((Z_-.05)/.2,0,1);Yh=MT+.012+Hh+fo;Yh=np.where(side>0,MT+.012-side*1.6+fo*.3,Yh);Xo=np.where(side>0,np.sign(X_)*(w+.03+.02*np.sin(Z_*30)*np.clip(side*8,0,1)),X_)
    V=np.stack([Xo,Yh,Z_],-1).reshape(-1,3);i=np.arange(nu*nv).reshape(nu,nv);a,b,c,d=i[:-1,:-1].ravel(),i[:-1,1:].ravel(),i[1:,:-1].ravel(),i[1:,1:].ravel();F=np.concatenate([np.stack([a,b,c],1),np.stack([c,b,d],1)]);fl=np.stack([X_,Hh*0,Z_],-1).reshape(-1,3);return [(trimesh.Trimesh(V,F,process=False),fl,EM,'cloth','sheet')]
def couch():
    m=rbox(-.44,.44,MT-.13,MT,-1.02,1.04,.04,5);m=trimesh.Trimesh(back(m.vertices),m.faces,process=False);P=[(m,None,WHT,'x','matt'),(cat(rbox(-.42,.42,MT-.24,MT-.13,-.98,1.02,.02,3),*[cyl((a*.34,FL_,b*.8),(a*.34,MT-.2,b*.8),.03) for a in(-1,1) for b in(-1,1)]),None,WOOD,'wood3','frame')]
    def pill(u,v):x=lp(-.33,.33,u);z=lp(-1.0,-.60,v);e=(1-abs(2*u-1)**5)*(1-abs(2*v-1)**4);return (x,MT+.004+.10*max(0,e)**.6-.05*np.exp(-((x/.12)**2+((z+.80)/.12)**2))+.005*np.sin(x*50+z*30),z)
    p=grid(pill,70,50);P.append((trimesh.Trimesh(back(p.vertices),p.faces,process=False),None,PL_['peri'],'x','pill'));return P
def leaf(c,ang,L,up,w=.05):
    """one arched palm leaf made of blades"""
    M=[];a=math.radians(ang);d=np.array([math.cos(a),0,math.sin(a)]);pt=lambda s:np.array(c)+d*L*s+np.array([0,up*math.sin(s*2.1)-.25*L*s*s,0])
    for i in range(3,24):
        s=i/24;p=pt(s);q=pt(s+.02)-p;q/=np.linalg.norm(q);n=np.cross(q,[0,1,0]);n/=np.linalg.norm(n)+1e-9;l=w*5*math.sin(math.pi*min(1,s*.9+.1))**.7
        for sg in(-1,1):
            e=p+n*sg*l*.8+q*l*.6-np.array([0,l*.35,0]);k=q*.010+np.array([0,.004,0]);M.append(trimesh.Trimesh([p-k,p+k,(p+e)/2+k*1.3+np.array([0,.012,0]),e,(p+e)/2-k*1.3+np.array([0,.012,0])],[[0,1,2],[0,2,4],[4,2,3],[0,2,1],[0,4,2],[4,3,2]],process=False))
    M+= [cyl(pt(i/12),pt((i+1)/12),.006,6) for i in range(12)];return M
def palm(x,z,s=1.):
    P=[(lathe([(.001,0),(.13,0),(.17,.30),(.18,.33),(.15,.33),(.14,.28),(.001,.28)],30,None,(x,FL_,z)),None,hx('0c1c40 142c5c 1e4080 2c58a2 4274bc 6090d0 86aee0 aecaec d0e2f6 ecf4fc ffffff'),'gloss','pot')]
    M=[]
    for i in range(9):M+=leaf((x,FL_+.55*s,z),i*40+10,.62*s*(1+.15*(i%3)),.55*s+.12*(i%2))
    P.append((cat(cyl((x,FL_+.25,z),(x,FL_+.6*s,z),.022),*M),None,LEAF,'x','leaf'));return P
def lattice(z0,z1,y0,y1,X):
    """carved wooden screen in the window: stars and bars"""
    n=5;P=(z1-z0)/n;b=[]
    for i in range(n+1):b.append(BX(X-.02,X+.02,y0,y1,z0+i*P-.012,z0+i*P+.012))
    m=int(round((y1-y0)/P))
    for j in range(m+1):b.append(BX(X-.02,X+.02,y0+j*P-.012,y0+j*P+.012,z0,z1))
    for i in range(n):
        for j in range(m):
            c=(X,y0+(j+.5)*P,z0+(i+.5)*P)
            for a in range(4):t=a*math.pi/4;b.append(cyl((X,c[1]-math.sin(t)*P*.5,c[2]-math.cos(t)*P*.5),(X,c[1]+math.sin(t)*P*.5,c[2]+math.cos(t)*P*.5),.007,6))
            b.append(cyl((X-.012,c[1],c[2]),(X+.012,c[1],c[2]),P*.17,8))
    return cat(*b)
WZ0,WZ1,WY0_,WY1_=-.62,.38,.52,1.52
def room(side=True):
    X=XW_;wx=lambda a,b,y0,y1,z0,z1:BX(X+a,X+b,y0,y1,z0,z1)
    P=[(BX(-6,X,FL_-.05,FL_,-3.,3.),None,TER,'floor','floor'),(cat(wx(0,.08,FL_,WY0_,-3,3),wx(0,.08,WY1_,3.2,-3,3),wx(0,.08,WY0_,WY1_,-3,WZ0),wx(0,.08,WY0_,WY1_,WZ1,3)),None,APR,'wall','wall')]
    P.append((cat(wx(-.03,.03,WY0_-.05,WY0_,WZ0-.05,WZ1+.05),wx(-.03,.03,WY1_,WY1_+.05,WZ0-.05,WZ1+.05),wx(-.03,.03,WY0_,WY1_,WZ0-.05,WZ0),wx(-.03,.03,WY0_,WY1_,WZ1,WZ1+.05),wx(-.06,.02,WY0_-.08,WY0_-.05,WZ0-.09,WZ1+.09)),None,WOOD,'wood3','wfr'));P.append((lattice(WZ0,WZ1,WY0_,WY1_,X+.03),None,WOOD,'wood3','lat'));P.append((wx(.10,.11,WY0_-.1,WY1_+.1,WZ0-.1,WZ1+.1),None,WHT,'x','tsky'))
    P.append((cat(wx(-.02,0,FL_,FL_+.12,-3,3),wx(-.025,0,.18,.215,-3,3)),None,WHT,'x','skirt'));P+=palm(.55,-1.42,1.15)
    # heart monitor on a stand by her side
    P.append((rbox(X-.30,X-.12,.24,.52,.66,1.10,.03,3),None,WHT,'gloss','ctg'));P.append((BX(X-.306,X-.30,.28,.48,.70,1.06),None,P2['dark'],'x','lcd'));P.append((cat(cyl((X-.2,FL_+.05,.88),(X-.2,.25,.88),.02),rbox(X-.42,X-.02,FL_,FL_+.05,.66,1.10,.02,2)),None,WHT,'gloss','stand'));return P
CAM=camera(80,9,176,(.30,.27,-.18))
def lat_light(X):
    """sun through the screen falls on the bed and floor"""
    u=(X[...,2]*1.0+X[...,1]*.5)*5.;w=(X[...,0]+X[...,1]*.9)*5.;du,dw=(u%1)-.5,(w%1)-.5;r=np.hypot(du,dw);an=np.arctan2(dw,du);return ((r<.27+.075*np.cos(an*8))|((r>.40)&(np.abs(np.abs(du)-.5)>.06)&(np.abs(np.abs(dw)-.5)>.06))).astype(float)
PLR=[((-2.2,2.4,.8),2.6,.4),((.6,2.0,-1.2),2.0,.25)]
def dopat(d):
    """cream stripes and stars on the sheet, in cloth space"""
    nm=np.array(d['names']+['']);k=nm[d['pid']]=='sheet';R=d['rest'] if 'rest' in d else d['P'];x,z=R[...,0],R[...,2];im=d.get('im')
    return k,x,z
def go(ps,cam,aon=10,faces=(),pat=True,sun=1.):
    d=render(ps,cam,aon=aon,aol=.3,edge=.02,pls=PLR);m=c=None
    for who,kw in faces:
        paint(d,**dict(dict(o=1.,mouth=0.,brow=.1,bd=False,gaze=0.,gy=0.),**kw),who=who)
        if m is None:m,c=d['ovm'].copy(),d['ovc'].copy()
        else:k=d['ovm'];m|=k;c[k]=d['ovc'][k]
    if m is not None:d['ovm'],d['ovc']=m,c
    return d
BR=-.4
def colour(d,sunk=1.):
    """flat picture: soft fill + sun through the lattice; cream pattern printed on the sheet"""
    e=d['e'];nm=np.array(d['names']+['']);p=nm[d['pid']];A,X=d['A'],d['X'];v=.16+.62*d['v']+.22*np.minimum(d['PL'][0]*1.3,1)+.10*np.minimum(d['PL'][1],1);h,w=v.shape
    im=pal_(d,v).astype(float);k=p=='sheet';v=np.where(k,v*.86-.05,v);im=pal_(d,v).astype(float);x,z=A[...,0],A[...,2];P_c=.092;u=(x/P_c+.5)%1-.5;q=(z/P_c+.5)%1-.5;ln=(np.abs(u)>.462)|(np.abs(q)>.462);r=np.hypot(u,q);an=np.arctan2(q,u);st=(r<.17+.07*np.cos(an*8));dt=(r<.07)
    bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w];cr=hx('3a3a2c 66694a 97946a c4ba88 e8dcac f8f0cc fffbe6');f=cr[np.clip(np.floor(np.clip(v*1.02,0,.999)*len(cr)+bb*.7),0,len(cr)-1).astype(int)]
    if 'ovm' in d:k=k&~d['ovm']
    m=k&(ln|(st&~dt))&~e;im[m]=f[m]
    L=lat_light(X)*(np.clip(d['N']@(nview_(d).T@np.array([-.35,.9,.1])) if False else 1,0,1));lit=(d['sh'] if False else 1)*gaussian_filter(L*1.,.7);wallk=np.isin(p,['wall']);zone=np.exp(-(((X[...,2]-1.05)/.55)**2+((X[...,1]-.95)/.45)**2))*wallk+.55*np.isin(p,['floor']);t=np.floor(np.clip(lit*zone*sunk,0,1)*4+bb*.9+.5)/4;im=im*(np.array([.94,.90,.92])+t[...,None]*np.array([.42,.36,.18]))
    im[p=='tsky']=(255,238,190);im[e]=im[e]*.12+np.array([18,8,16]);return np.clip(im,0,255).astype(np.uint8)
def dochands(P,pts,seed=0):
    Q=dict(root=(.47,FL_+.90,-.20),rroot=(0,-90,0),waist=(30,0,0),neck=(2,0,0),shL=(-20,0,-10),shR=(-20,0,10),elL=(-40,0,0),elR=(-40,0,0),sc=.98,sx=.88);Q.update(P)
    # she faces -x: her right hand is at larger z? decided by position
    for side,(x,z),dn in pts:
        y=MT+.012+float(hump(np.array(x),np.array(z)))+.028;e=.01;gx=(hump(np.array(x+e),np.array(z))-hump(np.array(x-e),np.array(z)))/(2*e);gz=(hump(np.array(x),np.array(z+e))-hump(np.array(x),np.array(z-e)))/(2*e);n=np.array([-gx,1,-gz]);n/=np.linalg.norm(n);Q=hold2(Q,np.array([x,y,z])+n*.005,side,dn,-n)
    return Q
def docw(P):
    P=dict(dict(sc=.98,sx=.88),**P);L=doc(P);o=[]
    for q in L:
        n=q[4]
        if n=='dslv' or n=='dtop':q=q[:2]+(WHT,)+q[3:]
        elif n=='h_trou':q=q[:2]+(NVY,)+q[3:]
        o.append(q)
    return o
CPOV=camera(64,58,318,(-.03,.20,-.43))
if __name__=='__main__':
    Aa=sys.argv[1:];q_=5 if 'q' in Aa else 11;base=room()+couch()+her(PF);f=A_+'dpose.pkl'
    if os.path.exists(f) and 'np' not in Aa:DP=pickle.load(open(f,'rb'))
    else:
        DP=[dochands({},((('R'),(.02,-.40),(-.75,0,.55)),(('L'),(.02,-.09),(-.75,0,-.55))))];pickle.dump(DP,open(f,'wb'))
    sv=lambda L,fn,k=1.6:cv2.imwrite(HERE+fn,cv2.resize(np.concatenate(L,1)[...,::-1],None,fx=k,fy=k,interpolation=0))
    if 'wide' in Aa:
        o=[];jobs=(('hands',1.57,DP[0],{}),) if 'q' in Aa else None
        d=go(base+sheet_(1.57)+docw(DP[0]),CAM,q_,faces=(('fskin',dict(brow=.8)),('dskin',dict(brow=-.8,gy=-.003))));o.append(colour(d));print(time.time()-t0)
        if 'q' not in Aa:pass
        d=go(base+sheet_(1.57),CPOV,q_,faces=(('fskin',dict(brow=.8)),));o.append(colour(d));print(time.time()-t0);sv(o,'t/room.png')

    if 'pq' in Aa:
        o=[]
        for ph,b in((1.57,.5),(2.6,-1.),(3.6,1.),(4.71,.2)):o.append(colour(go(base+sheet_(ph),CPOV,5,faces=(('fskin',dict(brow=b,gaze=0.,gy=-.004)),))))
        sv(o,'t/pov.png',1)
    if 'pov' in Aa:
        o=[]
        for i in range(17):o.append(colour(go(base+sheet_(math.pi/2+math.pi*i/16),CPOV,10,faces=(('fskin',dict(brow=BR,gy=-.004)),))));print(i,round(time.time()-t0),flush=True)
        bl=colour(go(base+sheet_(math.pi/2),CPOV,10,faces=(('fskin',dict(o=.05,brow=BR)),)))
        pts={i:[tuple(float(a) for a in proj(CPOV,np.array([(r*math.cos(ph),MT+float(hump(np.array(r*math.cos(ph)),np.array(BC[1]-r*math.sin(ph)),ph)),BC[1]-r*math.sin(ph))]))[0,:2]) for r in(.10,-.095)] for i in range(17) for ph in(math.pi/2+math.pi*i/16,)}
        pickle.dump(dict(fr=o,blink=bl,pts=pts),open(A_+'pov.pkl','wb'));sv([o[0],o[8],o[16],bl],'t/pov.png',1)

    if 'wides' in Aa:
        f2=A_+'dp4.pkl'
        if os.path.exists(f2):D4=pickle.load(open(f2,'rb'))
        else:
            D4=[dochands({},(('R',a,(-.75,0,.5)),('L',b,(-.75,0,-.5)))) for a,b in(((.05,-.43),(.05,-.06)),((-.07,-.36),(.10,-.12)),((-.05,-.16),(.10,-.32)))];up=dict(D4[0]);up.update(waist=(22,0,0),shR=tuple(np.array(up['shR'])+[-14,0,0]),shL=tuple(np.array(up['shL'])+[-14,0,0]));D4=[up]+D4;pickle.dump(D4,open(f2,'wb'))
        F_=lambda e=1.:(('fskin',dict(brow=BR,o=e)),('dskin',dict(brow=-.8,gy=-.003)));o={}
        o['doc']=[colour(go(base+sheet_(ph)+docw(P),CAM,10,faces=F_())) for P,ph in((D4[0],1.57),(D4[1],1.57),(D4[2],2.8),(D4[3],4.2))];print(time.time()-t0,flush=True)
        o['blink']=colour(go(base+sheet_(1.57)+docw(D4[1]),CAM,10,faces=F_(.05)))
        b0=room()+couch();o['lie']=[colour(go(b0+her(dict(PF,waist=(w,0,0),neck=(16-w*.1,-20,2)))+sheet_(1.57,z0=-.50+.004*(w-12)),CAM,10,faces=(('fskin',dict(brow=BR)),))) for w in(44,33,22,12)]
        o['lcd']=[tuple(float(a) for a in q[:2]) for q in proj(CAM,np.array([(XW_-.306,.48,.70),(XW_-.306,.28,1.06)]))];o['bel']=tuple(float(a) for a in proj(CAM,np.array([(0,MT+.45,-.235)]))[0,:2])
        pickle.dump(o,open(A_+'wide.pkl','wb'));sv(o['doc'][1:]+o['lie'][:1],'t/wide.png',1);print(o['lcd'],o['bel'],time.time()-t0)
