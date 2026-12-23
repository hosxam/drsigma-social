"""the older man: white hair, short white beard, glasses, wine-red cardigan over a cream shirt; daughter; kitchen; fridge; scanner"""
import sys;sys.path.insert(0,'/home/claude/px/vid/cupboarddoor')
from bake1 import *
from pset import *
SKD=hx('2c1010 4c1e18 703226 94493a b4654c cc8262 e09e7c eeb997 f8d2b4 ffeada ffffff')
WHR=hx('3a3644 565260 726e7c 8e8a96 a8a4ae c0bcc4 d4d0d6 e4e2e6 f2f0f2 fcfcfc ffffff')
CARD=hx('1c0410 34081c 500e28 701636 902244 ae3454 c64e66 da7080 ea9aa0 f6c6c4 fff0ec')
TAUP=hx('16120e 28221c 3c342c 50463c 665a4e 7e7062 978878 b0a292 c8bcae dfd6cc f4f0ea')
MINT=hx('0a2420 123a32 1c5246 2a6c5c 3e8874 58a48e 78bca6 9cd2be bee4d4 dcf2e8 f6fcf8')
TILE=hx('5a4420 7c6230 a08444 c0a45c d8be78 e8d294 f2e2b2 f8eecc fcf6e2 fffcf2 ffffff')
OAK=hx('24100a 40200e 5e3216 7c4820 9a602e b67a40 cc9456 deae72 ecc694 f6deba fdf2e0')
RAW['beard']=shell(lambda c:(c[:,2]>-.02)&(np.abs(c[:,0])<.085)&(c[:,1]>.672)&(c[:,1]<np.interp(np.abs(c[:,0]),[0,.018,.03,.045,.06,.08],[.7285,.7285,.745,.752,.770,.800]))&(c[:,2]>.055-.9*(np.abs(c[:,0])>.045)*(np.abs(c[:,0])-.045)*2),lambda v:.0065*np.ones(len(v)),3)
RAW['mous']=shell(lambda c:(c[:,2]>.05)&(np.abs(c[:,0])<.030)&(c[:,1]>.743)&(c[:,1]<.7555),lambda v:.0045*np.ones(len(v)),2)
_op=lambda c:(c[:,2]>0)&(np.abs(c[:,0])<.022+.12*np.clip((c[:,1]-.30)/.32,0,1))
RAW['card']=shell(lambda c:((isarm(c)&(c[:,1]>.085))|(tors(c)&(c[:,1]>-.09)&(c[:,1]<.632)))&~(tors(c)&_op(c)),lambda v:.030-.006*ss_(v[:,1],.50,.60),9)
RAW['cshirt']=shell(lambda c:tors(c)&(c[:,1]>-.02)&(c[:,1]<.645-.03*np.clip(c[:,2]/.1,0,1)*(np.abs(c[:,0])<.05))&((np.abs(c[:,0])<.115)|(c[:,1]>.56))|(isarm(c)&(c[:,1]>.56)&(c[:,1]<.66)),.012,6)
def specs(P):
    """thin gold glasses fixed to the head"""
    L=[]
    for s in(-1,1):
        th=np.linspace(0,2*np.pi,22);p=np.stack([s*.0335+.0205*np.sign(np.cos(th))*np.abs(np.cos(th))**.8,.8060+.0170*np.sign(np.sin(th))*np.abs(np.sin(th))**.8,.1135-1.6*(s*.0335+.0205*np.cos(th))**2*4],1);L+=[cyl(a,b,.0016,6) for a,b in zip(p,p[1:])];L.append(cyl((s*.054,.809,.098),(s*.080,.812,.0),.0016,6))
    L.append(cyl((-.013,.810,.1125),(.013,.810,.1125),.0016,6));m=cat(*L);v=np.asarray(m.vertices,float);return (trimesh.Trimesh(poser(P)(v,'f_skin'),m.faces,process=False),v,PC['yel'],'gloss','specs')
_h=RAW['h_hair'];_v=np.asarray(_h.vertices)-np.asarray(_h.vertex_normals)*.0045;_c0=_v[np.asarray(_h.faces)].mean(1);_ph=np.degrees(np.arctan2(np.abs(_c0[:,0]),_c0[:,2]+.0))
_hl=np.interp(_ph,[0,22,40,56,70,180],[.905,.905,.893,.868,.70,.60]);_q=trimesh.Trimesh(_v,np.asarray(_h.faces)[_c0[:,1]>-9 if 0 else (_c0[:,1]<_hl+9)&~((_c0[:,2]>.045)&(_c0[:,1]<.888)&(np.abs(_c0[:,0])<.062))],process=False);_q.remove_unreferenced_vertices();RAW['whair']=_q
DD=dict(sc=.95,sx=.85,twL=0.,twR=0.)
def pose_h(n,P,pal):m=RAW[n];v=np.asarray(m.vertices,float);return (trimesh.Trimesh(poser(P)(v,'h_hair'),m.faces,process=False),v,pal,'hair','hair')
def dad(P,pre='',specs_=True):
    P=dict(DD,**P);R=[pose('h_skinc',P,SKD,'skin','skin'),pose_h('whair',P,WHR),pose('h_brow',P,WHR,'x','brow'),pose('h_trou',P,TAUP,'cloth'),pose('h_boot',P,PC['navy'],'x'),pose('cshirt',P,PC['cream'],'cloth'),pose('card',P,CARD,'cloth')]
    if specs_:R.append(specs(P))
    return R
ST=dict(root=(0,FL0+.87,0),rroot=(0,0,0),waist=(7,0,0),neck=(6,0,0),shL=(-4,0,-13),shR=(-4,0,13),elL=(-18,0,0),elR=(-18,0,0))
def keys_(c,u=(0,-1,0),s=1.):
    """a ring with two keys and a red tag, hanging from c"""
    L=[];th=np.linspace(0,2*np.pi,20);p=np.stack([.026*np.cos(th),-.026+.026*np.sin(th),0*th],1);ring=cat(*[cyl(a,b,.0040,6) for a,b in zip(p,p[1:])])
    K=[]
    for a in(-20,14):
        R0=rot(0,a*1.2,a);k=cat(cyl((0,-.078,-.004),(0,-.078,.004),.022,18),BX(-.006,.006,-.155,-.09,-.003,.003),BX(.0,.018,-.150,-.140,-.003,.003),BX(.0,.015,-.132,-.123,-.003,.003));K.append(trimesh.Trimesh((np.asarray(k.vertices)+[0,.05,0])@R0.T+[0,-.045,0],k.faces,process=False))
    tag=rbox(.018,.060,-.120,-.05,-.006,.006,.005,2);A=frame_(-np.array(u,float));T=lambda m:trimesh.Trimesh((np.asarray(m.vertices)*s)@A.T+np.array(c),m.faces,process=False)
    return [(T(ring),None,PC['grey'],'gloss','ring'),(T(cat(*K)),None,PC['yel'],'gloss','keys'),(T(tag),None,PC['red'],'gloss','tag')]
# ------------------------------------------------ kitchen: sunny, mint cupboards, yellow tiles, oak top
HNG=(-.62,-1.10);DW=.58;CB0,CB1=.44,1.34
def cdoor(a):
    """the cupboard door, hinge on the left, a = degrees open"""
    p=cat(rbox(0,DW,CB0+.01,CB1-.01,-.0,.034,.008,3),);fr=cat(BX(.045,DW-.045,CB0+.055,CB0+.063,.030,.037),BX(.045,DW-.045,CB1-.063,CB1-.055,.030,.037),BX(.045,.053,CB0+.055,CB1-.055,.030,.037),BX(DW-.053,DW-.045,CB0+.055,CB1-.055,.030,.037));k=ball((DW-.05,CB0+.10,.055),(.020,.020,.020))
    R0=rot(0,-a,0);j=np.array([HNG[0],0,HNG[1]]);T=lambda m:trimesh.Trimesh(np.asarray(m.vertices)@R0.T+j,m.faces,process=False);return [(T(p),None,MINT,'x','cdoor'),(T(fr),None,MINT[:6],'x','cdfr'),(T(k),None,PC['yel'],'gloss','knob')]
def kitch():
    Z=-1.46;P=[(BX(-5,5,FL0-.05,FL0,-1.5,8),None,PC['sand'],'floor','floor'),(BX(-5,5,.42,2.8,-1.52,Z),None,PC['cream'],'wall','wall'),(BX(-5,5,-.05,.42,-1.52,Z),None,TILE,'brick','tile')]
    P.append((cat(*[rbox(x,x+.57,FL0+.10,-.10,Z,-.92,.010,2) for x in np.arange(-3.0,1.2,.60)]),None,MINT,'x','unit'));P.append((cat(*[cyl((x+.20,-.17,-.905),(x+.37,-.17,-.905),.010,8) for x in np.arange(-3.0,1.2,.60)]),None,PC['yel'],'gloss','pull'));P.append((BX(-3.2,1.25,FL0,FL0+.10,Z,-.98),None,PC['tyre'],'x','kick'))
    P.append((rbox(-3.2,1.27,-.10,-.045,Z,-.88,.012,2),None,OAK,'wood3','top'))
    # wall units, the open one shows its shelves
    cb=[]
    for x in(-1.66,-1.14):cb.append(rbox(x,x+.50,CB0,CB1,Z,HNG[1],.008,2))
    P.append((cat(*cb),None,MINT,'x','cup'));P.append((cat(*[ball((x+.44,CB0+.10,HNG[1]+.02),(.02,)*3) for x in(-1.66,-1.14)]),None,PC['yel'],'gloss','cknob'))
    x0,x1=HNG[0]-.01,HNG[0]+DW+.01;P.append((cat(BX(x0,x0+.025,CB0,CB1,Z,HNG[1]-.005),BX(x1-.025,x1,CB0,CB1,Z,HNG[1]-.005),BX(x0,x1,CB0,CB0+.025,Z,HNG[1]-.005),BX(x0,x1,CB1-.025,CB1,Z,HNG[1]-.005),BX(x0,x1,CB0,CB1,Z,Z+.02),BX(x0,x1,.88,.90,Z,HNG[1]-.03)),None,MINT[:9],'x','cbox'))
    cu=lambda x,y,p:(lathe([(.001,0),(.034,0),(.044,.02),(.048,.085),(.044,.085),(.036,.012),(.001,.010)],22,None,(x,y,-1.24)),p)
    for x,y,p in((-.54,CB0+.025,'red'),(-.40,CB0+.025,'yel'),(-.27,CB0+.025,'blue'),(-.50,.90,'white'),(-.36,.90,'oran'),(-.24,.90,'white')):m,q=cu(x,y,p);P.append((m,None,PC[q],'gloss','cup_'))
    # window with a sill plant, kettle, jars
    P.append((cat(rbox(.12,1.16,.34,1.52,Z-.02,Z+.04,.01,2)),None,PC['white'],'x','wfr'));P.append((cat(BX(.19,.62,.41,1.45,Z+.03,Z+.045),BX(.66,1.09,.41,1.45,Z+.03,Z+.045)),None,PC['blue'],'x','win'));P.append((rbox(.06,1.22,.30,.35,Z,Z+.17,.01,2),None,PC['white'],'x','sill'))
    pot=lathe([(.001,0),(.055,0),(.075,.11),(.082,.11),(.082,.13),(.001,.128)],26,None,(.98,.35,Z+.10));P.append((pot,None,PC['oran'],'x','pot'));r=np.random.default_rng(5);lv=[]
    for i in range(30):
        a=r.uniform(0,6.28);l=r.uniform(.10,.24);e=np.array([.98+l*.55*math.cos(a),.48+l*.9,Z+.10+l*.35*math.sin(a)]);lv+=[cyl((.98,.47,Z+.1),tuple(e),.004,5),ball(tuple(e),(.034,.018,.028))]
    P.append((cat(*lv),None,PC['green'],'x','leaf'))
    ke=lathe([(.001,0),(.10,0),(.112,.02),(.105,.10),(.075,.17),(.03,.19),(.001,.195)],30,None,(-1.42,-.045,-1.16));P.append((cat(ke,ball((-1.42,.16,-1.16),(.02,.02,.02)),*[cyl((-1.42+.09*math.cos(a),.10+.14*math.sin(a),-1.16),(-1.42+.09*math.cos(a+.3),.10+.14*math.sin(a+.3),-1.16),.010,7) for a in np.arange(0,3.0,.3)],cyl((-1.33,.03,-1.16),(-1.24,.12,-1.16),.018,10)),None,PC['red'],'gloss','kettle'))
    for x,p,h in((-.98,'oran',.17),(-.82,'yel',.14),(.36,'teal',.16)):P.append((cat(cyl((x,-.045,-1.26),(x,-.045+h,-1.26),.056,24)),None,PC['glass'] if 0 else PC[p],'gloss','jar'));P.append((cyl((x,-.045+h,-1.26),(x,-.02+h,-1.26),.060,24),None,OAK,'x','lid'))
    P.append((cat(cyl((.72,-.045,-1.14),(.72,-.03,-1.14),.13,30)),None,PC['white'],'gloss','plate'));P.append((cat(ball((.68,.01,-1.14),(.045,.043,.045)),ball((.76,.01,-1.12),(.045,.043,.045)),ball((.72,.06,-1.14),(.045,.043,.045))),None,PC['oran'],'gloss','fruit'))
    return P
CKI=camera(-24,9,212,(-.02,.42,-.7))
KLS=[((1.7,2.1,1.6),2.5,.30),((-.35,1.25,-.55),.7,.2)]
def fin(d,cam,mood='day'):
    o=lit(d,cam,mood);o['im'][~d['m']]=(20,12,18);k=np.array(d['names']+[''])[d['pid']]=='win';
    if k.any():
        yy,xx=np.nonzero(k);v=np.clip((yy-yy.min())/max(1,np.ptp(yy)),0,1);pal=hx(dict(day='3f9bd8 6cbce8 9ed8f2 cdeef6 f6f6dc',room='2a1a4a 5a2e64 9a4668 d86a56 f8a85c',night='080c24 0e1636 182450 24346c 32468a')[mood]);n=gaussian_noise(k.shape)[yy,xx];b=np.tile(B8,(k.shape[0]//8+1,k.shape[1]//8+1))[:k.shape[0],:k.shape[1]][yy,xx];o['im'][yy,xx]=pal[np.clip(np.floor(np.clip(v*.9+.10*(n>1),0,.99)*5+b*.8),0,4).astype(int)]
    o['win']=k;o['pid']=d['pid'].astype(np.uint8);o['names']=d['names'];return o
def shotk(P,cam,w=380,h=520,mood='day',faces=(),aon=10,pls=KLS):
    d=render(P,cam,w=w,h=h,aon=aon,aol=.3,edge=.02,pls=pls);m=c=None
    for who,kw in faces:
        mpaint(d,**kw) if who=='skin' else paint(d,**dict(dict(o=1.,mouth=0.,brow=.1,bd=False,gaze=0.,gy=0.),**kw),who=who)
        if 'ovm' not in d:continue
        if m is None:m,c=d['ovm'].copy(),d['ovc'].copy()
        else:k=d['ovm'];m|=k;c[k]=d['ovc'][k]
    if m is not None:d['ovm'],d['ovc']=m,c
    return fin(d,cam,mood)
import room as _R
def mpaint(d,**kw):
    _R.paint(d,**dict(dict(o=1.,mouth=0.,brow=.1,bd=False,gaze=0.,gy=0.),**kw),who='skin');k=d['ovm']&(d['ovc']==np.array([20,10,12])).all(-1);d['ovc'][k]=(222,216,220);k=d['ovm']&(d['ovc']==np.array([172,88,80])).all(-1);d['ovc'][k]=(176,100,88)
    A=d['A'];x,y,z=A[...,0],A[...,1],A[...,2];nm=np.array(d['names']+['']);p=nm[d['pid']];r=np.random.default_rng(5);X_=np.abs(x);n=r.random(x.shape);s1=gaussian_filter(r.standard_normal(x.shape),(1.6,.55));s1/=s1.std();M_,C_=d['ovm'],d['ovc']
    yc=np.interp(X_,[0,.018,.028,.042,.055,.066,.074],[.7205,.7215,.741,.746,.757,.778,.806]);yb=np.interp(X_,[0,.03,.06,.08],[.668,.676,.700,.735]);b=np.clip((yc-y)/.0045+.45,0,1)*np.clip((y-yb)/.008,0,1);b=np.maximum(b,np.clip((.0290-X_)/.003+.3,0,1)*np.clip((.7572-y)/.002+.3,0,1)*np.clip((y-.7450)/.0015,0,1));b*=~((X_<.0215)&(y>.7265)&(y<.7450));k=(p=='skin')&(z>-.022)&(n<b*1.3);v=np.clip(.36+.62*d['v']+.07*s1,0,.99);M_[k]=True;C_[k]=WHR[(v*11).astype(int)][k]
    h=(p=='hair');v=np.clip(.30+.62*d['v']+.06*s1,0,.99);M_[h]=True;C_[h]=WHR[(v*11).astype(int)][h];sk=(p=='skin');e=sk&(cv2.dilate(h.astype(np.uint8),np.ones((3,3) if d['ppm']<500 else (9,7),np.uint8))>0)&(n<.5);M_[e]=True;C_[e]=(206,196,196)
def gaussian_noise(s):g=gaussian_filter(np.random.default_rng(4).standard_normal(s),(3,9),mode='wrap');return g/g.std()

def ik(P,side,pt,u,palm=None):
    """hand to a room point; fingers and palm in room directions"""
    P=dict(DD,**P);R0=rot(*P['rroot']);r=(np.array(pt,float)-np.array(P['root'],float))@R0;q=(tuple(r.round(4)),tuple((np.array(u,float)@R0).round(3)))
    if palm is not None:q+=(tuple((np.array(palm,float)@R0).round(3)),)
    return hands_(P,**{side:q})
