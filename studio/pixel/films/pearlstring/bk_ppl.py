"""the clinic by the sea: her (sky scarf, plum dress), her husband (white kandura), the doctor (navy scarf, white coat); terracotta wall, arched window"""
import sys;sys.path.insert(0,'/home/claude/px/vid/pearlstring')
from pset import *
import pset
from kit import noise
import kit as K_
HERE='/home/claude/px/vid/pearlstring/'
PK=dict(terr=hx('3a1210 5c2018 803224 a04834 bc6248 d07e5e e09a78 ecb696 f6d0b6 fce6d4 fff6ea'),sand=hx('4a3426 6e5240 947458 b69472 d0b08c e2c8a6 f0dcc0 f8ead4 fef6e6 ffffff ffffff'),
 sky=hx('102438 1c3c58 2c587a 40769a 5a94b6 7ab0cc 9cc8dc bedcea dceef6 f2fafc ffffff'),plum=hx('1c0820 301038 48194f 622668 7c3680 964c98 b068b0 c88cc6 deb2da f0d6ec fcf0fa'),
 white=hx('3c4458 5a6478 7a8496 98a2b0 b2bac6 c8ced8 dce0e6 eceef2 f8f8f8 ffffff ffffff'),navy=PC['navy'],oak=hx('2a1210 44201a 623426 824c34 a26644 be8256 d49e6e e6b98a f3d2a8 fce8c8 fff8e4'),
 sea=hx('04242c 083a44 0e5460 18707c 2a8e96 48aaac 70c4c0 9cdad2 c6ece4 e6f8f4 ffffff'),steel=PC['grey'],dark=hx('060814 0c1020 141a2e 1e263e 2a3450 384464 4a587a 607092 7c8cac a0aec8 ccd6e6'),hair=hx('0a0506 140a0a 200f0e 2e1814 3e221c 522e26 6a4034 845646 a07260 c09a88 e0c8bc'))
SKW=hx('34150f 5a2a1e 7e402c a25c40 be7a54 d6966c e8b086 f4c8a2 fcdebe fff0dc ffffff');SKH=(P_['skin']*.60+P_['skindark']*.40).astype(np.uint8);SKD=SKB
WHO['M']=dict(sk=SKW,hj=PK['sky'],dr=PK['plum'],sc=.95,sx=.78);WHO['N']=dict(sk=SKD,hj=PK['navy'],dr=PK['white'],sc=.95,sx=.78)
RAW['k_slv']=shell(lambda c:isarm(c)&(c[:,1]>.105)&(c[:,1]<.60),lambda v:.010+.008*(1-ss_(v[:,1],.12,.25))-.004*ss_(v[:,1],.50,.58),10)
RAW['b_kan']=shell(lambda c:(isarm(c)&(c[:,1]>.36))|(tors(c)&(c[:,1]>-.03)&(c[:,1]<.645-.03*np.clip(c[:,2]/.1,0,1)*(np.abs(c[:,0])<.08))),lambda v:.008+.016*np.clip((.40-v[:,1])/.3,0,1),16)
def flatc_(m):
    v=np.asarray(m.vertices).copy();x,y,z=v.T;a=.185;b=np.interp(y,[-.05,.2,.38,.48,.56,.60],[.150,.148,.142,.126,.095,.05]);k=(np.abs(x)<a*.98)&(z>.0)&(y<.60);v[:,2]=np.where(k,np.maximum(z,b*np.sqrt(np.clip(1-(x/a)**2,0,1))**.8-.012),z);q=trimesh.Trimesh(v,m.faces,process=False);trimesh.smoothing.filter_laplacian(q,lamb=.4,iterations=3);return q
RAW['b_kan']=flatc_(RAW['b_kan']);RAW['b_tee']=flatc_(RAW['b_tee'])
HP,WP=520,300;F=FL0
def dump(n,o):pickle.dump(o,open(A_+n+'.pkl','wb'));print(n,round(time.time()-t0,1),flush=True)
def guy(P,sit=True,ph=0.):
    P=dict(dict(sc=1.,sx=.92,twL=0.,twR=0.),**P);R=[pose('h_skinc',P,SKH,'skin','skin'),pose('h_hair',P,PK['hair'],'hair','hair'),pose('h_brow',P,PK['hair'],'x','brow'),armcut('k_slv',P,PK['white'],'cloth',lambda c:c[:,1]>-9)[:4]+('hslv',),pose('b_kan',P,PK['white'],'cloth','kan')]
    th=np.linspace(0,2*np.pi,48,endpoint=False);col=loft([np.stack([rx*np.sin(th),y-.022*np.cos(th),rz*np.cos(th)-.022],1) for y,rx,rz in((.570,.150,.105),(.605,.128,.105),(.632,.104,.094),(.655,.086,.085),(.680,.078,.080),(.680,.072,.075),(.650,.074,.076))]);v=np.asarray(col.vertices,float);R.append((trimesh.Trimesh(poser(P)(v,'b_tee'),col.faces,process=False),v,PK['white'],'x','col'))
    if sit:r=lowrobe(P)
    else:r=robe(P,ph,1.)
    R.append((r[0],r[1],PK['white'],'cloth','krobe'))
    if not sit:R+=[q for q in woman('N',dict(P,sc=1.),ph,1.,extra=False)[0] if q[4]=='shoe']
    return R
def arch(x0,x1,y0,y1,Z):
    """wall panel with an arched opening"""
    c=(x0+x1)/2;r=(x1-x0)/2;P=[BX(-4,x0,-.02,2.6,Z-.06,Z),BX(x1,4,-.02,2.6,Z-.06,Z),BX(x0,x1,-.02,y0,Z-.06,Z),BX(x0,x1,y1+r+.0,2.6,Z-.06,Z)]
    n=26
    for i in range(n):xa,xb=lp(x0,x1,i/n),lp(x0,x1,(i+1)/n);xm=(xa+xb)/2-c;P.append(BX(xa,xb,y1+math.sqrt(max(0,r*r-xm*xm)),y1+r+.01,Z-.06,Z))
    a=np.linspace(0,np.pi,30);fr=[cyl((c+r*math.cos(p),y1+r*math.sin(p),Z+.01),(c+r*math.cos(q),y1+r*math.sin(q),Z+.01),.030,8) for p,q in zip(a,a[1:])]+[BX(x0-.03,x0+.03,y0,y1,Z-.03,Z+.04),BX(x1-.03,x1+.03,y0,y1,Z-.03,Z+.04),BX(x0-.08,x1+.08,y0-.05,y0,Z-.05,Z+.12)]
    lt=[BX(c-.010,c+.010,y0,y1+r,Z-.05,Z-.03)]+[BX(x0,x1,y-.009,y+.009,Z-.05,Z-.03) for y in(lp(y0,y1,.5),y1)]
    return cat(*P),cat(*fr),cat(*lt)
Z=-1.25
def room(wx=(-.42,.40),desk=True,wy=(.44,1.02),items=True):
    w,fr,lt=arch(wx[0],wx[1],wy[0],wy[1],Z);P=[(BX(-4,4,F-.05,F,Z,6),None,PK['sand'][:9],'floor','floor'),(w,None,PK['terr'],'wall','wall'),(BX(-4,4,F,-.02,Z-.05,Z+.012),None,PK['sea'],'brick','dado'),(BX(-4,4,-.03,.02,Z,Z+.03),None,PK['sand'],'x','rail'),(fr,None,PK['sand'],'x','win'),(lt,None,PK['white'],'x','win2')]
    # hanging brass-less lantern: white glass globe
    if items:
        P.append((cat(cyl((1.0,1.25,Z+.3),(1.0,2.4,Z+.3),.008,6)),None,PK['dark'],'x','cord'));P.append((ball((1.0,1.12,Z+.3),(.13,.13,.13)),None,PK['white'][4:],'gloss','globe'))
        P.append((cat(rbox(-1.05,-.72,.55,1.0,Z,Z+.03,.01,2)),None,PK['oak'],'wood3','cfr'));P.append((BX(-1.02,-.75,.58,.97,Z+.03,Z+.034),None,PK['sand'][3:],'x','pic'))
    if desk:P+=[(cat(rbox(-1.25,1.25,-.235,-.185,.0,.66,.014,2)),None,PK['white'],'gloss','table'),(cat(rbox(-1.2,1.2,F+.02,-.235,.06,.60,.01,2)),None,PK['oak'],'wood3','tleg')]
    return P
def mlit(d):
    e=d['e'];L0=np.minimum(d['PL'][0]*1.5,1.3);L1=np.minimum(d['PL'][1]*1.6,1.3);a=pal_(d,.13+.64*d['v']+.18*np.minimum(L0,1)+.12*L1);a=a*(np.array((.56,.54,.66))+q8(L0)*np.array((.50,.44,.32))+q8(L1)*np.array((.55,.42,.26)));a[e]=a[e]*.12+np.array([14,5,14]);return np.clip(a,0,255).astype(np.uint8)
def sea(y0,y1,sc=1.,cx=150):
    """sky, water and one small sailing boat, painted behind the window"""
    im=np.zeros((HP,WP,3),np.uint8);n=noise(HP,WP,12,3);yh=y0+.62*(y1-y0);v=np.clip((K_.Y_[:HP,:WP]-y0)/(yh-y0),0,1);im[:]=K_.ramp(np.clip(.08+.8*v+.07*n,0,.99),hx('58b4dc 7cc8e4 a4dcec cceeee f0f4e0 fee8c0'),.9);k=K_.Y_[:HP,:WP]>=yh;w=np.sin(K_.Y_*1.7+2*np.sin(K_.X_*.11+K_.Y_*.3));im[k]=K_.ramp(np.clip(.62-.006*(K_.Y_-yh)+.13*(w>.72)+.05*n,0,.99),hx('0c5a6c 187c8c 2c9ca6 58bcbc 94dcd2 dcfaf0'),.9)[k]
    s=sc;x,y=int(cx+16*s),int(yh+5*s);cv2.fillPoly(im,[np.array([(x-13*s,y),(x+13*s,y-1*s),(x+9*s,y+5*s),(x-9*s,y+5*s)]).astype(np.int32)],(84,40,28));cv2.fillPoly(im,[np.array([(x-9*s,y-2*s),(x+8*s,y-24*s),(x+7*s,y-3*s)]).astype(np.int32)],(255,248,232));cv2.line(im,(x,int(y)),(x,int(y-18*s)),(84,40,28),1);return im
PL=[((-1.2,1.6,2.2),2.5,.30),((.0,.9,-.75),1.0,.25)]
def comp(P,cam,faces,bg,aon=12,w=WP):
    d=render(P,cam,w=w,h=HP,aon=aon,aol=.3,edge=.02,pls=PL);m=c=None
    for who,kw in faces:
        if who not in d['names']:continue
        nm=list(d['names'])
        if who=='nskin':d['names']=['fskin' if n==who else('_' if n=='fskin' else n) for n in nm]
        paint(d,**dict(dict(o=1.,mouth=0.,brow=.1,bd=False),**kw),who='fskin' if who=='nskin' else who);d['names']=nm
        if m is None:m,c=d['ovm'].copy(),d['ovc'].copy()
        else:k=d['ovm'];m|=k;c[k]=d['ovc'][k]
    if m is not None:d['ovm'],d['ovc']=m,c
    im=mlit(d);im[~d['m']]=bg[~d['m']];return dict(im=im,d=d)
SITW=dict(hipL=(-86,0,-4),hipR=(-86,0,4),knL=(82,0,0),knR=(80,0,0))
def her(x=-.30,yaw=14,nk=(5,-6,0),hold_=False):
    b=base('M',root=(x,-.36,-.40),rroot=(0,yaw,0),waist=(6,0,0),neck=nk,shL=(-22,0,-6),shR=(-22,0,6),elL=(-46,0,0),elR=(-46,0,0),**SITW);return b
def him(x=.31,yaw=-14,nk=(5,6,0)):return dict(root=(x,-.40,-.40),rroot=(0,yaw,0),waist=(6,0,0),neck=nk,shL=(-20,0,-9),shR=(-20,0,9),elL=(-34,0,-20),elR=(-34,0,20),sc=1.,sx=.92,twL=0.,twR=0.,**SITW)
PALM=(0,-1.,.05);WR=hx('0a1a2c 10283e 183a54 224e6a 306480 427a94 5890a4 76a8b4 9ac0c4 c0d8d6 e6f0ea')
def world(P,p):return (np.array(p)-np.array(P['root'],float))@rot(*P['rroot'])
def pw(P,p,side,u,palm=PALM):R0=rot(*P['rroot']);return hands_(P,**{side:(tuple(world(P,p)),tuple(np.array(u,float)@R0),tuple(np.array(palm,float)@R0))})
def pot(x,z,s=1.):
    y=-.185;return [(lathe([(.001,0),(.052,0),(.058,.01),(.060,.115),(.001,.115)],34,None,(x,y,z)),None,PK['white'][3:],'gloss','pot'),(lathe([(.001,.112),(.066,.112),(.068,.118),(.068,.150),(.062,.156),(.001,.156)],34,None,(x,y,z)),None,PK['sea'],'gloss','lid')]
if __name__=='__main__':
    q='q' in sys.argv;n=3 if q else 11;A=sys.argv[1:]
    CC=camera(0,11,262,(.0,.23,0))
    a=her();a=pw(a,(-.40,-.165,.22),'R',(.55,0,.8));a=pw(a,(-.10,-.150,.24),'L',(.8,0,.45));h=him()
    h1=dict(h,waist=(8,0,6))
    pr=lambda C,*p:tuple(float(v) for v in proj(C,np.array([p],float),WP,HP)[0,:2])
    if 'pair' in A:
        bg=room();sk=sea(pr(CC,0,1.42,Z)[1],pr(CC,0,.44,Z)[1],1.1);o={}
        K=dict(i0=(a,h,dict(brow=1.),dict(brow=.8)),i1=(a,h,dict(o=.05,brow=1.),dict(brow=.8)),look=(dict(a,neck=(5,20,0)),dict(h1,neck=(5,-22,0)),dict(brow=.5,smile=.4),dict(brow=.3,smile=.4)),look1=(dict(a,neck=(5,20,0)),dict(h1,neck=(5,-22,0)),dict(o=.05,brow=.5,smile=.4),dict(brow=.3,smile=.4)),hap=(dict(a,neck=(2,-2,0)),dict(h1,neck=(2,2,0)),dict(brow=.3,smile=.6),dict(brow=.2,smile=.6)))
        if q:K={k:K[k] for k in('i0','look')}
        for k,(p,g,f1,f2) in K.items():
            for f in(f1,f2):f.pop('smile',None)
            L,_=woman('M',p,sit=True,extra=False);r=comp(bg+L+guy(g),CC,(('fskin',f1),('skin',f2)),sk,n);o[k]=r['im'];print(k,time.time()-t0,flush=True)
        o['hands']=pr(CC,-.03,-.13,.24);cv2.imwrite(HERE+'t/pair.png',np.concatenate([v for v in o.values() if isinstance(v,np.ndarray)],1)[...,::-1])
        if not q:dump('pair',o)
    if 'him' in A:
        CH=camera(4,10,400,(.02,.26,0));g=him(.02,-6,(5,2,0));g2=dict(g,neck=(16,-6,0));bg=room(wx=(-.62,.02),wy=(.44,1.0));sk=sea(pr(CH,-.3,1.3,Z)[1],pr(CH,-.3,.44,Z)[1],1.4,70);o=[]
        for p,f in((g,dict(o=1.,brow=.5)),(g,dict(o=.05,brow=.5)),(g2,dict(o=.7,brow=.5)))[:1 if q else 3]:o.append(comp(bg+guy(p)+pot(.02,.42),CH,(('skin',f),),sk,n)['im']);print('him',time.time()-t0,flush=True)
        cv2.imwrite(HERE+'t/him.png',np.concatenate(o,1)[...,::-1])
        if not q:dump('him',dict(im=o,pot=pr(CH,.02,-.10,.42)))
    if 'doc' in A:
        CD=camera(-8,9,330,(.04,.28,0));b=base('N',root=(.30,-.36,-.40),rroot=(0,-34,0),waist=(6,0,0),neck=(4,-14,0),shL=(-22,0,-6),shR=(-22,0,6),elL=(-46,0,0),elR=(-46,0,0),**SITW);b=pw(b,(.42,-.165,.20),'L',(-.6,0,.7));b=pw(b,(.02,.16,-.02),'R',(-.95,.2,.05),(-.2,-.4,-.8));bg=room(wx=(.10,.76),items=False);sk=sea(pr(CD,.4,1.35,Z)[1],pr(CD,.4,.44,Z)[1],1.2,235)
        R0=rot(0,16,0);T=lambda m:trimesh.Trimesh(np.asarray(m.vertices)@R0.T+np.array([-.24,.23,-.06]),m.faces,process=False);mon=[(T(cat(rbox(-.29,.29,-.27,.27,-.03,.02,.02,3),rbox(-.03,.03,-.40,-.25,-.03,.0,.008,2),rbox(-.12,.12,-.415,-.395,-.09,.09,.008,2))),None,PK['dark'],'gloss','mon'),(T(BX(-.265,.265,-.245,.245,.0201,.0215)),None,PK['dark'][:2],'flatc','scr')];o=[]
        for f in(dict(brow=.4,gaze=-.002),dict(o=.05,brow=.4))[:1 if q else 2]:
            L,_=woman('N',b,sit=True,extra=False);L=[(x[0],x[1],PK['white'] if x[4] in('m_slv','top','robe') else x[2],x[3],'n'+x[4][1:] if x[4]=='fskin' else x[4]) for x in L];r=comp(bg+L+mon,CD,(('nskin',f),),sk,n);o.append(r['im']);print('doc',time.time()-t0,flush=True)
        c4=[tuple(float(v) for v in proj(CD,(np.array([p],float)@R0.T+np.array([-.24,.23,-.06])),WP,HP)[0,:2]) for p in((-.265,.245,.022),(.265,.245,.022),(.265,-.245,.022),(-.265,-.245,.022))];scr=np.array(r['d']['names']+[''])[r['d']['pid']]=='scr';cv2.imwrite(HERE+'t/doc.png',np.concatenate(o,1)[...,::-1])
        if not q:dump('doc',dict(im=o,c=c4,scr=scr))
    if 'walk' in A:
        CW_=camera(38,6,232,(0,-.05,0));o=[]
        for i in((1,) if q else range(8)):
            u=i/8;s_=math.sin(2*math.pi*u);co=math.cos(2*math.pi*u);L,_=woman('M',dict(root=(.30,.012*abs(co),.12),rroot=(0,0,0),waist=(3,0,0),neck=(3,-8,0),shL=(16*s_,0,-7),shR=(-16*s_,0,7),elL=(-16,0,0),elR=(-16,0,0)),u,1.,extra=False)
            G=guy(dict(root=(-.34,.012*abs(co),-.14),rroot=(0,0,0),waist=(3,0,0),neck=(2,10,0),shL=(-18*s_,0,-7),shR=(18*s_,0,7),elL=(-18,0,0),elR=(-18,0,0)),False,(u+.5)%1)
            r=comp(L+G,CW_,(('fskin',dict(brow=.4)),('skin',dict(brow=.4))),np.zeros((HP,WP,3),np.uint8),n);o.append(dict(im=r['im'],m=r['d']['m']));print('walk',time.time()-t0,flush=True)
        b=[]
        for r in o[::3]:a_=r['im'].copy();a_[~r['m']]=(120,190,200);b.append(a_)
        cv2.imwrite(HERE+'t/walk.png',np.concatenate(b,1)[...,::-1])
        if not q:dump('walk',o)
