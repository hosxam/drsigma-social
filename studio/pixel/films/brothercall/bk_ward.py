"""her bed at night, the nurse asking; and the walk along the corridor"""
from bset import *
import ward as WD_
from ward import PRP,hbed
A=[a for a in sys.argv[1:] if a!='test']
WD_.V_.update(cur=G_['dado'],apri=G_['wall'],dado=G_['desk'],coral=G_['crim'])
PLB=[((.62,1.15,-1.05),1.0,.25),((-2.2,2.4,.8),2.4,.25),((-.4,1.6,1.8),1.9,.3)]
LB_=dict(g=(1.1,.9,.8),amb=(.36,.42,.52))
def her_(nk=(10,-46,6),hand=False):
    P=dict(PRP,root=(0,.035,-.10),shR=(4,0,13),elR=(-20,0,0),shL=(4,0,-13),elL=(-18,0,0),neck=nk);r=WD_.her(P);mp=dict(fskin=SKB,h_skinc=SKB,hijab=G_['rose'],m_slv=G_['lav'],top=G_['lav']);return [(m,v,mp.get(n,p),s,n+'H') for m,v,p,s,n in r]+[tuple(bibm(dict(dict(sc=.97,sx=.88),**P),G_['rose'],'bibH'))],P
def bedlamp():
    p=(.80,1.12,-1.02);return [(cat(cyl((.92,1.12,-1.02),(.80,1.12,-1.02),.010),mv(lathe([(.03,-.05),(.075,.04),(.07,.04),(.025,-.05)],24),rot(180,0,0),p)),None,G_['brass'],'gloss','blamp'),(ball((.80,1.09,-1.02),.026),None,G_['brass'][[9]*11],'flatc','bulb')]
bl=grid(lambda u,v:(lp(-.40,.40,u),MT+.085+.22*math.exp(-((u-.5)/.30)**4)*(1-.35*v)+.010*math.sin(u*22+v*9)-.16*abs(2*u-1)**7,lp(-.10,1.0,v)),70,60)
RM=WD_.ward()+hbed()+bedlamp()+[(bl,None,G_['cream'],'cloth','blank')]
CB_=camera(74,10,200,(.40,.52,-.24))
def nur(k,mouth=0.):
    P=base('N',root=(.56,-.0,.30),rroot=(0,-118,0),neck=(10,4,6*k),waist=(8,0,0),shL=(-14,0,-9),elL=(-50,0,0),shR=(2,0,12),elR=(-16,0,0));r,P=W('N',P);return hj(r)
def bedshot(nk=(10,-46,6),m=0.,sm=0.,k=0.,bn=-.3,bh=-.2,gz=0.):
    h,_=her_(nk);return shot(RM+h+nur(k),CB_,(('fskinH',dict(brow=bh,mouth=sm,gaze=gz)),('fskinN',dict(brow=bn,mouth=m))),pls=PLB,**LB_)
def hall():
    """long corridor wall seen from the side: doors, rail, night lights"""
    zw=-.75;P=[(BX(-4,4,FL_-.05,FL_,-1.,2.),None,G_['dado'],'floor','floor'),(BX(-4,4,.02,2.6,zw-.06,zw),None,G_['wall'],'wall','wall'),(BX(-4,4,FL_,.02,zw-.06,zw),None,G_['dado'],'wall','dado'),(cat(BX(-4,4,-.02,.05,zw,zw+.05),BX(-4,4,FL_,FL_+.09,zw,zw+.02)),None,G_['brass'],'x','rail')]
    for x in(-1.9,-.35,1.2,2.75):
        P.append((cat(BX(x-.40,x-.34,FL_,1.24,zw,zw+.06),BX(x+.34,x+.40,FL_,1.24,zw,zw+.06),BX(x-.40,x+.40,1.18,1.24,zw,zw+.06)),None,G_['white'],'x','fr'));P.append((BX(x-.34,x+.34,FL_,1.18,zw,zw+.02),None,G_['desk'],'wood','dr'));P.append((rbox(x-.10,x+.10,.35,.95,zw+.02,zw+.03,.01,2),None,G_['brass'][[8]*11],'flatc','pane'));P.append((cyl((x+.24,.0,zw+.05),(x+.24,.14,zw+.05),.012),None,G_['grey'],'gloss','hd'))
    return P
if 'bed' in A:
    o={}
    o['ask']=[bedshot(m=m) for m in((.4,) if T else (0.,.5,1.))]
    # she looks up at the nurse, looks down (thinking), nods
    o['nod']=[bedshot(nk=(10+a,-46,6),k=0.,bh=b,sm=0.) for a,b in(((16,-.1),) if T else ((4,-.2),(9,-.1),(14,0.),(18,0.)))];q=o['ask'][0]
    o['lcd']=proj(CB_,np.array([(WD_.XW_-.124,y,z) for y,z in((WD_.UY1,WD_.UZ0),(WD_.UY1,WD_.UZ1),(WD_.UY0,WD_.UZ1),(WD_.UY0,WD_.UZ0))]))[:,:2];o['mlcd']=q['name']=='lcd';o['pt']=dict(her=proj(CB_,np.array([(.05,.58,-.62)]))[0,:2],nur=proj(CB_,np.array([(.5,.74,.28)]))[0,:2])
    pic('ward',[q['im'],o['nod'][-1]['im']],1.6);o['ask']=[slim(x) for x in o['ask']];o['nod']=[slim(x) for x in o['nod']];save('ward',o)
if 'hall' in A:
    o={};C=camera(0,4,232,(0,.12,0));PH_=[((-1.2,1.9,.9),1.7,.3),((1.6,1.9,.9),1.7,.3),((0,1.6,2.),2.,.3)];s=shot(hall(),C,w=700,h=520,pls=PH_,**LB_);o['bg']=slim(s);o['walk']=[]
    for i in((1,) if T else range(8)):
        P=dict(base('N'),**walkp(i/8,ry=78));r,P=W('N',P,i/8,1.);d=shot(hj(r),C,(('fskinN',dict(brow=-.2)),),w=300,h=520,pls=[((-1.0,1.7,1.0),1.8,.3),((1.2,1.4,.6),1.6,.2),((0,1.6,2.),2.,.3)],**LB_);d['im'][~d['m']]=0;o['walk'].append(slim(d));print(i,time.time()-t0,flush=True)
    z=o['bg']['im'][:,200:500].copy();q=o['walk'][0];z[q['m']]=q['im'][q['m']];pic('hall',[z],1.6);save('hall',o)
