"""emergency bay: she sits on the trolley, the doctor stares, she lies down and is examined, pain climbs"""
from bb import *
XW=1.05
def bay():
    X=XW;wx=lambda a,b,y0,y1,z0,z1:BX(X+a,X+b,y0,y1,z0,z1);P=[(BX(-6,X,FL_-.05,FL_,-2.8,2.8),None,SLAT,'floor','floor')]
    P.append((wx(0,.06,.34,3.,-2.8,2.8),None,BUTR,'wall','wall'))
    tl=cat(*[wx(-.012,.0,FL_+.02+j*.155,FL_+.165+j*.155,-2.8+i*.31+(j%2)*.0,-2.8+i*.31+.300) for j in range(7) for i in range(19)]);P.append((wx(0,.05,FL_,.36,-2.8,2.8),None,CHAR,'x','grout'));P.append((tl,None,EMER,'gloss','tile'));P.append((wx(-.03,.0,.345,.385,-2.8,2.8),None,COAT,'x','trim'))
    cur=lambda z0,z1,n:grid(lambda u,v:(X-.20+.045*np.sin(u*n)+.015*np.sin(u*n*.37+v*2),lp(-.60,1.72,v),lp(z0,z1,u)+.010*np.sin(v*5+u*30)),170,20)
    P.append((cur(-2.4,-1.02,56),None,CORL,'cloth','cur'));P.append((cyl((X-.20,1.76,-2.5),(X-.20,1.76,2.5),.018),None,STEE,'gloss','rail'))
    # rail with outlets, gauge, light box, clock
    P.append((rbox(X-.06,X,.60,.74,-.62,.62,.014,2),None,COAT,'gloss','gas'));P.append((cat(*[cyl((X-.10,.67,z),(X-.04,.67,z),.030,18) for z in(-.50,-.38)]),None,EMER,'gloss','o1'));P.append((cat(*[cyl((X-.10,.67,z),(X-.04,.67,z),.030,18) for z in(.36,.48)]),None,PC['yel'],'gloss','o2'))
    P.append((rbox(X-.05,X,.92,1.42,.30,.86,.02,3),None,SLAT,'x','lbox'));P.append((wx(-.056,-.050,.96,1.38,.34,.82),None,COAT,'flatc','lface'))
    P.append((cyl((X-.05,1.30,-.52),(X,1.30,-.52),.17,40),None,CHAR,'x','clkf'));P.append((cyl((X-.054,1.30,-.52),(X-.05,1.30,-.52),.148,40),None,COAT,'flatc','clkw'))
    P.append((cat(cyl((.70,FL_,1.05),(.70,1.60,1.05),.013),cyl((.70,1.60,.96),(.70,1.60,1.14),.010)),None,STEE,'gloss','pole'));return P
def trolley(flat_=False):
    global BA_
    W=W_-.10;m=rbox(-W,W,MT-.12,MT,-1.0,1.04,.04,5)
    v=back(m.vertices) if not flat_ else m.vertices;P=[(trimesh.Trimesh(v,m.faces,process=False),None,SLAT,'hide','matt')]
    P.append((cat(rbox(-W-.02,W+.02,MT-.21,MT-.14,-.96,1.06,.012,2),*[cyl((-W-.02,MT+.12,a),(-W-.02,MT+.12,b),.013) for a,b in((.20,.90),)],*[cyl((-W-.02,MT-.16,z),(-W-.02,MT+.12,z),.011) for z in(.20,.55,.90)]),None,STEE,'gloss','frame'))
    P.append((cat(cyl((0,MT-.2,-.5),(0,FL_+.18,-.5),.055),cyl((0,MT-.2,.5),(0,FL_+.18,.5),.055),rbox(-.30,.30,FL_+.10,FL_+.20,-.85,.85,.03,3)),None,COAT,'gloss','leg'));P.append((cat(*[ball((sx*.30,FL_+.06,sz*.80),(.030,.06,.06)) for sx in(-1,1) for sz in(-1,1)]),None,CHAR,'gloss','wheel'));return P
PLB=[((-2.0,2.4,-.9),2.5,.35),((-.6,1.3,1.8),1.3,.15)]
def drd(P):
    """doctor: white coat over wine scrubs, charcoal scarf"""
    P=dict(dict(sc=.98,sx=.86),**P);R=[]
    for q in doc(P):
        n=q[4]
        if n=='h_trou':k=np.asarray(q[1])[q[0].faces][...,1].max(1)<-.30;q=(trimesh.Trimesh(q[0].vertices,q[0].faces[k],process=False),)+q[1:]
        pl=SKA if n in('dskin','dhand') else CHAR if n=='dhij' else COAT if n in('dslv','dtop') else WINE if n=='h_trou' else q[2];R.append(q[:2]+(pl,)+q[3:])
    # long coat skirt, open in front
    def ct(u,v):
        a=math.radians(lp(9,351,u));y=lp(.12,-.36,v);rx=lp(.205,.275,v);rz=lp(.170,.250,v);f=.010*math.sin(a*9)*v;return ((rx+f)*math.sin(a),y,(rz+f)*math.cos(a)-.012)
    g=grid(ct,80,20);v=np.asarray(g.vertices,float);f=poser(dict(P,hipL=(0,0,0),hipR=(0,0,0),waist=P.get('waist',(0,0,0))));w=P.get('waist',(0,0,0));wk=ss_(v[:,1],-.1,.12)[:,None];a=poser(dict(P,waist=(0,0,0)))(v,'h_shirt');b=f(v,'h_shirt');R.append((trimesh.Trimesh(a*(1-wk)+b*wk,g.faces,process=False),v,COAT,'cloth','coat'));return R
def markmap(d,P,y=.205,hw=.040,parts=('top','robe')):
    """how close a clothes pixel is to the line of the belt, from rest coordinates"""
    A=d['A'];k=np.isin(d['nm'],parts)&(A[...,2]>-.0)
    x=A[...,0];yc=y-.045*np.clip((np.abs(x)-.09)/.09,0,1)**1.5;return np.where(k&(np.abs(x)<.172),np.clip(1-np.abs(A[...,1]-yc)/hw,0,1),0).astype(np.float32)
SB=dict(sc=.95,sx=.80,twL=0.,twR=0.,root=(-.27,MT+.085,.02),rroot=(0,-90,0),hipL=(-84,0,-6),hipR=(-84,0,6),knL=(82,0,0),knR=(78,0,0),anL=(4,0,0),anR=(4,0,0),waist=(3,0,0),neck=(4,0,0),shL=(-16,0,-8),shR=(-16,0,8),elL=(-40,0,0),elR=(-40,0,0))
CB1=camera(80,10,236,(0,.40,.10));CB2=camera(80,12,330,(0,.42,.16));CBL=camera(66,16,250,(.2,.30,-.04))
def lyr(P):
    """her, lying: same dress following the legs"""
    w=WHO['S'];P=dict(dict(sc=.95,sx=.80,twL=0.,twR=0.),**P);R=[]
    for q in her(P)+[bibm(P,CORL,'bib')]:n=q[4];R.append(q[:2]+(CORL if n in('hijab','bib') else SKB if n in('fskin','h_skinc') else SKY,)+q[3:])
    f=poser(P);m=RAW['h_trou'];v=np.asarray(m.vertices,float).copy();n=np.asarray(m.vertex_normals);v2=v+n*(.016+.006*np.sin(v[:,1:2]*40+v[:,0:1]*30));R.append((trimesh.Trimesh(f(v2,'h_trou'),m.faces,process=False),v,SKY,'cloth','robe'));R.append(pose('h_boot',P,CHAR,'x','slip'));return R
def pk(d,**k):return dict(dict(out=d['out'],m=d['m']),**k)
if __name__=='__main__':
    A=sys.argv[1:];q='q' in A;t0=time.time();ao_=4 if q else 9
    base=bay()+trolley(True)
    if 'sit' in A:
        from ward import hold2
        kn=lambda s:np.array([-.27-.36,MT+.085+.115,.02+s*.10]);S0=dict(SB)
        HP=dict(S0,shL=(-14,0,-10),shR=(-14,0,10),elL=(-30,0,0),elR=(-30,0,0),twL=85.,twR=-85.)
        D0=dict(root=(-.30,FL_+.90,.66),rroot=(0,-168,0),waist=(26,0,0),neck=(12,0,0),shL=(-8,0,-10),shR=(-8,0,10),elL=(-26,0,0),elR=(-26,0,0),sc=.98,sx=.86)
        o={}
        J=[('home',HP,None,dict(brow=.5,mouth=.18,gaze=-.002),CB1),('stare',HP,D0,dict(brow=.4,mouth=0.,gaze=.004),CB2),('stare2',HP,dict(D0,waist=(32,0,0),neck=(16,0,0)),dict(brow=-.5,mouth=0.,gaze=.004),CB2)]
        for n,P,D,kw,cam in (J if not q else J[:2]):
            R=woman('S',P,sit=True,extra=False)[0];fc=[('fskin',kw)];B=base+R
            if n=='home':
                h=np.array([-.34,MT+.27,-.36]);B+=bag((-.10,MT+.40,-.40),1.)
            if D is not None:B+=drd(D);fc.append(('dskin',dict(brow=-.35,o=.85)))
            d=draw(B,cam,PLB,fc,aon=ao_);o[n]=pk(d,mk=markmap(d,P));print(n,time.time()-t0,flush=True)
        if not q:save_('sit',o)
        for a in o.values():a['out']=np.where((a['mk']>.35)[...,None],MARK[2],a['out']).astype(np.uint8)
        sh(list(o.values()),'b2.png')
