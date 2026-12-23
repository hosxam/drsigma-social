from geo import *
import place as PL
from place import Q
import rend as RD
from rend import Scene,light as L3,edges
import rend
from scipy.ndimage import gaussian_filter as gf
W,H=300,520
B_=np.tile(B8,(66,38))[:H,:W]
def dump(n,o):pickle.dump(o,open(A_+n+'.pkl','wb'));print(n,flush=True)
def q_(v,p,b=None):b=np.tile(B8,(v.shape[0]//8+1,v.shape[1]//8+1))[:v.shape[0],:v.shape[1]] if b is None else b;return p[np.clip(np.floor(np.clip(v,0,.999)*len(p)+b*.85),0,len(p)-1).astype(int)]
TT=hx('4a3a44 7a6a70 a89a98 cec2b6 ebe2d2 faf4e8 ffffff');GUM=hx('3a0a18 6a1a2c 9a3444 c45660 e47e80 f6aca4 ffd6cc');CHK=hx('30040e 540a18 7c1422 a2222e c4383e dc564e e87060 f08a74 fcb8a0');TNG=hx('3a0a1c 6a1c34 983850 c25a6c de8088 f0a8a6 fcd0c8')
# ------------------------------------------------ inside of the cheek, seen from the middle of the mouth
def tooth(cx,cy,a,b,c,z,up,kind):
    m=trimesh.creation.icosphere(5);v=m.vertices.copy();s=np.sign(v)*np.abs(v)**.62;s/= (np.abs(s)**4).sum(1,keepdims=True)**.25;x,y,zz=s.T;bite=y if up else -y
    n=1.-.20*np.clip(-bite,0,1)**1.5*(1 if kind=='m' else 1.3);X=x*n*a;Z=zz*n*c;k=np.clip(bite,0,1)**2
    if kind=='m':cu=(.17*np.cos(x*math.pi*1.9)*np.cos(zz*math.pi*.9)-.10*np.exp(-(zz/.35)**2))*k
    else:cu=(.42*(1-np.abs(x)**1.3)-.25)*k;X=X*(1-.45*k)
    Y=(y+(cu if up else -cu))*b;return np.stack([cx+X,cy+Y,z+Z],1),m.faces,np.stack([x,bite,zz,np.zeros(len(x))],1)
def cheek():
    S=Scene();u=np.linspace(-30,330,150);w=np.linspace(40,500,180);U,V=np.meshgrid(u,w,indexing='ij');r=vn(np.stack([U/60,V/44,0*U],-1),1.,3);r2=vn(np.stack([U/22,V/17,0*U],-1),1.,5)
    Z=-70+62*((V-268)/190)**2-16*np.exp(-((U-60)/200)**2)+9*r+3.*r2+6*np.exp(-((V-326-.10*U+8*np.sin(U/37))/12)**2)+30*np.exp(-((V-60)/40)**2)+30*np.exp(-((V-490)/40)**2)
    Z+=11*np.exp(-(((U-232)/9)**2+((V-196)/6)**2))      # duct opening papilla opposite the upper back tooth
    S.grid(np.stack([U,V,Z],-1),np.stack([U,V,0*U,0*U],-1),1)
    # gums
    x=np.linspace(-40,340,80)
    for y0,s in((52,1),(496,-1)):
        th=np.linspace(0,2*np.pi,30);P=np.stack([np.stack([x,np.full(80,0.)+y0+s*(6*np.cos(x/86*2*np.pi*.5)**2)+math.sin(a)*58,-4+math.cos(a)*40+2*np.sin(x/7+a*3)],1) for a in th],1);S.grid(P,np.stack([np.repeat(x[:,None],30,1),np.repeat(th[None],80,0),0*P[...,0],0*P[...,0]],-1),2)
    for cx,a,b,k in((6,29,40,'c'),(82,44,38,'m'),(184,54,40,'m'),(296,54,40,'m')):S.add(*tooth(cx,116,a,b,30,2,True,k),3)
    for cx,a,b,k in((26,26,38,'c'),(100,46,36,'m'),(208,57,37,'m'),(322,56,37,'m')):S.add(*tooth(cx,440,a,b,30,2,False,k),3)
    th=np.linspace(0,2*np.pi,60);xs=np.linspace(-60,360,120);P=np.stack([np.stack([xs,536+math.sin(a)*(58+5*np.sin(xs/50))+.0004*(xs-150)**2,70+math.cos(a)*50+0*xs],1) for a in th],1);S.grid(P,np.stack([P[...,0],P[...,1],P[...,2],0*P[...,0]],-1),4)
    q=S.cast(c=(150,260,0),aon=40,aol=60);pt=q['part'];A=q['A'];im=np.zeros((H,W,3));n1=vn(A[...,:3]*[1/7.,1/5.,0],1.,4);n2=vn(A[...,:3]*[1/2.6,1/2.6,0],1.,9);ht=np.zeros((H,W));ht+=np.where(pt==1,1.0*n1+.25*n2,0)+np.where(pt==4,1.3*vn(A[...,:3]/3.2,1.,6),0)+np.where(pt==2,.8*vn(np.stack([A[...,0]/5,A[...,1]*7,0*n1],-1),1.,2),0)
    v=L3(q['N'],q['ao'],ht,.45,.20,.60)
    for i,p,o in((1,CHK,.02),(2,GUM,.04),(3,TT,.12),(4,TNG,.06)):k=pt==i;im[k]=q_(v+o,p)[k]
    # fine vessels under the lining
    r=np.random.default_rng(6);ve=np.zeros((H,W),np.uint8)
    for i in range(26):
        x,y=r.uniform(-10,300),r.uniform(170,390);a=r.uniform(-.5,.5)+(0 if r.random()<.7 else 1.4);p=[(x,y)]
        for j in range(int(r.integers(10,30))):a+=r.normal(0,.28);x+=4*math.cos(a);y+=4*math.sin(a);p.append((x,y))
        cv2.polylines(ve,[np.int32(p)],False,255 if i%3 else 200,1)
    k=(ve>0)&(pt==1);im[k]=im[k]*np.array([.74,.50,.58])
    e=edges(q['P'],q['m'],7);im[e]=(34,4,16);g=np.random.default_rng(12);G=[]
    while len(G)<74:
        x,y=g.normal(168,52),g.normal(222,30)
        if 60<x<262 and 172<y<296 and pt[int(y),int(x)]==1 and all(np.hypot(x-a,y-b)>5.5 for a,b,_ in G) and np.hypot(x-232,y-196)>13:G.append((x,y,g.choice([1.5,2.,2.5,3.2],p=[.25,.35,.28,.12])))
    d=dict(im=im.clip(0,255).astype(np.uint8),pt=pt.astype(np.uint8),G=G);dump('cheek',d);return d
# ------------------------------------------------ macro : wet red lining, sprites of grains
def macro():
    u=np.linspace(-20,320,220);w=np.linspace(-20,540,320);U,V=np.meshgrid(u,w,indexing='ij');S=Scene();Z=16*vn(np.stack([U/80,V/80,0*U],-1),1.,3)+5*vn(np.stack([U/28,V/28,0*U],-1),1.,5);S.grid(np.stack([U,V,Z],-1),np.stack([U,V,0*U,0*U],-1),1);q=S.cast(c=(150,260,0),aon=16,aol=40);A=q['A']
    # plate-like surface cells : voronoi
    r=np.random.default_rng(3);pts=np.array([(x+r.uniform(-6,6),y+r.uniform(-6,6)) for x in range(-10,320,15) for y in range(-10,540,15)]);from scipy.spatial import cKDTree;Y,X=np.mgrid[0:H,0:W];dd,ii=cKDTree(pts).query(np.stack([X,Y],-1),k=2);f=dd[...,1]-dd[...,0];ht=1.1*np.clip(f/6,0,1)+.7*vn(np.stack([X/9,Y/9,0*X],-1),1.,4)
    v=L3(q['N'],q['ao'],ht,.75,.18,.58)+.03*((ii[...,0]*37%11)/11-.5);im=q_(v,CHK);im[f<.7]=im[f<.7]*.80
    ve=np.zeros((H,W),np.uint8)
    for i in range(9):
        x,y=r.uniform(-10,60),r.uniform(0,520);a=r.uniform(-.6,.6);p=[(x,y)]
        for j in range(46):a+=r.normal(0,.2);x+=7*math.cos(a);y+=7*math.sin(a);p.append((x,y))
        cv2.polylines(ve,[np.int32(p)],False,255,5)
    k=(ve>0);im[k]=im[k]*np.array([.80,.52,.56])
    GR=[];SP=hx('5a4a5c 8a7c8c b4a8b0 d6ccca ece4da faf4ea ffffff')
    for i in range(10):
        m=trimesh.creation.icosphere(4);v=m.vertices;n=.30*vn(v,1.5,40+i)+.13*vn(v,3.4,60+i);R=[9,11,13,15,17,19,12,14,10,16][i];p=v*(1+n)[:,None]*R*np.array([1.1,.95,.8]);S=Scene();S.add(p*[1,-1,1],m.faces[:,::-1],np.c_[p,p[:,0]],1);c=S.cast(c=(0,0,0),w=52,h=52,aon=20,aol=12);g=vn(c['A'][...,:3]/2.1,1.,5);val=L3(c['N'],c['ao'],.7*g,.5,.26,.56)+.16;o=q_(val,SP);e=edges(c['P'],c['m'],5);o[e]=(70,34,52);GR.append((o.astype(np.uint8),c['m'],R))
    r=np.random.default_rng(8);G=[];t=0
    while len(G)<34 and t<9000:
        t+=1;x,y=r.uniform(20,280),r.uniform(40,470);i=int(r.integers(10))
        if all(np.hypot(x-a,y-b)>(GR[i][2]+GR[j][2])*1.55 for a,b,j in G):G.append((x,y,i))
    im=im.astype(float)
    for x,y,i in G:k=np.exp(-(np.hypot(X-x,Y-y)/(GR[i][2]*1.7))**4)[...,None]*.55*(B_[...,None]+.5<.8);im=im*(1-k)+np.array([176,14,30])*k
    dump('macro',dict(im=im.clip(0,255).astype(np.uint8),GR=GR,G=G))
# ------------------------------------------------ gloved hand with a penlight
def torchhand():
    s=open('/home/claude/px/vid/rvspray/hnd.py').read().split("if __name__=='__main__':")[0].replace('/vid/rvspray/','/vid/whitesand/');g={'__name__':'h'};d0=os.getcwd();exec(s,g);O=g['O']
    C1={2:(64,70,34),3:(66,72,40),4:(70,74,40),5:(74,76,40),1:(24,30,34)};S1={2:5,3:1,4:-3,5:-7,1:-30};o=g['spray'](C1,S1,mir=-1,press=0,top=.25,LN=.95);o=list(o);LA=g['lathe'];T=o[7];yc=T[1]
    body=LA([(0,-1.05),(.060,-1.05),(.066,-1.0),(.066,.62),(.075,.64),(.075,.70),(0,.70)]);ring=LA([(.070,.30),(.079,.31),(.079,.36),(.070,.37)]);head=LA([(.078,.68),(.098,.74),(.100,.90),(.090,.91),(0,.90)]);lens=LA([(0,.905),(.080,.905),(.060,.935),(0,.945)])
    for q in(body,ring,head,lens):q.fix_normals()
    for k,m in zip(('g','pb','pr','ph','pl'),(o[0],body,ring,head,lens)):O._C[k]=[(k,m)]
    os.chdir('/home/claude/px/mesh');d=O.sprite([('g','.',g['GL'],'skin'),('pb','.',Q['navy'],'cartilage'),('pr','.',Q['shirt'],'cartilage'),('ph','.',Q['steel'],'cartilage'),('pl','.',hx('ffe9a0 fff2c0 fffbe8 ffffff'),'x')],w=300,h=300,ext=2.9,cen=(.55,-.05,0),yaw=40,pitch=8,aon=20,aol=.3,edge=.004);p=d['pix'](np.array([0,.93,0]));dump('torch',dict(im=d['im'],m=d['m'],tip=(float(p[0]),float(p[1]))))
def staff():
    s=open('/home/claude/px/vid/emptychair/bake2.py').read();a=s.index('def staff():');b=s.index('def airway(');s=s[a:b].replace("tq=hx('08101c 0e1c2e 162c44 203e5a 2c5270 3c6886 50809c 6c9ab0 90b4c4 b8d0da e0ecf0')","tq=Q['wine']").replace("Q['scrub']","Q['coat']").replace("[70,96,128]","[120,70,96]").replace("'/tmp/ec/s.png'","A_+'staff.png'")
    sys.path.insert(0,'/home/claude/px/vid/anaphylaxis');import facep;os.chdir('/home/claude/px/mesh');g=dict(globals());g['facep']=facep;g['dump']=dump;exec(s,g);g['staff']()
def virus():
    V=pickle.load(open('/home/claude/px/vid/emptychair/a/virus.pkl','rb'));LM=hx('0a1a08 16340c 2a5810 48821a 72ac2a a2d044 ccec74 eefcb0 ffffff');o={}
    f=lambda a:q_(np.clip((a.astype(float)@np.array([.3,.59,.11]))/255.*1.12+.06,0,.99),LM).astype(np.uint8)
    for k in('big','mid','sm'):o[k]=[(f(q[0]),q[1]) for q in V[k]]
    dump('virus',o)
def phone():
    cam=camera(-24,34,470,(0,.0,0));cr,iv,dk=Q['coral'],Q['ivory'],Q['navy'];b=rbox(-.20,.20,-.05,.03,-.17,.17,.03,5);v=b.vertices.copy();v[:,1]+=np.where(v[:,1]>-.01,(.17-v[:,2])*.28,0);b=trimesh.Trimesh(v,b.faces,process=False);top=lambda z:.03+(.17-z)*.28
    K=[]
    for i in range(3):
        for j in range(4):x,z=.035+i*.050,-.045+j*.048;K.append(rbox(x-.018,x+.018,top(z)-.005,top(z)+.014,z-.016,z+.016,.007,3))
    scr=rbox(.012,.160,top(-.11)-.01,top(-.11)+.008,-.145,-.08,.008,3);cr1=[rbox(-.17,-.06,top(z)-.01,top(z)+.022,z-.03,z+.03,.012,3) for z in(-.12,.11)];P=[(b,None,cr,'gloss','base'),(cat(*K),None,iv,'gloss','keys'),(scr,None,Q['aqua'],'gloss','scr'),(cat(*cr1),None,cr,'gloss','cradle')]
    d=render(P,cam,aon=24,aol=.1,edge=.006);im=d['im'];o=dict(base=(im,d['m']),scr=d['pid']==2)
    z=np.linspace(-.19,.19,40);h=loft([np.stack([-.115+.030*np.cos(a),.17+.02*np.sin(a)+.030*np.ones(24)*(1-(zz/.19)**2)*1.3+0*a,np.full(24,zz)],1) for zz in z for a in[np.linspace(0,2*np.pi,24,endpoint=False)]]);e=[ball((-.115,.155,s*.155),(.050,.040,.052)) for s in(-1,1)];d=render([(cat(h,*e),None,cr,'gloss','hs')],cam,aon=24,aol=.1,edge=.006);o['hs']=(d['im'],d['m']);dump('phone',o)
B=dict(cheek=cheek,macro=macro,torch=torchhand,staff=staff,virus=virus,phone=phone)
if __name__=='__main__':
    for k in(sys.argv[1:] or B):B[k]()
    L=lambda n:pickle.load(open(A_+n+'.pkl','rb'));c,m,t,s,v,p=[L(n) for n in('cheek','macro','torch','staff','virus','phone')]
    a=c['im'].copy()
    for x,y,r in c['G']:cv2.circle(a,(int(x),int(y)),int(r),(255,255,255),-1)
    b=m['im'].copy()
    for x,y,i in m['G']:
        g=m['GR'][i];x0,y0=int(x)-26,int(y)-26
        if x0>=0 and x0+52<=300:b[y0:y0+52,x0:x0+52][g[1]]=g[0][g[1]]
    t_=np.full((520,300,3),90,np.uint8);t_[:300][t['m']]=t['im'][t['m']];h,w=v['big'][0][1].shape;t_[310:310+h,20:20+w][v['big'][0][1]]=v['big'][0][0][v['big'][0][1]]
    s_=np.full((520,300,3),90,np.uint8);s_[s['on'][1]]=s['on'][0][s['on'][1]];p_=np.full((520,300,3),90,np.uint8);p_[p['base'][1]]=p['base'][0][p['base'][1]];p_[p['hs'][1]]=p['hs'][0][p['hs'][1]]
    os.chdir('/');cv2.imwrite(A_+'../st3.png',cv2.resize(np.concatenate([a,b,t_,s_,p_],1)[...,::-1],None,fx=1.3,fy=1.3,interpolation=0))
