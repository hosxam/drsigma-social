from geo import *
sys.path.insert(0,'/home/claude/px/vid/anaphylaxis')
import facep
from scipy.ndimage import gaussian_filter as gf,distance_transform_edt as edt,binary_fill_holes
sys.path.insert(0,'/home/claude/px');os.chdir('/home/claude/px')
def noise(h,w,s,seed=0,ax=1.):
    g=gf(np.random.default_rng(seed).standard_normal((h,w)),(s,s*ax),mode='wrap');return g/g.std()
def bgd(pal,seed=1,glow=None,H=520,W=300):
    Y,X=np.mgrid[0:H,0:W].astype(float);v=.30+.10*noise(H,W,26,seed)+.10*(1-Y/H)
    if glow:v+=.45*np.exp(-(((X-glow[0])**2+(Y-glow[1])**2)/(2*glow[2]**2)))
    p=hx(pal);b=np.tile(B8,(66,38))[:H,:W];return p[np.clip(np.floor(np.clip(v,0,.99)*len(p)+b*.9),0,len(p)-1).astype(int)].astype(np.uint8)
_d=os.getcwd();os.chdir('/home/claude/px');from art import cells;os.chdir('/home/claude/px/mesh')
def dump(n,o):pickle.dump(o,open(A_+n+'.pkl','wb'));print(n,flush=True)
def staff():
    """nurse in hijab, N95 on and off"""
    f=[x for _,x in load('hra/skinf.glb')][0];h=[x for _,x in load('hra/hijab.glb')][0];hv=hijab(np.asarray(h.vertices,float),'hijab');k=f.triangles_center;fs=trimesh.Trimesh(f.vertices,f.faces[(np.hypot((k[:,0]+.004)/.068,(k[:,1]-.752)/.093)<1.15)&(k[:,2]>-.05)],process=False);fs.remove_unreferenced_vertices();v=np.asarray(fs.vertices)
    th=np.linspace(0,2*np.pi,72,endpoint=False);RG_=[];cx,cy=-.0065,.714
    for r in np.linspace(1.,.0005,24):
        x=cx+.0475*r*np.sin(th)*np.where(np.cos(th)>0,1-.30*np.abs(np.cos(th))**1.5*(np.cos(th)>0),1);y=cy+np.where(np.cos(th)>0,.040,.050)*r*np.cos(th);R_=[]
        for a,b in zip(x,y):
            d=np.hypot(v[:,0]-a,v[:,1]-b);z=v[d<.006,2];R_.append(z.max() if len(z) else v[d.argmin(),2])
        z=gf(np.array(R_),1.5,mode='wrap');b=.030*np.sqrt(max(0,1-r**2.6))+.003;zc=.098;z=z*(r**1.5)+zc*(1-r**1.5)*.93+b;RG_.append(np.stack([x,y,z],1))
    m=loft(RG_);mv=np.asarray(m.vertices)
    cam=dict(R=nview(6,0),c=np.array([-.004,.728,0.]),ppm=1330.);tq=hx('08101c 0e1c2e 162c44 203e5a 2c5270 3c6886 50809c 6c9ab0 90b4c4 b8d0da e0ecf0')
    top=RAW['h_scrub'];tv=np.asarray(top.vertices).copy();tv[:,1]+=.02;o={}
    for nm in('off','on'):
        P=[(fs,v,SKM,'skin','fskin'),(trimesh.Trimesh(hv,h.faces,process=False),hv,tq,'x','hijab'),(trimesh.Trimesh(tv,top.faces,process=False),tv,Q['scrub'],'cloth','top')]
        if nm=='on':P.append((m,mv,Q['white'],'x','n95'))
        for op in((1.,.12) if nm=='on' else (1.,)):
            d=render(P,cam,aol=.03,aon=24,edge=.004);im=d['im'];A=d['A'];sk=d['pid']==0;us=sk&(A[...,1]>.812-3.0*(A[...,0]+.004)**2);im=im.astype(float);im[us]=(im[us]@np.array([.3,.59,.11]))[:,None]/255*np.array([70,96,128]);ue=us&~np.roll(us,-1,0);im[ue]=(20,16,34);sk=sk&~us;im=facep.paint(im,A,sk,op,0.,(0,0));
            if nm=='on':
                k=d['pid']==3;n=vn(A,900,4);im=im.astype(float);im[k]=(im[k]*(1+.05*n[k][:,None]));x,y=A[...,0]-cx,A[...,1];w=k&(np.abs(y-(cy+.030-.25*np.abs(x)))<.0016)&(np.abs(x)<.018);im[w]=(150,160,176);w=k&(np.abs(y-(cy+.001))<.0008);im[w]*=.72;r=np.hypot(x/.0475,(y-cy)/np.where(y>cy,.040,.050));w=k&(r>.90);im[w]*=.80
                fcl=np.isin(d['pid'],(0,1))
                for ya,sl in((cy+.013,.50),(cy-.020,-.10)):
                    w=fcl&(np.abs(y-(ya+sl*(np.abs(x)-.045)))<.0022)&(np.abs(x)>.040);im[w]=(236,206,110);w=fcl&(np.abs(y-(ya+sl*(np.abs(x)-.045))+.0027)<.0006)&(np.abs(x)>.040);im[w]=(70,50,40)
                rim=k&~cv2.erode(k.astype(np.uint8),np.ones((3,3))).astype(bool);im=im.clip(0,255).astype(np.uint8);im[rim]=(40,44,60)
                if op==1.:o['mk']=k
            o[nm+('' if op==1. else 'b')]=(im,d['m'])
    dump('staff',o);show([o['off'],o['on'],o['onb']],'/tmp/ec/s.png',1.5)
def airway(PPM=1000.,CZ=.012,CY=.722):
    """mid-line cut through head and neck, facing right. z -> right, y -> up"""
    w,h=300,520;d=sprite([('skinm','.','skin','skin')],w=w,h=h,ext=h/PPM,cen=(0,CY,CZ),yaw=90,pitch=0,aon=4);m=binary_fill_holes(d['m']);X,Y=np.meshgrid(np.arange(w)+.5,np.arange(h)+.5);U=(X-w/2)/PPM+CZ;Vv=CY-(Y-h/2)/PPM
    zs=lambda z:z if z<.03 else .03+(z-.03)*1.27
    px=lambda z,y:((zs(z)-CZ)*PPM+w/2,h/2-(y-CY)*PPM);im=bgd('0a0c1e 12142c 1c1e40 2a2a56',4,(230,120,90));D=edt(m);n1=noise(h,w,9,3);n2=noise(h,w,2.2,5);n3=noise(h,w,1,6);b=np.tile(B8,(66,38))[:h,:w]
    def rm(k,p,v):q=hx(p);im[k]=q[np.clip(np.floor(np.clip(v,0,.999)*len(q)+b*.8),0,len(q)-1).astype(int)][k]
    def smooth(pts,cl_=True,n=10):
        p=np.array([px(*q) for q in pts]);
        for _ in range(3):
            q=np.roll(p,-1,0);a=np.stack([p*.75+q*.25,p*.25+q*.75],1).reshape(-1,2);p=a if cl_ else np.concatenate([p[:1],a[1:-3],p[-1:]])
        return p
    def poly(pts):k=np.zeros((h,w),np.uint8);cv2.fillPoly(k,[np.round(smooth(pts)).astype(np.int32)],1);return k>0
    def edge_(k,c=(38,8,20),t=1):e=(cv2.dilate(k.astype(np.uint8),np.ones((3,3)),iterations=t)>0)&~k;im[e&m]=c
    def solid(pts,p,v0=.5,st=0.,ang=0.,out=(38,8,20)):
        k=poly(pts);dd=edt(k);g=np.gradient(gf(dd,1.5));bev=np.clip(.5-.5*(g[0]*-.7+g[1]*-.6)*-1,0,1);v=v0+.20*(bev-.5)*np.exp(-dd/7)+.05*n1+.05*n3+.10*np.clip(1-dd/3,0,1)
        if st:v=v+st*np.sin((U*np.cos(ang)+Vv*np.sin(ang))*1500+n1*2)
        rm(k,p,v);edge_(k,out);return k
    FL_='4a1420 742434 9a3c44 b85a56 d07e70 e4a48e f4c8ae';BO='5a4630 8a7250 b49c74 d6c298 eee0be fff6e0';MU='3a0c1a 621828 8a2836 aa4044 c8605a e08a7a f2b6a0'
    rm(m,FL_,.52+.05*n1+.08*n3+.12*(D<7)-.06*(n2>1.1));k=m&(D<4);rm(k,'7a3a2a a85a3e cc8056 e6a878 f8d0a0',.55+.1*n3+.2*(X<120));e=m&(D<=1.6);im[e]=(30,8,18)
    cr=poly([(-.085,.80),(-.090,.86),(-.055,.905),(0,.915),(.05,.900),(.080,.865),(.084,.838),(.055,.825),(.02,.818),(.0,.800),(-.012,.785),(-.045,.765),(-.075,.772)])
    r=cv2.dilate(cr.astype(np.uint8),np.ones((13,13)))>0;rm(r&m&~cr,BO,.55+.15*n3-.2*(n2>.8));edge_(r&m);gy=np.abs(noise(h,w,4.2,17));rm(cr,'2a1838 48285a 6a407a 8c5e98 b086b6 d4b2d2',.52+.10*n1-.36*(gy<.16)+.10*n3);edge_(cr)
    solid([(-.012,.790),(.010,.800),(.004,.770),(-.020,.720),(-.030,.700),(-.048,.700),(-.040,.735),(-.028,.770)],'6a5434 9a8050 c6ac78 e8d4a4',.5,.06,1.4)   # brain stem
    vc=np.round(np.array([px(-.017-.010*math.sin(i*.55),.742-.032*i) for i in range(9)])).astype(np.int32);cv2.polylines(im,[vc],False,(40,14,24),25);cv2.polylines(im,[vc],False,(150,176,190),21);cv2.polylines(im,[vc-[3,0]],False,(196,216,222),8)
    for i in range(9):    # vertebrae
        y=.742-.032*i;z=-.017-.010*math.sin(i*.55)-.0*i;solid([(z-.011,y+.011),(z+.011,y+.012),(z+.012,y-.010),(z-.011,y-.012)],BO,.58,.0);solid([(z-.056,y+.004),(z-.040,y+.009),(z-.036,y-.004),(z-.058,y-.010)],BO,.50)
    cord=[(-.036-.010*math.sin(i*.55)*1.,.735-.032*i) for i in range(8)];q=np.round(np.array([px(*c) for c in cord])).astype(np.int32);cv2.polylines(im,[q],False,(60,30,20),13);cv2.polylines(im,[q],False,(226,196,132),10);cv2.polylines(im,[q-[2,0]],False,(250,232,182),3)
    solid([(.030,.812),(.052,.822),(.050,.804),(.030,.798)],'0c0614 1a0c22 2a1630',.4,out=(230,170,150));solid([(.082,.858),(.090,.838),(.080,.832),(.076,.850)],'0c0614 1a0c22 2a1630',.4,out=(230,170,150))
    AIR='100614 1c0a24 2a1236 3c1c4c'
    # mandible, tongue, palate
    solid([(.070,.712),(.083,.722),(.088,.706),(.082,.690),(.070,.694)],BO,.55)
    air=[poly([(.105,.752),(.099,.752),(.101,.764),(.092,.790),(.070,.806),(.045,.803),(.030,.792),(.018,.790),(.006,.782),(.004,.760),(.018,.762),(.030,.757),(.060,.757),(.085,.755)])]     # nose
    air.append(poly([(.004,.786),(.016,.790),(.022,.768),(.016,.745),(.016,.722),(.020,.704),(.020,.688),(.004,.686),(.002,.715),(.002,.750)]))            # throat
    air.append(poly([(.014,.700),(.026,.692),(.028,.672),(.026,.640),(.022,.600),(.018,.560),(.012,.500),(.008,.440),(-.010,.440),(-.004,.500),(.002,.560),(.008,.610),(.012,.650),(.008,.682)]))
    a=(air[0]|air[1]|air[2])&m;lin=cv2.dilate(a.astype(np.uint8),cv2.getStructuringElement(2,(9,9)))>0;rm(lin&m&~a,'8a2436 b43c4a d85c62 f08a84 ffc0b0',.55+.2*np.sin(U*1900+Vv*900)*.3+.12*n3);edge_(lin&m,(70,10,28));rm(a,AIR,.45+.10*n1)
    tr=(Vv<.640)&(Vv>.44);zf=np.interp(Vv,[.44,.50,.56,.60,.64],[.008,.012,.018,.022,.026]);c_=tr&(U>zf+.003)&(U<zf+.0105);ring=((Vv-.44)/.0125)%1<.66;rm(c_&ring,'3c6a78 6a9cac 9cc6d0 cceaee f2ffff',.5+.2*(1-np.abs(((Vv-.44)/.0125)%1/.66-.5)*2)+.1*n3);im[c_&~ring]=(130,40,54);im[(cv2.dilate((c_&ring).astype(np.uint8),np.ones((3,3)))>0)&~(c_&ring)&~a&c_]=(30,20,40)
    for pts in([(.088,.787),(.066,.794),(.042,.789),(.044,.783),(.066,.785),(.086,.780)],[(.094,.772),(.066,.777),(.034,.773),(.036,.766),(.066,.768),(.092,.765)],[(.062,.803),(.046,.800),(.042,.796),(.058,.797)]):solid(pts,'7c2038 a83a4c cc5c62 ea8c84 ffc4b4',.55,.04,.5)
    solid([(.036,.757),(.060,.7565),(.086,.754),(.090,.748),(.060,.7495),(.036,.750)],BO,.62)
    solid([(.040,.7555),(.024,.758),(.013,.747),(.011,.728),(.016,.724),(.020,.738),(.040,.7485)],MU,.62)
    solid([(.084,.7385),(.070,.7475),(.046,.7475),(.028,.738),(.022,.718),(.030,.700),(.046,.694),(.066,.704),(.076,.722)],MU,.56,.07,2.2)
    for y0,y1 in((.747,.737),(.722,.734)):solid([(.0875,y0),(.0935,y0),(.0925,y1),(.0895,y1)],'9a8c80 cabfb0 f0e8da ffffff',.75)
    solid([(.026,.697),(.030,.694),(.026,.708),(.019,.722),(.016,.720),(.021,.706)],'8c5a3a bc8a5a e0b884 f8e0b4',.6)   # epiglottis
    solid([(.028,.690),(.036,.684),(.036,.664),(.029,.654),(.029,.672)],'3c6a78 6a9cac 9cc6d0 cceaee',.55);solid([(.029,.668),(.019,.666),(.028,.661)],'d8c0a0 f4e6cc ffffff',.7)
    es=[(.000,.688),(-.002,.650),(-.007,.600),(-.013,.550),(-.020,.480),(-.024,.440)];q=np.round(np.array([px(*c) for c in es])).astype(np.int32);cv2.polylines(im,[q],False,(60,14,30),9);cv2.polylines(im,[q],False,(196,84,84),6);cv2.polylines(im,[q],False,(110,26,44),2)
    P=[(.150,.735),(.122,.742),(.103,.757),(.094,.7615),(.070,.7615),(.040,.7625),(.016,.768),(.009,.752),(.009,.728),(.0105,.706),(.016,.690),(.020,.672),(.018,.640),(.012,.590),(.007,.540),(.002,.480),(-.001,.445)];path=np.array([px(*c) for c in P])
    dump('sec',dict(im=im,m=m,path=path,air=a));cv2.imwrite('/tmp/ec/a.png',cv2.resize(im[...,::-1],None,fx=2,fy=2,interpolation=0))
def lining():
    """airway wall : tall ciliated cells standing on tissue"""
    w,h=300,520;r=np.random.default_rng(9);im=bgd('0c0820 160f34 221848 32245e',7,(150,90,120));X,Y=np.meshgrid(np.arange(w)+.5,np.arange(h)+.5);n1=noise(h,w,7,1);n3=noise(h,w,1,2)
    base=lambda x:392+5*np.sin(x*.03);top=lambda x:276+4*np.sin(x*.05+1);t_=cells(h,w,20,11,hx('2c0a22 501436 7a2448 a43a58 c85a6a e6887e'),(30,6,24),5,nuc=(5,2.6,hx('30104a 5a2c86 9064ba'),.6))[0];lo=Y>base(X);im[lo]=t_[lo]
    xs=[-6];
    while xs[-1]<312:xs.append(xs[-1]+r.uniform(15,20))
    C_=[];lab=np.full((h,w),-1)
    for i,(a,b_) in enumerate(zip(xs,xs[1:])):
        go=i%6==4;wob=2.2*np.sin(Y*.035+i*1.7);l=a+wob;rr=b_+wob;k=(X>l)&(X<=rr)&(Y>top(X))&(Y<base(X));u=(X-l)/(rr-l);lab[k]=i;v=.52+.26*(.5-u)+.06*n1+.05*n3+.10*np.clip((top(X)+10-Y)/10,0,1)
        pal=hx('0c3a30 1a6450 349474 62c09a a8e4c4') if go else hx('4a1a4a 7a2e64 a84a7c d07094 eca0b0 fcd0cc');b=np.tile(B8,(66,38))[:h,:w];im[k]=pal[np.clip(np.floor(np.clip(v,0,.999)*len(pal)+b*.8),0,len(pal)-1).astype(int)][k];im[k&((X-l<1.3)|(rr-X<.6))]=(36,8,34)
        cy=350+r.uniform(-12,12);cx=(a+b_)/2+2.2*math.sin(cy*.035+i*1.7);q=((X-cx)/4.9)**2+((Y-cy)/10.5)**2;im[q<1]=(34,12,64);z=q<.74;pn=hx('4c2490 7446c0 a47ae0 d8b8f8');im[z]=pn[np.clip((2.2-(X-cx)*.3-(Y-cy)*.10+b*.9),0,3).astype(int)][z]
        if go:
            for j in range(11):
                gx,gy=cx+r.uniform(-5,5),288+r.uniform(0,38);q=np.hypot(X-gx,Y-gy);im[q<3.3]=(14,60,48);im[q<2.4]=(150,236,190);im[(q<1)]=(236,255,240)
        C_.append((a,b_,go))
    e=np.abs(Y-base(X))<1.6;im[e]=(250,190,170);e=np.abs(Y-base(X)-3)<1;im[e]=(60,10,40);e=(np.abs(Y-top(X))<1.4);im[e]=(255,206,214)
    for x0,y0 in((70,452),(214,470)):
        q=((X-x0)/34)**2+((Y-y0)/15)**2;im[q<1]=(70,8,24);im[q<.80]=(150,26,40);im[(q<.80)&(n1>.2)]=(176,40,48)
    dump('lining',dict(im=im,cells=C_,lab=lab));cv2.imwrite('/tmp/ec/l.png',cv2.resize(im[...,::-1],None,fx=2,fy=2,interpolation=0))
def virus():
    """measles virion: enveloped ball with two kinds of stalked proteins, ray traced, turning"""
    r=np.random.default_rng(2);n=130;i=np.arange(n)+.5;ph=np.arccos(1-2*i/n);th=np.pi*(1+5**.5)*i;U=np.stack([np.sin(ph)*np.cos(th),np.cos(ph),np.sin(ph)*np.sin(th)],1);body=trimesh.creation.icosphere(4);v=body.vertices*(1+.025*np.sin(body.vertices[:,:1]*7)+.02*np.sin(body.vertices[:,1:2]*9));body=trimesh.Trimesh(v,body.faces,process=False);A=[];B_=[]
    for j,u in enumerate(U):(A if j%5 else B_).extend([cyl(u*.98,u*1.17,.022,6),trimesh.Trimesh(trimesh.creation.icosphere(1).vertices*(.062 if j%5 else .072)+u*1.21,trimesh.creation.icosphere(1).faces,process=False)])
    A=cat(*A);B_=cat(*B_);o={}
    for nm,ppm,wh in(('big',30.,84),('mid',13.,38),('sm',6.5,20)):
        o[nm]=[]
        for i in range(12):
            R0=rot(12*math.sin(i*math.pi/6),30*i,0);f=lambda m:trimesh.Trimesh(m.vertices@R0.T,m.faces,process=False);d=render([(f(body),None,Q['violet'],'gloss','a'),(f(A),None,Q['rose'],'gloss','b'),(f(B_),None,Q['shirt'],'gloss','c')],dict(R=np.eye(3),c=np.zeros(3),ppm=ppm),w=wh,h=wh,aol=.6,edge=.10);o[nm].append((d['im'],d['m']))
    # water drops : glassy balls
    for nm,R_ in(('drop',46),('dropm',26),('drops',11)):
        n=R_*2+6;y,x=np.mgrid[0:n,0:n]-n/2+.5;q=np.hypot(x,y)/R_;m=q<1;z=np.sqrt(np.clip(1-q*q,0,1));v=.18+.30*np.clip((x*.5+y*.62)/R_,0,1)+.42*q**5+.10*np.clip(-(x*.5+y*.62)/R_,0,1);p=hx('16245c 24408c 3a68b8 5e98d8 96c8f0 d4f0ff ffffff');b=np.tile(B8,(20,20))[:n,:n];a=p[np.clip(np.floor(np.clip(v,0,.99)*7+b*.8),0,6).astype(int)];s=np.hypot((x+R_*.38)/(R_*.24),(y+R_*.44)/(R_*.15))<1;a[s]=(255,255,255);s=np.hypot((x-R_*.44)/(R_*.12),(y-R_*.5)/(R_*.10))<1;a[s]=(226,246,255);a[m&(q>1-1.6/R_)]=(12,18,54);o[nm]=(a,m,.45+.55*np.clip((q-.45)/.5,0,1))
    dump('virus',o);show([o['big'][0],o['big'][3],o['mid'][0],o['sm'][0],o['drop'][:2],o['drops'][:2]],'/tmp/ec/v.png',3)
if __name__=='__main__':
    for k in(sys.argv[1:] or('staff','airway','lining','virus')):globals()[k]()
