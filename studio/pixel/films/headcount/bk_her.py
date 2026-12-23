"""her: mustard clinic, powder-blue scarf, wine dress. seat / glass body with real lungs, liver, brain / later with a newborn / close face"""
import sys;sys.path.insert(0,'/home/claude/px/vid/headcount')
from bk_base import *
import organ as O
PK['must']=hx('22140a 3a2410 563618 724a1e 8e6026 a67630 ba8c3e cca254 dcb872 eacf98 f6e6c4')
PK['wine']=hx('16040e 2a0a1a 431228 5e1c38 7a2a4a 963e5e b05874 c87a90 dea2b0 f0ccd2 fcf0f0')
PK['powd']=hx('14202e 22364a 345068 4a6e88 648ca4 80a8bc 9cc0d0 b8d6e0 d2e8ee e8f6f8 ffffff')
PK['petr']=hx('04141a 08242c 0e3840 165058 206a70 32868a 52a2a2 7cbebA a8d8d0 d2ece6 f4fcfa'.lower())
WHO['M']=dict(sk=SKB,hj=PK['powd'],dr=PK['wine'],sc=.95,sx=.78)
def plant(x,z,s=1.):
    r=np.random.default_rng(5);lv=[]
    for i in range(15):
        a=i*2.4;L=r.uniform(.45,.85)*s;b=r.uniform(.25,.6);w=.055*s
        def f(u,v,a=a,L=L,b=b,w=w):q=u*L;rr=b*q*(.4+u);y=F+.40+q*(1-.35*u*u*b*2);t=(v-.5)*2*w*math.sin(math.pi*min(1,u*.95+.04))**.7;return (x+rr*math.cos(a)-t*math.sin(a),y+abs(t)*.3,z+rr*math.sin(a)+t*math.cos(a))
        lv.append(grid(f,18,6))
    return [(cat(*lv),None,PC['green'],'gloss','leaf'),(lathe([(.001,0),(.13,0),(.17,.34),(.185,.36),(.185,.41),(.16,.41),(.15,.36),(.001,.35)],34,None,(x,F,z)),None,PK['ivory'],'gloss','pot')]
CLX=dict(x0=-.80,x1=-.30,y0=.38,y1=.82)
def clinic(mon=True,z=-1.0):
    Z=z;P=[(BX(-4,4,F-.05,F,Z,6),None,PC['floor'][3:],'floor','floor'),(BX(-4,4,.02,2.6,Z-.06,Z),None,PK['must'],'wall','wall'),(BX(-4,4,F,.02,Z-.05,Z+.012),None,PK['petr'],'brick','dado'),(BX(-4,4,.00,.05,Z,Z+.035),None,PK['ivory'],'x','rail')]
    if mon:
        q=CLX;P.append((rbox(q['x0']-.05,q['x1']+.05,q['y0']-.05,q['y1']+.05,Z,Z+.07,.02,3),None,PC['tyre'],'gloss','mon'));P.append((BX(q['x0'],q['x1'],q['y0'],q['y1'],Z+.07,Z+.073),None,PC['tyre'][:2],'flatc','scr'))
    return P
def cchair(x,z):return [(cat(rbox(x-.27,x+.27,-.46,-.38,z-.25,z+.27,.03,3),rbox(x-.25,x+.25,-.14,.22,z-.30,z-.24,.03,3)),None,PK['petr'],'cloth','seat'),(cat(*[cyl((x+a,F,z+b),(x+a,-.44,z+b),.016,10) for a in(-.24,.24) for b in(-.24,.24)],*[cyl((x+a,-.44,z-.27),(x+a,.0,z-.27),.016,10) for a in(-.2,.2)]),None,PK['steel'],'gloss','legs')]
CM=camera(-14,9,262,(.0,.12,0))
def bseat():
    P=clinic()+cchair(.03,-.36)+plant(.80,-.62,1.1)
    b=base('M',root=(.12,-.34,-.40),rroot=(0,-6,0),waist=(4,0,0),neck=(4,0,0),shL=(-22,0,-6),shR=(-22,0,6),elL=(-46,0,0),elR=(-46,0,0),**S_);b=hands_(b,L=((.045,.105,.30),(-.8,-.25,.5)),R=((-.055,.125,.31),(.8,-.25,.5)))
    o=dict(her=[]);pr=lambda *p:tuple(float(q) for q in proj(CM,np.array([p],float),WP,HP)[0,:2])
    for f,n in((dict(o=.9,brow=.5),(4,0,0)),(dict(o=.05,brow=.5),(4,0,0)),(dict(o=.9,brow=1.0),(-2,-34,0)),(dict(o=.05,brow=1.0),(-2,-34,0))):
        L,_=woman('M',dict(b,neck=n),sit=True,extra=False);q=comp(P+L,CM,[((-1.2,1.9,1.6),2.4,.30),((-.6,.9,-.5),.9,.25)],'am',None,11,f);o['her'].append(q['im'])
    q=CLX;o['scr']=[pr(q['x0'],q['y1'],-.927),pr(q['x1'],q['y1'],-.927),pr(q['x1'],q['y0'],-.927),pr(q['x0'],q['y0'],-.927)];o['face']=pr(.12,.36,-.3);dump('seat',o);return o['her']
def bglass():
    """standing, clothed, seen as glass; organs in the same frame"""
    os.chdir('/home/claude/px/mesh');CG=camera(0,2,560,(0,.505,0));b=base('M',root=(0,0,0),shL=(0,0,-6),shR=(0,0,6),neck=(0,0,0));L,P=woman('M',b,extra=False);d=render(L,CG,w=WP,h=HP,aon=12,aol=.2,edge=.02,pls=PL)
    o=dict(her=dict(im=mlit(d,'cl'),m=d['m']));go=poser(P);out=[L]
    def org(f,rx,pal,st,head=False,nm='x'):
        R_=[]
        for n,m in O._load(f):
            if re.search(rx,n):v=np.asarray(m.vertices,float);R_.append((trimesh.Trimesh(go((v-np.array([0,.82,0]))*np.array([.86,.86,.86])+np.array([-.004,.803,0]) if head else v,'h_helm' if head else 'organ'),m.faces,process=False),v,pal,st,nm))
        return R_
    G=dict(lung=org('lung','.',P_['lung'],'skin')+org('trachea','.',P_['cart'],'x')+org('bronchus','.',P_['cart'],'x'),liver=org('liver','.',P_['liver'],'skin'),brain=org('brain','.',P_['brain'],'skin',True))
    for k,p in G.items():
        d=render(p,CG,w=WP,h=HP,aon=16,aol=.03,edge=.006,pls=());a=np.clip(pal_(d,.08+.86*d['v']),0,255);a[d['e']]=a[d['e']]*.2;o[k]=dict(im=a.astype(np.uint8),m=d['m']);ys,xs=np.nonzero(d['m']);o[k]['c']=(float(xs.mean()),float(ys.mean()));print(k,o[k]['c'],flush=True)
    dump('glass',o);bg=np.zeros((HP,WP,3),np.uint8);bg[:]=(30,34,20);h=o['her'];bg[h['m']]=(h['im'][h['m']]*.5).astype(np.uint8)
    for k in G:bg[o[k]['m']]=o[k]['im'][o[k]['m']]
    return [h,bg]
def bbab():
    """months and years later, at home by the window"""
    PK['coral0']=PK['coral'];PK['mint']=PK['must'];PK['sage']=PK['petr'];PK['coral']=PK['powd'];PK['butter']=hx('3a3040 5c5060 7e7078 a0908e beaea2 d6c8b6 e8dcca f4ecdc fcf7ec ffffff ffffff')
    CB=camera(-6,7,372,(-.03,.42,0));bg=[q for q in kitchen(False) if q[4] not in('tile','shelf','cup','top','unit','unit2','kettle')];sk=sky(WP,HP,0,250);b=base('M',root=(-.02,F+.915*.95,-.35),rroot=(0,6,0),waist=(3,0,0),neck=(16,-16,0),shL=(-22,0,-8),shR=(-22,0,8),elL=(-70,0,0),elR=(-70,0,0))
    b=hands_(b,L=((-.02,.315,.33),(-.97,-.12,.05)),R=((.03,.245,.22),(.97,.05,.05)));L,PB=woman('M',b,extra=False);c=np.array(PB['root'])+np.array([-.105,.345,.20]);R0=rot(-24,0,0)@rot(0,-6,0)@rot(0,0,-13);o=[]
    for f in(dict(o=.62,brow=1.1),dict(o=.05,brow=1.1)):
        q=comp(bg+plant(.62,-.75,1.25)+L+swad(c,R0,.98),CB,PL,'am',sk,11,f);d=q['d'];im=q['im'];A=d['A'];k=np.array(d['names']+[''])[d['pid']]=='bskin';x,y=A[...,0]+.055,A[...,1]-.004
        for s_ in(-1,1):e=(x-s_*.022);im[k&(np.abs(e)<.0125)&(np.abs(y-.006+.35*np.maximum(0,.010-np.abs(e)))<.0020)]=(84,36,34);im[k&(np.abs(e)<.011)&(np.abs(y-.021)<.0014)]=(176,120,92)
        im[k&(np.hypot(x/.0062,(y+.008)/.0045)<1)]=(222,146,116);im[k&(np.abs(x)<.0095)&(np.abs(y+.0235-.5*np.abs(x)*.3)<.0026)]=(178,74,70)
        o.append(im)
    dump('baby',dict(im=o));return o
if __name__=='__main__':
    for k in sys.argv[1:]:
        L=dict(seat=bseat,glass=bglass,baby=bbab)[k]();showim(L,'t/r_%s.png'%k,1.5)
