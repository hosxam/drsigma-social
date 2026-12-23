"""the clinic by the sea: waiting room with the bench, exam room with the door; everybody in them"""
from geo import *
import geo as G
Q.update(sand=hx('3a1e1a 5a3226 7c4a34 9c6646 b88258 ce9e6e e0b888 eccea2 f4dfbc faeed6 fffaf0'),brick=hx('200810 340e18 4e1622 6a202c 863038 a04244 b85a54 cc786c dc988a ecbcb0 f8e0d8'),aqua=hx('04202a 08343e 0c4c56 126870 1c868a 34a2a0 58bcb4 86d2c6 b0e4d8 d4f2ea f4fefa'),
 plum=hx('180818 281028 3e1a3c 562852 703a6a 8a5084 a46c9e bc8cb6 d2b0ce e6d2e4 f8f0f8'),wine=hx('1c0410 300818 4a1024 681a32 882844 a43c58 bc566e d07a8c e2a2ae f0cad0 fcecee'),navy=hx('060a1c 0c142e 142044 1e305c 2c4476 405c90 5a78a8 7a96be 9eb4d2 c4d2e4 e8eef6'),glove=hx('0a1c44 10306a 184890 2462b0 387ecc 5698de 7cb2ea a4cef4 c8e4fa e6f4fe ffffff'),
 lime=hx('0c1c06 183408 28500c 3e7012 5a921c 7eb42e a2ce4a c2e274 dcf0a2 f0fad0 fcfeee'),coat=hx('343a50 505a72 727e94 929eb0 b0bac8 c8d0da dce2e8 ecf0f3 f8fafb ffffff ffffff'))
WC=camera(17,15,150,(-.13,.10,-.4));EC=camera(-14,10,150,(.08,.10,-.2))

def _cut(m,y):f=m.faces[(m.triangles_center[:,1]<y)];q=trimesh.Trimesh(m.vertices,f,process=False);q.remove_unreferenced_vertices();return q
RAW['h_shorts']=_cut(BD.O._C['h_shorts'][0][1],.03);RAW['h_skinb']=BD.O._C['h_skinb'][0][1]
def kid(P,shirt='shirt',tr='jean',hair='hairp',shorts=False,puff=False,sc=.54):
    P=dict(dict(sc=sc,hs=1.52,sx=.84),**P);o=[pose('h_skinc' if not shorts else 'h_skinb',P,SKG,'skin','skin'),pose('h_brow',P,Q['hairp'],'x','brow'),pose('h_boot',P,Q['white'],'x'),pose('h_shirt',P,Q[shirt],'cloth')]
    o.append(pose('g_hair' if puff else 'h_hair',P,Q[hair],'hair','hair'));o.append(pose('h_shorts' if shorts else 'h_trou',P,Q[tr],'cloth'))
    if puff:o.append(pose('g_tie',P,Q['coral'],'x','tie'))
    return o
def woman(P,hij='wine',rb='coat',hands=None,ph=None,amp=0.):
    P=dict(dict(sc=.95,sx=.86),**P);r=robe(P,ph,amp);return [pose('f_skin',P,SKM,'skin','fskin'),pose('f_hijab',P,Q[hij],'cloth','hijab'),armcut('h_skinc',P,SKM if hands is None else Q[hands],'skin',lambda c:isarm(c)&(c[:,1]<.13)),armcut('m_slv',P,Q[rb],'cloth',lambda c:c[:,1]>-9),(r[0],r[1],Q[rb],r[3],r[4])]
def seated(P,hij,rb):
    """woman sitting: trousers and long tunic instead of the straight dress loft"""
    P=dict(dict(sc=.95,sx=.86),**P);return [pose('f_skin',P,SKM,'skin','fskin'),pose('f_hijab',P,Q[hij],'cloth','hijab'),armcut('h_skinc',P,SKM,'skin',lambda c:isarm(c)&(c[:,1]<.13)),pose('g_tun',P,Q[rb],'cloth'),pose('h_trou',P,Q[rb],'cloth'),pose('h_boot',P,Q['shoe'],'x')]
def hand(P,s,q=(.375,-.045,.0),n='h_skinc'):
    P=dict(dict(sc=.95,sx=.86),**P);return poser(P)(np.array([[s*q[0],q[1],q[2]],[s*q[0],q[1]-.02,q[2]]]),n)[0]
def beard(d):
    nm=np.array(d['names']+['']);A=d['A'];x,y,z=A[...,0],A[...,1],A[...,2];k=(nm[d['pid']]=='skin')&(y<.752-.9*np.maximum(0,.05-np.abs(x))*0+.6*np.clip(np.abs(x)-.03,0,1))&(y>.68)&(z>-.01)&~((np.abs(x)<.020)&(np.abs(y-.7355)<.006));n=vn(A,330,4)
    for key in('im','su'):im=d[key].astype(float);im[k]=(im[k]*.34+np.array([14,8,10]))*(1+.25*n[k][:,None]);d[key]=im.clip(0,255).astype(np.uint8)
    return d
def coat(d):
    """front of the white coat: opening, plum top in the V, pocket"""
    nm=np.array(d['names']+['']);A=d['A'];x,y,z=A[...,0],A[...,1],A[...,2];k=nm[d['pid']]=='robe';px=1/d['ppm']
    for key in('im','su'):
        im=d[key];g=(im@np.array([.3,.59,.11]))/255.;V=k&(z>0)&(np.abs(x)<np.clip((y-.24)*.30,0,.07));im[V]=Q['navy'][np.clip((g*9).astype(int)+1,0,10)][V];im[k&(z>0)&(np.abs(x-.002)<px*.6)&(y<=.26)]=(96,106,128)
        p=k&(z>0)&(x>.06)&(x<.15)&(np.abs(y+.02)<px*.7);im[p]=(110,120,142)
    return d
def arch(x0,x1,y0,y1,z,th=.05):
    """arched window hole + frame as meshes on the back wall; returns frame"""
    n=20;xc=(x0+x1)/2;r=(x1-x0)/2;ys=y1-r;pts=[(x0,y0),(x0,ys)]+[(xc-r*math.cos(a),ys+r*math.sin(a)) for a in np.linspace(0,math.pi,n)]+[(x1,ys),(x1,y0)]
    return cat(*[cyl((a[0],a[1],z),(b[0],b[1],z),th,10) for a,b in zip(pts,pts[1:]+pts[:1]) if a!=b]),pts
AW=(-1.02,.42,.42,1.62)
def bwall(holes_arch=None,door=None,x0=-2.2,x1=2.0,top=2.5):
    """back wall cut as strips around an arch and a door"""
    M_=[];N_=200;xs=np.linspace(x0,x1,N_+1)
    for a,b in zip(xs,xs[1:]):
        xm=(a+b)/2;cut=[]
        if holes_arch:
            ax0,ax1,ay0,ay1=holes_arch;xc=(ax0+ax1)/2;r=(ax1-ax0)/2
            if abs(xm-xc)<r:cut.append((ay0,ay1-r+math.sqrt(r*r-(xm-xc)**2)))
        if door and door[0]<xm<door[1]:cut.append((FL,door[2]))
        y=FL
        for c0,c1 in sorted(cut):
            if c0>y:M_.append((a,b,y,c0))
            y=c1
        M_.append((a,b,y,top))
    return M_
def slabs(L,lo,hi):return cat(*[BX(a,b,max(c,lo),min(d,hi),ZB-.09,ZB) for a,b,c,d in L if min(d,hi)>max(c,lo)+1e-4])
def shellroom(P,L,wall='sand',dado='brick',floor='aqua'):
    P.append((BX(-2.2,2.0,FL-.09,FL,ZB-1.0,4.5),None,Q[floor],'floor','floor'));P.append((slabs(L,-.10,2.5),None,Q[wall],'wall','wall'));P.append((slabs(L,FL,-.10),None,Q[dado],'wall','dado'));P.append((cat(*[BX(a,b,-.13,-.07,ZB,ZB+.025) for a,b,c,d in L if c<-.13 and d>-.07]+[BX(a,b,FL,FL+.09,ZB,ZB+.018) for a,b,c,d in L if c<FL+.01]),None,Q['cream'],'x','rail'));return P
BXS=dict(kidL=-1.02,dad=-.44,mom=.20,kidR=.72);BZ=-.93
def bench(x0=-1.28,x1=1.0):
    s=[rbox(x0+i*(x1-x0)/4+.012,x0+(i+1)*(x1-x0)/4-.012,SEAT-.05,SEAT,BZ-.20,BZ+.24,.022,4) for i in range(4)]+[rbox(x0+i*(x1-x0)/4+.012,x0+(i+1)*(x1-x0)/4-.012,SEAT+.08,SEAT+.44,BZ-.25,BZ-.205,.02,4) for i in range(4)]
    l=[BX(x0+.02,x1-.02,SEAT-.09,SEAT-.05,BZ-.12,BZ+.10)]+[cyl((x,SEAT-.07,BZ+s_*.12),(x,FL,BZ+s_*.20),.018) for x in(x0+.15,(x0+x1)/2,x1-.15) for s_ in(-1,1)];return cat(*s),cat(*l)
def waiting():
    L=bwall(AW);P=shellroom([],L);f,_=arch(*AW,ZB+.01,.035);P.append((cat(f,BX(-.32,-.28,.42,1.60,ZB-.04,ZB),BX(-1.02,.42,.92,.955,ZB-.04,ZB),BX(-1.1,.5,.36,.42,ZB-.02,ZB+.10)),None,Q['cream'],'x','win'))
    s,l=bench();P+=[(s,None,Q['aqua'],'gloss','chair'),(l,None,Q['steel'],'gloss','legs')]
    P.append((cyl((.98,1.12,ZB),(.98,1.12,ZB+.05),.20,40),None,Q['brick'],'x','clock'));P.append((cyl((.98,1.12,ZB+.05),(.98,1.12,ZB+.053),.172,40),None,Q['white'],'flatc','cface'))
    P.append((BX(.66,1.30,.26,.72,ZB,ZB+.02),None,Q['cream'],'x','poster'))
    # low table with blocks and a boat, rug
    P.append((cyl((-.05,FL,.25),(-.05,FL+.012,.25),.72,60),None,Q['wine'],'cloth','rug'));P.append((cyl((-.05,FL+.012,.25),(-.05,FL+.016,.25),.60,60),None,Q['sand'],'cloth','rug2'));P.append((cyl((-.05,FL+.016,.25),(-.05,FL+.020,.25),.34,60),None,Q['aqua'],'cloth','rug3'))
    y=FL+.02;P.append((cat(BX(.22,.34,y,y+.12,.10,.22)),None,Q['shirt'],'x','b1'));P.append((cat(BX(.36,.48,y,y+.12,.16,.28)),None,Q['coral'],'x','b2'));P.append((cat(BX(.29,.41,y+.12,y+.24,.12,.24)),None,Q['lime'],'x','b3'))
    P.append((ball((-.42,y+.10,.46),(.10,.10,.10)),None,Q['coral'],'gloss','ball'))
    r=np.random.default_rng(7);px,pz=1.28,-.62;P.append((loft([np.stack([px+q*np.sin(np.linspace(0,2*np.pi,28,endpoint=False)),np.full(28,yy),pz+q*np.cos(np.linspace(0,2*np.pi,28,endpoint=False))],1) for q,yy in((.11,FL),(.17,FL+.32),(.18,FL+.32),(.18,FL+.36),(.15,FL+.36),(.001,FL+.32))]),None,Q['cream'],'x','pot'));lv=[]
    for i in range(30):
        a=r.uniform(0,6.28);L_=r.uniform(.5,1.15);b=r.uniform(.12,.45);w_=r.uniform(.02,.035)
        def fn(u,v,a=a,L_=L_,b=b,w_=w_):q=u*L_;rr=b*u**1.6;yy=FL+.34+q*(1-.35*u*b);s=(v-.5)*2*w_*np.sin(np.pi*min(1,u*.97+.03))**.8;return (px+rr*np.cos(a)-s*np.sin(a),yy,pz+rr*np.sin(a)+s*np.cos(a))
        lv.append(grid(fn,14,4))
    P.append((cat(*lv),None,Q['leaf'],'gloss','leaf'));return P
ED=(.0,.70,1.08)
def edoor(a):
    """leaf hinged on the right, opens towards us; a = 0 shut"""
    x0,x1,DY=ED;z=ZB;p=[BX(x0,x1,FL+.01,FL+1.0,z-.03,z+.015),BX(x0,x1,DY-.18,DY,z-.03,z+.015),BX(x0,x0+.22,FL+1.0,DY-.18,z-.03,z+.015),BX(x1-.22,x1,FL+1.0,DY-.18,z-.03,z+.015)];h=[cyl((x0+.07,FL+.95,z+.055),(x0+.19,FL+.95,z+.055),.015),cyl((x0+.08,FL+.95,z),(x0+.08,FL+.95,z+.055),.012)];g=[BX(x0+.22,x1-.22,FL+1.0,DY-.18,z-.01,z-.005)]
    R0=rot(0,-a,0);j=np.array([x1,0,z]);f=lambda m:trimesh.Trimesh((m.vertices-j)@R0.T+j,m.faces,process=False);return [(f(cat(*p)),None,Q['coral'],'wood','door'),(f(cat(*h)),None,Q['steel'],'gloss','handle'),(f(cat(*g)),None,Q['navy'],'gloss','glass')]
def exam():
    L=bwall(None,ED);P=shellroom([],L,'aqua','navy','sand');x0,x1,DY=ED
    P.append((cat(BX(x0-.06,x0,FL,DY+.06,ZB-.09,ZB+.03),BX(x1,x1+.06,FL,DY+.06,ZB-.09,ZB+.03),BX(x0-.06,x1+.06,DY,DY+.06,ZB-.09,ZB+.03)),None,Q['cream'],'x','dframe'))
    # couch on the left, shelf, stool, eye chart like poster with shells, lamp
    P.append((rbox(-1.40,-.30,-.42,-.30,-.95,-.30,.05,4),None,Q['wine'],'gloss','couch'));P.append((cat(BX(-1.36,-.34,-.50,-.42,-.90,-.35),*[cyl((x,-.46,z),(x,FL,z),.022) for x in(-1.28,-.42) for z in(-.84,-.40)]),None,Q['steel'],'gloss','cl'))
    P.append((BX(-1.12,-.50,.55,1.15,ZB,ZB+.02),None,Q['cream'],'x','poster'));P.append((cat(BX(-1.30,-.32,1.36,1.40,ZB,ZB+.22)),None,Q['wood'],'wood','shelf'));P.append((cat(*[cyl((x,1.40,ZB+.11),(x,1.40+h,ZB+.11),r_,20) for x,h,r_ in((-1.18,.20,.06),(-.62,.16,.07))]),None,Q['shirt'],'gloss','jar'));P.append((cat(*[cyl((x,1.40,ZB+.11),(x,1.40+h,ZB+.11),r_,20) for x,h,r_ in((-1.0,.13,.055),(-.80,.24,.045),(-.44,.22,.05))]),None,Q['coral'],'gloss','jar2'))
    return P
# ---------------- people
LAP=dict(hipL=(-84,0,-14),hipR=(-84,0,14),knL=(78,0,0),knR=(82,0,0),waist=(-4,0,0),neck=(2,0,0),shL=(-24,0,-8),shR=(-24,0,8),elL=(-62,-46,0),elR=(-62,46,0))
DADF=dict(LAP,rroot=(0,0,0),root=(BXS['dad'],SEAT+.085,BZ+.02),sx=.93)
BOYF=dict(hipL=(-80,0,-6),hipR=(-80,0,6),knL=(62,0,0),knR=(70,0,0),waist=(0,0,0),neck=(2,0,0),shL=(-10,0,-10),shR=(-10,0,10),elL=(-44,-34,0),elR=(-44,34,0),rroot=(0,8,0),root=(BXS['dad'],SEAT+.085+.135,BZ+.23))
SITF=dict(LAP,hipL=(-86,0,-6),hipR=(-86,0,6),shL=(-14,0,-10),shR=(-14,0,10),elL=(-52,-36,0),elR=(-52,36,0))
MOMF=dict(SITF,rroot=(0,6,0),root=(BXS['mom'],SEAT+.065,BZ+.02))
KL=dict(BOYF,rroot=(0,14,0),root=(BXS['kidL'],SEAT+.055,BZ+.02));KR=dict(BOYF,rroot=(0,-10,0),root=(BXS['kidR'],SEAT+.055,BZ+.02))
KID=lambda P,cam,**f:crop(LITE(faceit(render(kid(P,**f.pop('k',{})),cam),**f)))

def poster(im,cam,x0,x1,y0,y1,z,art,m=None):
    h,w=art.shape[:2];q=proj(cam,np.array([(x0,y1,z),(x1,y1,z),(x0,y0,z)]))[:,:2].astype(np.float32);A=cv2.getAffineTransform(np.float32([[0,0],[w,0],[0,h]]),q);a=cv2.warpAffine(art,A,(im.shape[1],im.shape[0]),flags=0);k=cv2.warpAffine(np.ones((h,w),np.uint8),A,(im.shape[1],im.shape[0]),flags=0)>0
    if m is not None:k&=m
    im[k]=a[k]
def art_boat(w=96,h=66):
    Y,X=np.mgrid[0:h,0:w].astype(float);b=np.tile(B8,(h//8+1,w//8+1))[:h,:w];f=lambda v,p:p[np.clip((v*len(p)+b*.8).astype(int),0,len(p)-1)];im=f(.5+.4*(1-Y/h),hx('e88a5a f4b070 fcd48c fff0c0'));k=Y>40;im[k]=f(.6-.3*np.sin(X*.5+Y*.9)*.4-(Y-40)/60,hx('10485a 1c7484 3aa0a0 8cd0c0'))[k];k=np.hypot(X-70,Y-22)<9;im[k]=(255,246,200)
    im=np.ascontiguousarray(im.astype(np.uint8));cv2.fillPoly(im,[np.array([(24,42),(58,42),(52,52),(30,52)])],(150,40,50));cv2.fillPoly(im,[np.array([(40,10),(40,38),(20,38)])],(255,250,236));cv2.fillPoly(im,[np.array([(43,16),(43,38),(58,38)])],(250,214,120));im[:3]=im[-3:]=(70,34,26);im[:,:3]=im[:,-3:]=(70,34,26);return im
def art_height(w=64,h=64):
    """growth chart with a giraffe-like ruler: just bars and shells"""
    im=np.zeros((h,w,3),np.uint8);im[:]=(250,240,214);im[:2]=im[-2:]=(60,40,60);im[:,:2]=im[:,-2:]=(60,40,60)
    for i in range(11):im[5+i*5,8:(22 if i%2 else 30)]=(190,70,70)
    for (x,y,c) in((44,14,(240,130,110)),(48,32,(80,170,170)),(42,50,(240,180,70))):
        cv2.circle(im,(x,y),7,(70,40,50),-1);cv2.circle(im,(x,y),6,c,-1)
        for a in(-.6,0,.6):cv2.line(im,(x,y+6),(int(x+6*math.sin(a)),int(y-5*math.cos(a))),(255,244,224),1)
    return im
def sea(cam,k=0.):
    """what is outside the arch: white sand, sea, sky"""
    Y,X=np.mgrid[0:520,0:300].astype(float);b=np.tile(B8,(66,38))[:520,:300];f=lambda v,p:p[np.clip((np.clip(v,0,.99)*len(p)+b*.9).astype(int),0,len(p)-1)];hz=proj(cam,np.array([-.3,.93,ZB-.05]))[1]
    im=f(.95-(hz-Y)/170+.10*vn(np.stack([X/34,Y/11,0*X],-1),1.,3),hx('3a7ab8 5a9cd0 82bce2 b0daee dcf2f4 fff6e0'));k=Y>hz;im[k]=f(.35+(Y-hz)/60+.25*np.sin(Y*1.3+3*vn(np.stack([X/20,Y/3,0*X],-1),1.,4)),hx('125a7a 1c7e96 2ea4ae 5cc6c2 a4e6d8'))[k];s=Y>hz+34+4*np.sin(X/17);im[s]=f(.75+.12*vn(np.stack([X/5,Y/3,0*X],-1),1.,6)-.2*(Y-hz-34)/60,hx('b89a78 d8bc96 ecd8b4 f8ecd2 fffaf0'))[s];e=s&~(Y>hz+37+4*np.sin(X/17));im[e]=(255,255,255);return im.astype(np.uint8)
AMB=(.86,.84,.92);KEY=(1.14,1.05,.90)
