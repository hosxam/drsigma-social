"""the office, daylight, and him: purple jumper, white collar, blue-grey trousers. His RIGHT arm (x-) is the one that fails"""
from room import *
import functools
Z0=-1.55
O2=dict(P2,wall=hx('0c2426 143638 1e4a4a 2a605c 3a7870 509084 6ca89a 8cc0b0 aed6c6 d0e8dc eef8f0'),carp=hx('1a1c30 282b46 383c5c 4a4f72 5e6488 747a9c 8c92b0 a5abc4 bec3d6 d6dae6 eef0f6'),
 jump=hx('14061e 280e3a 3e1a58 562878 703a98 8a50b4 a26aca ba88dc d0a8ea e4caf6 f6ecfe'),trou=hx('0a1018 141e2a 1e2e40 2c4156 3c566e 506e86 68869c 86a0b2 a6bac8 c8d6de eaf0f4'),
 desk=hx('30344a 4a5068 686e84 888ea0 a6acba c0c6d0 d6dae2 e8ebf0 f4f6f8 ffffff ffffff'),red=hx('2c0408 500a12 7a121c a41e26 c83032 e04a42 f06c58 fa9478 fcbca0 fee0cc ffffff'),
 cup=hx('5a5a70 7a7a90 9a9aac b8b8c6 d0d0da e4e4ea f2f2f4 fcfcfa ffffff ffffff ffffff'),grn=hx('04201a 083428 0e4c3a 16684c 208460 34a078 56ba92 84d2b0 b4e6d0 dcf6ea ffffff'))
SALT=hx('0c0a0e 171419 25212a 37323c 4c4750 655f68 807a82 9c969c b8b2b6 d2ced0 eae8e8')
SK0=(P_['skin']*.62+P_['skindark']*.38).astype(np.uint8)
AX=np.array([-.11,-.24,0]);AX/=np.linalg.norm(AX);EJ=np.array([-.295,.31,-.03]);PN=np.array([0,0,1.])      # palm faces the thigh at rest
armu=lambda c:(np.stack([-np.abs(c[:,0]),c[:,1],c[:,2]],1)-EJ)@AX
RAW['j_top']=shell(lambda c:(isarm(c)&(armu(c)<.212)&(c[:,1]>.02))|(tors(c)&(c[:,1]>-.05)&(c[:,1]<.636-.03*np.clip(c[:,2]/.1,0,1)*(np.abs(c[:,0])<.06))),lambda v:.0145+.020*np.clip((.36-v[:,1])/.3,0,1)*(np.abs(v[:,0])<.2),6)
_t=RAW['h_trou'];_v=_t.vertices.copy();_k=ss_(_v[:,1],-.03,.05);_v[:,0]*=1-.14*_k;_v[:,2]=(_v[:,2]+.02)*(1-.25*_k)-.02;_t.vertices=_v
RAW['j_col']=shell(lambda c:tors(c)&(c[:,1]>.61)&(c[:,1]<.662),.011,3)
RAW['j_cuf']=shell(lambda c:isarm(c)&(armu(c)<.222)&(armu(c)>.17),.0085,2)
import room as _rm
_rm.P2['hair']=hx('141116 221e24 332e36 48424b 605a63 7b757e 9a949c b4afb6 cac6cc dedbe0 f0eef0')
def him(P):return [pose('h_skinc',P,SK0,'skin','skin'),pose('h_hair',P,SALT,'hair','hair'),pose('h_brow',P,SALT,'x','brow'),pose('j_top',P,O2['jump'],'cloth','tee'),pose('j_col',P,O2['white'],'x','col'),pose('j_cuf',P,O2['white'],'x','cuf'),pose('h_trou',P,O2['trou'],'cloth','trou'),pose('h_boot',P,P2['dark'],'gloss','boot')]
def cupmesh():
    pr=[(.0,.0),(.0270,.0),(.0275,.004),(.0385,.098),(.0405,.099),(.0410,.104),(.0385,.107),(.0350,.107),(.0330,.112),(.0,.112)];th=np.linspace(0,2*np.pi,36,endpoint=False)
    b=loft([np.stack([r*np.cos(th),np.full(36,y-.055),r*np.sin(th)],1) for r,y in pr]);s=loft([np.stack([r*np.cos(th),np.full(36,y-.055),r*np.sin(th)],1) for r,y in((.0300,.024),(.0318,.025),(.0374,.074),(.0355,.075))]);return b,s
CUP=cupmesh()
def cupat(c,R=np.eye(3),k=1.0):
    f=lambda m:trimesh.Trimesh(np.asarray(m.vertices)*k@R.T+c,m.faces,process=False);return [(f(CUP[0]),None,O2['cup'],'gloss','cup'),(f(CUP[1]),None,O2['grn'],'x','slv')]
GU,GO=.318,.078
def grip(P):
    """where the cup sits in his right hand"""
    f=poser(P);q=f(np.stack([EJ+AX*GU,EJ+AX*GU+PN*.05,EJ+AX*.36]),'h_skinc');n=q[1]-q[0];n/=np.linalg.norm(n);return q[0]+n*GO
CLK=(-.60,.80,Z0)
def office():
    P=[(BX(-3,3,FL-.05,FL,Z0-.05,3.6),None,O2['carp'],'floor','floor')]
    wx0,wx1,wy0,wy1=.02,1.70,-.10,1.50
    P.append((cat(BX(-3,wx0,FL,2.6,Z0-.05,Z0),BX(wx1,3,FL,2.6,Z0-.05,Z0),BX(wx0,wx1,FL,wy0,Z0-.05,Z0),BX(wx0,wx1,wy1,2.6,Z0-.05,Z0)),None,O2['wall'],'wall','wall'))
    P.append((BX(-3,3,FL,FL+.09,Z0,Z0+.018),None,O2['desk'],'x','rail'));P.append((BX(wx0-.2,wx1+.2,wy0-.2,wy1+.2,Z0-.32,Z0-.30),None,P2['dark'],'x','sky'))
    P.append((cat(BX(wx0-.05,wx0,wy0-.05,wy1+.05,Z0-.06,Z0+.03),BX(wx1,wx1+.05,wy0-.05,wy1+.05,Z0-.06,Z0+.03),BX(wx0-.05,wx1+.05,wy1,wy1+.05,Z0-.06,Z0+.03),BX(wx0-.08,wx1+.08,wy0-.05,wy0,Z0-.06,Z0+.08),BX(.56,.60,wy0,wy1,Z0-.05,Z0)),None,O2['desk'],'x','win'))
    P.append((cat(*[BX(wx0,wx1,y,y+.028,Z0-.012,Z0+.022) for y in np.arange(.92,wy1,.062)]),None,O2['desk'],'x','blind'))
    P.append((cyl((CLK[0],CLK[1],Z0),(CLK[0],CLK[1],Z0+.04),.165,44),None,O2['red'],'gloss','clk'));P.append((cyl((CLK[0],CLK[1],Z0+.04),(CLK[0],CLK[1],Z0+.044),.140,44),None,O2['cup'],'flatc','cface'))
    dy=FL+.74;P.append((cat(rbox(-1.7,-.30,dy-.035,dy,-1.36,-.74,.012,3)),None,O2['desk'],'x','desk'));P.append((cat(*[BX(x,x+.04,FL,dy-.03,z,z+.04) for x in(-.38,) for z in(-1.32,-.82)],BX(-1.4,-.36,FL+.3,dy-.05,-1.33,-1.31)),None,O2['trou'],'x','dleg'))
    P.append((cat(rbox(-.96,-.42,dy+.13,dy+.49,-1.20,-1.165,.012,3),cyl((-.69,dy,-1.19),(-.69,dy+.2,-1.19),.018),rbox(-.80,-.58,dy,dy+.012,-1.27,-1.08,.005,2)),None,P2['dark'],'gloss','mon'));P.append((BX(-.94,-.44,dy+.15,dy+.47,-1.166,-1.160),None,O2['trou'],'flatc','screen'))
    P.append((cat(rbox(-.88,-.50,dy,dy+.018,-1.02,-.89,.006,2)),None,O2['desk'],'x','keyb'));P.append((cat(BX(-.44,-.34,dy,dy+.03,-1.05,-.90),BX(-.435,-.345,dy+.03,dy+.05,-1.045,-.91)),None,O2['red'],'x','book'))
    # chair pushed back, right of him; plant by the window
    cx,cz=.62,-.95;P.append((cat(rbox(cx-.23,cx+.23,FL+.42,FL+.49,cz-.22,cz+.22,.03,4),rbox(cx-.21,cx+.21,FL+.60,FL+1.05,cz-.27,cz-.21,.03,4)),None,O2['red'],'cloth','seat'));P.append((cat(cyl((cx,FL+.08,cz),(cx,FL+.43,cz),.024),*[cyl((cx,FL+.09,cz),(cx+.25*np.sin(a),FL+.05,cz+.25*np.cos(a)),.016) for a in np.arange(5)*2*np.pi/5+.3],*[ball((cx+.25*np.sin(a),FL+.03,cz+.25*np.cos(a)),(.028,.028,.028)) for a in np.arange(5)*2*np.pi/5+.3],cyl((cx,FL+.45,cz-.22),(cx,FL+.70,cz-.26),.018)),None,P2['dark'],'gloss','cleg'))
    return P
CO=camera(-15,9,214,(-.06,-.10,0));CH_=620
PLS=[((1.1,1.0,-.9),1.6,.12),((-.9,1.5,1.5),1.7,.22),((-.2,1.5,.4),1.6,.3)]
_st=[]
def fin(d,cam):
    e=d['e'];M=[np.minimum(a*g,1.3) for a,g in zip(d['PL'],(1.6,1.75,.9))];b=pal_(d,d['v'])*np.array([.60,.64,.76])
    b+=pal_(d,.30+.55*d['v']+.2*np.minimum(M[0],1))*q8(M[0])*np.array([.62,.52,.34])+pal_(d,.22+.65*d['v'])*q8(M[1])*np.array([.40,.40,.42])+pal_(d,d['v'])*q8(M[2])*np.array([.25,.22,.18]);im=np.clip(b,0,255);nm=np.array(d['names']+[''])[d['pid']];X=d['X'];h,w=nm.shape;bb=BBt(h,w)
    k=nm=='sky';u=(X[...,0]-.0)/1.72;v=(X[...,1]+.15)/1.7;s=hx('f6fbff d6effc aee0f8 86ccf2 64b4e8 4e9cdc')[::1];im[k]=s[np.clip((v*5.2+bb*.9).astype(int),0,5)][k]
    hs=np.array([.30,.22,.46,.36,.26,.58,.40,.24,.34,.72,.30,.42,.28,.50,.36,.22,.44,.30]);r=np.random.default_rng(2)
    for lay,(cc,sc,of) in enumerate((((150,196,222),1.0,0),((96,146,184),.66,7))):
        i=((u*17+lay*.5).astype(int)+of)%18;t=k&(v<hs[i]*sc+.05);im[t]=cc;g=t&((np.floor(u*85)%3)==1)&((np.floor(v*60)%3)==1);im[g]=np.array(cc)+34
    k=nm=='screen';im[k]=(28,48,78);yy=(X[...,1]*52).astype(int);g=k&(yy%2==0)&(((X[...,0]+.94)*70)%36<(np.sin(yy*2.3)*8+20));im[g]=(120,190,220);im[nm=='cface']=(250,248,238)
    if 'ovm' in d:pass
    im[e]=(14,8,22);return np.clip(im,0,255).astype(np.uint8),nm
def shot(P,cam=CO,cup=None,aon=9,w=300,h=CH_,k=0.,bg=True,**f):
    if not _st:_st.extend(office())
    P=dict(P);d=render((_st if bg else [])+him(P)+(cup or []),cam,w=w,h=h,aon=aon,aol=.35,edge=.018,pls=PLS);paint(d,**f);im,nm=fin(d,cam);g=poser(P);pj_=lambda q:tuple(float(a) for a in proj(cam,np.array([q],float))[0,:2])
    man=np.isin(nm,['skin','hair','brow','tee','col','cuf','trou','boot','cup','slv']);return dict(im=im,man=man,skin=nm=='skin',m=d['m'],pt=dict(grip=pj_(grip(P)),clk=pj_((CLK[0],CLK[1],Z0+.046)),head=pj_(g(np.array([[0,.80,.05]]),'h_skinc')[0]),arm=pj_(g(np.array([[-.26,.38,.0]]),'h_skinc')[0]),gripw=grip(P)))
STD=dict(hipL=(2,0,-3),hipR=(-3,0,3),knL=(3,0,0),knR=(5,0,0),anL=(-3,0,0),anR=(-3,0,0),rroot=(0,58,0),root=(-.06,.0,0),shL=(3,0,-15),elL=(-16,0,0),twL=75.,fiL=14.,f2L=14.,neck=(4,0,0))
HOLD=dict(STD,shR=(-14,0,12),elR=(-80,8,0),twR=-85.,fiR=22.,f2R=40.,neck=(8,-34,0));HANG=dict(STD,shR=(1,0,13),elR=(-6,0,0),twR=-70.,fiR=14.,f2R=14.,neck=(24,-26,2),waist=(6,0,3))

def mixt(a,b,k):
    o=mix(a,b,k)
    for q in('twL','twR','wrL','wrR','fiL','fiR','f2L','f2R'):o[q]=float(a.get(q,0))*(1-k)+float(b.get(q,0))*k
    return o
ez=lambda k:k*k*(3-2*k)
LOOKD=dict(HANG,neck=(30,-20,3),waist=(10,0,4))
UP=dict(STD,shR=(-22,0,14),elR=(-112,14,0),twR=-60.,fiR=6.,f2R=6.,neck=(12,-24,0))
FIST=dict(UP,fiR=62.,f2R=62.)
def drop(q):
    k=min(1,q/.62)**1.6;P=mixt(HOLD,HANG,k);f=min(1,q/.18);P['fiR']=22*(1-f)+4*f if q<.4 else 4+10*ez((q-.4)/.6);P['f2R']=40*(1-f)+4*f if q<.4 else 4+10*ez((q-.4)/.6)
    if q>.62:P['shR']=np.array(P['shR'],float)+[9*math.sin((q-.62)/.38*2*math.pi)*(1-q)*2.2,0,0]
    h=ez(cl_((q-.25)/.75));P['neck']=np.array(HOLD['neck'],float)*(1-h)+np.array(LOOKD['neck'],float)*h;P['waist']=np.array(LOOKD['waist'],float)*h;return P
B={}
B['drop']=lambda:[shot(drop(q),cup=cupat(grip(HOLD)) if q==0 else None,brow=min(1,q*3),mouth=min(.7,q*2)) for q in np.linspace(0,1,14)]
B['hang']=lambda:[shot(mixt(LOOKD,dict(LOOKD,shR=(1,0,17),waist=(8,0,5),neck=(27,-22,3)),k),brow=1,mouth=.35) for k in(0,.33,.66,1)]
B['wake']=lambda:[shot(mixt(LOOKD,UP,ez(q)),brow=1-.6*q,mouth=.3*(1-q)) for q in np.linspace(0,1,8)]
B['flex']=lambda:[shot(mixt(UP,FIST,k),brow=.3) for k in np.linspace(0,1,6)]
def lift(q):P=mixt(dict(HANG,fiR=22.,f2R=40.,neck=(10,-30,0)),HOLD,ez(q));return P
B['lift']=lambda:[shot(lift(q),cup=cupat(grip(lift(q))),brow=.3) for q in np.linspace(0,1,9)]
B['shake']=lambda:[shot(dict(HOLD,elR=(-80+a,8+b,0)),cup=cupat(grip(dict(HOLD,elR=(-80+a,8+b,0)))),brow=.3+.7*(i>0)) for i,(a,b) in enumerate(((0,0),(3,2),(-3,-1),(2,-3)))]
def b_cup():
    o=[];cam=camera(-15,9,330,(0,0,0))
    for i in range(24):
        a=i*15;d=render(cupat(np.zeros(3),rot(0,0,a)@rot(20,0,0)),cam,w=60,h=60,aon=10,aol=.1,edge=.02,pls=PLS);im,_=fin(d,cam);o.append((im,d['m']))
    return o
def b_ghost():
    o={};P=dict(shR=(1,0,8),shL=(1,0,-8),elR=(-6,0,0),elL=(-6,0,0),twR=-60.,twL=60.,fiR=12.,f2R=12.,fiL=12.,f2L=12.);cam=camera(0,0,660,(-.03,.40,0));d=render(him(P),cam,w=460,h=760,aon=6,aol=.2,edge=.02);nm=np.array(d['names']+[''])[d['pid']];o['body']=dict(m=d['m'],N=d['N'].astype(np.float16),e=d['e'],v=d['v'].astype(np.float16),skin=np.isin(nm,['skin','hair','brow']))
    KW=dict(w=460,h=760,ext=760/660.,cen=(-.03,.40,0),yaw=0,pitch=0,aon=10,aol=.03,edge=.003)
    b=sprite([('brain','.','brain','brain')],**KW);c=sprite([('cord','cord|cervical|thoracic|lumbar','nerve','smooth')],**KW);o['brain']=dict(im=b['im'],m=b['m']);o['cord']=dict(im=c['im'],m=c['m'])
    g=poser(P);h=[g(np.array([q],float),'h_skinc')[0] for q in(EJ+AX*.30,EJ+AX*.2,EJ,(-.245,.42,-.03),(-.185,.545,-.03))];pc=[m for n,m in O._load('brain') if 'precentral_gyrus_R' in n][0].vertices;w=pc[np.abs(pc[:,1]-.872)<.004];w=w[w[:,0].argmax()]
    rt=h+[(-.10,.605,-.03),(-.025,.625,-.03),(-.004,.66,-.03),(-.004,.715,-.02),(.004,.755,0),(.016,.80,0),(.030,.84,0),tuple(w)];from cr_bake import spl
    o['road']=proj(cam,spl(np.array(rt),200),460,760)[:,:2];return o
def b_face():
    o={}
    for nm_,s,cy in(('face',1080,.742),('bust',620,.640)):
        cam=camera(0,0,s,(0,cy,0));d=render([q for q in him(dict(shL=(0,0,-14),shR=(0,0,14))) if q[4]!='brow'],cam,aon=20,aol=.10,edge=.012,pls=[((.62,1.05,.75),1.3,.25),((-.45,1.35,.85),1.2,.15)]);nm=np.array(d['names']+[''])[d['pid']];im=pal_(d,d['v']);im[d['e']]=(20,3,10);M=[np.minimum(a*1.5,1.2) for a in d['PL']]
        o[nm_]=dict(im=im.astype(np.uint8),m=d['m'],skin=nm=='skin',hr=nm=='hair',L=(np.array([.62,.62,.70])+q8(M[0])*np.array([.40,.36,.28])+q8(M[1])*np.array([.34,.32,.30])).astype(np.float16),view=dict(s=s,c=np.array([0,cy,0]),w=300,h=520))
    return o
def b_bg():
    d=render(office(),camera(-15,9,214,(-.06,-.10,0)),h=CH_,aon=14,aol=.35,edge=.018,pls=PLS);im,_=fin(d,None);return im
B.update(cup=b_cup,ghost=b_ghost,face=b_face,bg=b_bg)
if __name__=='__main__':
    t0=time.time()
    for k in sys.argv[1:] or B:
        o=B[k]();pickle.dump(o,open(A_+k+'.pkl','wb'),4);print(k,round(time.time()-t0),flush=True)
        if isinstance(o,list) and isinstance(o[0],dict):cv2.imwrite(HERE+f't/p_{k}.png',np.concatenate([x['im'] for x in o],1)[...,::-1])
