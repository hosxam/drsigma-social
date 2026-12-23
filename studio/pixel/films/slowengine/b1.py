"""people on the evening pitch"""
from gal import *
import time
D_='/home/claude/px/vid/slowengine/';T0=time.time();TEST='t' in sys.argv;AON=5 if TEST else 16
def pk(r,keep=()):
    ys,xs=np.nonzero(r['m']);a,b,c,e=ys.min(),ys.max()+1,xs.min(),xs.max()+1;o=dict(im=r['im'][a:b,c:e],m=r['m'][a:b,c:e],o=(c,a))
    for k in keep:o[k]=r[k][a:b,c:e]
    return o
V_={n:np.asarray(RAW[n].vertices,float)[::7] for n in('h_boot','h_trou')}
def gr(P,up=0.,fl=0.):
    P=dict(P);r=np.array(P.get('root',(0,0,0)),float);P['root']=r;f=poser(ks(P));lo=min(f(V_[n],n)[:,1].min() for n in V_);r[1]-=lo-fl-up;return P
from scipy.interpolate import CubicSpline
PH=[0,.12,.25,.38,.50,.62,.75,.88,1];cs=lambda y:CubicSpline(PH,y,bc_type='periodic')
FH,FK,FA=map(cs,([-26,0,20,24,2,-36,-60,-50,-26],[18,20,14,46,96,102,72,26,18],[-6,-12,22,34,20,4,-8,-8,-6]))
def run(p,arms=0,ry=0,lean=9):
    a,b=p%1,(p+.5)%1;h=lambda q:float(FH(q));s=math.sin(2*np.pi*(p+.03));aL,aR=(h(b)+16)*.9,(h(a)+16)*.9
    P=dict(rroot=(lean,ry,0),waist=(6,10*s,0),neck=(-12,-7*s,0),hipL=(h(a),0,0),hipR=(h(b),0,0),knL=(float(FK(a)),0,0),knR=(float(FK(b)),0,0),anL=(float(FA(a)),0,0),anR=(float(FA(b)),0,0))
    P.update(dict(shL=(aL,0,-14),shR=(aR,0,14),elL=(-84+.15*aL,0,0),elR=(-84+.15*aR,0,0)) if not arms else dict(shL=(-10+8*s,0,112),shR=(-10-8*s,0,-112),elL=(-18,0,16),elR=(-18,0,-16)))
    return gr(P,.05*max(0,math.sin(4*np.pi*(p-.14))))
def fr(P,cam,f,**k):
    r=shot(gal(P,**f),cam,f,aon=AON,**k);r['p']=[proj(cam,q)[:2] for q in(P.get('root',(0,0,0)),)];return r
FC=camera(8,4,262,(0,.60,0));SCM=camera(0,5,236,(0,.60,0))
swing=lambda p:(.55*math.sin(2*np.pi*p),.35+.25*math.cos(4*np.pi*p))
KS=[dict(waist=(10,-16,0),neck=(-6,10,0),hipL=(-14,0,0),knL=(16,0,0),hipR=(38,0,-6),knR=(72,0,0),shL=(-40,0,52),shR=(24,0,-46),elL=(-20,0,0),elR=(-20,0,0),anR=(30,0,0),rroot=(4,-6,0)),
    dict(waist=(14,-4,0),neck=(-6,4,0),hipL=(-8,0,0),knL=(18,0,0),hipR=(4,0,-4),knR=(60,0,0),shL=(-16,0,60),shR=(0,0,-52),elL=(-20,0,0),elR=(-20,0,0),anR=(34,0,0),rroot=(4,-2,0)),
    dict(waist=(10,10,0),neck=(-4,-6,0),hipL=(0,0,0),knL=(10,0,0),hipR=(-52,0,0),knR=(16,0,0),shL=(18,0,62),shR=(-34,0,-44),elL=(-20,0,0),elR=(-20,0,0),anR=(34,0,0),rroot=(0,6,0)),
    dict(waist=(4,16,0),neck=(-2,-10,0),hipL=(4,0,0),knL=(6,0,0),hipR=(-84,0,4),knR=(10,0,0),shL=(26,0,66),shR=(-50,0,-38),elL=(-20,0,0),elR=(-20,0,0),anR=(30,0,0),rroot=(-6,8,0))]
STD=[dict(IDLE,waist=(1.5*c,0,0),neck=(1,3*s,2*s),shL=(4,0,-12-2*c),shR=(4,0,12+2*c),elL=(-24,0,0),elR=(-24,0,0)) for c,s in((0,0),(1,.6),(0,1.),(-1,.4))]
B={}
def b_kick():return [pk(fr(gr(p),FC,dict(JOY if i>1 else SM,tail=(.3*(i-1.5),.5)))) for i,p in enumerate(KS)]
def b_joy():return [pk(fr(run(i/10,1),FC,dict(JOY,tail=swing(i/10)))) for i in range(10)]
def b_side():return [pk(fr(run(i/12,0,72,12),SCM,dict(JOY,jaw=.4,prof=True,tail=(0,1.1+.3*math.cos(4*np.pi*i/12))))) for i in range(12)]
def b_stand():return [pk(fr(gr(p),FC,dict(SM,lid=1. if i==3 else -.2))) for i,p in enumerate(STD)]
BUST=[(dict(IDLE,neck=(-3,0,0)),dict(SM)),(dict(IDLE,neck=(-2,5,3),waist=(0,2,1)),dict(SM)),(dict(IDLE,neck=(-3,0,0)),dict(SM,lid=1.)),(dict(IDLE,neck=(-6,-6,-4),waist=(0,-3,-1)),dict(JOY)),(dict(IDLE,neck=(-9,4,4),waist=(0,2,1)),dict(JOY,jaw=.42)),(dict(IDLE,neck=(-6,-6,-4),waist=(0,-3,-1)),dict(JOY,lid=1.)),(dict(IDLE,neck=(-13,0,0)),dict(SM))]
BCAM=headcam(IDLE,640,0,2,(0,-.05,0))
def b_bust():return [pk(fr(p,BCAM,f),('A','pid')) for p,f in BUST]
SIT=[dict(rroot=(0,0,0),hipL=(-84,0,-8),hipR=(-84,0,8),knL=(80+3*c,0,0),knR=(76,0,0),waist=(6+c,0,0),neck=(8+3*q,8*s,2*s),shL=(-22,0,-6),shR=(-22,0,6),elL=(-34,-26,0),elR=(-34,26,0)) for c,s,q in((0,0,0),(1,.5,1),(0,1,0),(0,-1,3))]
QU=dict(jaw=0.,smile=.10,lid=.05,red=.12)
BEN=lambda y:[(cat(*[rbox(-1.05,1.05,y-.05,y-.012,-.20+i*.135,-.09+i*.135,.012,4) for i in range(3)],*[rbox(-1.05,1.05,y+.16+i*.15,y+.27+i*.15,-.30-i*.02,-.265-i*.02,.012,4) for i in range(2)]),None,Q['wood'],'wood','bench'),(cat(*[cyl((x,0,z),(x,y-.05,z*.8),.022) for x in(-.8,.8) for z in(-.22,.16)],*[cyl((x,y-.05,-.20),(x,y+.48,-.33),.018) for x in(-.8,.8)]),None,Q['steel'],'gloss','legs')]
SY=.40
def b_neck():
    cam=camera(0,2,1500,tuple(KH.toworld(IDLE,np.array([[0,6.15,.6]]*2))[0]));f=dict(SM);r=shot(gal(BUST[6][0],**f),cam,f,aon=AON);r['p']=0;return dict(real=pk(r),g=pk(dict(r,im=glassy(r))))
GH=hx('04122a 0a2450 123e74 1e6098 3490c0 66c0e2 b4ecfa f4ffff')
def glassy(r):
    g=(r['im']@np.array([.3,.59,.11]))/255.;b=np.tile(B8,(66,38))[:520,:300];im=GH[np.clip(np.floor(np.clip(g*.72,0,.99)*8+(b-.5)*.9),0,7).astype(int)].astype(np.uint8);m=r['m'];e=m&(cv2.erode(m.astype(np.uint8),np.ones((3,3)))==0);im[e]=(150,240,255);return im
def b_bench():
    o={};cam=camera(-10,7,238,(.02,.62,0));P=[dict(p,root=(0,SY+.075,.02)) for p in SIT]
    o['solo']=[pk(shot(BEN(SY)+gal(p,**f),cam,f,aon=AON)) for p,f in[(P[0],QU),(P[1],QU),(P[2],QU),(P[3],dict(QU,lid=.5))]]
    cam2=camera(-4,6,236,(.0,.93,0));M=[dict(root=(-.50,.93,-.42),rroot=(0,22,0),waist=(16+s,0,0),neck=(6+s,12,4),shL=(-34+3*s,0,-6),shR=(-6,0,12),elL=(-46,-20,0),elR=(-14,0,0)) for s in(0,3)]
    C=[dict(root=(.52,.93,-.46),rroot=(0,-22,0),waist=(12+s,0,0),neck=(8+s,-12,-4),shR=(-34+3*s,0,6),shL=(-6,0,-12),elR=(-46,20,0),elL=(-14,0,0),sc=.95,sx=.93) for s in(3,0)]
    TT=[dict(root=(.02,.95,-.72),waist=(6,0,0),neck=(14+s,0,0),shL=(-4,0,-10),shR=(-4,0,10),elL=(-20,0,0),elR=(-20,0,0)) for s in(1,4)]
    o['grp']=[]
    for i,p in((0,P[0]),(1,P[1])):
        parts=BEN(SY)+woman(M[i],'ivory','terra')+woman(TT[i],'violet','scrub')+man(C[i],'mint','jean')+gal(p,**QU)
        d=render(parts,cam2,aon=AON,aol=.25);faceit(d,who='fskin');faceit(d,who='skin');paint(d,**QU);r=dict(im=np.clip(d['im']*np.array([1.06,.98,.94]),0,255).astype(np.uint8),m=d['m']);o['grp'].append(pk(r))
    return o
def b_boy():
    """goalkeeper, seen from behind, big gloves"""
    cam=camera(180,4,300,(0,.60,0));o=[]
    for s in(0,1,2):
        P=gr(dict(waist=(14,0,4*(s-1)),neck=(-12,0,0),hipL=(-34,0,12),hipR=(-34,0,-12),knL=(50,0,0),knR=(50,0,0),shL=(-20,0,58+4*s),shR=(-20,0,-66+4*s),elL=(-34,0,10),elR=(-34,0,-10)))
        P1=ks(P);f=poser(P1);ps=gal(P,shirt=Q['coral'],trou=Q['navy'],boots=Q['white'],braid=False)
        for sd in(1,-1):
            c=f(np.array([[sd*.378,-.055,.0]]*2),'h_skinc')[0];ps.append((ball(c,(.066,.080,.046)),None,Q['lime'],'cloth','glove'));u=f(np.array([[sd*.36,.04,0.]]*2),'h_skinc')[0];ps.append((ball(u,(.036,.036,.034)),None,Q['navy'],'cloth','cuff'))
        d=render(ps,cam,aon=AON);im=d['im'];A=d['A'];nm=np.array(d['names']+['']);k=nm[d['pid']]=='k_hair';v=.07+.44*np.clip(d['N']@LK,0,1)*(.3+.7*d['ac'])+.26*d['ac'];im[k]=HRC[np.clip((v*7).astype(int),0,6)][k];q=(nm[d['pid']]=='h_trou')&(A[...,1]<-.47);im[q]=SOCK[np.clip((v*10).astype(int),0,9)][q]
        x1=np.clip((-A[...,0]/.0050+30).astype(int),0,59);y1=np.clip(((.42-A[...,1])/.0050+24).astype(int),0,59);n1=(nm[d['pid']]=='n_shirt')&(A[...,2]<0)&_ONE[y1,x1];im[n1]=(250,240,226)
        o.append(pk(dict(im=im,m=d['m'])))
    return o
_ONE=(lambda I:(ImageDraw.Draw(I).text((30,30),'1',font=VT(48),fill=(255,255,255),anchor='mm'),np.array(I)[...,0]>128)[1])(Image.fromarray(np.zeros((60,60,3),np.uint8)))
def view_(o,n):
    L=[]
    def go(x):
        if isinstance(x,dict) and 'im' in x:a=np.full((520,300,3),(60,90,120),np.uint8);c,r=x['o'];h,w=x['m'].shape;a[r:r+h,c:c+w][x['m']]=x['im'][x['m']];L.append(a)
        elif isinstance(x,dict):[go(q) for q in x.values()]
        elif isinstance(x,list):[go(q) for q in x]
    go(o);R=[]
    while len(L)%6:L.append(L[0]*0)
    cv2.imwrite(D_+f'ref/{n}.png',np.concatenate([np.concatenate(L[i:i+6],1) for i in range(0,len(L),6)])[...,::-1])
if __name__=='__main__':
    for n in sys.argv[1:]:
        if n=='t':continue
        o=globals()['b_'+n]();view_(o,n)
        if not TEST:dump(n,o)
        print(n,round(time.time()-T0,1),flush=True)
