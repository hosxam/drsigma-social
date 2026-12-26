"""seedwind people: a woman of 62, lavender scarf, loose green dress with a buttoned waistband; her kitchen; the foods; old face"""
import sys;sys.path.insert(0,'/home/claude/px/vid/pearlstring')
from bk_ppl import *
import bk_ppl as BP,pset
HERE='/home/claude/px/vid/seedwind/';MY=HERE+'a/';pset.A_=MY
def dump(n,o):pickle.dump(o,open(MY+n+'.pkl','wb'));print(n,round(time.time()-t0,1),flush=True)
LAV=hx('1a1238 2c2054 443474 5e4c92 7a68ac 9684c2 b0a0d4 c8bce4 dcd4f0 eeeaf8 fbfaff');GRN_=hx('04180e 08281a 0e3c26 165236 206a46 2e8258 469a6e 68b28a 92caa8 bee0c8 e8f6ea')
CRE=hx('5a4428 7e6238 a4844e c4a468 dcc084 ecd49c f6e2b4 fcedca fff6e0 fffcf2 ffffff');BLU=PC['blue'];SK6=(SKA*.62+SKB*.38).astype(np.uint8)
CRU=hx('2e1206 562408 80400f a86020 c88036 e0a052 f0c078 f8d89c fdeac0 fff6de ffffff');CRM_=hx('6a4c28 9a7644 c8a468 e4c68c f2dcaa faeac4 fff4da fffaea ffffff ffffff ffffff');BEA=hx('26060a 420c10 641a18 842a22 a2402e bc5a40 d27a58 e4a07c f2c6a8 fce4d2 ffffff')
WHO['M']=dict(sk=SK6,hj=LAV,dr=GRN_,sc=.93,sx=.82)
def bulge(v,A,y0=.165):
    v=np.array(v,float);x,y,z=v.T;v[:,2]+=A*np.exp(-((y-y0)/.125)**2)*np.exp(-(x/.15)**4)*ss_(z,-.02,.07);return v
def aged(im,d,who='fskin'):
    """soft folds: beside the mouth, under the eyes, at the outer corners; greyer brows are left to the painter"""
    return im
def kitchen(fx=0.):
    w=[BX(-4,-.52+fx,-.02,2.6,Z-.06,Z),BX(.30+fx,4,-.02,2.6,Z-.06,Z),BX(-.52+fx,.30+fx,-.02,.50,Z-.06,Z),BX(-.52+fx,.30+fx,1.22,2.6,Z-.06,Z)];fr=[BX(-.56+fx,.34+fx,.46,.50,Z-.05,Z+.10),BX(-.56+fx,.34+fx,1.22,1.27,Z-.03,Z+.04),BX(-.56+fx,-.52+fx,.46,1.27,Z-.03,Z+.04),BX(.30+fx,.34+fx,.46,1.27,Z-.03,Z+.04),BX(-.122+fx,-.098+fx,.5,1.22,Z-.04,Z-.01),BX(-.52+fx,.30+fx,.85,.872,Z-.04,Z-.01)]
    cur=[]
    for s,x0 in((1,-.60+fx),(-1,.38+fx)):
        xs=np.linspace(0,.17,40);y=np.linspace(.40,1.32,8);V=np.array([[x0+s*x*(1-.25*math.sin((b-.4)/.92*3.1)),b,Z+.09+.018*math.sin(x*110)] for b in y for x in xs]);F_=[]
        for i in range(7):
            for j in range(39):a=i*40+j;F_+=[[a,a+1,a+40],[a+1,a+41,a+40]]
        m=trimesh.Trimesh(V,np.array(F_),process=False);cur+=[m,trimesh.Trimesh(V-[0,0,.004],np.array(F_)[:,::-1],process=False)]
    P=[(cat(*w),None,CRE,'wall','wall'),(BX(-4,4,F,-.02,Z-.05,Z+.012),None,BLU[2:],'brick','dado'),(BX(-4,4,-.03,.02,Z,Z+.05),None,PK['white'],'x','rail'),(cat(*fr),None,PK['white'],'x','win'),(cat(*cur),None,PC['red'][1:],'cloth','cur')]
    sx=.52+fx;P.append((cat(rbox(sx,sx+.62,.62,.65,Z,Z+.16,.008,2)),None,PK['oak'],'wood3','sh'))
    for i,(p,h) in enumerate(((PC['red'],.17),(PC['yel'],.13),(PC['teal'],.19),(PC['oran'],.12))):P.append((lathe([(.001,0),(.050,0),(.054,.01),(.054,h),(.044,h+.012),(.044,h+.030),(.001,h+.034)],26,None,(sx+.09+i*.135,.65,Z+.09)),None,p,'gloss','jar%d'%i))
    P+=[(cat(rbox(-1.25,1.25,-.235,-.185,.0,.66,.014,2)),None,PK['oak'][2:],'wood3','table'),(cat(rbox(-1.2,1.2,F+.02,-.235,.06,.60,.01,2)),None,PK['oak'],'wood3','tleg')]
    return P
def slice_(c,rot_,s=1.):
    """one slice of a tin loaf, standing"""
    th=np.linspace(0,2*np.pi,56,endpoint=False);x=.055*np.sign(np.sin(th))*np.abs(np.sin(th))**.55;y=.050*np.sign(np.cos(th))*np.abs(np.cos(th))**.6;x=x*(1+.16*np.exp(-((y-.030)/.016)**2));y=y+.010*(y>0)*np.cos(x*22);R=rot(*rot_);f=lambda k,z0,z1:trimesh.Trimesh(np.asarray(loft([np.stack([x*q*k,y*q*k,np.full(56,z)],1) for z,q in((z0,.002),(z0,1),(z1,1),(z1,.002))]).vertices)*s@R.T+np.array(c),loft([np.stack([x,y,0*x],1)]*4).faces,process=False);return f(1.,-.008,.008),f(.90,-.0092,.0092)
def foods():
    Y=-.185;o={}
    pl=lathe([(.001,.004),(.080,.004),(.118,.020),(.121,.017),(.085,0),(.001,0)],56,None,(0,Y,0));a,b=[],[]
    for i in range(4):p,q=slice_((-.045+.034*i,Y+.058,.002*i),(0,64,-3+2*i),1.02);a.append(p);b.append(q)
    p,q=slice_((.040,Y+.020,.055),(-80,0,24),.98);a.append(p);b.append(q)
    o['bread']=[(pl,None,PK['white'][3:],'gloss','p'),(cat(*a),None,CRU[1:],'x','c'),(cat(*b),None,CRM_[1:],'wall','i')]
    g=lathe([(.001,0),(.036,0),(.044,.118),(.041,.118),(.034,.012),(.001,.012)],44,None,(0,Y,0));m=lathe([(.001,.006),(.0365,.004),(.0425,.094),(.001,.094)],44,None,(0,Y,0));o['milk']=[(lathe([(.044,.094),(.0455,.120),(.0415,.120),(.041,.095)],44,None,(0,Y,0)),None,PK['sky'][5:],'gloss','g'),(m,None,PK['white'][4:],'gloss','m')]
    r=np.random.default_rng(3);bw=lathe([(.001,0),(.042,0),(.046,.008),(.086,.056),(.090,.057),(.088,.052),(.050,.012),(.001,.010)],52,None,(0,Y,0));B=[]
    for i in range(120):
        q=.074*math.sqrt(r.random());t_=r.uniform(0,6.28);e=trimesh.creation.icosphere(2);v=np.asarray(e.vertices)*[.0135,.0078,.0080];v[:,1]+=.35*v[:,0]**2/.0135*.6;v=v@rot(r.uniform(-30,30),r.uniform(0,360),r.uniform(-25,25)).T;B.append(trimesh.Trimesh(v+np.array([q*math.cos(t_),Y+.050+.016*(1-(q/.074)**2)+r.uniform(-.004,.003),q*math.sin(t_)]),e.faces,process=False))
    o['beans']=[(bw,None,PK['sky'],'gloss','b'),(lathe([(.001,.046),(.078,.046)],30,None,(0,Y,0)),None,BEA[:4],'x','s'),(cat(*B),None,BEA[1:],'gloss','n')];return o
def crop_(im,m,p=2):ys,xs=np.nonzero(m);a,b,c,e=max(0,ys.min()-p),ys.max()+1+p,max(0,xs.min()-p),xs.max()+1+p;return dict(im=im[a:b,c:e],m=m[a:b,c:e],o=(c,a))
CK=camera(0,13,400,(.0,.21,0));CB_=camera(0,20,760,(0,-.14,.36))
def sky(y0,y1):return sea(y0,y1,1.,1000)
if __name__=='__main__':
    A=sys.argv[1:];q='q' in A;n=3 if q else 11;pr=lambda C,*p:tuple(float(v) for v in proj(C,np.array([p],float),WP,HP)[0,:2])
    b=base('M',root=(.0,-.36,-.24),rroot=(0,0,0),waist=(6,0,0),neck=(5,0,0),shL=(-22,0,-6),shR=(-22,0,6),elL=(-46,0,0),elR=(-46,0,0),**SITW)
    if 'kit' in A:
        r1=pw(b,(-.17,-.150,.20),'R',(.55,0,.8));rs=pw(r1,(.17,-.150,.20),'L',(-.35,0,.9));p1=pw(r1,(.12,-.140,.22),'L',(-.6,.05,.8));p2=pw(r1,(.16,-.135,.36),'L',(-.25,.05,.95));bg=kitchen();sk=sky(pr(CK,0,1.22,Z)[1],pr(CK,0,.3,Z)[1]);o={}
        K=dict(idle=(rs,dict(brow=.4)),blink=(rs,dict(o=.05,brow=.4)),down=(dict(rs,neck=(17,3,0)),dict(o=.6,brow=.6)),sL=(dict(rs,neck=(6,24,0)),dict(brow=.5)),sR=(dict(rs,neck=(6,-24,0)),dict(brow=.5)),p0=(dict(p1,neck=(12,8,0)),dict(o=.8,brow=.6)),p1=(dict(p2,neck=(9,12,0),waist=(9,0,0)),dict(o=.8,brow=.7)))
        if q:K={k:K[k] for k in('idle','p1')}
        o['bg']=comp(bg,CK,(),sk,n)['im']
        for k,(p,f) in K.items():
            L,_=woman('M',p,sit=True,extra=False);r=comp(bg+L,CK,(('fskin',f),),sk,n);nm=np.array(r['d']['names']+[''])[r['d']['pid']];o[k]=dict(im=r['im'],hand=nm=='h_skinc');print(k,time.time()-t0,flush=True)
        cv2.imwrite(HERE+'t/kit.png',np.concatenate([v['im'] if isinstance(v,dict) else v for v in o.values()],1)[...,::-1]);dump('kitq' if q else 'kit',o)
    if 'food' in A:
        o={}
        for k,P in foods().items():
            for tag,C_ in(('s',CK),('b',CB_)):
                off=np.array([0,0,.38]);d=render([(trimesh.Trimesh(np.asarray(m.vertices)+off,m.faces,process=False),)+tuple(x) for m,*x in P],C_,w=WP,h=HP,aon=16,aol=.10,edge=.008,pls=PL);d.setdefault('PL',None);o[k+tag]=crop_(mlit(d),d['m']);o[k+tag]['c']=pr(C_,0,-.185,.38)
        ims=[]
        for v in o.values():z=np.full((HP//2,WP,3),90,np.uint8);h,w=v['m'].shape;h=min(h,HP//2);z[:h,:w][v['m'][:h]]=v['im'][:h][v['m'][:h]];ims.append(z)
        cv2.imwrite(HERE+'t/food.png',np.concatenate(ims,1)[...,::-1]);dump('food',o)
    if 'stand' in A:
        o=[];CS=camera(-52,5,330,(.0,.20,0))
        for i,A_b in enumerate((0.,.035,.07,.10) if not q else (.09,)):
            for bl in((0,1) if i==3 else (0,)):
                P=base('M',root=(0,0,0),rroot=(0,0,0),waist=(-3,0,0),neck=(14,-10,0),shL=(4,0,-9),shR=(16,0,8),elL=(-20,0,0),elR=(-2,0,0));s=.93;P=hands_(P,L=((.035,.215,.135+A_b*.70),(-.93,-.25,.05),(0,-.5,-1)))
                L,_=woman('M',P,extra=False);M_=[]
                for m,v,p,st,nm in L:
                    if nm in('top','robe'):
                        w=bulge(np.asarray(m.vertices)/s,A_b)*s;m=trimesh.Trimesh(w,m.faces,process=False);k=np.all(np.abs(w[m.faces][...,1]-.150)<.024,1);bd=trimesh.Trimesh(w+m.vertex_normals*.007,m.faces[k],process=False);M_.append((bd,None,PC['navy'],'cloth','band'))
                    M_.append((m,v,p,st,nm))
                r=comp(M_,CS,(('fskin',dict(o=.05 if bl else .8,brow=.7)),),np.zeros((HP,WP,3),np.uint8),n);o.append(crop_(r['im'],r['d']['m']));print('stand',time.time()-t0,flush=True)
        z=[]
        for v in o:u=np.full((HP,WP,3),(200,190,170),np.uint8);h,w=v['m'].shape;u[:h,:w][v['m']]=v['im'][v['m']];z.append(u)
        cv2.imwrite(HERE+'t/stand.png',np.concatenate(z,1)[...,::-1]);dump('standq' if q else 'stand',o)
