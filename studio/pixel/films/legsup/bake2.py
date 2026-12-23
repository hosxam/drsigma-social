"""young face in the violet scarf; the lying glass body, legs raised, with its real veins and heart"""
import sys;sys.path.insert(0,'/home/claude/px/vid/legsup')
w=sys.argv[1:]
if 'face' in w:
    from geope import *
    import geope,time;t=time.time()
    HJ=hx('12061e 240e3c 3c1a60 562a86 7440aa 925cca ae7ce2 c89ef2 dec0fa f0defe ffffff');geope.TUc=hx('0c0418 1a0a2c 2c1448 421f68 5a2e88 7440a2 8e58ba a878d0 c49ce2 dfc4f2 f6eafe');CB_=hx('060c2c 0a1648 102468 18368c 244cb0 3866cc 5684e0 7ca2ee a6c2f6 d0e0fc f4f8ff')
    def jaw(v,o,n):
        if n!='VH_F_skin' or o==0:return v
        v=v.copy();x,y,z=v.T;f=np.clip((z+.03)/.05,0,1);k=np.clip((.699-y)/.004,0,1)*np.clip((y-.636)/.03,0,1)*f*np.exp(-(np.abs(x+.006)/.050)**4);v[:,1]-=.0150*o*k;v[:,2]-=.003*o*k;return v
    def puff_(v,p,n):
        if n!='VH_F_skin' or p==0:return v
        v=v.copy();x,y,z=v.T;k=np.exp(-(((np.abs(x+.006)-.040)/.016)**2+((y-.703)/.018)**2))*(z>0);v[:,2]+=.010*p*k;v[:,0]+=np.sign(x+.006)*.006*p*k;return v
    o=[]
    for q,p in((0,0),(.3,0),(0,1.)):
        d=fix(sprite([('skinf','.','skin','skin'),('hijab','.',HJ,'x'),(D+'tunic.glb','.',CB_,'skin',drape)],300,520,ext=.36,cen=(-.004,.690,0),yaw=-9,pitch=0,aon=14,deform=lambda v,n:hijab(puff_(jaw(v,q,n),p,n),n)));o.append(dict(im=d['im'],m=d['m'],face=d['face'],P=d['P'].astype(np.float32)));print(time.time()-t,flush=True)
    pickle.dump(o,open(D+'face.pkl','wb'));cv2.imwrite(D+'../t/face.png',np.concatenate([a['im'] for a in o],1)[...,::-1])
if 'glass' in w:
    from crew import *
    import organ
    CG=camera(76,8,228,(.0,.14,-.30));P=dict(SC_,**up(1.));f=poser(P);BV='/home/claude/px/mesh/bv.glb';H2='/home/claude/px/mesh/h2.glb'
    cr=lambda A:gaussian_filter(np.stack([np.interp(np.linspace(0,len(A)-1,70),range(len(A)),np.array(A,float)[:,i]) for i in range(3)],1),(3,0),mode='nearest')
    def tb(C,r0,r1,n=12):
        T=np.gradient(C,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);th=np.linspace(0,2*np.pi,n,endpoint=False);R=[]
        for i,(c,t) in enumerate(zip(C,T)):a=np.cross(t,[0,0,1.]);a/=np.linalg.norm(a);b=np.cross(t,a);r=lp(r0,r1,i/(len(C)-1));R.append(c+r*(np.outer(np.cos(th),a)+np.outer(np.sin(th),b)))
        return loft(R)
    BL=hx('0a1030 142050 223a7e 3658a8 567cc8 84a6e0 b8d0f2 e0ecfc');RD=hx('2a060a 541014 86201e b83a2c de5c46 f28a68 fcbc98 ffe6d6');BN=hx('2a2c34 484a50 6a6a6a 8c8a84 aeaa9e ccc6b6 e2dccc f4f0e4');PS=[];LN=[]
    def add_(m,pal,st,nm):v=np.asarray(m.vertices,float);k='f_skin' if 0 else 'b_tee';PS.append((trimesh.Trimesh(f(v,k),m.faces,process=False),v,pal,st,nm))
    for s in(-1,1):
        C=cr([(s*.045,.062,.035),(s*.075,-.02,.035),(s*.105,-.16,.012),(s*.125,-.30,-.012),(s*.138,-.42,-.030),(s*.142,-.56,-.028),(s*.155,-.70,-.026),(s*.165,-.79,-.020)]);add_(tb(C,.0105,.0065),BL,'gloss','v');LN.append(C)
        C2=cr([(s*.080,-.03,.055),(s*.085,-.18,.050),(s*.088,-.34,.020),(s*.095,-.46,.010),(s*.118,-.62,.018),(s*.128,-.78,.030)]);add_(tb(C2,.0060,.0040,10),BL,'gloss','v')
    for n,m in organ._load(BV):
        if re.search('inferior_vena_cava|common_iliac_vein|external_iliac_vein|superior_vena_cava|brachiocephalic_vein',n):add_(m,BL,'gloss','v')
        if re.search('ascending_aorta|aortic_arch',n):add_(m,RD,'gloss','a')
    for n,m in organ._load(H2):
        if re.search('ventricle|septum|cardiac_atrium',n):add_(m,RD,'gloss','heart')
    ca=cr([(0-.012,.140,.012),(-.016,.20,.005),(-.018,.30,.008),(-.022,.39,.010),(-.024,.44,.018),(-.020,.475,.026)]);WAY=[]
    for C in LN:WAY.append(proj(CG,f(np.concatenate([C[::-1],ca]),'b_tee'))[:,:2])
    BB=[q for q in patient(up(1.)) if q[4]!='top0'];d=render(BB,CG,aon=1);g=render(PS,CG,aon=12,aol=.06,edge=.01);b=render(trolley(0),CG,aon=6,aol=.2);print(g['names'][:3])
    pickle.dump(dict(z=d['z'].astype(np.float32),m=d['m'],oi=g['im'],om=g['m'],oh=g['pid']>=0,hp=np.isin(np.array(g['names']+[''])[g['pid']],['heart','a']),bed=b['im'],bm=b['m'],bz=b['z'].astype(np.float32),way=WAY),open(A_+'glass.pkl','wb'))
    a=b['im'].copy()//2;a[d['m']]=a[d['m']]//2+40;a[g['m']]=g['im'][g['m']]
    for q in WAY:cv2.polylines(a,[q.astype(np.int32)],False,(255,255,0),1)
    cv2.imwrite('/home/claude/px/vid/legsup/t/glass.png',cv2.resize(a,None,fx=2,fy=2,interpolation=0)[...,::-1])
