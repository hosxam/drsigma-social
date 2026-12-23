from rig import *
CL=(-.30,.80);WI=(.40,1.04,.42,1.34)
def armch():
    T=np.array([MR[0],0,MR[2]]);f=lambda m:trimesh.Trimesh(m.vertices@rot(0,YW,0).T+T,m.faces,process=False)
    c=[rbox(-.32,.32,SEAT-.16,SEAT+.02,-.20,.36,.06,5),rbox(-.38,.38,SEAT-.10,SEAT+.70,-.38,-.19,.09,5),rbox(-.50,-.31,SEAT-.24,SEAT+.19,-.26,.36,.08,5),rbox(.31,.50,SEAT-.24,SEAT+.19,-.26,.36,.08,5),rbox(-.42,.42,SEAT-.27,SEAT-.12,-.28,.34,.04,4)]
    l=[cyl((a,SEAT-.24,b),(a*1.05,FL,b*1.1),.026) for a in(-.40,.40) for b in(-.26,.30)];return [(f(cat(*c)),None,Q['chk'],'cloth','chair'),(f(cat(*l)),None,Q['steel'],'gloss','legs')]
TOY=np.array([.80,-.22,-.02])
def dino():
    """little green toy dinosaur on the locker"""
    x,y,z=TOY;b=[ball((x,y+.085,z),(.070,.062,.045)),ball((x-.060,y+.165,z),(.045,.036,.034)),ball((x-.092,y+.157,z),(.030,.022,.026))]
    for k in np.linspace(0,1,7):b.append(ball((x+.05+.10*k,y+.075-.045*k+.05*k*k,z),(.040*(1-.75*k),)*3))
    b+=[cyl((x-.035,y+.10,z),(x-.052,y+.15,z),.026)]
    b+=[cyl((x+a,y,z+c),(x+a,y+.07,z+c),.017) for a in(-.035,.035) for c in(-.026,.026)]
    s=[ball((x-.05+i*.028,y+.187-abs(i-1.2)*.012-.013*i,z),(.012,.019,.006)) for i in range(6)];e=[ball((x-.078,y+.178,z+s_*.028),(.008,.010,.006)) for s_ in(1,-1)]
    return [(cat(*b),None,Q['grn'],'gloss','dino'),(cat(*s),None,Q['coral'],'x','spk'),(cat(*e),None,Q['nav'],'gloss','deye')]
def room():
    L=[];xs=(-2.2,WI[0],WI[1],2.0);L=[(xs[0],xs[1],FL,2.5),(xs[1],xs[2],FL,WI[2]),(xs[1],xs[2],WI[3],2.5),(xs[2],xs[3],FL,2.5)]
    P=shellroom([],L,'sun','chk','slate');x0,x1,y0,y1=WI
    P.append((cat(BX(x0-.05,x0,y0-.05,y1+.05,ZB-.09,ZB+.03),BX(x1,x1+.05,y0-.05,y1+.05,ZB-.09,ZB+.03),BX(x0-.05,x1+.05,y1,y1+.05,ZB-.09,ZB+.03),BX(x0-.08,x1+.08,y0-.06,y0,ZB-.09,ZB+.10),BX((x0+x1)/2-.018,(x0+x1)/2+.018,y0,y1,ZB-.05,ZB),BX(x0,x1,.90,.935,ZB-.05,ZB)),None,Q['white'],'x','win'))
    cx,cy=CL;P.append((cyl((cx,cy,ZB),(cx,cy,ZB+.05),.235,48),None,Q['cob'],'gloss','clock'));P.append((cyl((cx,cy,ZB+.05),(cx,cy,ZB+.053),.200,48),None,Q['white'],'flatc','cface'))
    # head panel with oxygen outlet, animals border made of round paw spots
    P.append((BX(-1.25,-.30,.30,.44,ZB,ZB+.05),None,Q['white'],'x','panel'));P.append((cat(*[cyl((a,.37,ZB+.05),(a,.37,ZB+.09),.040,20) for a in(-1.10,-.90,-.70)]),None,Q['cob'],'gloss','out'))
    r=np.random.default_rng(4);o=[]
    for i,x in enumerate(np.linspace(-1.9,1.7,13)):
        y=.06+.05*(i%2);o.append(cyl((x,y,ZB),(x,y,ZB+.006),.034,14));o+=[cyl((x+a,y+b,ZB),(x+a,y+b,ZB+.006),.014,10) for a,b in((-.038,.040),(-.013,.056),(.013,.056),(.038,.040))]
    P.append((flat(cat(*o)),None,Q['coral'],'x','paw'))
    # locker with the toy, striped rug
    x,y,z=TOY;P.append((rbox(x-.17,x+.20,FL+.05,y,z-.20,z+.16,.02,4),None,Q['white'],'gloss','lock'));P.append((cat(BX(x-.13,x+.16,-.62,-.60,z+.158,z+.168),BX(x-.02,x+.05,-.44,-.42,z+.16,z+.19)),None,Q['slate'],'x','lk2'));P+=dino()
    P.append((flat(cyl((-.02,FL,.05),(-.02,FL+.014,.05),.92,60)),None,Q['cob'],'cloth','rug'));P.append((flat(cyl((-.02,FL+.012,.05),(-.02,FL+.024,.05),.74,60)),None,Q['white'],'cloth','rug2'));P.append((flat(cyl((-.02,FL+.022,.05),(-.02,FL+.034,.05),.58,60)),None,Q['cob'],'cloth','rug3'))
    return P+armch()
WC_=camera(-6,10,212,(.10,.10,-.3));MC=camera(-6,8,372,(.13,.02,-.2))
def sh(parts,cam,f=None,mum=True,op=1.0,wor=1.4,mg=(.08,-.22),aon=18,edge=None,aol=.25):
    d=render(parts,cam,aon=aon,aol=aol,edge=edge or (.02 if cam['ppm']<500 else .008),line=(18,6,18))
    if mum:d=mface(d,op,wor,mg)
    if f is not None:
        d=paintb(d,**f)
        if cam['ppm']>330 and f.get('jaw',0)>.12:d=mouthin(d,f['jaw'])
    return d
def pk(d,ex=()):
    ys,xs=np.nonzero(d['m']);a,b,c,e=ys.min(),ys.max()+1,xs.min(),xs.max()+1;o=dict(im=d['im'][a:b,c:e],m=d['m'][a:b,c:e],o=(c,a))
    for k in ex:o[k]=d[k][a:b,c:e]
    return o
