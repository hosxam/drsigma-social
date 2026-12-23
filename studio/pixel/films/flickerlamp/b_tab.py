"""her kitchen table: tiled teal wall, window, brass pendant lamp; she sits facing you"""
from base_ import *
F=FL0;Z=-1.10;WX0,WX1,WY0,WY1=.13,.83,.20,1.00
CT=camera(-3,23,365,(.0,.07,0));LMP=(-.03,.86,.10)
PLT=[((1.0,1.0,1.6),2.4,.30),((-.03,.76,.12),1.0,.12),((-1.2,1.6,2.4),3.0,.3)]
def room_():
    P=[(BX(-4,4,F-.05,F,Z,6),None,PK['ink'],'floor','floor')]
    P.append((cat(BX(-4,WX0,.06,2.6,Z-.06,Z),BX(WX1,4,.06,2.6,Z-.06,Z),BX(WX0,WX1,.06,WY0,Z-.06,Z),BX(WX0,WX1,WY1,2.6,Z-.06,Z)),None,PK['teal'],'wall','wall'))
    s=.088;r=np.random.default_rng(2);T1=[];T2=[]
    for i in range(-14,15):
        for j in range(9):
            q=BX(i*s+.003,(i+1)*s-.003,.055-(j+1)*s,.055-j*s-.006,Z,Z+.010);(T1 if (i+j)%2 else T2).append(q)
    P.append((cat(*T1),None,PK['teal'][2:],'gloss','tileA'));P.append((cat(*T2),None,PK['cream'],'gloss','tileB'));P.append((BX(-4,4,-.8,.06,Z-.05,Z),None,PK['ink'],'x','grout'));P.append((rbox(-3,3,.055,.085,Z,Z+.035,.008,2),None,PK['oak'],'wood3','rail'))
    P.append((cat(BX(WX0-.04,WX0,WY0-.04,WY1+.04,Z-.05,Z+.03),BX(WX1,WX1+.04,WY0-.04,WY1+.04,Z-.05,Z+.03),BX(WX0-.04,WX1+.04,WY1,WY1+.04,Z-.05,Z+.03),BX(WX0-.07,WX1+.07,WY0-.05,WY0,Z-.05,Z+.11),BX(.45,.475,WY0,WY1,Z-.05,Z-.01),BX(WX0,WX1,.58,.60,Z-.05,Z-.01)),None,PK['cream'],'x','win'))
    # shelf left with jars
    P.append((rbox(-.62,-.22,.34,.365,Z,Z+.18,.006,2),None,PK['oak'],'wood3','shelf'))if 0 else None
    # table: round top with a cloth, chair behind her
    th=np.linspace(0,2*np.pi,120,endpoint=False);R_=[]
    for r_,y in((.001,-.19),(.55,-.19),(.70,-.19),(.725,-.196),(.735,-.215),(.745,-.30),(.75,-.42)):f=.016*np.sin(th*17)*(y<-.21)*(-y-.2)*7;R_.append(np.stack([(r_+f)*np.cos(th)*1.05,np.full(120,y),.62+(r_+f)*np.sin(th)*.92],1))
    P.append((loft(R_),None,PK['ink'],'cloth','cloth'))
    P.append((cat(rbox(-.25,-.20,F,.16,-.72,-.67,.01,2),rbox(.20,.25,F,.16,-.72,-.67,.01,2),*[rbox(-.21,.21,y,y+.055,-.71,-.68,.01,2) for y in(-.04,.07)]),None,PK['oak'],'wood3','chair'))
    # pendant
    x,y,z=LMP;P.append((lathe([(.028,.14),(.030,.115),(.05,.105),(.11,.07),(.150,.02),(.158,.0),(.150,.0),(.105,.06),(.045,.095),(.02,.10)],56,None,(x,y,z)),None,PK['brass'],'gloss','shade'));P.append((cyl((x,y+.12,z),(x,y+1.,z),.006,8),None,PK['dark'],'x','cord'));P.append((ball((x,y+.018,z),(.036,.042,.036)),None,hx('8a5a20 c89038 f0c060 fce08c fff2c0 fffbe6 ffffff ffffff'),'flatc','bulb'))
    return P
S_=dict(hipL=(-86,0,-4),hipR=(-86,0,4),knL=(82,0,0),knR=(80,0,0))
def her(L,R,**kw):
    b=base('G',**dict(dict(root=(0,-.36,-.36),rroot=(0,3,0),waist=(7,0,0),neck=(7,0,0),shL=(-22,0,-6),shR=(-22,0,6),elL=(-46,0,0),elR=(-46,0,0)),**S_,**{}));b.update(kw);return hands_(b,L=L,R=R)
TBL=((.16,.19,.44),(-.75,-.05,.65),(0,-1,.0));TBR=((-.16,.19,.44),(.75,-.05,.65),(0,-1,.0))
FAN=((.115,.335,.46),(-.55,.75,.25),(-.1,.1,-1))
POSE=dict(
 up=lambda:her(FAN,((-.13,.60,.46),(.15,.7,.6),(0,-.3,.9)),neck=(3,0,0)),
 slap=lambda:her(FAN,((-.105,.205,.60),(.10,-.12,1)),waist=(14,0,0),neck=(-2,0,0)),
 hold=lambda:her(FAN,TBR,neck=(8,4,0)),
 lost=lambda:her(((.14,.215,.46),(-.6,.10,.7),(-.1,-1,-.1)),TBR,waist=(11,0,0),neck=(12,14,5)),
 cup=lambda:her(TBL,((-.07,.24,.60),(.25,.25,.9),(.1,1,.0)),waist=(9,0,0),neck=(3,0,-3)),
 talk=lambda:her(TBL,((-.25,.33,.42),(-.75,.35,.45),(.2,.9,.3)),waist=(5,0,0),neck=(2,-46,0)),
 talk2=lambda:her(TBL,((-.21,.40,.40),(-.55,.65,.45),(.2,.7,.5)),waist=(6,0,0),neck=(6,-42,4)),
 quiet=lambda:her(TBL,TBR,waist=(13,0,0),neck=(15,9,3)))
def mixp(a,b,k):
    o={}
    for q in set(a)|set(b):
        u,v=a.get(q,0.),b.get(q,0.);o[q]=float(lp(float(u),float(v),k)) if np.isscalar(u) and np.isscalar(v) else tuple(lp(np.array(u,float)*np.ones(3),np.array(v,float)*np.ones(3),k))
    return o
SEQ=dict(slap1=('up','slap',.45),slap2=('up','slap',.80),lost1=('hold','lost',.5))
CW=camera(-3,20,292,(-.25,.12,0))
def soft(L):
    o=[]
    for q in L:
        if q[4]=='shawl':                                    # a short shawl: ends above the elbow
            r=np.asarray(q[1]);cc=r[q[0].faces].mean(1);kf=~((np.abs(cc[:,0])>armb(cc[:,1]))&(cc[:,1]<.415));q=(trimesh.Trimesh(q[0].vertices,q[0].faces[kf],process=False),)+tuple(q[1:])
        if q[4] in('shawl','top','m_slv'):m=q[0].copy();trimesh.smoothing.filter_laplacian(m,lamb=.5,iterations=9 if q[4]=='shawl' else 5);q=(m,)+tuple(q[1:])
        o.append(q)
    return o
def chair2(x=-.53,z=-.12):
    """the empty chair, turned towards her"""
    m=[rbox(-.21,-.165,F,.16,-.24,-.195,.01,2),rbox(.165,.21,F,.16,-.24,-.195,.01,2),*[rbox(-.17,.17,y,y+.055,-.235,-.205,.01,2) for y in(-.17,-.05,.07)],rbox(-.22,.22,-.47,-.43,-.24,.22,.012,2),*[rbox(a-.02,a+.02,F,-.46,.16,.20,.008,2) for a in(-.18,.18)]];R0=rot(0,52,0);m=cat(*m);return [(trimesh.Trimesh(np.asarray(m.vertices)@R0.T+np.array([x,0,z]),m.faces,process=False),None,PK['oak'],'wood3','chair2')]
LS=dict(n=(0,.5,(.20,.26,.42),(.16,.20,.36)),d=(2,1.3,(.62,.58,.50),(.34,.34,.38)),l=(1,1.7,(1.15,.80,.42),(.03,.02,.015)))
def shot_(k,aon=11):
    wide=k in('talk','talk2','bgw','quietw');cam=CW if wide else CT;kk=k
    bg=room_()+(chair2() if wide else [])
    P=None;L=[]
    if k not in('bg','bgw'):
        k=k.replace('quietw','quiet');P=mixp(*[POSE[q]() for q in SEQ[k][:2]],SEQ[k][2]) if k in SEQ else POSE[k]();L,P=woman('G',P,sit=True,extra=False);L=soft(L+[shawl(P,PK['wine'])])
    d=render(bg+L,cam,w=WP,h=HP,aon=aon,aol=.3,edge=.016,pls=PLT);o=lay(d,LS);nm=np.array(d['names']+['']);p=nm[d['pid']];o.update(z=d['z'].astype(np.float32),sky=~d['m'],bulb=p=='bulb',cloth=p=='cloth',f=fmap(d) if L else None,her=np.isin(p,['fskin','hijab','h_skinc','m_slv','top','robe','bib']))
    if P is not None:o['hR']=hpt(P,'R');o['hL']=hpt(P,'L')
    return o
if __name__=='__main__':
    ks=sys.argv[2:] or ['bg','bgw','quietw']+list(POSE)+list(SEQ);q=sys.argv[1]=='q';I=[]
    for k in ks:
        o=shot_(k,4 if q else 11);I.append(np.clip(o['n']*.6+o['d']*.35+o['l']*.9,0,255).astype(np.uint8));print(k,round(time.time()-t0,1),flush=True)
        if not q:dump('tab_'+k,o)
    saveim(I,'tab.png',1.3)
