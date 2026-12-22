"""the talking room (two armchairs, therapist in hijab) and the weekly tablet box"""
from room import *
t0=time.time()
def dump(n,o):pickle.dump(o,open(A_+n+'.pkl','wb'));print(n,round(time.time()-t0,1),flush=True)
P4=dict(sage=hx('0e1e1a 1a3029 284438 385a4a 4c725e 648a74 7ea28c 9abaa4 b8d0be d6e4d8 f4faf4'),peach=hx('3a2018 5c3628 80503c a46c52 c48a6a daa684 ecc0a0 f6d6bc fce8d6 fff6ec ffffff'),plum=hx('16081e 280f34 3c1a4c 522866 6a3a80 845098 9e6cae b68cc4 cfb0d8 e6d2ea faf2fc'),tealh=hx('04201e 083634 0f4e4a 1a6660 2a7e76 42968c 60aca0 84c2b6 acd8cc d2ebe2 f2fbf7'))
FLR=-.915
def armchair(x,z,ry,pal):
    f=lambda m:trimesh.Trimesh(np.asarray(m.vertices)@rot(0,ry,0).T+np.array([x,0,z]),m.faces,process=False)
    a=cat(rbox(-.30,.30,-.68,-.46,-.30,.30,.06,4),rbox(-.33,.33,-.66,.22,-.40,-.24,.07,4),rbox(-.42,-.28,-.70,-.24,-.34,.30,.06,4),rbox(.28,.42,-.70,-.24,-.34,.30,.06,4));l=cat(*[cyl((sx*.32,-.70,sz*.26),(sx*.34,FLR,sz*.28),.022) for sx in(-1,1) for sz in(-1,1)]);return [(f(a),None,pal,'cloth','arm'),(f(l),None,P2['beam'],'x','leg')]
def seated(x,z,ry,**k):
    P=dict(root=(x,-.36,z),rroot=(0,ry,0),hipL=(-84,0,-5),hipR=(-84,0,5),knL=(82,0,0),knR=(76,0,0),anL=(0,0,0),anR=(4,0,0),waist=(-4,0,0),neck=(4,0,0),shL=(-24,0,-4),shR=(-24,0,4),elL=(-46,-24,0),elR=(-46,24,0));P.update(k);return P
def lowrobe(P):
    s_=np.linspace(0,1,60);pth=lambda s:np.array([0,np.interp(s,[0,.12,.5,.62,1],[.16,.03,.035,-.03,-.44]),np.interp(s,[0,.12,.5,.62,1],[-.01,.03,.40,.47,.49])]);C=gaussian_filter(np.array([pth(s) for s in s_]),(2.5,0),mode='nearest');T=np.gradient(C,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);th=np.linspace(0,2*np.pi,70,endpoint=False);R_=[]
    for i,s in enumerate(s_):
        n=np.cross(T[i],[1,0,0]);n/=np.linalg.norm(n);rx=np.interp(s,[0,.15,.5,1],[.185,.215,.215,.25]);rn=np.interp(s,[0,.15,.5,1],[.14,.125,.105,.13]);f=(.010*np.sin(th*8+s*5)+.006*np.sin(th*15-s*9))*min(1,s*3);R_.append(C[i]+np.outer((rx+f)*np.sin(th),[1,0,0])+np.outer((rn+f)*np.cos(th),n))
    m=loft(R_);v=np.asarray(m.vertices);return trimesh.Trimesh(P.get('sc',1.)*(v@rot(*P['rroot']).T)+np.array(P['root']),m.faces,process=False),v
def her(P):
    P=dict(dict(sc=.95,sx=.86),**P);up=dict(P);R=[pose('f_skin',P,SKM,'skin','fskin'),pose('f_hijab',P,P4['tealh'],'cloth','hijab'),armcut('h_skinc',P,SKM,'skin',lambda c:isarm(c)&(c[:,1]<.13)),armcut('m_slv',P,P4['plum'],'cloth',lambda c:c[:,1]>-9)]
    m=RAW['b_tee'];c=m.triangles_center;q=trimesh.Trimesh(np.asarray(m.vertices)*np.array([1,1,1]),m.faces[(~isarm(c))],process=False);v=np.asarray(q.vertices,float);R.append((trimesh.Trimesh(poser(P)(v,'b_tee'),q.faces,process=False),v,P4['plum'],'cloth','top'));m,v=lowrobe(P);R.append((m,v,P4['plum'],'cloth','robe'));R.append(pose('h_boot',P,P2['beam'],'x'));return R
RAW['b_slv']=shell(lambda c:isarm(c)&(c[:,1]>.10)&(c[:,1]<.60),lambda v:.022*(1-ss_(v[:,1],.42,.56))-.008*ss_(v[:,1],.50,.58),8)
def his(P):return [pose('h_skinc',P,SKB,'skin','skin'),pose('h_hair',P,P2['hair'],'hair','hair'),pose('h_brow',P,P2['hair'],'x','brow'),pose('b_tee',P,P2['must'],'cloth','tee'),armcut('b_slv',P,P2['must'],'cloth',lambda c:c[:,1]>-9),pose('h_trou',P,P2['plaid'],'cloth','trou'),pose('h_boot',P,P2['rust'],'x')]
def troom():
    ZB_=-1.0;P=[]
    P.append((cat(*[BX(-1.9,1.9,FLR-.05,FLR,z,z+.142) for z in np.arange(ZB_,1.6,.15)]),None,P2['plank'],'wood2','floor'));P.append((BX(-1.9,1.9,FLR-.07,FLR-.02,ZB_,1.7),None,P2['dark'],'x','gap'))
    x0,x1,y0,y1=-.34,.34,.42,1.36;P.append((cat(BX(-1.9,x0,FLR,2.3,ZB_-.06,ZB_),BX(x1,1.9,FLR,2.3,ZB_-.06,ZB_),BX(x0,x1,FLR,y0,ZB_-.06,ZB_),BX(x0,x1,y1,2.3,ZB_-.06,ZB_)),None,P4['peach'],'wall','wall'))
    P.append((cat(BX(x0-.05,x0,y0-.05,y1+.05,ZB_-.05,ZB_+.03),BX(x1,x1+.05,y0-.05,y1+.05,ZB_-.05,ZB_+.03),BX(x0-.05,x1+.05,y1,y1+.05,ZB_-.05,ZB_+.03),BX(x0-.09,x1+.09,y0-.06,y0,ZB_-.05,ZB_+.08),BX(-.013,.013,y0,y1,ZB_-.05,ZB_-.01),BX(x0,x1,.90,.925,ZB_-.05,ZB_-.01),BX(-1.9,1.9,FLR,FLR+.10,ZB_,ZB_+.02)),None,P2['white'],'x','win'));P.append((BX(x0-.02,x1+.02,y0-.02,y1+.02,ZB_-.08,ZB_-.07),None,P2['white'],'x','tsky'))
    cur=lambda a,b:grid(lambda u,v:(lp(a,b,u)+.012*np.sin(v*7+u*20),lp(-.30,1.52,v),ZB_+.075+.026*np.sin(u*30)+.012*np.sin(u*14+v*3)),90,20);P.append((cat(cur(-.58,-.32),cur(.32,.58)),None,P4['sage'],'cloth','cur'));P.append((cyl((-.64,1.53,ZB_+.08),(.64,1.53,ZB_+.08),.014),None,P2['brass'],'gloss','rail'))
    P.append((grid(lambda u,v:(1.05*math.cos(6.2832*u)*v,FLR+.012,.25+.62*math.sin(6.2832*u)*v),70,20),None,P2['teal'],'rug','rug'))
    # little table with tissues + glass, floor plant
    P.append((lathe([(.20,.0),(.20,.03),(.03,.03),(.03,-.40),(.14,-.43),(.14,-.45),(.001,-.45)][::-1],30,None,(0,-.465,.02)),None,P2['beam'],'wood3','tab'));P.append((rbox(-.09,.05,-.435,-.36,-.05,.07,.012,2),None,P4['tealh'],'x','box'));P.append((grid(lambda u,v:(-.05+.05*u+.02*np.sin(v*8),-.36+.09*np.sin(np.pi*v)+.02*u,.0+.05*(v-.5)),10,10),None,P2['white'],'x','tis'));P.append((lathe([(.026,0),(.032,.10),(.028,.10),(.024,.01),(.001,.01)],18,None,(.12,-.435,.06)),None,P2['white'],'gloss','glass'))
    r=np.random.default_rng(4);px,pz=.98,-.78;P.append((lathe([(.10,0),(.14,.26),(.155,.26),(.155,.30),(.12,.30),(.001,.29)],28,None,(px,FLR,pz)),None,P2['rust'],'x','pot'));lv=[]
    for i in range(22):
        a=r.uniform(0,6.28);L=r.uniform(.45,.95);b=r.uniform(.12,.5);w_=r.uniform(.03,.055)
        def f(u,v,a=a,L=L,b=b,w_=w_):q=u*L;rr=b*u**1.6;yy=FLR+.28+q*(1-.35*u*b);s=(v-.5)*2*w_*np.sin(np.pi*min(1,u*.97+.03))**.8;return (px+rr*np.cos(a)-s*np.sin(a),yy+.25*abs(s),pz+rr*np.sin(a)+s*np.cos(a))
        lv.append(grid(f,14,5))
    P.append((cat(*lv),None,P2['leaf'],'x','leaf'));P.append((cat(BX(-1.12,-.76,.62,1.10,ZB_,ZB_+.02)),None,P2['beam'],'x','pic'));P.append((BX(-1.08,-.80,.66,1.06,ZB_+.02,ZB_+.025),None,P4['sage'],'x','picin'));return P
CT=camera(-14,13,150,(.0,.26,-.1));CTM=camera(-14,9,208,(.0,.12,.0))
def talk():
    o={'wide':[],'mid':[]};base=troom()+armchair(-.56,.12,58,P2['rust'])+armchair(.56,.12,-58,P4['sage'])
    pls=[((-.1,1.5,2.0),2.2,.25),((.1,1.0,-.80),1.2,.1),((.0,1.4,.6),1.2,.2)]
    for i,(a,b,mh,ms,hd) in enumerate(((0,0,0,.55,0),(4,3,0,.1,-14),(2,5,.5,0,-22),(0,2,.15,0,-6))):
        M=seated(-.52,.14,58,neck=(6+a,8,0),shL=(-2,0,-6),elL=(-58,-14,0),shR=(-6+hd*.3,0,6),elR=(-62,16,0));H=seated(.52,.14,-58,neck=(4+b,-8,0),shR=(2,0,6),elR=(-64,24,0),shL=(-16+hd,0,-10),elL=(-74+hd,-10,0))
        for n,c in(('wide',CT),('mid',CTM)):
            d=render(base+his(M)+her(H),c,aon=14,aol=.35,edge=.03 if n=='wide' else .02,pls=pls);paint(d,o=1.,mouth=mh);om,oc=d['ovm'],d['ovc'];paint(d,o=1.,mouth=ms,who='fskin',bd=False);d['ovc'][om]=oc[om];d['ovm']|=om
            K=q8(np.minimum(d['PL'][0]*1.7,1.25));W=q8(np.minimum(d['PL'][1]*1.5,1.2));im=pal_(d,d['v']*.8+.14*K[...,0])*(np.array([.60,.60,.70])+K*np.array([.52,.46,.36])+W*np.array([.40,.32,.16]));im[d['e']]=(28,12,20);nm=np.array(d['names']+['']);p=nm[d['pid']];k=p=='tsky';X=d['X'];sk=hx('ffe9b8 ffd9a8 d8e6ee a8d4ee 7cbce8');v=np.clip((X[...,1]-.42)/.94,0,.99);im[k]=sk[np.clip((v*5+BBt(520,300)*.9).astype(int),0,4)][k];u=X[...,0];hl=.62+.05*np.sin(u*9)+.02*np.sin(u*31);im[k&(X[...,1]<hl)]=(96,156,112);im[k&(X[...,1]<hl-.07)]=(60,120,96)
            f1=poser(M);g=lambda P,q:tuple(float(a) for a in proj(c,P.get('sc',1.)*np.zeros(3)+poser(P)(np.array([q],float),'h_hair'))[0,:2]);o[n].append(dict(im=np.clip(im,0,255).astype(np.uint8),hm=g(M,(0,.92,0)),hf=g(dict(H,sc=.95),(0,.92,0)),mm=g(M,(0,.735,.12)),mf=g(dict(H,sc=.95),(0,.70,.12))))
    dump('talk',o);cv2.imwrite('/tmp/sm/talk.png',np.concatenate([a['im'] for a in o['wide'][::2]+o['mid'][::1]],1)[...,::-1])
def pills():
    n=7;s=.052;P=[];zc=lambda i:(i-3)*s
    def trough(i):
        z=zc(i);return cat(rbox(-.033,.033,-.012,-.004,z-s/2+.003,z+s/2-.003,.002,1),rbox(-.036,-.030,-.012,.022,z-s/2+.002,z+s/2-.002,.002,1),rbox(.030,.036,-.012,.022,z-s/2+.002,z+s/2-.002,.002,1),rbox(-.036,.036,-.012,.022,z-s/2+.002,z-s/2+.007,.002,1),rbox(-.036,.036,-.012,.022,z+s/2-.007,z+s/2-.002,.002,1))
    pals=['teal','rust','must','teal','rust','must','teal']
    for i in range(n):P.append((trough(i),None,P2[pals[i]],'gloss',f'c{i}'))
    lid=lambda i:trimesh.Trimesh(np.asarray(rbox(.0,.068,-.002,.003,-s/2+.004,s/2-.004,.0015,1).vertices)@rot(0,0,62).T+np.array([.036,.024,zc(i)]),rbox(.0,.068,-.002,.003,-s/2+.004,s/2-.004,.0015,1).faces,process=False)
    for i in range(n):P.append((lid(i),None,P2['cream'],'gloss',f'l{i}'))
    P.append((BX(-.3,.3,-.03,-.012,-.4,.4),None,P2['beam'],'wood3','top'))
    tab=[]
    for i in range(n):m=trimesh.creation.icosphere(subdivisions=4);v=np.asarray(m.vertices);r=np.hypot(v[:,0],v[:,2]);y=np.sign(v[:,1])*np.minimum(np.abs(v[:,1])*2.0,.62+.25*np.sqrt(np.clip(1-r**2,0,1)));tab.append((trimesh.Trimesh(np.stack([v[:,0]*.0135,y*.0062+.003,v[:,2]*.0135],1)+np.array([0,0,zc(i)]),m.faces,process=False),None,P2['white'],'x',f't{i}'))
    cam=camera(-16,50,1230,(.012,0,.0));pls=[((-.25,.45,.1),.6,.2)]*3;o={}
    for n_,L in(('empty',P),('full',P+tab)):
        d=render(L,cam,aon=20,aol=.05,edge=.004,pls=pls);K=q8(np.minimum(d['PL'][0]*1.7,1.25));im=pal_(d,d['v']*.8+.12*K[...,0])*(np.array([.50,.50,.62])+K*np.array([.62,.54,.40]));im[d['e']]=(20,8,14);nm=np.array(d['names']+['']);o[n_]=np.clip(im,0,255).astype(np.uint8);o['p_'+n_]=nm[d['pid']]
    o['tab']=[tuple(float(a) for a in proj(cam,np.array([0,.004,zc(i)]))[:2]) for i in range(n)];o['let']=[tuple(float(a) for a in proj(cam,np.array([.036,.024,zc(i)])+rot(0,0,62)@np.array([.036,.004,0]))[:2]) for i in range(n)];dump('pills',o);cv2.imwrite('/tmp/sm/pills.png',np.concatenate([o['empty'],o['full']],1)[...,::-1])
if __name__=='__main__':
    for k in(sys.argv[1:] or('talk','pills')):globals()[k]()
