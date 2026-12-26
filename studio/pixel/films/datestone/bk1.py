from shoe import *
W1=sys.argv[1:]
q='q' in W1;t0=time.time()
def sv(n,o):pickle.dump(o,open(A_+n+'.pkl','wb'));print(n,round(time.time()-t0),flush=True)
def cr(d,extra=None):
    ys,xs=np.nonzero(d['m']);a,b,c,e=ys.min(),ys.max()+1,xs.min(),xs.max()+1;o=dict(im=d['im'][a:b,c:e],m=d['m'][a:b,c:e],pid=d['pid'][a:b,c:e].astype(np.int8),names=d['names'],o=(c,a));return o
PS['lea']=hx('12060a 220c0e 361412 4c1e18 642c20 7c3c2a 965036 b26a48 ce8e66 e8ba94 fae6cc')
RAW['wshirt']=RAW['h_shirt']
WIN_=hx('16040e 2c0a1c 45112c 60193c 7c254c 98365f b04e74 c66e8c d994a8 eabec8 f8e4e8');MSK=PS['skn'];GH=hx('1e1d24 32313a 4a4852 64626e 7e7c88 9896a2 b2b0ba cac8d0 dedce2 eeecf0 fcfcfe');NV=hx('060c24 0c1838 14264e 1c3666 284a82 38609e 4e7aba 6c98d2 94b8e4 c0d8f2 eaf4fe')
def capm():
    c=np.array([0,.828,-.010]);th=np.linspace(0,2*np.pi,60,endpoint=False);R=[]
    for u in np.linspace(0,1,24):
        ph=u*np.pi/2;r=np.cos(ph)**.75;R.append(np.stack([.100*r*np.sin(th),np.full(60,.092*np.sin(ph)),.122*r*np.cos(th)],1)+c)
    d=loft(R);S=[]
    def br(u,v):a=(u-.5)*2.3;e=.075*np.cos(a*.9)**.8;return (.098*np.sin(a)*(1+.0*v),.832-.020*v*np.cos(a)+.012*np.cos(a)*(1-v)-.004*0,-.010+.120*np.cos(a)+e*v)
    b=grid(br,40,10);v=np.asarray(b.vertices);b2=trimesh.Trimesh(v-np.array([0,.005,0]),b.faces[:,::-1],process=False);return cat(d,b,b2)
CAP=capm()
def cutf(n,new,f):
    m=RAW[n];c=m.triangles_center;q_=trimesh.Trimesh(m.vertices,m.faces[f(c)],process=False);q_.remove_unreferenced_vertices();RAW[new]=q_
cutf('h_hair','m_hair',lambda c:c[:,1]<.838);cutf('h_trou','m_trou',lambda c:c[:,1]<.02)
def bossman(P):
    f=poser(P);NV_=NV*.62;L=[pose('h_skinc',P,MSK,'skin','skin'),pose('m_hair',P,GH,'hair','hair'),pose('h_brow',P,GH,'x','brow'),pose('m_trou',P,PS['jean'],'cloth'),pose('h_boot',P,PS['lea'],'gloss'),pose('h_shirt',P,WIN_,'cloth')]
    L.append((trimesh.Trimesh(f(np.asarray(CAP.vertices,float),'h_helm'),CAP.faces,process=False),None,NV_,'x','cap'));return L
def mou(d):
    nm=np.array(d['names']+['']);A=d['A'];k=(nm[d['pid']]=='skin')&(A[...,2]>.05)&(np.abs(A[...,0])<.028)&(A[...,1]>.7425)&(A[...,1]<.7560);d['im'][k]=(128,124,136);return d
if 'shoe' in W1 or q:
    C=camera(90,7,720,(.23,-.80,.06));o={}
    P=parts(.206);C7=dict(C,ppm=700,c=C['c']+np.array([0,.17,0]));d=render(P,C7,320,660,aon=24,aol=.06,edge=.004);o['cut']=cr(d)
    p=proj(C7,STN[None],320,660)[0];o['cutp']=(p[0],p[1])
    if not q:
        d=render(P,dict(C,ppm=1250,c=np.array([.23,-.835,.075])),520,520,aon=24,aol=.06,edge=.003);o['big']=dict(im=d['im'],m=d['m'],pid=d['pid'].astype(np.int8),names=d['names']);p=proj(dict(C,ppm=1250,c=np.array([.23,-.835,.075])),STN[None],520,520)[0];o['bigp']=(p[0],p[1])
        # empty shoe, tipped
        tp=[];S0=build(None);cen=np.array([.23,-.84,.055])
        for a in(0,-20,-42,-66,-90,-112,-128,-138):
            R0=rot(a,0,0);L=[]
            for k,pl,s in(('up','lea','gloss'),('sole','rub','x'),('ins','foam','x'),('tong','lea','x'),('lace','lace','x')):m=S0[k];L.append((trimesh.Trimesh((np.asarray(m.vertices)-cen)@R0.T,m.faces,process=False),np.asarray(m.vertices),PS[pl],s,k))
            d=render(L,dict(camera(90,7,620,(0,0,0))),320,320,aon=16,aol=.06,edge=.004);tp.append((d['im'],d['m']))
        o['tip']=tp
        m=stone();o['stone']=[]
        for a in range(0,180,15):
            R0=rot(a,0,0)@rot(0,0,-14);d=render([(trimesh.Trimesh(np.asarray(m.vertices)@R0.T,m.faces,process=False),np.asarray(m.vertices),PS['stn'],'gloss','stone')],camera(90,12,1500,(0,0,0)),56,56,aon=12,aol=.03,edge=.002);o['stone'].append((d['im'],d['m']))
        d=render([(trimesh.Trimesh(np.asarray(m.vertices)@rot(12,0,-16).T,m.faces,process=False),np.asarray(m.vertices),PS['stn'],'gloss','stone')],camera(90,14,7600,(0,0,0)),260,160,aon=24,aol=.03,edge=.0006,);o['stoneB']=(d['im'],d['m'])
        sv('shoe',o);show(tp[::2]+[(o['big']['im'],o['big']['m'])],T_+'tips.png',1);show(o['stone'][:6]+[o['stoneB']],T_+'stones.png',2)
    show([(d['im'],d['m'])],T_+'big.png',2)
if 'walk' in W1 or q:
    K=[];n=2 if q else 14
    for i in range(n):
        P=dict(WALKM(i/n+.25*q),rroot=(0,90,0));s=math.sin(2*math.pi*(i/n+.25*q));P['root']=(0,-.83*(1-math.cos(math.radians(24*abs(s))))*.9,0);P['waist']=(3,0,0)
        d=render(bossman(P),camera(0,9,190,(0,-.02,0)),240,400,aon=8 if q else 16,aol=.2,edge=.02);mou(faceit(d,1.,0));K.append(d)
    show([(d['im'],d['m']) for d in K[:5]],T_+'walk.png',2);
    if not q:sv('walk',[cr(d) for d in K])
