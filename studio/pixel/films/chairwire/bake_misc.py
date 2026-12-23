from scene import *
t0=time.time()
def dump(n,o):pickle.dump(o,open(A_+n+'.pkl','wb'));print(n,round(time.time()-t0,1),flush=True)
def face():
    O_={}
    for nm_,s,cy in(('face',1080,.742),('bust',640,.655)):
        cam=camera(0,0,s,(0,cy,0));d=render([q for q in him3({}) if q[4]!='brow'],cam,aon=20,aol=.10,edge=.012,pls=[((-.62,1.05,.75),1.3,.25),((.22,1.35,.55),1.1,.10),((.70,.70,.55),1.0,.25)]);nm=np.array(d['names']+['']);p=nm[d['pid']];im=pal_(d,d['v']);im[d['e']]=(20,3,10)
        g=lambda a:a.astype(np.float16);M=d['PL'][0]*1.6;L=d['PL'][2]*1.5
        O_[nm_]=dict(im=im.astype(np.uint8),m=d['m'],skin=p=='skin',hr=p=='hair',tee=p=='tee',gn=g(np.array([.72,.66,.72])+q8(M)*np.array([.62,.42,.30])),gr=g(q8(M)*0),gl=g(np.array([.05,.05,.08])+q8(np.minimum(L,1.2))*np.array([.30,.32,.42])),view=dict(s=s,c=np.array([0,cy,0]),w=300,h=520))
    dump('face',O_);cv2.imwrite(A_+'p_face.png',np.concatenate([np.clip(a['im']*(a['gn']+a['gl']),0,255) for a in O_.values()],1).astype(np.uint8)[...,::-1])
def amb():
    """an ambulance at the kerb, three-quarter view"""
    W_=.50;P=[]
    P.append((BX(-9,9,-.06,0,-3.,9),None,hx('12141e 1a1d2a 242838 303548 3e4458 4e5468 626878 7a808c 969ba4 b4b8be d4d6da'),'floor','road'));P.append((cat(BX(-9,9,0,.05,-3.,-1.05)),None,P2['white'],'wall','kerb'))
    body=rbox(-1.55,.62,.30,2.05,-W_*1.7,W_*1.7,.09,5)
    cab=rbox(.50,1.62,.30,1.72,-W_*1.6,W_*1.6,.10,5);v=cab.vertices.copy();k=ss_(v[:,1],.98,1.66)*ss_(v[:,0],.9,1.6);v[:,0]-=.52*k;cab=trimesh.Trimesh(v,cab.faces,process=False)
    hood=rbox(1.35,1.92,.30,1.02,-W_*1.55,W_*1.55,.10,4);P.append((cat(body,cab,hood),None,P2['white'],'gloss','van'))
    z=W_*1.7;P.append((cat(BX(-1.56,.60,.78,1.02,z,z+.012),BX(.55,1.86,.78,.96,W_*1.6-.01,W_*1.6+.014)),None,P3['cur'],'x','stripe'))
    st=[]
    for q in(0,60,120):m_=BX(-.055,.055,-.24,.24,z,z+.014);m_=trimesh.Trimesh(np.asarray(m_.vertices)@rot(0,0,q).T+np.array([-.46,1.52,0]),m_.faces,process=False);st.append(m_)
    P.append((cat(*st),None,P3['tee'],'x','star'))
    P.append((cat(BX(.66,1.18,1.08,1.52,W_*1.6-.02,W_*1.6+.012)),None,P2['dark'],'gloss','glass'));w=grid(lambda u,v:(lp(1.60,1.18,v)+.03,lp(1.04,1.62,v),lp(-W_*1.45,W_*1.45,u)),12,12);P.append((w,None,P2['dark'],'gloss','wind'))
    P.append((cat(*[cyl((x,.30,s*W_*1.62-.0),(x,.30,s*W_*1.62+s*.10),.30,36) for x in(-.95,1.18) for s in(-1,1)]),None,P2['dark'],'x','tyre'));P.append((cat(*[cyl((x,.30,s*W_*1.72),(x,.30,s*W_*1.72+s*.03),.16,28) for x in(-.95,1.18) for s in(-1,1)]),None,P2['white'],'gloss','rim'))
    P.append((rbox(.62,.86,1.72,1.88,-W_*1.3,-.03,.03,3),None,P2['rust'],'gloss','lred'));P.append((rbox(.62,.86,1.72,1.88,.03,W_*1.3,.03,3),None,P3['tee'],'gloss','lblu'));P.append((cat(ball((1.90,.70,W_*1.2),(.05,.10,.12)),ball((1.90,.70,-W_*1.2),(.05,.10,.12))),None,P2['cream'],'flatc','head'))
    P.append((cat(BX(1.86,1.98,.30,.46,-W_*1.5,W_*1.5),BX(-1.62,1.7,.26,.34,-W_*1.5,W_*1.5)),None,P2['dark'],'x','bump'))
    R=[(cat(*[BX(x,x+w,0.05,h,-3.4,-3.) for x,w,h in((-5,1.5,3.2),(-3.4,1.1,4.6),(-2.2,1.6,2.9),(-.5,1.0,5.4),(.6,1.7,3.6),(2.4,1.2,4.9),(3.7,1.6,3.),(-6.6,1.4,4.),(5.5,1.4,4.4))]),None,hx('1a1430 241c40 302650 3e3262 4e4074 604f86 746298 8c7aac a896c0 c4b6d4 e0d8e8'),'brick','bld')]
    cam=camera(-34,9,88,(.12,1.30,0));o={}
    f=dict(aon=10,aol=.5,edge=.05,pls=[((1.,3.,3.),4.,.2)])
    d=render(P[:2]+R+P[2:],cam,**f);nm=np.array(d['names']+[''])[d['pid']];im=pal_(d,d['v']);im[d['e']]=(10,6,14);van=~np.isin(nm,['road','kerb','bld',''])
    o['van']=dict(im=np.clip(im,0,255).astype(np.uint8),m=van,red=nm=='lred',blu=nm=='lblu',head=nm=='head',N=d['N'].astype(np.float16),X=d['X'].astype(np.float16))
    d=render(P[:2]+R,cam,**f);im=pal_(d,d['v']);im[d['e']]=(10,6,14);nm=np.array(d['names']+[''])[d['pid']];o['bg']=dict(im=np.clip(im,0,255).astype(np.uint8),m=d['m'],road=nm=='road',bld=nm=='bld',X=d['X'].astype(np.float16));dump('amb',o)
    a=o['bg']['im'].copy();a[van]=o['van']['im'][van];cv2.imwrite(A_+'p_amb.png',a[...,::-1])
for k in sys.argv[1:]:globals()[k]()
