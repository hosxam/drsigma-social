from bk1 import *
from ward import doc,PL_
SANDW=hx('3a1c1c 5a2e28 7c4434 9e5e44 bc7a56 d4966c e6b084 f2c8a0 fadcbc fdecd6 fffaf0');PAV=hx('2a2434 40364a 5a4c60 766474 928086 ae9c9a c6b6ae dacdc0 ebe1d2 f7f0e4 ffffff');VAN=hx('04201e 08322e 0e4842 165f56 22776a 33907f 4aa895 68bfab 90d4c1 bce7d8 e6f8f0');CRM=Q['ivory'];DK=hx('0a0a12 14141e 20202c 2e2e3c 3e3e4e 505062 666678 808090 9e9eac c0c0ca e6e6ec');GLS=hx('0c2038 143456 1e4a74 2c6292 407cac 5a96c0 78b0d2 9accE2 bee2f0 def2f8 ffffff')
def street():
    P=[(BX(-4,6,FL-.06,FL,-2.0,3.5),None,PAV,'floor','floor'),(BX(-4,6,FL,3,-2.1,-2.0),None,SANDW,'wall','wall'),(cat(BX(-4,6,FL,FL+.16,-2.0,-1.95),BX(-4,6,1.15,1.22,-2.0,-1.94)),None,CRM,'x','trim')]
    P.append((cat(BX(-1.75,-1.0,FL,.70,-2.0,-1.97)),None,Q['jean'],'wood3','door'));P.append((cat(BX(-1.83,-1.75,FL,.78,-2,-1.93),BX(-1.0,-.92,FL,.78,-2,-1.93),BX(-1.83,-.92,.70,.78,-2,-1.93)),None,CRM,'x','dfr'))
    P.append((cat(*[BX(-1.69+i*.36,-1.42+i*.36,y,y+.42,-1.97,-1.955) for i in(0,1) for y in(-.75,-.22,.20)]),None,GLS*.6,'x','pan'))
    # awning
    aw=lambda k:cat(*[grid(lambda u,v,i=i:(lp(-2.0+i*.16,-1.84+i*.16,u),lp(.98,.76,v)-.03*abs(math.sin(math.pi*u))*(v>.97),lp(-2.0,-1.45,v)),5,12) for i in range(k,8,2)])
    P.append((aw(0),None,WIN_,'x','aw1'));P.append((aw(1),None,CRM,'x','aw2'))
    # palm in a pot
    px,pz=-.45,-1.6;P.append((loft([np.stack([px+q*np.sin(np.linspace(0,2*np.pi,28,endpoint=False)),np.full(28,y),pz+q*np.cos(np.linspace(0,2*np.pi,28,endpoint=False))],1) for q,y in((.14,FL),(.20,FL+.34),(.22,FL+.34),(.22,FL+.40),(.18,FL+.40),(.001,FL+.38))]),None,Q['terra'],'x','pot'))
    r=np.random.default_rng(4);lv=[cyl((px,FL+.3,pz),(px+.03,FL+.95,pz),.045,14)];P.append((cat(*lv),None,Q['wood'],'wood3','trunk'));lv=[]
    for i in range(22):
        a=i*2.4;L=r.uniform(.45,.75);b=r.uniform(.5,1.)
        def f(u,v,a=a,L=L,b=b):rr=b*L*u;y=FL+.93+L*(.75*u-1.05*u*u*b);s=(v-.5)*.10*math.sin(math.pi*min(1,u*.95+.05))**.7;return (px+.03+rr*math.cos(a)-s*math.sin(a),y+abs(s)*.4,pz+rr*math.sin(a)*.7+s*math.cos(a))
        lv.append(grid(f,14,4))
    P.append((cat(*lv),None,Q['leaf'],'gloss','leaf'))
    # the van
    z0,z1=-1.62,-.62;P.append((rbox(.45,2.70,-.62,1.02,z0,z1,.07,4),None,VAN,'x','van'))
    cab=rbox(2.60,3.75,-.62,.98,z0,z1,.07,4);v=cab.vertices.copy();k=ss_(v[:,1],-.02,1.0)*np.clip((v[:,0]-2.7)/1.05,0,1);v[:,0]-=k*.62;hd=ss_(v[:,1],.02,-.08)*0;cab=trimesh.Trimesh(v,cab.faces,process=False);P.append((cab,None,VAN,'x','van'))
    P.append((cat(BX(.47,3.74,-.36,-.27,z1-.02,z1+.012)),None,CRM,'x','strip'))
    P.append((cat(BX(1.52,1.535,-.55,.95,z1-.02,z1+.004),BX(2.68,2.692,-.55,.95,z1-.02,z1+.004)),None,DK,'x','seam'));w=np.array([[2.80,.10],[3.52,.10],[3.18,.84],[2.80,.84]]);P.append((trimesh.Trimesh([[a,b,z1+.008] for a,b in w],[[0,1,2],[0,2,3]],process=False),None,GLS,'gloss','glass'))
    P.append((cat(rbox(2.86,2.98,-.12,-.08,z1,z1+.03,.008,2),rbox(.42,3.85,-.68,-.56,z0+.02,z1+.02,.03,3)),None,DK,'gloss','bump'))
    for x in(1.0,3.18):P.append((cyl((x,FL+.30,z1-.20),(x,FL+.30,z1+.03),.30,48),None,DK,'gloss','tyre'));P.append((cyl((x,FL+.30,z1+.02),(x,FL+.30,z1+.04),.17,40),None,Q['steel'],'gloss','rim'));P.append((cat(*[ball((x+.10*math.cos(a),FL+.30+.10*math.sin(a),z1+.045),.018) for a in np.arange(6)*math.pi/3],ball((x,FL+.30,z1+.045),.04)),None,DK,'gloss','bolt'))
    # parcels beside the van
    for a,b,c_,pl in((.02,.36,.30,WIN_),(.08,.32,.56,CRM)):P.append((BX(a,b,FL+c_-.28 if c_>.4 else FL,FL+c_,-1.2,-.88),None,pl,'x','box'))
    return P
SUNS=np.array([.55,-.95,-.55])
def lit(d,k=.60):
    im=d['im'].astype(float);s=(d['sh']<=0);im[s]=im[s]*np.array([k*.86,k*.92,k*1.22]);im[~s]=im[~s]*np.array([1.06,1.0,.90]);return im.clip(0,255).astype(np.uint8)
if __name__=='__main__':
    if 'street' in W1:
        S=street();kw=dict(aon=8,aol=.3,edge=.025,shadow=SUNS)
        d=render(S,camera(0,9,190,(.62,-.02,0)),1050,400+120,**kw);W=lit(d);X_=[float(proj(camera(0,9,190,(.62,-.02,0)),np.array([[0,FL,0]]),1050,520)[0,1])]
        c=camera(0,7,430,(.62,-.50,0));d=render(S,c,1100,520,**kw);C2=lit(d);fy=float(proj(c,np.array([[0,FL,0.35]]))[0,1]);
        c=camera(0,38,430,(.35,-.80,.55));d=render(S,c,300,520,**kw);C3=lit(d)
        sv('street',dict(wide=W,close=C2,floor=C3,gy=X_[0],cy=fy));cv2.imwrite(T_+'st1.png',W[...,::-1]);cv2.imwrite(T_+'st2.png',C2[...,::-1])
    if 'soles' in W1:
        FV=np.asarray(FT.vertices);o={}
        fc=np.asarray(FT.faces);fc=fc[FV[fc].mean(1)[:,1]<-.72]
        def two(lv=0.):
            L=[]
            for s in(1,-1):
                v=FV-np.array([.240,0,0]);v=v*np.array([s*1.,1,1])+np.array([s*.070,0,0]);f=fc;f=f if s>0 else f[:,::-1]
                R0=rot(0,-6*s,0) if 0 else rot(0,0,0);L.append((trimesh.Trimesh(v,f,process=False),FV,PS['skn'],'skin','foot'+'LR'[s<0]))
                m=legm();mf_=np.asarray(m.faces);mf_=mf_[np.asarray(m.vertices)[mf_].mean(1)[:,1]<-.73];m=trimesh.Trimesh(m.vertices,mf_,process=False);v=np.asarray(m.vertices)-np.array([.240,0,0]);v=v*np.array([s*1.,1,1])+np.array([s*.070,0,0]);v[:,1]+=.03;L.append((trimesh.Trimesh(v,np.asarray(m.faces) if s>0 else np.asarray(m.faces)[:,::-1],process=False),None,PS['jean'],'cloth','leg'))
            return L
        R1=nview(0,-78);c=dict(R=R1,c=np.array([0,-.88,.075]),ppm=1050)
        d=render(two(),c,300,520,aon=24,aol=.06,edge=.006);p=proj(c,np.array([[STN[0]-.24+.07,-.881,STN[2]],[-(STN[0]-.24+.07),-.881,STN[2]]]));print(p);o=dict(im=d['im'],m=d['m'],pid=d['pid'].astype(np.int8),names=d['names'],p=p[:,:2]);sv('soles',o);show([(d['im'],d['m'])],T_+'soles.png',2)
    if 'clinic' in W1:
        FT_=[m for _,m in O._load(A_+'footh.glb')][0];_f=np.asarray(FT_.vertices);RAW['foot2']=trimesh.Trimesh(np.concatenate([_f,_f*[-1,1,1]]),np.concatenate([np.asarray(FT_.faces),np.asarray(FT_.faces)[:,::-1]+len(_f)]),process=False)
        FY=-.80;WL=hx('101c3a 1a2c54 263f6e 365588 4a6da0 6286b4 7ea0c6 9cbad6 bcd2e4 daE6f0 f6fafc');LV_=hx('201430 34224c 4a3468 624a84 7c649e 9680b4 b09cc8 c8b8da dcd2ea eeE8f4 ffffff')
        P=[(BX(-3,3,FY-.05,FY,-1.5,2),None,LV_,'floor','floor'),(BX(-3,3,FY,3,-1.4,-1.3),None,WL,'wall','wall'),(BX(-3,3,-.02,.03,-1.3,-1.27),None,CRM,'x','rail'),(cat(BX(-.95,-.35,.75,1.45,-1.3,-1.27)),None,CRM,'x','wfr'),(cat(BX(-.91,-.67,.79,1.41,-1.272,-1.262),BX(-.63,-.39,.79,1.41,-1.272,-1.262)),None,GLS,'flatc','pane')]
        P+=[(rbox(-1.05,.56,-.40,-.28,-.34,.34,.05,5),None,Q['mint'],'x','couch'),(cat(BX(-.95,.52,-.48,-.40,-.28,.28),*[cyl((x,-.45,z),(x,FY,z),.022) for x in(-.85,.42) for z in(-.24,.24)]),None,Q['steel'],'gloss','cl')]
        P+=[(lathe([(.001,0),(.05,0)],8,None,(9,9,9)),None,CRM,'x','z')] if 0 else []
        P+=[(BX(-.02,.44,.62,1.25,-1.3,-1.28),None,CRM,'x','poster')]
        mP=dict(root=(-.55,-.150,0),rroot=(0,90,0),hipL=(-91,0,-5),hipR=(-91,0,5),knL=(3,0,0),knR=(3,0,0),anL=(0,0,0),anR=(0,0,0),waist=(-8,0,0),neck=(10,0,0),shL=(20,0,-14),shR=(14,0,12),elL=(-10,0,0),elR=(-20,0,0))
        M=bossman(mP);M=[x for x in M if x[4]!='h_boot']+[pose('foot2',mP,PS['skn'],'skin','bfoot')]
        dP=dict(root=(.90,.11,.10),rroot=(0,-90,0),waist=(30,0,0),neck=(8,0,0),shL=(-46,0,-8),shR=(-38,0,8),elL=(-34,0,0),elR=(-40,0,0));D_=doc(dP)
        c=camera(-14,8,172,(.06,.16,0));o=[]
        for k in(0,1):
            m2=dict(mP,neck=(10-8*k,0,0),shR=(-30*k+14*(1-k),0,12),elR=(-20-40*k,0,0));M=bossman(m2);M=[x for x in M if x[4]!='h_boot']+[pose('foot2',m2,PS['skn'],'skin','bfoot')]
            d=render(P+M+D_,c,300,520,aon=12,aol=.3,edge=.02,shadow=np.array([.5,-.9,-.5]));faceit(d,1.,.0);faceit(d,1.,0,who='fskin');mou(d);im=lit(d,.80);o.append(im)
        ft=proj(c,poser(mP)(np.array([[.2,-.85,.12]]),'x'));sv('clinic',dict(im=o,foot=ft[0,:2]));cv2.imwrite(T_+'clinic.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=2,fy=2,interpolation=0))
    if 'hands' in W1:
        a=pickle.load(open('/home/claude/px/vid/zigzags/a/hand.pkl','rb'))['pen'];b=pickle.load(open('/home/claude/px/vid/leaningpipe/a/hands.pkl','rb'))['claw'][0];print(type(a),[ (k,getattr(v,'shape',v)) for k,v in a.items()] if isinstance(a,dict) else len(a));sv('hands',dict(pen=a,claw=b))
