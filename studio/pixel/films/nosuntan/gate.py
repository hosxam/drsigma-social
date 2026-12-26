"""the gut lining in 3D, cut open: food side on top (villus edge with tiny hairs), one big lining cell with the iron gate in its floor, blood underneath, the guard post beside the gate"""
from room import *
G=dict(cell=hx('1c0a26 32143e 4c2058 6a3072 88468c a462a2 bc82b4 d2a2c6 e6c4d8 f4e0ea ffffff'),cell2=hx('14082a 261242 3c205e 54327a 6e4a96 8a66b0 a686c6 c0a8d8 d8cae8 ece4f6 ffffff'),
 nuc=hx('0a0a26 14123e 201c5a 302a7a 443e9a 5c58b6 7a78cc 9c9cde c0c0ec e0e0f8 ffffff'),hair=hx('2a0e2c 4a1c48 6e3064 94487e b86896 d48cac e8b0c4 f4d0dc fce8ee ffffff ffffff'),
 iron=hx('08090e 12151e 1e2430 2e3644 424c5c 5a6676 768394 96a2b0 b8c2cc d8dee4 f6f8fa'),brass=P2['brass'],wall=hx('2a060c 480c14 6a161e 8c242a ac383a c8544e de766a ee9c8c f8c0b0 fee0d4 ffffff'),
 post=hx('0c1a3a 142858 1e3a78 2c5098 406cb4 5c8aca 7ca8dc 9ec4ea c0dcf4 e0f0fa ffffff'),white=P2['white'],red=hx('2c0408 500a12 7a121c a41e26 c83032 e04a42 f06c58 fa9478 fcbca0 fee0cc ffffff'))
BRK=[hx('2c0e0a 48180f 682818 883a22 a45030 bc6842 d0845a e0a27c eec0a0 f8dcc6 fff0e4'),hx('240a0c 3c1412 582018 743024 904434 a85c48 c07860 d4967e e6b8a2 f4d8c8 fff0e8')]
PLS=[((-.5,.9,1.2),1.5,.2),((.45,-.75,.9),.9,.2)]
CO=camera(-9,7,300,(.05,0,0));W,H=400,600
def slab(x0,x1,y0,y1,z0,z1,r):return rbox(x0,x1,y0,y1,z0,z1,r,5)
FY=-.12;GW=.135                                               # floor of the lining, half width of the gate
def scene_(a,guard=True):
    """a: 0 shut .. 1 open (both leaves swing down into the blood)"""
    P=[];R=np.random.default_rng(4)
    for i,(x0,x1) in enumerate(((-.86,-.60),(-.59,-.31),(.31,.58),(.59,.86))):
        P.append((slab(x0,x1,FY,.44,-.26,.02,.05),None,G['cell' if i%2 else 'cell2'],'cloth','cell'));c=(x0+x1)/2;P.append((ball((c,.04,.03),(.070,.088,.030)),None,G['nuc'],'gloss','nuc'))
    # the big cell: a hollow box, open at the front
    P.append((cat(slab(-.30,.30,FY,.44,-.27,-.21,.02),slab(-.30,-.245,FY,.44,-.24,.03,.025),slab(.245,.30,FY,.44,-.24,.03,.025)),None,G['cell'],'cloth','big'));P.append((ball((-.165,.24,-.17),(.062,.075,.045)),None,G['nuc'],'gloss','nuc'))
    # hairs on the food side
    for x in np.arange(-.86,.87,.030):
        for z in(-.20,-.12,-.04,.02):
            if abs(x)<.245 and abs(x)<.05 and z>-.3 and 0:continue
            h=.085+.016*R.random();P.append((cat(cyl((x,.41,z),(x,.43+h,z),.0105,8),ball((x,.43+h,z),(.0108,.0108,.0108))),None,G['hair'],'x','vil'))
    P=[q for q in P if q[4]!='vil']+[(cat(*[q[0] for q in P if q[4]=='vil']),None,G['hair'],'x','vil')]
    P.append((cat(slab(-.30,-.06,.395,.44,-.24,.03,.018),slab(.06,.30,.395,.44,-.24,.03,.018)),None,G['cell'],'cloth','lid'))
    # blood vessel wall far below and behind
    P.append((BX(-1.2,1.2,-1.0,FY-.02,-.42,-.40),None,G['red'],'flatc','blood'));P.append((slab(-1.2,1.2,-1.02,-.72,-.42,.05,.05),None,G['wall'],'cloth','vw'))
    # floor on both sides of the gate + frame
    P.append((cat(slab(-1.2,-GW-.03,FY-.045,FY,-.30,.05,.018),slab(GW+.03,1.2,FY-.045,FY,-.30,.05,.018)),None,G['wall'],'cloth','floor'))
    P.append((cat(slab(-GW-.045,-GW,FY-.075,FY+.05,-.24,.075,.012),slab(GW,GW+.045,FY-.075,FY+.05,-.24,.075,.012),*[ball((s*(GW+.022),FY-.01,.08),(.013,.013,.013)) for s in(-1,1)]),None,G['brass'],'gloss','frame'))
    an=np.radians(82*a)
    for s in(-1,1):
        L=GW-.004;bars=[BX(0,L,-.012,.012,-.20,-.17),BX(0,L,-.012,.012,.03,.06),BX(0,.022,-.012,.012,-.20,.06),BX(L-.022,L,-.012,.012,-.20,.06),BX(0,L,-.004,.004,-.20,.06)]+[cyl((x,.012,-.19),(x,.012,.05),.010,10) for x in np.linspace(.04,L-.04,3)]
        m=cat(*bars);v=np.asarray(m.vertices)*np.array([s,1,1]);v=v*1.;x,y=v[:,0].copy(),v[:,1].copy();th=-s*an;v[:,0]=x*np.cos(th)+y*np.sin(-th)*1.;v[:,1]=x*np.sin(th)+y*np.cos(th);v[:,0]-=0;v+=np.array([-s*GW,FY-.012,0]);f=np.asarray(m.faces);f=f[:,::-1] if s<0 else f
        P.append((flat(trimesh.Trimesh(v,f,process=False)),None,G['iron'],'gloss','leaf'))
    # guard post: a striped sentry box standing on the vessel floor... hangs under the lining, right of the gate
    x0,x1,y0,y1=.30,.52,-.56,FY-.045
    for i in range(7):
        yy0,yy1=lp(y0,y1-.02,i/7),lp(y0,y1-.02,(i+1)/7);P.append((cat(BX(x0,x0+.03,yy0,yy1,-.20,.02),BX(x1-.03,x1,yy0,yy1,-.20,.02)),None,G['red'] if i%2 else G['white'],'x','stripe'))
    # the way out, bricked up
    bx0,bx1,by0,by1=-.60,-.30,-.72,-.40
    for j in range(8):
        for i in range(-1,4):
            a0=max(bx0,bx0+i*.10+.05*(j%2));a1=min(bx1,bx0+(i+1)*.10+.05*(j%2)-.008)
            if a1-a0>.02:P.append((BX(a0,a1,by0+j*.04,by0+j*.04+.034,-.38,-.31+.008*R.random()),None,BRK[(i+j*2)%2],'x','brick'))
    P.append((BX(bx0,bx1,by0,by1,-.38,-.325),None,G['iron'],'x','mort'));P.append((cat(BX(bx0-.035,bx0,by0,by1+.035,-.38,-.27),BX(bx1,bx1+.035,by0,by1+.035,-.38,-.27),BX(bx0-.035,bx1+.035,by1,by1+.035,-.38,-.27)),None,G['brass'],'gloss','dfr'));P.append((BX(bx0+.01,bx1-.01,by1+.055,by1+.125,-.38,-.33),None,P2['leaf'],'flatc','exit'))
    P.append((BX(x0,x1,y0,y1,-.22,-.20),None,G['post'],'x','back'));P.append((cat(BX(x0-.03,x1+.03,y0-.04,y0,-.23,.05),BX(x0-.02,x1+.02,y1-.05,y1,-.22,.035)),None,G['post'],'x','sill'))
    P.append((cat(cyl(((x0+x1)/2,y0,-.09),((x0+x1)/2,y0+.13,-.09),.012),cyl(((x0+x1)/2,y0+.125,-.09),((x0+x1)/2,y0+.145,-.09),.055,24)),None,G['brass'],'gloss','stool'));return P
def cap(P0,R):
    """a guard's peaked cap"""
    pr=[(0,.052),(.045,.050),(.066,.034),(.068,.022),(.048,.012),(.046,-.010),(0,-.010)];th=np.linspace(0,2*np.pi,48,endpoint=False);top=loft([np.stack([r*np.cos(th),np.full(48,y),r*np.sin(th)],1) for r,y in pr[::-1]]);vis=grid(lambda u,v:((.050+.030*v*np.sin(u*np.pi))*np.cos(np.pi*u),-.006-.016*v,(.046+.040*v)*np.sin(np.pi*u)),20,6)
    f=lambda m:trimesh.Trimesh(np.asarray(m.vertices)@R.T+P0,m.faces,process=False);return [(f(top),None,G['post'],'gloss','cap'),(f(cat(vis,cyl((0,-.002,0),(0,.010,0),.0475,32))),None,P2['dark'],'gloss','capv'),(f(ball((0,.030,.056),(.013,.013,.006))),None,G['brass'],'gloss','badge')]
def hep(a=0.,hat=True):
    """hepcidin: a small folded hairpin of 25 beads, with four cross links; wears the cap"""
    n=25;P=[]
    for i in range(n):
        u=i/(n-1);s=-1 if u<.5 else 1;k=abs(u-.5)*2;P.append((s*(.030+.016*np.sin(k*9))*min(1,(k+.05)*5),-.105*k+.045+(.012*np.sin(i*2.)),.020*np.sin(i*1.7+s)))
    P=np.array(P);C=dict(a=hx('02201e 04383a 085458 0e7478 1a969a 34b6b4 5ed0c8 90e4da c0f4ea e6fcf6 ffffff'),b=hx('3a2404 5e3e08 8a600e b48418 d8a82c f0c850 fadf84 fef0b4 fffae0 ffffff ffffff'));R=rot(0,a,0)
    o=[(cat(*[ball(p@R.T,(.0185,)*3) for i,p in enumerate(P)]),None,C['a'],'gloss','hep'),(cat(*[cyl(P[i]@R.T,P[n-1-i]@R.T,.007,8) for i in(2,5,8,10)]),None,C['b'],'gloss','link')]
    return o+(cap(np.array([0,.078,0]),rot(4,a,6)) if hat else [])
def fin(d,back=(0,0,0)):
    e=d['e'];M=[np.minimum(a*g,1.3) for a,g in zip(d['PL'],(1.6,1.2))];b=pal_(d,d['v'])*np.array([.56,.54,.66])+pal_(d,.24+.6*d['v']+.2*np.minimum(M[0],1))*q8(M[0])*np.array([.56,.50,.42])+pal_(d,.2+.6*d['v'])*q8(M[1])*np.array([.34,.24,.26]);nm=np.array(d['names']+[''])[d['pid']];k=nm=='blood';b[k]=0;im=np.clip(b,0,255);im[e]=(16,6,18);return im.astype(np.uint8),nm
def wallshot(a,aon=12):
    d=render(scene_(a),CO,w=W,h=H,aon=aon,aol=.22,edge=.014,pls=PLS);im,nm=fin(d);return dict(im=im,m=d['m']&(nm!='blood')&(nm!=''),blood=nm=='blood',food=nm=='',inn=nm=='big',z=d['z'].astype(np.float32),leaf=nm=='leaf',post=nm=='back')
def small(parts,cam,w,h,aon=12):d=render(parts,cam,w=w,h=h,aon=aon,aol=.05,edge=.008,pls=[((-.4,.7,.8),1.2,.25),((.5,-.2,.8),.8,.2)]);im,nm=fin(d);return im,d['m']
def bake():
    o=dict(gate=[wallshot(a) for a in np.linspace(0,1,8)]);pj=lambda q:tuple(float(a) for a in proj(CO,np.array([q],float),W,H)[0,:2])
    o['pt']=dict(gate=pj((0,FY,0)),mouth=pj((0,.47,0)),post=pj((.41,-.33,0)),seat=pj((.41,-.40,-.06)),top=pj((0,.40,0)),under=pj((0,FY-.12,0)),floor=pj((0,-.70,0)))
    cs=camera(-10,7,300,(0,0,0));cb=camera(-6,5,900,(0,.01,0));o['hep']=[small(hep(a),cs,70,80) for a in np.linspace(-30,30,7)];o['hepB']=[small(hep(a),cb,220,260) for a in np.linspace(-30,30,9)];o['cap']=small(cap(np.zeros(3),rot(4,12,8)),cs,70,50)
    # beads of iron: rough, rust coloured lumps
    IR=hx('1a0602 38100a 5e1e0c 8a3410 b45016 d87222 f09640 fab868 fed69a fff0cc ffffff');bd=[]
    for i in range(4):
        m=trimesh.creation.icosphere(3);v=np.asarray(m.vertices);v=v*(1+.10*vn(v,2.2,30+i))[:,None]*.024;bd.append([small([(trimesh.Trimesh(v*k,m.faces,process=False),None,IR,'gloss','b')],cs,s,s,8) for k,s in((.75,16),(1.,20),(1.7,32),(3.4,60))])
    o['bead']=bd;o['pt']['exit']=pj((-.45,-.335,-.33));o['pt']['brick']=pj((-.45,-.56,-.32))
    # crumbs of food with iron in them
    fd=[]
    for i,pl in enumerate((hx('1c0a08 32140e 4a2016 643020 80442c 9a5c3c b27852 c8966e dcb692 eed6ba fcf0e0'),P2['leaf'],hx('240806 420f0a 641c10 86301a a84628 c4603c d87e58 e89e7a f4bea0 fcdcc8 fff2e8'))):
        m=trimesh.creation.icosphere(4);v=np.asarray(m.vertices);v=v*(1+.22*vn(v,1.2,80+i)+.05*vn(v,6,60+i))[:,None]*np.array([(.052,.050,.05),(.080,.040,.05),(.060,.052,.05)][i]);r=np.random.default_rng(i);q=v[r.integers(0,len(v),60)];q=q[q[:,2]>.02][:6];fd.append(small([(trimesh.Trimesh(v,m.faces,process=False),None,pl,'cloth','f')]+[(ball(p,(.017,)*3),None,IR,'gloss','b') for p in q],cs,70,60))
    o['food']=fd;return o
if __name__=='__main__':
    if sys.argv[1]=='t':
        a=wallshot(0,4)['im'];b=wallshot(1,4)['im'];h_=small(hep(0),camera(-6,5,900,(0,.01,0)),220,260,6)[0];c=np.zeros((H,220,3),np.uint8);c[:260]=h_;cv2.imwrite(HERE+'t/gate.png',cv2.resize(np.concatenate([a,b,c],1)[...,::-1],None,fx=2,fy=2,interpolation=0))
    else:pickle.dump(bake(),open(A_+'gate.pkl','wb'),4)
