"""her: face (yellow eyes painted live) and the night ward, from two finished films with new colours and cameras"""
import sys,pickle,numpy as np;W_=sys.argv[1];ARG=list(sys.argv);Q='/home/claude/px/vid/greenflood/'
h=lambda s:np.array([[int(c[i:i+2],16) for i in(0,2,4)] for c in s.split()],float)
HJ=h('240614 400c22 621632 862444 a83a58 c25670 d67a8e e6a0ae f2c4cc fae4e6 ffffff')
if W_=='face':
    sys.argv=['x'];sys.path.insert(0,'/home/claude/px/vid/dammedkidney');import bake_face as B,geope;from geope import *
    geope.TUc=h('14101e 221a34 34284c 483a66 5e4e80 76669a 9082b2 aea2c8 cac2dc e6e0ee f8f6fa');GN=h('101c30 1c3048 2c4864 406482 5a82a0 78a0ba 9abcd0 bcd6e2 d8eaf0 eef8fa ffffff');o=[]
    for i in range(4):
        q=i/3*.6;d=fix(sprite([('skinf','.','skin','skin'),('hijab','.',HJ,'x'),(D+'tunic.glb','.',GN,'skin',drape)],300,520,ext=.33,cen=(-.004,.700,0),yaw=-9,pitch=3,aon=16,deform=lambda v,n:B.hijab(B.jaw(v,q,n),n)));o.append(dict(im=d['im'],m=d['m'],face=d['face'],P=d['P'].astype(np.float32)))
    pickle.dump(o,open(Q+'a/face.pkl','wb'))
    d=sprite([('skinf','.','skin','skin'),('hijab','.',HJ,'x'),(D+'tunic.glb','.',GN,'skin',drape)],300,520,ext=.66,cen=(0,.560,0),yaw=0,pitch=-4,aon=12,deform=lambda v,n:hijab(v,n));d=fix(d);pickle.dump(dict(im=d['im'],m=d['m'],face=d['face'],P=d['P'].astype(np.float32)),open(Q+'a/bust.pkl','wb'));show([dict(im=o[0]['im'],m=o[0]['m']),dict(im=d['im'],m=d['m'])],Q+'t/face.png',k=1)
else:
    sys.argv=['x'];sys.path.insert(0,'/home/claude/px/vid/yellowwater');import bk_ward as B;from bk_ward import *
    G.update(green=HJ,slate=h('1c3044 2c4860 40627c 5a7e98 789ab0 98b4c6 b6cdd8 d0e0e8 e6f0f4 f6fbfc ffffff'),mint=h('140a24 20123a 2e1c50 402a68 543c82 6c529a 886eb0 a690c8 c4b2dc e2d6ee f8f4fc'),blan=h('061226 0c2044 143266 1e488a 2e62ac 467eca 6a9ade 94b8ea bcd4f4 e0ecfa ffffff'),cream=h('2a2438 443c56 625a76 827a96 a29ab2 bcb6ca d2cedc e4e2ea f2f0f6 fcfcfe ffffff'))
    def her(P):
        """loose hospital gown: own soft shape, not the body shell. wide sleeves, sloping shoulders, scarf falling over the upper chest"""
        P=dict(dict(sc=.97,sx=.88),**P);f=poser(P);S_=G['slate'];th=np.linspace(0,2*np.pi,120,endpoint=False);R=[pose('f_skin',P,SKM,'skin','fskin'),armcut('f_hijab',P,G['green'],'cloth',lambda c:c[:,1]>.640),armcut('h_skinc',P,SKM,'skin',lambda c:isarm(c)&(c[:,1]<.09))];R[1]=R[1][:4]+('hijab',)
        def body_(ys,rx,rz,amp,nm,pal,cz=-.015,hem=0.):
            r=[]
            for y in ys:
                k=ss_(np.array(-y),-ys[0],-ys[-1]);fo=amp(y)*(.55*np.sin(th*9+3.*y+1.1*np.sin(th*2))+.45*np.sin(th*15-5*y+.8*np.sin(th*3)));a,b=rx(y)+fo,rz(y)+fo;r.append(np.stack([a*np.sin(th),y+hem*k*(.5+.5*np.cos(th*2+.4))*-1.+hem*.25*k*np.sin(th*7),b*np.cos(th)+cz],1))
            m=loft(r);v=np.asarray(m.vertices,float);return (trimesh.Trimesh(f(v,'x'),m.faces,process=False),v,pal,'cloth',nm)
        I=lambda xs,vs:(lambda y:float(np.interp(y,xs,vs)))
        poser0=f;f=lambda v,n:poser0(np.where((np.abs(v[:,:1])>9),v,v),'b_tee')
        R.append(body_(np.linspace(.600,-.02,90),I([-.3,0,.15,.30,.42,.50,.545,.575,.600],[.205,.190,.176,.166,.158,.146,.122,.092,.062]),I([-.3,0,.15,.30,.42,.50,.56,.600],[.180,.168,.158,.146,.134,.116,.092,.064]),I([-.3,.1,.35,.48,.6],[.013,.011,.008,.004,.0]),'robe',S_))
        def sleeve(s):
            q=poser0(np.array([[.105*s,.500,-.020],[.165*s,.470,-.025],[.295*s,.31,-.03],[.345*s,.195,-.012],[.376*s,.118,.0]]),'h_skinc');q[0]=poser0(np.array([[.085*s,.490,-.02]]),'b_tee')[0];q[1]=.55*q[1]+.45*poser0(np.array([[.142*s,.455,-.015]]),'b_tee')[0]
            from scipy.interpolate import CubicSpline
            l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))];u=np.linspace(0,1,80);C=CubicSpline(l/l[-1],q)(u);T_=np.gradient(C,axis=0);T_/=np.linalg.norm(T_,axis=1,keepdims=True);a=np.cross(T_,[.1,.2,.97]);a/=np.linalg.norm(a,axis=1,keepdims=True);b=np.cross(T_,a);t=np.linspace(0,2*np.pi,72,endpoint=False);r=[]
            for i in range(80):
                w=u[i];rr=np.interp(w,[0,.12,.35,.6,.85,1],[.052,.063,.064,.062,.056,.050]);fo=.0055*np.sin(w*46+2.2*np.sin(t+s)+1.5*np.sin(t*2))*np.interp(w,[0,.2,.45,.62,.8,1],[.2,.5,1.2,1.5,.8,.3])+.005*np.sin(t*5+w*7)*np.interp(w,[0,.3,1],[0,.6,1.4]);z=(rr+fo)[:,None];ring=C[i]+z*(np.cos(t)[:,None]*a[i]+np.sin(t)[:,None]*b[i]);ring[:,1]-=.012*np.sin(np.pi*w)*(ring[:,1]<C[i,1]);r.append(ring)
            m=loft(r);v=np.zeros((len(m.vertices),3));v[:,1]=.3;v[:,0]=.3*s;return (m,v,S_,'cloth','slv')
        R+=[sleeve(-1),sleeve(1)]
        R.append(body_(np.linspace(.682,.500,46),I([.500,.53,.56,.59,.625,.655,.682],[.172,.158,.136,.112,.090,.078,.070]),I([.500,.53,.56,.59,.625,.655,.682],[.142,.134,.122,.110,.098,.090,.080]),I([.5,.55,.62,.68],[.0065,.005,.002,0.]),'bib',G['green'],-.012,.030));return R
    B.her=her
    CW=camera(17,15,226,(.0,.33,-.45));CF=camera(13,9,400,(.0,.50,-.55));aon=4 if 'q' in ARG else 13;base=wroom()+wbed();o={}
    H=lambda n,a,b=0.,c=0.:dict(SITW,neck=(n,c,a),waist=(56+b,0,0))
    HP=hold(SITW,np.array([.10,.165,.05]),'L',down=(-.75,-.1,.6));HP=hold(HP,np.array([-.085,.20,.06]),'R',down=(.75,-.1,.6))
    for s_ in('L','R'):HP['tw'+s_]=HP['tw'+s_]+(175 if s_=='L' else -175)
    SITW.update({k:HP[k] for k in('shL','shR','elL','elR','twL','twR')})
    for n,P,C,e,br in(('a',H(9,0),CW,.95,-.8),('b',H(9,0),CW,.0,-.8),('c',H(27,8,5),CW,.35,-.5),('d',H(29,9,6),CW,.0,-.5),('f',H(12,4,1),CF,.9,-.8),('g',H(12,4,1),CF,.0,-.8)):
        o[n]=shot2(base+quiltw(P,-.10)+her(P),C,e,.1,br,aon);print(n,flush=True)
        o[n]['pt']={k:tuple(float(z) for z in proj(C,poser(dict(dict(sc=.97,sx=.88),**P))(np.array([v],float),'b_tee'))[0,:2]) for k,v in dict(ribs=(-.075,.36,.10),head=(0,.78,.05)).items()}
    Q='/home/claude/px/vid/greenflood/';pickle.dump(o,open(Q+('t/wq.pkl' if 'q' in ARG else 'a/ward.pkl'),'wb'));add=lambda q,**k:np.clip(sum(q[a].astype(float)*b for a,b in k.items()),0,255).astype(np.uint8)
    print([o[k]['pt'] for k in('a','f')]);cv2.imwrite(Q+'t/ward.png',np.concatenate([add(o[k],n=1,l=1) for k in('a','c','f')]+[add(o['a'],d=1,w=1)],1)[...,::-1])
