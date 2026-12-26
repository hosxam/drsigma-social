"""the rooms and everybody in them"""
import sys;sys.path[:0]=['/home/claude/px/vid/sleepybreath']
import bk_wire as B
from bk_wire import *
import time;t0=time.time()
V=lambda p,m,s,n:(m,None,p,s,n)
FLR=-.585;MTC=-.115;WB=-1.10
LB=(-.44,.44,.62,1.46)         # light box x0 x1 y0 y1
def her(P,nm=''):return [q[:4]+(q[4]+nm,) for q in lady1(dict(dict(sc=.95,sx=.78,twL=0.,twR=0.),**P))]
def lapt(P):
    """tunic over the lap when she sits"""
    a,b=lap(dict(dict(sc=.95,sx=.78),**P));return (a,b,K.TUN,'cloth','lap')
def seated(P,nm='',tun=K.TUN,hij=K.HIJ,tr=K.NAV,skin=K.SKW,sock=K.SOCK):
    P=dict(dict(sc=.95,sx=.78,twL=0.,twR=0.),**P);R=[pose('f_skin',P,skin,'skin','fskin'),pose('f_hijab',P,hij,'cloth','hijab'),armcut('h_skinc',P,skin,'skin',lambda c:isarm(c)&(c[:,1]<.13)),armcut('m_slv',P,tun,'cloth',lambda c:c[:,1]>-9),bibm(P,hij,'bib')]
    m=RAW['b_tee'];v=np.asarray(m.vertices,float);R.append((trimesh.Trimesh(poser(P)(v,'b_tee'),m.faces,process=False),v,tun,'cloth','top'))
    s_=np.linspace(0,1,60);pth=lambda s:np.array([0,np.interp(s,[0,.15,.6,.78,1],[.17,.04,.045,.0,-.15]),np.interp(s,[0,.15,.6,.78,1],[-.01,.05,.35,.445,.475])]);C=gaussian_filter(np.array([pth(s) for s in s_]),(2.,0),mode='nearest');T=np.gradient(C,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);th=np.linspace(0,2*np.pi,80,endpoint=False);R_=[]
    for i,s in enumerate(s_):n=np.cross(T[i],[1,0,0]);n/=np.linalg.norm(n);f=(.007*np.sin(th*8+s*5))*min(1,s*3);R_.append(C[i]+np.outer((np.interp(s,[0,.2,1],[.20,.258,.268])+f)*np.sin(th),[1,0,0])+np.outer((np.interp(s,[0,.2,1],[.14,.138,.126])+f)*np.cos(th),n))
    m=loft(R_);v=np.asarray(m.vertices);R.append((trimesh.Trimesh(P['sc']*((v*np.array([P['sx'],1,1]))@rot(*P['rroot']).T)+np.array(P['root']),m.faces,process=False),v,tun,'cloth','lap'))
    R.append(pose('h_trou',P,tr,'cloth','trou'));R.append(pose('h_boot',P,sock,'x','sock'));return [q[:4]+(q[4]+nm,) for q in R]
WHO={}
def coat():
    """white coat: shell open at the front, long to the knee as a loft"""
    ys=np.linspace(.60,-.36,70);th=np.linspace(.16,2*np.pi-.16,90);R_=[]
    for y in ys:
        rx=np.interp(y,[-.36,-.1,0,.12,.25,.40,.50,.56,.60],[.250,.236,.226,.210,.200,.196,.188,.160,.10]);rz=np.interp(y,[-.36,-.1,0,.12,.25,.40,.5,.56,.60],[.190,.172,.162,.150,.146,.146,.134,.108,.078]);lo=ss_(np.array(y),.3,-.3);f=(.008*np.sin(th*7+y*4))*lo;tt=np.interp(th,[th[0],th[-1]],[.16+.10*lo,2*np.pi-.16-.10*lo]);R_.append(np.stack([(rx+f)*np.sin(tt),np.full(90,y),(rz+f)*np.cos(tt)-.012],1))
    V_=np.concatenate(R_);F=[]
    for j in range(len(R_)-1):
        for i in range(89):a,b=j*90+i,j*90+i+1;F+=[[a,b,a+90],[b,b+90,a+90]]
    return trimesh.Trimesh(V_,np.array(F),process=False)
RAW['coat']=coat();RAW['cslv']=shell(lambda c:isarm(c)&(c[:,1]>.125)&(c[:,1]<.60),lambda v:.020+.004*(v[:,1]<.2)-.006*ss_(v[:,1],.50,.58),8);RAW['yoke']=B._yoke();_q=RAW['h_scrub'];RAW['scr']=trimesh.Trimesh(_q.vertices,_q.faces[(np.abs(_q.triangles_center[:,0])<.10)],process=False)
def doctor(P,nm='D',skirt=True):
    """the doctor: man, white coat over navy scrubs"""
    P=dict(dict(sc=1.,sx=.92,twL=0.,twR=0.),**P);R=[pose('h_skinc',P,K.SKD,'skin','skin'),pose('h_hair',P,K.HAIRP,'hair','hair'),pose('h_brow',P,K.HAIRP,'x','brow'),pose('h_trou',P,K.DADO,'cloth','dtrou'),pose('h_boot',P,K.STL,'x','shoe'),pose('scr',P,K.DADO,'cloth','scrub'),armcut('cslv',P,K.COAT,'cloth',lambda c:c[:,1]>-9)]
    for n in('yoke','coat'):
        m=RAW[n];v=np.asarray(m.vertices,float);v2=v+np.asarray(m.vertex_normals)*(.008 if n=='yoke' else 0)
        if n=='coat' and not skirt:k=m.triangles_center[:,1]>.02;m=trimesh.Trimesh(m.vertices,m.faces[k],process=False)
        R.append((trimesh.Trimesh(poser(P)(v2,'b_tee'),m.faces,process=False),v,K.COAT,'cloth',n))
    return [q[:4]+(q[4]+nm,) for q in R]
# ---------------------------------------------------------------- the rose room with the light box
def tiles_():
    T=.30;a=[];b=[]
    for i in range(-10,11):
        for k in range(-5,11):(a if (i+k)%2 else b).append(BX(i*T+.005,(i+1)*T-.005,FLR-.02,FLR,k*T+.005,(k+1)*T-.005))
    return [V(K.STL[:6],BX(-3,3,FLR-.06,FLR-.006,-1.5,3.2),'x','grout'),V(K.FLO,cat(*a),'gloss','ta'),V(K.DADO,cat(*b),'gloss','tb')]
def room1(box=True):
    P=tiles_();P+=[V(K.WALL,BX(-3,3,.02,3,WB-.12,WB),'wall','wall'),V(K.DADO,BX(-3,3,FLR,.02,WB-.12,WB),'wall','dado'),V(K.COAT,cat(BX(-3,3,.0,.05,WB,WB+.025),BX(-3,3,FLR,FLR+.09,WB,WB+.02)),'x','rail')]
    if box:
        x0,x1,y0,y1=LB;t=.05;P.append(V(K.STL,cat(rbox(x0-t,x1+t,y1,y1+t+.02,WB,WB+.12,.018,3),rbox(x0-t,x1+t,y0-t-.02,y0,WB,WB+.12,.018,3),rbox(x0-t,x0,y0-t,y1+t,WB,WB+.12,.018,3),rbox(x1,x1+t,y0-t,y1+t,WB,WB+.12,.018,3)),'gloss','lbx'));P.append(V(hx('b8dcf0 d0ecf8 e4f8fc f4fefe ffffff'),BX(x0,x1,y0,y1,WB+.04,WB+.06),'flatc','panel'))
    return P
def couch(x0=-.95,x1=.95,z0=-.62,z1=.0):
    P=[V(K.MINT,rbox(x0,x1,MTC-.09,MTC,z0,z1,.035,5),'cloth','pad'),V(K.STL,cat(rbox(x0+.04,x1-.04,MTC-.14,MTC-.09,z0+.04,z1-.04,.01,2),*[cyl((x,MTC-.12,z),(x,FLR,z),.022) for x in(x0+.14,x1-.14) for z in(z0+.09,z1-.09)],cyl((x0+.14,FLR+.12,z1-.09),(x1-.14,FLR+.12,z1-.09),.014)),'gloss','leg')];return P
def plant(x=.98,z=-.72):
    r=np.random.default_rng(6);lv=[]
    for i in range(22):
        a=r.uniform(0,6.28);L=r.uniform(.35,.75);b=r.uniform(.12,.5);w_=r.uniform(.03,.05)
        def f(u,v,a=a,L=L,b=b,w_=w_):q=u*L;rr=b*u**1.6;s=(v-.5)*2*w_*np.sin(np.pi*min(1,u*.97+.03))**.8;return (x+rr*np.cos(a)-s*np.sin(a),FLR+.32+q*(1-.35*u*b)+.25*abs(s),z+rr*np.sin(a)+s*np.cos(a))
        lv.append(grid(f,14,5))
    return [V(K.LEM,lathe([(.10,0),(.14,.26),(.155,.27),(.155,.31),(.13,.31),(.12,.26),(.001,.26)],28,None,(x,FLR,z)),'x','pot'),V(K.TUN,cat(*lv),'gloss','leaf')]
PL1=[((-1.8,2.3,2.0),2.6,.32),((.0,1.05,-.55),1.25,.25),((1.9,1.2,.6),1.5,.2)]
def lit1(d,mood=0):
    """soft room, cool spill of the light box, warm side light"""
    e=d['e'];pl=d['PL'];L0=np.minimum(pl[0]*1.4,1.3);L1=np.minimum(pl[1]*1.7,1.3);L2=np.minimum(pl[2]*1.5,1.3);a=pal_(d,.15+.66*d['v']+.20*np.minimum(L0,1)+.10*L1);a=a*(np.array([.56,.54,.70])+q8(L0)*np.array([.52,.46,.38])+q8(L1)*np.array([.26,.42,.52])+q8(L2)*np.array([.50,.30,.12]));a[e]=a[e]*.12+np.array([10,4,16])
    nm=np.array(d['names']+['']);p=nm[d['pid']];k=p=='panel';a[k]=d['su'][k];return dict(im=np.clip(a,0,255).astype(np.uint8),m=d['m'],p=d['pid'].astype(np.int8),names=d['names'],z=d['z'].astype(np.float32))
def shotx(parts,cam,faces,aon=10,w=300,h=520,pls=PL1):
    d=render(parts,cam,w=w,h=h,aon=aon,aol=.3,edge=.02,pls=pls);m=c=None
    for who,kw in faces:
        r2=dict(d);r2['names']=[('fskin' if n==who else 'zz' if n=='fskin' else n) for n in d['names']];paint(r2,**dict(dict(o=1.,mouth=0.,brow=0.,bd=False,gaze=0.,gy=0.),**kw),who='fskin')
        if m is None:m,c=r2['ovm'].copy(),r2['ovc'].copy()
        else:q=r2['ovm'];m|=q;c[q]=r2['ovc'][q]
    if 'skinD' in d['names']:
        nm=d['names'];d['names']=[('skin' if n=='skinD' else n) for n in nm];faceit(d,1.,0.,who='skin');d['names']=nm
    if m is not None:d['ovm'],d['ovc']=m,c
    return lit1(d)
def pt(cam,q,w=300,h=520):return [tuple(float(a) for a in v[:2]) for v in proj(cam,np.array(q,float),w,h)]
CS=camera(-14,9,214,(.03,.33,0))
SIT=dict(root=(.0,MTC+.095,-.10),rroot=(0,-4,0),hipL=(-86,0,-4),hipR=(-86,0,4),knL=(78,0,0),knR=(82,0,0),anL=(0,0,0),anR=(6,0,0),waist=(16,0,0),neck=(16,6,0),shL=(-30,0,-10),shR=(-30,0,10),elL=(-30,0,0),elR=(-30,0,0),sc=.95,sx=.78)
def knee(P,side,o=(0,0,0)):s=-1 if side=='R' else 1;return poser(P)(np.array([[s*.14,-.36,.075]]),'h_trou')[0]+np.array(o)
def grip(P):
    """both hands round the lower right thigh"""
    k=knee(P,'R');a=ik(P,k+np.array([-.045,.045,-.03]),'R',(.25,-.45,.85),(.15,-1,-.2),key='gR');return ik(a,k+np.array([.035,.05,.0]),'L',(-.5,-.4,.75),(-.15,-1,-.2),key='gL')
def dump(n,o):pickle.dump(o,open(A_+n+'.pkl','wb'));print(n,round(time.time()-t0),flush=True)
def prev(n,L,k=1.5):
    o=[]
    for a in L:b=a['im'].copy();b[~a['m']]=(70,60,90);o.append(b)
    cv2.imwrite(TT+n+'.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=k,fy=k,interpolation=0))
# ---------------------------------------------------------------- supine on the couch, seen from her right side
FLL,MT_=-.72,-.115
SUP=dict(root=(0,MT_+.105,-.06),rroot=(-90,0,0),waist=(2,0,0),neck=(10,0,0),shL=(4,0,-14),shR=(4,0,14),elL=(-10,0,0),elR=(-10,0,0),hipL=(0,0,-2),hipR=(0,0,2),knL=(2,0,0),knR=(2,0,0),anL=(-6,0,0),anR=(-6,0,0),sc=.95,sx=.78,twL=0.,twR=0.)
def lift(k,press=0.,up=0.,head=0.):return dict(SUP,hipL=(-25*k,0,-2),knL=(2+4*k,0,0),hipR=(-3.8+2.8*press,0,2),neck=(10+26*head,-26*head,0),waist=(2+6*head,0,0))
def heel(P,s):return poser(P)(np.array([[s*.165,-.845,-.075]]),'h_boot')[0]
def shin(P,s):return poser(P)(np.array([[s*.165,-.765,.035]]),'h_trou')[0]
def room2(cz=.0):
    WX=.95;P=[];T=.30;a=[];b=[]
    for i in range(-19,4):
        for k in range(-9,10):(a if (i+k)%2 else b).append(BX(i*T+.005,(i+1)*T-.005,FLL-.02,FLL,k*T+.005,(k+1)*T-.005))
    P=[V(K.STL[:6],BX(-6,WX,FLL-.06,FLL-.006,-3,3),'x','grout'),V(K.FLO,cat(*a),'gloss','ta'),V(K.DADO,cat(*b),'gloss','tb'),V(K.WALL,BX(WX,WX+.1,.24,3.,-3,3),'wall','wall'),V(K.DADO,BX(WX,WX+.1,FLL,.24,-3,3),'wall','dado'),V(K.COAT,cat(BX(WX-.025,WX,.21,.27,-3,3),BX(WX-.02,WX,FLL,FLL+.09,-3,3)),'x','rail')]
    # window with slats, a wall chart rail
    P.append(V(K.COAT,cat(BX(WX-.04,WX+.01,.62,.68,-.72,.32),BX(WX-.04,WX+.01,1.50,1.56,-.72,.32),BX(WX-.04,WX+.01,.62,1.56,-.76,-.70),BX(WX-.04,WX+.01,.62,1.56,.30,.36)),'x','wfr'));P.append(V(hx('6ab0d0 88c4de a6d6ea c4e6f4 e0f4fa'),BX(WX-.012,WX-.006,.66,1.52,-.72,.32),'flatc','sky'));P.append(V(K.MINT,cat(*[BX(WX-.045,WX-.03,.70+i*.085,.745+i*.085,-.70,.30) for i in range(10)]),'x','slat'))
    P.append(V(K.STL,cat(rbox(WX-.10,WX,.46,.52,.62,1.15,.012,2)),'gloss','shelf'));r=np.random.default_rng(2)
    for i in range(7):P.append(V((K.TUN,K.LEM,K.HIJ,K.MINT)[i%4],BX(WX-.09,WX-.01,.52,.52+r.uniform(.18,.27),.65+i*.066,.705+i*.066),'x','bk%d'%i))
    W=.31;P.append(V(K.MINT,rbox(-W,W,MT_-.10,MT_,-1.02,.98,.035,5),'cloth','pad'));P.append(V(K.STL,cat(rbox(-W+.03,W-.03,MT_-.15,MT_-.10,-.98,.94,.01,2),*[cyl((x,MT_-.12,z),(x,FLL,z),.024) for x in(-W+.07,W-.07) for z in(-.86,.80)],cyl((-W+.07,FLL+.14,-.86),(-W+.07,FLL+.14,.80),.014)),'gloss','leg'))
    def pill(u,v):x=lp(-.25,.25,u);z=lp(-1.0,-.62,v);e=(1-abs(2*u-1)**5)*(1-abs(2*v-1)**4);return (x,MT_+.004+.075*max(0,e)**.6-.030*np.exp(-((x/.12)**2+((z+.80)/.12)**2)),z)
    P.append(V(K.COAT,grid(pill,60,50),'cloth','pill'));return P
PL2=[((-2.4,2.3,-.6),2.8,.32),((.5,1.3,-.2),1.2,.12),((-.8,1.2,2.2),1.8,.2)]
CG=camera(78,12,160,(.2,.10,.06));CW=camera(78,12,124,(.2,.22,.27));CC=camera(78,11,252,(0,.12,.80))
def docp():
    """far side of the foot end: his left hand under the right heel, his right hand on the left shin"""
    return dict(root=(.03,-.20,1.35),rroot=(0,180,0),waist=(37,0,0),neck=(6,0,0),hipL=(-84,0,34),hipR=(-84,0,-34),knL=(76,0,0),knR=(76,0,0),anL=(6,0,0),anR=(6,0,0),shL=(-40,0,-6),shR=(-40,0,6),elL=(-30,0,0),elR=(-30,0,0),sc=1.,sx=.92)
STOOL=lambda x,z,y:[V(K.MINT,lathe([(.001,-.07),(.16,-.07),(.175,-.05),(.175,-.02),(.15,0),(.001,0)],36,None,(x,y,z)),'cloth','stl'),V(K.STL,cat(cyl((x,y-.06,z),(x,FLL+.06,z),.026),*[cyl((x,FLL+.07,z),(x+.2*math.cos(a),FLL+.03,z+.2*math.sin(a)),.016) for a in np.arange(5)*1.2566]),'gloss','stp')]
from bedr import _c,minimize
_X0={}
def ik(P,pt_,side,down,palm,n=2,key=None):
    s=-1 if side=='R' else 1;H_=_c*np.array([-s,1,1]);tip=H_[H_[:,1]<np.quantile(H_[:,1],.12)].mean(0);wr=H_[H_[:,1]>np.quantile(H_[:,1],.90)].mean(0);mid=lp(wr,tip,.55);A=np.stack([wr,mid,tip,mid+[0,0,.05]]);u=lambda q:np.array(q,float)/np.linalg.norm(q);d0=u(down);n0=u(palm);key=key or side;w=_X0.get(key);x0=np.array([-45,0,0,-60,-10*s,0,0],float) if w is None else w
    def f(x):
        q=poser(dict(P,**{'sh'+side:x[:3],'el'+side:x[3:6],'tw'+side:x[6]}))(A,'h_skinc');return 900*((q[1]-pt_)**2).sum()+.3*(1-u(q[2]-q[0])@d0)+.3*(1-u(q[3]-q[1])@n0)+.00003*((x-x0)**2).sum()
    k=4 if w is None else 1;r=min((minimize(f,x0+np.random.default_rng(i).normal(0,28,7)*(i>0),method='Nelder-Mead',options=dict(maxiter=1500,maxfev=1500,adaptive=True)) for i in range(k)),key=lambda r:r.fun);x=r.x;_X0[key]=x;print('ik',key,round(r.fun,3),flush=True);return dict(P,**{'sh'+side:tuple(x[:3]),'el'+side:tuple(x[3:6]),'tw'+side:float(x[6])})
def arms(P,u,l):return ik(ik(P,l,'L',(-.1,.0,-1),(0,1,0)),u,'R',(-.45,-.15,-.9),(0,-1,.05))
MM=dict(quadR=cat(*Q3),hamR=cat(*HAM),quadL=mirm(cat(*Q3)))
def inside(P,cam):
    """bones and the working muscles in the same pose"""
    f=poser(P);R=[]
    for n,m in [('knb',cat(*[m for _,m in organ._C['knb']])),('pel',cat(*[m for n,m in organ._load('pelvis') if re.search('(?i)compact|sacrum|coccyx',n)])),('ver',cat(*[m for n,m in organ._C['cage'] if 'vert' in n or 'disc' in n]))]:v=np.asarray(m.vertices,float);R.append((trimesh.Trimesh(f(v,'b_tee'),m.faces,process=False),v,K.BONEP,'x',n))
    for n,m in MM.items():v=np.asarray(m.vertices,float);R.append((trimesh.Trimesh(f(v,'b_tee'),m.faces,process=False),v,K.MUSP,'x',n))
    m=cat(*[m for n,m in organ._load('brain') if 'atrium' not in n and re.search('gyrus|lobule|cerebell|pole|pons|medulla|cuneus|operculum',n)]);v=np.asarray(m.vertices,float);R.append((trimesh.Trimesh(f(hd(v),'f_skin'),m.faces,process=False),v,P_['brain'],'x','brain'))
    d=render(R,cam,aon=5,aol=.05,edge=.012);nm=np.array(d['names']+['']);return dict(im=d['su'],m=d['m'],p=d['pid'].astype(np.int8),names=d['names'])
def sup(k,press,slide,cam,aon,head=0.,face=None,hand=True,up=1.):
    P=lift(k,press,0,head);hl=heel(P,-1);sh=shin(P,1);D=docp();l=hl+np.array([.0,-.030-.010*press,.02+.32*(1-slide)]);u=sh+np.array([0,.032+.16*(1-up),.03+.10*(1-up)]);D=arms(D,u,l)
    pd=V(K.LEM,rbox(hl[0]-.045,hl[0]+.045,hl[1]-.020,hl[1]-.002-.004*press,l[2]-.075,l[2]+.045,.009,3),'gloss','hpad');b=cat(pd[0]);R=room2()+her(P)+doctor(D,skirt=False)+STOOL(.03,1.37,-.30)+[(b,)+pd[1:]]
    o=shotx(R,cam,[('fskin',dict(dict(o=1.,mouth=0.,brow=-.3),**(face or {})))],aon=aon,pls=PL2);o['heel']=pt(cam,[hl])[0];o['shin']=pt(cam,[sh])[0];o['pad']=pt(cam,[(l[0]-.045,hl[1]-.012,l[2]+.045)])[0];f=poser(dict(P));o['w1']=wires(P,cam,W1);o['w2']=wires(P,cam,W2);o['w3']=wires(P,cam,W1*MI);o['P']=P
    if cam is CW or cam is CG:o['in']=inside(P,cam)
    return o
def wires(P,cam,W):
    f=poser(P);a=hd(W);h=a[:,1]>.735;q=f(a,'b_tee');q2=f(a,'f_skin');q[h]=q2[h];return proj(cam,q,300,520)[:,:2].astype(np.float32)
# ---------------------------------------------------------------- the doctor beside her: tell her
CT=camera(-14,9,236,(.16,.33,0))
FLL0=FLR
def tell(m,nod):
    S=dict(SIT,root=(-.16,MTC+.095,-.10),rroot=(0,16,0),neck=(4+5*nod,14,0),waist=(6,0,0),shL=(-24,0,-6),elL=(-50,-14,0),shR=(-24,0,6),elR=(-50,14,0))
    D=dict(root=(.56,-.10,.18),rroot=(0,-62,0),waist=(12+3*nod,0,0),neck=(4+3*nod,2,0),hipL=(-84,0,10),hipR=(-84,0,-10),knL=(74,0,0),knR=(80,0,0),shL=(-34-8*m,0,-8),elL=(-64-10*m,-10,0),shR=(-22,0,8),elR=(-58,10,0),sc=1.,sx=.92)
    st=[(trimesh.Trimesh(np.asarray(q[0].vertices)*[1,.72,1]+[0,-.07,0],q[0].faces,process=False),)+q[1:] for q in STOOL(.56,.18,-.17)]
    return shotx(room1()+couch()+seated(S)+doctor(D,skirt=False)+st,CT,[('fskin',dict(o=1.,brow=.5,mouth=0.))],ao)
def okk(k):
    """she straightens the right knee a little, calm"""
    P=dict(SIT,neck=(2,2,0),waist=(4,0,0),knR=(82-40*k,0,0),anR=(6-4*k,0,0),shL=(-24,0,-10),elL=(-48,-10,0),shR=(-24,0,10),elR=(-48,10,0));return shotx(room1()+couch()+plant()+seated(P),CS,[('fskin',dict(o=1.,brow=.5,mouth=0.))],ao)
# ---------------------------------------------------------------- parallel bars
CB=camera(-26,10,216,(.06,.42,.10))
def bars(k):
    """first step with the right leg between two bars; the physiotherapist walks beside her"""
    BY=.32;P=room1(False);P+=[V(K.LEM,cat(*[cyl((x,BY,-1.0),(x,BY,1.25),.021,18) for x in(-.27,.27)]),'gloss','bar'),V(K.STL,cat(*[cyl((x,BY,z),(x,FLR,z),.017) for x in(-.27,.27) for z in(-.85,1.05)],*[rbox(x-.04,x+.04,FLR,FLR+.025,z-.13,z+.13,.01,2) for x in(-.27,.27) for z in(-.85,1.05)]),'gloss','post'),V(K.MINT,rbox(-.21,.21,FLR,FLR+.014,-1.0,1.3,.006,2),'cloth','mat')]
    w=math.sin(math.pi*k);S=dict(root=(.0,FLR+.885-.010*w,-.02+.13*k),rroot=(3,0,0),waist=(5,0,0),neck=(8-6*k,0,0),hipR=(6-28*k,0,2),knR=(6+30*w+4*k,0,0),anR=(-4+4*k,0,0),hipL=(-6+18*k,0,-2),knL=(4+6*k,0,0),anL=(0,0,0),shL=(-20,0,-12),shR=(-20,0,12),elL=(-40,0,0),elR=(-40,0,0),sc=.95,sx=.78,twL=0.,twR=0.)
    for sd,x in(('L',.27),('R',-.27)):S=ik(S,np.array([x,BY+.030,.20]),sd,(0,-.25,1),(0,-1,0),key='b'+sd)
    T=dict(root=(.62,FLR+.885,-.12),rroot=(0,-38,0),waist=(8,0,0),neck=(6,-6,0),shL=(-26,0,-8),elL=(-60,0,0),shR=(-40-6*k,0,4),elR=(-44,16,0),hipL=(6,0,-4),hipR=(-8,0,4),knL=(4,0,0),knR=(8,0,0),sc=.97,sx=.80,twL=0.,twR=0.)
    th=[(q[0],q[1],(K.LEM if q[4] in('hijab','bib') else K.DADO if q[4] in('top','m_slv') else K.STL if q[4]=='trou' else q[2]),q[3],q[4]+'T') for q in lady1(T)]
    return shotx(P+lady1(S)+th+plant(-.95,-.75),CB,[('fskin',dict(o=1.,brow=.4,mouth=.1*k)),('fskinT',dict(o=1.,brow=.3))],ao)
# ---------------------------------------------------------------- talking
CK_=camera(0,8,214,(.02,.25,0))
def talk(k):
    P=room1(False);P.append(V(K.WOOD,cat(rbox(-.20,.24,-.20,-.17,-.60,-.18,.012,3),cyl((.02,-.18,-.40),(.02,FLR,-.40),.022),rbox(-.13,.17,FLR,FLR+.02,-.55,-.25,.01,2)),'wood3','tab'));P.append(V(K.COAT,lathe([(.001,0),(.035,0),(.045,.09),(.040,.09),(.033,.01),(.001,.01)],22,None,(-.07,-.17,-.36)),'gloss','cup'));P.append(V(K.LEM,lathe([(.001,0),(.05,.0),(.06,.03),(.03,.14),(.035,.17),(.001,.17)],24,None,(.12,-.17,-.42)),'gloss','vase'));r=np.random.default_rng(3);P.append(V(K.TUN,cat(*[cyl((.12,0,-.42),(.12+r.uniform(-.1,.1),.12+r.uniform(0,.12),-.42+r.uniform(-.06,.06)),.005,6) for _ in range(9)]),'gloss','stem'));P.append(V(K.WALL,cat(*[ball((.12+r.uniform(-.1,.1),.14+r.uniform(0,.10),-.41+r.uniform(-.06,.06)),(.024,.024,.024)) for _ in range(9)]),'gloss','flw'))
    P.append(V(K.COAT,BX(-.38,.42,.72,1.34,WB,WB+.03),'x','pfr'));P.append(V(K.MINT,BX(-.34,.38,.76,1.30,WB+.03,WB+.035),'wall','pic'));P.append(V(K.TUN,cat(grid(lambda u,v:(lp(-.34,.38,u),lp(.76,.90+.07*math.sin(u*5+1),v),WB+.040),60,8)),'x','hill'));P.append(V(K.LEM,cyl((.20,1.14,WB+.034),(.20,1.14,WB+.042),.06,30),'x','sun'))
    for x,s,pl in((-.52,1,K.MINT),(.58,-1,K.HIJ)):
        P+=[V(pl,cat(rbox(x-.25,x+.25,-.25,-.115,-.27,.25,.05,5),rbox(x-s*.24-.05,x-s*.24+.05,-.16,.42,-.25,.23,.045,5)),'cloth','arm%d'%s),V(K.WOOD,cat(*[cyl((x+a*.2,-.24,b*.19),(x+a*.22,FLR,b*.21),.018) for a in(-1,1) for b in(-1,1)]),'wood3','lg%d'%s)]
    A=dict(SIT,root=(-.50,MTC+.095,0),rroot=(0,54,0),neck=(4-3*k,-6,0),waist=(6+3*k,0,0),shL=(-28-8*k,0,-8),elL=(-54-14*k,-6,0),shR=(-22,0,6),elR=(-50,18,0))
    D=dict(SIT,root=(.56,MTC+.095,0),rroot=(0,-52,0),neck=(4+5*k,6,0),waist=(8+2*k,0,0),shL=(-22,0,-6),elL=(-48,-18,0),shR=(-24,0,6),elR=(-52,16,0),sc=.97)
    return shotx(P+seated(A)+seated(D,'T',tun=K.DADO,hij=K.LEM,tr=K.STL,skin=K.SKD,sock=K.WOOD),CK_,[('fskin',dict(o=1.,brow=.5,mouth=.22*k)),('fskinT',dict(o=1.,brow=.3))],ao)
if __name__=='__main__':
    A=sys.argv[1:];q='q' in A;ao_=ao=4 if q else 10
    if 'sit' in A:
        base=room1()+couch()+plant();L=[];G=grip(SIT);pickle.dump(G,open(A_+'grip.pkl','wb'))
        for kl,e,br,nk in(((0,1.,-.8,16),) if q else ((0,1.,.7,8),(.5,1.,.9,11),(1.,.4,1.,14))):
            P=dict(G,neck=(nk,6,0),waist=(16-5*kl,0,0),knL=(78-26*kl,0,0),anL=(-10*kl,0,0));L.append(shotx(base+seated(P),CS,[('fskin',dict(o=e,brow=br,mouth=.1*kl))],ao_))
        x0,x1,y0,y1=LB;box=pt(CS,[(x0,y1,WB+.06),(x1,y1,WB+.06),(x1,y0,WB+.06),(x0,y0,WB+.06)]);dump('sit',dict(L=L,box=box,knee=pt(CS,[knee(G,'R')])[0]));prev('sit',L)
    if 'sup' in A:
        L=[sup(1,1,1,CW,ao_),sup(0,0,1,CC,ao_),sup(1,1,1,CC,ao_)];prev('sup',L,1.4);print(time.time()-t0)
        a=L[0]['im'].copy();g=L[0]['in'];a[g['m']]=g['im'][g['m']];cv2.polylines(a,[L[0]['w1'].astype(np.int32)],False,(255,210,60),2);cv2.polylines(a,[L[0]['w2'].astype(np.int32)],False,(60,210,230),2);cv2.imwrite(TT+'ins.png',cv2.resize(a[...,::-1],None,fx=2.4,fy=2.4,interpolation=0))
    if 'close' in A:
        L=[]
        for k,p,s_,u in((0,0,0,0),(0,0,.5,0),(0,0,1,0),(0,0,1,.5),(0,0,1,1),(.25,.0,1,1),(.5,.4,1,1),(.75,.8,1,1),(1,1,1,1)):L.append(sup(k,p,s_,CC,ao_,up=u));print(k,round(time.time()-t0),flush=True)
        dump('close',L);prev('close',L,1)
    if 'wide' in A:
        L=[]
        for k,p,s_,u,h,f in((0,0,0,0,0,{}),(0,0,1,0,.55,dict(brow=-1.,mouth=.3)),(0,0,1,1,.3,{}),(.35,.2,1,1,.3,{}),(.7,.7,1,1,.3,{}),(1,1,1,1,.3,{})):L.append(sup(k,p,s_,CW,ao_,up=u,head=h,face=f));print(k,round(time.time()-t0),flush=True)
        dump('wide',L);prev('wide',L,1)
    if 'tell' in A:
        L=[tell(0,0)] if q else [tell(0,0),tell(1,0),tell(1,1)];dump('tell',L);prev('tell',L)
    if 'ok' in A:
        L=[okk(1)] if q else [okk(0),okk(.5),okk(1)];dump('ok',L);prev('ok',L)
    if 'bars' in A:
        L=[bars(0),bars(1)] if q else [bars(k) for k in(0,.2,.4,.6,.8,1.)];dump('bars',L);prev('bars',L)
    if 'talk' in A:
        L=[talk(1)] if q else [talk(0),talk(1)];dump('talk',L);prev('talk',L)
    if 'glass' in A:
        L=[]
        for k,p in((0,0),(.35,.2),(.7,.7),(1,1)):L.append(sup(k,p,1,CG,ao_,up=1.,head=.2));print(k,round(time.time()-t0),flush=True)
        dump('glass',L);prev('glass',L,1)
