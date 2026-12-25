"""attic bedroom: sloped timber ceiling with the smoke alarm on it, patchwork quilt, the man"""
from geo import *
import geo
A_='/home/claude/px/vid/blankline/a/'
BBt=lambda h,w:np.tile(B8,(h//8+1,w//8+1))[:h,:w]
def pal_(d,v,bay=.8):
    im=np.zeros(d['v'].shape+(3,));bb=BBt(*d['v'].shape)
    for i,pl in enumerate(d['pal']):
        k=d['pid']==i
        if k.any():im[k]=pl[np.clip(np.floor(np.clip(v[k],0,.999)*len(pl)+bb[k]*bay),0,len(pl)-1).astype(int)]
    if 'ovm' in d:im[d['ovm']]=d['ovc'][d['ovm']]
    return im
def q8(L,n=9):h,w=L.shape;return np.clip(np.floor(L*n+BBt(h,w)*.95+.5)/n,0,None)[...,None]
def lights(d,amb=(.34,.43,.62),moon=(.46,.62,.78),red=(1.5,.26,.20),lamp=(1.25,.92,.52),gr=1.5,gl=1.6,gm=1.6):
    """PL order: moon, alarm, lamp -> three layers that simply add up in the film"""
    e=d['e'];o={}
    M=d['PL'][0]*gm;b=pal_(d,d['v'])*np.array(amb);b+=pal_(d,.30+.55*d['v']+.25*M)*q8(M)*np.array(moon);b[e]=(8,8,18);o['n']=np.clip(b,0,255).astype(np.uint8)
    for k,L,c,g in(('r',d['PL'][1],red,gr),('l',d['PL'][2],lamp,gl)):
        L=L*g;a=pal_(d,.25+.60*d['v']+.22*np.minimum(L,1))*q8(np.minimum(L,1.25))*np.array(c);a[e]*=.12;o[k]=np.clip(a,0,255).astype(np.uint8)
    o.update(m=d['m'],z=d['z'].astype(np.float32),pid=d['pid'].astype(np.int8),names=d['names']);return o
# ---------------- numbers
FL_,MT,WZ,W_,SX=-.72,-.115,-1.36,.50,1.45
Y0,SL=.62,1.62                 # knee wall height, slope rise per z
sy=lambda z:Y0+SL*(z-WZ)
P2=dict(plank=hx('140a0c 26140f 3a2016 52301e 6c4228 885834 a47046 be8c5e d4aa7e e8caa4 f8e6cc'),beam=hx('0c0608 1a0c0c 2a1410 3e2016 543020 6c422c 86583c a07250 ba9070 d2b094 ead2bc'),
 wall=hx('06161c 0a222a 10323a 18444c 22585e 2e6e72 408686 5aa09c 7cbab2 a4d2c8 d0eae2'),white=hx('3a3c4c 54586a 70768a 8c94a6 a8b0be c0c8d2 d6dce2 e8ecf0 f4f6f8 ffffff ffffff'),
 must=hx('2c1604 4c2a08 70420e 965e16 ba7c20 d89a30 eeb84c f8d074 fce4a2 fff2cc fffbec'),rust=hx('240806 420f0a 641c10 86301a a84628 c4603c d87e58 e89e7a f4bea0 fcdcc8 fff2e8'),
 teal=hx('041418 082428 0e383c 165052 206a6a 30868258 4aa29a 70beb2 9cd6ca c8eae2 eefaf6'.replace('30868258','308682')),cream=hx('3a2c28 5a463c 7c6454 9e846c bea48a d6c0a6 e8d8c2 f4eada fcf6ee ffffff ffffff'),
 shirt=hx('2a2a34 44444e 60606a 7e7e86 9c9aa0 b8b6b8 d0cecc e4e2de f2f0ec fcfaf8 ffffff'),plaid=hx('060c1c 0c1830 142848 1e3a62 2c507e 40699a 5c86b2 80a4c8 a8c4dc d0e0ee f2f8fc'),
 brass=hx('2c1404 502808 7c4410 a8641c cc8830 e4aa4c f4c974 fce0a0 fff0c8 fffae8 ffffff'),leaf=hx('04160e 082818 0e3e24 185832 267442 3a9054 56aa68 7cc284 a4d6a4 ccead0 f0faf0'),
 shade=hx('3a1c0c 5c3014 84501e ac7430 cc984c e2b870 f0d296 f8e6ba fef4da ffffff ffffff'),dark=hx('04040a 08080f 0c0c16 12121e 181826 20202e 28283a 323246 3e3e54 4c4c64 5e5e78'),
 hair=hx('050306 080508 0d080b 140d10 1b1316 241a1d 302326 3c2e30 48383a 544244 604c4e'))
def lathe(pr,n=40,axis=None,c=(0,0,0)):
    th=np.linspace(0,2*np.pi,n,endpoint=False);m=loft([np.stack([r*np.cos(th),np.full(n,y),r*np.sin(th)],1) for r,y in pr]);v=np.asarray(m.vertices)
    if axis is not None:v=v@axis.T
    return trimesh.Trimesh(v+np.array(c),m.faces,process=False)
def frame_(nrm):
    """columns x, y(up=normal), z"""
    n=np.array(nrm,float);n/=np.linalg.norm(n);x=np.array([1.,0,0]);x-=n*(x@n);x/=np.linalg.norm(x);z=np.cross(x,n);return np.stack([x,n,z],1)
def alarm(c,nrm,s=.105):
    """a real round detector: skirt, body, sounding slots, test button, lens"""
    A=frame_(nrm);f=lambda pr:lathe([(r*s,y*s) for r,y in pr],48,A,c)
    body=f([(1.0,0),(1.02,.06),(1.0,.16),(.96,.20),(.90,.22),(.88,.40),(.84,.50),(.74,.57),(.50,.60),(.001,.605)])
    sl=[]
    for i in range(28):
        a=2*np.pi*i/28;w=.05
        q=np.array([[.885*np.cos(a-w),.26,.885*np.sin(a-w)],[.885*np.cos(a+w),.26,.885*np.sin(a+w)],[.875*np.cos(a+w),.38,.875*np.sin(a+w)],[.875*np.cos(a-w),.38,.875*np.sin(a-w)]])*s*1.012
        sl.append(trimesh.Trimesh(q@A.T+np.array(c),[[0,1,2],[0,2,3]],process=False))
    for rr in(.42,.54,.66):
        for i in range(10):
            a0=2*np.pi*i/10+.08;k=np.linspace(0,.42,5);V=[]
            for a in a0+k:V+=[[(rr-.022)*np.cos(a),.0,(rr-.022)*np.sin(a)],[(rr+.022)*np.cos(a),.0,(rr+.022)*np.sin(a)]]
            V=np.array(V);V[:,1]=np.interp(np.hypot(V[:,0],V[:,2]),[0,.50,.74],[.612,.607,.578]);F=[]
            for j in range(4):F+=[[2*j,2*j+1,2*j+2],[2*j+1,2*j+3,2*j+2]]
            sl.append(trimesh.Trimesh((V*s)@A.T+np.array(c),F,process=False))
    btn=f([(.26,.60),(.26,.66),(.22,.69),(.001,.695)])
    ln=trimesh.creation.icosphere(subdivisions=3);ln=trimesh.Trimesh((np.asarray(ln.vertices)*.10*s+np.array([.0,.60,.80-.0])*np.array([s,s*.90,s*.78]))@A.T+np.array(c),ln.faces,process=False)
    return [(body,None,P2['white'],'gloss','al_body'),(flat(cat(*sl)),None,P2['dark'],'x','al_slot'),(btn,None,P2['white'],'gloss','al_btn'),(ln,None,P2['rust'],'gloss','al_lens')]
AZ=-.78;AC=np.array([.0,sy(AZ),AZ]);SN=np.array([0,-1,SL])/np.hypot(1,SL);LA=AC+SN*.16
SKW=np.array([.98,1.24]);        # skylight (x centre, y centre)
def slopebox(x0,x1,y0,y1,t0,t1):
    """box lying on the slope between heights y0,y1; t = thickness out of the slope"""
    V=[];
    for y in(y0,y1):
        z=WZ+(y-Y0)/SL
        for x in(x0,x1):
            for t in(t0,t1):V.append(np.array([x,y,z])+SN*t)
    V=np.array(V);F=[[0,2,3],[0,3,1],[4,5,7],[4,7,6],[0,1,5],[0,5,4],[2,6,7],[2,7,3],[1,3,7],[1,7,5],[0,4,6],[0,6,2]];return flat(trimesh.Trimesh(V,F,process=False))
wx0,wx1,wy0,wy1=-.90,-.52,1.02,1.62
def attic():
    P=[];ytop=2.75
    fl=[BX(-1.6,SX+.3,FL_-.05,FL_,z,z+.142) for z in np.arange(WZ,1.7,.15)];P.append((cat(*fl),None,P2['plank'],'wood2','floor'))
    P.append((BX(-1.6,SX+.3,FL_-.08,FL_-.02,WZ,1.7),None,P2['dark'],'x','gap'))
    P.append((BX(-1.6,SX+.3,FL_,Y0+.05,WZ-.05,WZ),None,P2['wall'],'wall','knee'))
    pl=[]
    for i in range(24):
        a=Y0+i*.092;b=a+.086
        if a>ytop:break
        if b>wy0-.04 and a<wy1+.04:pl+=[slopebox(-1.6,wx0-.05,a,b,-.03,0),slopebox(wx1+.05,SX+.3,a,b,-.03,0)]
        else:pl.append(slopebox(-1.6,SX+.3,a,b,-.03,0))
    P.append((cat(*pl),None,P2['plank'],'wood2','slope'))
    P.append((cat(slopebox(-1.6,wx0-.05,Y0,ytop,-.06,-.035),slopebox(wx1+.05,SX+.3,Y0,ytop,-.06,-.035),slopebox(wx0-.06,wx1+.06,Y0,wy0-.04,-.06,-.035),slopebox(wx0-.06,wx1+.06,wy1+.04,ytop,-.06,-.035)),None,P2['dark'],'x','gap2'))
    P.append((cat(*[slopebox(x-.045,x+.045,Y0-.02,ytop,0,.085) for x in(-1.02,-.40,.44,1.06)]),None,P2['beam'],'wood3','beam'))
    P.append((cat(slopebox(wx0-.05,wx0,wy0-.05,wy1+.05,-.06,.03),slopebox(wx1,wx1+.05,wy0-.05,wy1+.05,-.06,.03),slopebox(wx0-.05,wx1+.05,wy0-.05,wy0,-.06,.03),slopebox(wx0-.05,wx1+.05,wy1,wy1+.05,-.06,.03),slopebox((wx0+wx1)/2-.012,(wx0+wx1)/2+.012,wy0,wy1,-.05,-.02)),None,P2['white'],'x','win'))
    P.append((slopebox(wx0-.02,wx1+.02,wy0-.02,wy1+.02,-.065,-.055),None,P2['dark'],'x','sky'))
    # gable wall on the left
    P.append((BX(-1.66,-1.6,FL_,2.9,WZ,1.7),None,P2['wall'],'wall','gable'))
    P.append((cat(BX(-1.6,-1.585,FL_,FL_+.10,WZ,1.7),BX(-1.6,SX+.3,FL_,FL_+.10,WZ,WZ+.015)),None,P2['white'],'x','skirt'))
    # shelf with books on the gable, low bookcase
    r=np.random.default_rng(3);bk={k:[] for k in('rust','teal','must','cream')}
    z=-1.12
    while z<-.32:
        t=r.uniform(.028,.055);h=r.uniform(.17,.25);bk[('rust','teal','must','cream')[int(r.integers(4))]].append(BX(-1.585,-1.42,.62,.62+h,z,z+t));z+=t+.004
    for k,v in bk.items():
        if v:P.append((cat(*v),None,P2[k],'x','book_'+k))
    P.append((cat(BX(-1.6,-1.40,.585,.62,-1.20,-.10),BX(-1.6,-1.42,.50,.585,-1.12,-1.09),BX(-1.6,-1.42,.50,.585,-.22,-.19)),None,P2['beam'],'wood3','shelf'))
    P.append((lathe([(.001,0),(.05,0),(.07,.10),(.075,.10),(.06,.09),(.001,.09)],24,None,(-1.50,.62,-.20)),None,P2['rust'],'x','pot'));lv=[]
    for i in range(12):
        a=r.uniform(0,6.28);L=r.uniform(.14,.30)
        def f(u,v,a=a,L=L):s=(v-.5)*.05*np.sin(np.pi*min(1,u*.95+.05));q=u*L;return (-1.50+q*.8*np.cos(a)-s*np.sin(a),.71+.18*np.sin(u*2.6)-.10*u*u,-.20+q*np.sin(a)+s*np.cos(a))
        lv.append(grid(f,9,4))
    P.append((cat(*lv),None,P2['leaf'],'x','leaf'))
    # night table, lamp, glass
    nx,nz=.80,-1.08;P.append((cat(rbox(nx-.22,nx+.22,-.14,-.10,nz-.20,nz+.20,.01,2),rbox(nx-.19,nx+.19,-.40,-.14,nz-.17,nz+.17,.008,2),*[BX(nx+a-.018,nx+a+.018,FL_,-.38,nz+b-.018,nz+b+.018) for a in(-.16,.16) for b in(-.14,.14)]),None,P2['beam'],'wood3','ntab'))
    P.append((cat(rbox(nx-.15,nx+.15,-.36,-.18,nz+.17,nz+.185,.006,2)),None,P2['plank'],'wood2','ndrw'));P.append((ball((nx,-.27,nz+.20),.016),None,P2['brass'],'gloss','knob'))
    P.append((lathe([(.001,0),(.07,0),(.07,.015),(.02,.035),(.016,.20),(.001,.20)],24,None,(nx+.04,-.10,nz-.03)),None,P2['brass'],'gloss','lbase'));P.append((lathe([(.125,.17),(.075,.36),(.001,.36)],32,None,(nx+.04,-.10,nz-.03)),None,P2['shade'],'x','lshade'))
    P.append((lathe([(.028,0),(.034,.09),(.030,.09),(.026,.01),(.001,.01)],18,None,(nx-.12,-.10,nz+.10)),None,P2['white'],'gloss','glass'))
    # rug + slippers
    P.append((grid(lambda u,v:(lp(.62,1.55,u),FL_+.012+.003*np.sin(u*80)*np.sin(v*60),lp(-.55,1.0,v)),50,50),None,P2['teal'],'rug','rug'))
    P.append((cat(*[rbox(.72+a,.81+a,FL_+.01,FL_+.075,.02,.26,.03,3) for a in(0,.13)]),None,P2['rust'],'x','slip'))
    return P
LPOS=np.array([.90,.16,-1.05])
def bed():
    W=W_;P=[(rbox(-W,W,MT-.17,MT,-1.04,1.04,.045,4),None,P2['white'],'x','matt')]
    P.append((cat(rbox(-W-.03,W+.03,MT-.28,MT-.15,-1.10,1.10,.012,2),rbox(-W-.05,W+.05,MT-.30,.36,-1.14,-1.08,.02,3),rbox(-W-.05,W+.05,MT-.30,.02,1.08,1.13,.02,3),*[BX(sx*(W+.01)-.035,sx*(W+.01)+.035,FL_,MT-.1,sz*1.10-.035,sz*1.10+.035) for sx in(-1,1) for sz in(-1,1)]),None,P2['beam'],'wood3','frame'))
    def pill(u,v):x=lp(-.34,.34,u);z=lp(-1.05,-.66,v);e=(1-abs(2*u-1)**5)*(1-abs(2*v-1)**4);return (x,MT+.006+.15*max(0,e)**.6-.045*np.exp(-((x/.12)**2+((z+.82)/.12)**2))+.005*np.sin(x*50+z*30),z)
    P.append((grid(pill,70,50),None,P2['cream'],'x','pill'))
    return P
# ---------------- the man
RAW['b_tee']=shell(lambda c:(isarm(c)&(c[:,1]>.30))|(tors(c)&(c[:,1]>-.03)&(c[:,1]<.632-.05*np.clip(c[:,2]/.1,0,1)*(np.abs(c[:,0])<.08))),lambda v:.013+.010*np.clip((.40-v[:,1])/.3,0,1),6)
SKB=(P_['skin']*.72+P_['skindark']*.28).astype(np.uint8)
def him(P,legs=True):
    p=[pose('h_skinc',P,SKB,'skin','skin'),pose('h_hair',P,P2['hair'],'hair','hair'),pose('h_brow',P,P2['hair'],'x','brow'),pose('b_tee',P,P2['shirt'],'cloth','tee')]
    return p+([pose('h_trou',P,P2['plaid'],'cloth','trou')] if legs else [])
LYP=dict(rroot=(-90,0,0),waist=(12,0,0),neck=(16,0,0),shL=(2,0,-12),shR=(2,0,12),elL=(-10,0,0),elR=(-10,0,0))
SIT=dict(rroot=(-74,0,0),hipL=(-14,0,-3),hipR=(-14,0,3),waist=(62,0,0),neck=(2,0,0),shL=(8,0,-14),shR=(-29,0,-17),elL=(-22,0,0),elR=(-95,92,1))
def drapeH(P,arms=False):
    from scipy.ndimage import maximum_filter
    HM=np.zeros((230,130));f=poser(P);m=RAW['h_trou'];v=np.asarray(m.vertices,float);k=v[:,1]<.10;v=f(v,'h_trou')[k];x=((v[:,0]+.65)*100).astype(int).clip(0,129);z=((v[:,2]+1.15)*100).astype(int).clip(0,229);np.maximum.at(HM,(z,x),np.maximum(v[:,1]-MT,0))
    m=RAW['b_tee'];v=np.asarray(m.vertices,float);k=(np.abs(v[:,0])<.2)&(v[:,1]<.25);v=f(v,'b_tee')[k];x=((v[:,0]+.65)*100).astype(int).clip(0,129);z=((v[:,2]+1.15)*100).astype(int).clip(0,229);np.maximum.at(HM,(z,x),np.clip(v[:,1]-MT,0,.24))
    if arms:
        for n in('h_skinc','b_tee'):m=RAW[n];v=np.asarray(m.vertices,float);k=v[:,1]<.45;v=f(v,n)[k];x=((v[:,0]+.65)*100).astype(int).clip(0,129);z=((v[:,2]+1.15)*100).astype(int).clip(0,229);np.maximum.at(HM,(z,x),v[:,1]-MT+.01)
    HM=maximum_filter(HM,5);A=HM.copy()
    for _ in range(22):A=np.maximum(gaussian_filter(A,2.0),HM)
    return gaussian_filter(A,1.4)+.010
def quilt(P,z0,seed=0.,br=0.,arms=False):
    D=drapeH(P,arms);W=W_
    def f(u,v):
        x=lp(-W-.12,W+.12,u);z=lp(z0+.03*np.sin(u*9+seed),1.09,v);h=float(D[int(np.clip((z+1.15)*100,0,229)),int(np.clip((x+.65)*100,0,129))])*min(1,max(0,(1.05-z)/.06))+.026+br*.014*np.exp(-((z+.30)/.25)**2)*(abs(x)<.3)
        w=.008*np.sin(x*22+z*9+2.2*np.sin(z*5+x*3)+seed)+.006*np.sin(z*28+x*13+1.5*np.sin(x*9)+seed*2);pf=.010*abs(np.sin(x*np.pi/.175))**.5*abs(np.sin(z*np.pi/.175))**.5
        ov=max(0,abs(x)-W+.015);h=h+w+pf-3.4*ov-1.2*max(0,z-1.0);r=.045*np.exp(-(v/.04)**2);return (np.sign(x)*min(abs(x),W+.085+.014*np.sin(z*24)),MT+max(h+r,-.44),z)
    n=170;m=grid(f,n,n);uv=np.array([(lp(-W-.12,W+.12,i/(n-1)),lp(z0,1.09,j/(n-1))) for i in range(n) for j in range(n)]);c=uv[np.asarray(m.faces)].mean(1);ix=np.floor(c[:,0]/.175+50).astype(int);iz=np.floor(c[:,1]/.175+50).astype(int);k=(ix*2+iz*3+(ix*iz)%3)%4;vj=np.arange(n*n)%n;hem=(np.asarray(m.faces)%n).max(1)<9
    o=[]
    for i,nm in enumerate(('must','teal','rust','cream')):
        s=(k==i)&~hem
        if s.any():o.append((trimesh.Trimesh(m.vertices,np.asarray(m.faces)[s],process=False),None,P2[nm],'cloth','q_'+nm))
    o.append((trimesh.Trimesh(m.vertices,np.asarray(m.faces)[hem],process=False),None,P2['cream'],'cloth','q_hem'));return o
def paint(d,o=1.,mouth=0.,brow=0.,gaze=0.,gy=0.,sweat=0.,who='skin',bd=True,sm=0.):
    """eyes, brows, mouth, beard painted from rest coordinates as an overlay, so every light layer gets them"""
    A=d['A'];x,y,z=A[...,0],A[...,1],A[...,2];nm=np.array(d['names']+['']);p=nm[d['pid']];sk0=p==who;px=1/d['ppm'];M_=np.zeros(sk0.shape,bool);C_=np.zeros(sk0.shape+(3,));r=np.random.default_rng(5)
    def put_(k,c):M_[k]=True;C_[k]=c if np.ndim(c)<2 else c[k]
    fr=sk0&(z>.02)
    if who=='fskin':ex,ey,my,x,w_=.0365,.764,.699,x+.006,.024
    else:ex,ey,my,w_=.0325,.8095,.7355,.0245
    if bd:
        n=r.random(x.shape);X_=np.abs(x);yc=np.interp(X_,[0,.020,.027,.045,.058,.066,.076],[.7225,.7235,.746,.757,.774,.798,.824]);b=np.clip((yc-y)/.0045+.45,0,1)*np.clip((y-.664)/.010,0,1);b=np.maximum(b,np.clip((.0290-X_)/.003+.3,0,1)*np.clip((.7572-y)/.002+.3,0,1)*np.clip((y-.7450)/.0015,0,1));b*=~((X_<.0215)&(y>.7265)&(y<.7450));k=sk0&(z>-.030)&(n<b);v=np.clip(.10+.42*d['v']+.16*(r.random(x.shape)-.5),0,.99);put_(k,P2['hair'][(v*9).astype(int)])
        hr=p=='hair';fr2=cv2.dilate(hr.astype(np.uint8),np.ones((3,3) if px>.004 else (7,5),np.uint8))>0;k=sk0&fr2&(r.random(hr.shape)<.55);put_(k,P2['hair'][2]);nn=gaussian_filter(r.standard_normal(hr.shape),(1.2,.6));nn/=nn.std();k=hr&(nn>.9);put_(k,P2['hair'][6]);k=hr&(nn<-.7);put_(k,P2['hair'][0])
    big=px<.0042
    for s in(-1,1):
        e=(x-s*ex)*s;q=y-ey+e*-.05
        if not big:
            k=fr&(np.abs(e)<.0165)
            if o<.3:put_(k&(np.abs(q)<max(px*.55,.002)),(30,12,14));continue
            hh=max(.0075,px*1.05)*min(1.2,.6+.4*o);put_(k&(np.abs(q)<hh),(240,232,224));put_(k&(np.abs(q)<hh)&(np.abs(x-s*ex-gaze)<max(.0062,px*.7)),(26,12,12));put_(k&(q>=hh*.85)&(q<hh*.85+px),(24,10,12))
        else:
            u=np.clip(1-(e/.0162)**2,0,1);h=.0092*u**.7*max(o,.001);lo=-.0058*u**.8;t=lo+h*1.45 if o>.08 else lo+.001
            if o>.08:
                op=fr&(np.abs(e)<.0162)&(q<t)&(q>lo);put_(op,(240,232,224));gx=x-s*ex-gaze;put_(op&(np.hypot(gx,q-.001-gy)<.0068),(78,42,22));put_(op&(np.hypot(gx,q-.001-gy)<max(.0034,px*.8)),(10,6,8));put_(op&(np.hypot(gx+.0030,q-.0035-gy)<max(.0014,px*.55)),(255,252,240))
            put_(fr&(np.abs(e)<.0170)&(q>=t-px*.2)&(q<t+max(.0026,px*.9)),(28,10,12))
        yb=.0175+.006*(brow if brow>0 else -.55*brow)+.004*(1-(e/.018)**2)-(.006*np.clip(.004+e,0,.02)/.02)*max(0,-brow);put_(sk0&(z>.0)&(np.abs(e)<.021)&(np.abs(q-yb)<max(.0032,px*.55)),(20,10,12))
    u=np.clip(1-(x/w_)**2,0,1);q=y-my+.001-(.0065*sm*np.clip(np.abs(x)/w_,0,1.1)**2-.0015*sm);op_=.0170*mouth*u**.6;up=.0055*u;lo=.0080*u
    if big:
        put_(fr&(q<up)&(q>-lo-op_),(172,88,80));put_(fr&(q<.0010)&(q>-op_-.0010)&(np.abs(x)<w_*1.02),(40,8,14))
        if mouth>.3:put_(fr&(q<-.0002)&(q>-.0050)&(np.abs(x)<w_*.8),(240,232,220))
        for s in(-1,1):put_(fr&(((x-s*.0085)/.0046)**2+((y-(.7575 if who=='skin' else .727))/.0025)**2<1),(70,26,24))
    else:put_(fr&(np.abs(x)<.020)&(np.abs(q)<max(.003+.011*mouth,px*.5)),(64,18,22) if mouth<.2 else (46,8,16))
    d['ovm'],d['ovc']=M_,C_;return d
