"""her living room, late afternoon: sage wall, wine sofa, blue scarf, mustard dress, tea"""
import time;t0=time.time()
from bedr import *
which=sys.argv[1:]
def dump(n,o):pickle.dump(o,open(A_+n+'.pkl','wb'));print(n,round(time.time()-t0,1),flush=True)
SAGE=hx('0c1610 16261a 223827 304c36 406248 54785c 6c9072 88a88a a6c0a4 c6d8c2 e6f0e0')
WINE=hx('16040c 2a0816 420e22 5c1630 762040 902e50 aa4464 c2647e d88c9e ecb8c2 fae2e4')
SKYB=hx('0e1c38 1a3054 284872 386292 4c7eb0 669ac8 86b4da a6cce8 c4e0f2 e0f0fa ffffff')
MUST=hx('2a1402 4a2606 6e3c0a 945610 b87418 d49428 e8b244 f6cc6a fce29a fff2ca ffffee')
CREAM_=PL_['linen'];OAK=hx('1a0c06 301808 4a280e 663a16 845020 a26a2e bc8644 d2a264 e4be88 f2dab0 fcf0d8')
SX_=1.02
def sofa():
    P=[];S0=MT
    P.append((cat(rbox(-SX_,-.005,S0-.17,S0,-.56,.30,.05,4),rbox(.005,SX_,S0-.17,S0,-.56,.30,.05,4)),None,WINE,'cloth','seat'))
    def back(x0,x1):
        def f(u,v):
            x=lp(x0,x1,u);y=lp(S0-.02,.42,v);e=(1-abs(2*u-1)**6)*(1-abs(2*v-1)**6);b=.0
            for bx in(.28,.72):b-=.030*np.exp(-(((u-bx)/.05)**2+((v-.55)/.07)**2))
            return (x,y+.02*np.sin(math.pi*u),-.50+.13*max(0,e)**.45-.10*v+b)
        return grid(f,60,44)
    P.append((cat(back(-SX_,-.005),back(.005,SX_)),None,WINE,'cloth','back'))
    P.append((cat(rbox(-SX_-.16,SX_+.16,FL_+.10,S0-.15,-.66,.28,.03,3),rbox(-SX_-.02,SX_+.02,S0-.2,.40,-.74,-.60,.04,3)),None,WINE,'cloth','sframe'))
    arm=lambda s:cat(rbox(min(s*SX_,s*(SX_+.20)),max(s*SX_,s*(SX_+.20)),FL_+.10,.10,-.68,.32,.06,4),cyl((s*(SX_+.10),.10,-.68),(s*(SX_+.10),.10,.335),.115,28))
    P.append((cat(arm(-1),arm(1)),None,WINE,'cloth','arms'))
    P.append((cat(*[cyl((sx*(SX_+.08),FL_+.11,z),(sx*(SX_+.10),FL_,z),.028) for sx in(-1,1) for z in(-.58,.22)]),None,P2['brass'],'gloss','legs'))
    q=rbox(-.17,.17,-.17,.17,-.05,.05,.05,4);R=rot(-18,24,12);P.append((trimesh.Trimesh(np.asarray(q.vertices)*np.array([1,1,1.1])@R.T+np.array([.66,.11,-.26]),q.faces,process=False),None,SKYB,'cloth','cush'))
    q=rbox(-.16,.16,-.16,.16,-.05,.05,.05,4);R=rot(-20,-20,-10);P.append((trimesh.Trimesh(np.asarray(q.vertices)@R.T+np.array([-.72,.10,-.26]),q.faces,process=False),None,OAK,'cloth','cush2'))
    return P
def living():
    Z=-.95;P=[(cat(*[BX(-2.4,2.4,FL_-.05,FL_,z,z+.142) for z in np.arange(Z,1.9,.15)]),None,OAK,'wood2','floor'),(BX(-2.4,2.4,FL_-.08,FL_-.02,Z,1.9),None,P2['dark'],'x','gap')]
    wx0,wx1,wy0,wy1=-1.45,-.52,.50,1.62
    P.append((cat(BX(-2.4,wx0,FL_,2.8,Z-.06,Z),BX(wx1,2.4,FL_,2.8,Z-.06,Z),BX(wx0,wx1,FL_,wy0,Z-.06,Z),BX(wx0,wx1,wy1,2.8,Z-.06,Z)),None,SAGE,'wall','wall'))
    P.append((BX(wx0-.02,wx1+.02,wy0-.02,wy1+.02,Z-.09,Z-.08),None,CREAM_,'x','tsky'))
    fr=[BX(wx0-.05,wx0,wy0-.05,wy1+.05,Z-.05,Z+.03),BX(wx1,wx1+.05,wy0-.05,wy1+.05,Z-.05,Z+.03),BX(wx0-.05,wx1+.05,wy1,wy1+.05,Z-.05,Z+.03),BX(wx0-.09,wx1+.09,wy0-.06,wy0,Z-.05,Z+.08),BX((wx0+wx1)/2-.012,(wx0+wx1)/2+.012,wy0,wy1,Z-.05,Z-.02),BX(wx0,wx1,1.10,1.124,Z-.05,Z-.02)]
    P.append((cat(*fr,BX(-2.4,2.4,FL_,FL_+.12,Z,Z+.02),*[BX(-2.4,2.4,y,y+.022,Z,Z+.014) for y in(.40,)] ),None,CREAM_,'x','win'))
    cur=lambda a,b:grid(lambda u,v:(lp(a,b,u)+.012*np.sin(v*7+u*20),lp(-.60,1.80,v),Z+.075+.028*np.sin(u*30)+.012*np.sin(u*14+v*3)),90,20);P.append((cat(cur(-1.95,-1.42),cur(-.56,-.20)),None,MUST,'cloth','cur'));P.append((cyl((-2.,1.82,Z+.08),(-.10,1.82,Z+.08),.016),None,P2['brass'],'gloss','rail'))
    # round mirror-like picture: a desert road, and a small one
    P.append((loft([np.stack([.62+r*np.sin(a_),1.22+r*np.cos(a_),np.full(60,z)],1) for a_ in[np.linspace(0,2*np.pi,60,endpoint=False)] for r,z in((.26,Z),(.26,Z+.03),(.235,Z+.035),(.225,Z+.02))]),None,P2['brass'],'gloss','rim'))
    P.append((loft([np.stack([.62+r*np.sin(a_),1.22+r*np.cos(a_),np.full(60,z)],1) for a_ in[np.linspace(0,2*np.pi,60,endpoint=False)] for r,z in((.228,Z+.018),(.001,Z+.018))]),None,CREAM_,'x','pic'))
    # side table with lamp
    tx,tz=1.52,-.35;P.append((cat(cyl((tx,-.16,tz),(tx,-.12,tz),.24,40),cyl((tx,FL_,tz),(tx,-.14,tz),.022),cyl((tx,FL_,tz),(tx,FL_+.025,tz),.17,32)),None,OAK,'wood3','stab'))
    P.append((lathe([(.001,0),(.08,0),(.10,.05),(.085,.13),(.03,.19),(.016,.30),(.001,.30)],32,None,(tx,-.12,tz)),None,SKYB,'gloss','lbase'));P.append((lathe([(.17,.26),(.11,.50),(.001,.50)],36,None,(tx,-.12,tz)),None,P2['shade'],'x','lshade'))
    P.append((grid(lambda u,v:(1.75*math.cos(6.2832*u)*v,FL_+.012,.55+1.0*math.sin(6.2832*u)*v),90,24),None,CREAM_,'rug','rug'))
    return P
def cupmesh(c,tilt=0.,az=0.,sau=True):
    R=rot(tilt*math.cos(az),0,tilt*math.sin(az));f=lambda m,d=(0,0,0):trimesh.Trimesh((np.asarray(m.vertices)*CS+np.array(d))@R.T+np.array(c),m.faces,process=False)
    cup=lathe([(.001,0),(.028,0),(.030,.008),(.044,.030),(.052,.072),(.049,.072),(.041,.034),(.001,.030)],36);tea=lathe([(.0482,.062),(.001,.062)],30)
    a=np.linspace(-1.35,1.35,14);h=cat(*[cyl((.047+.026*math.cos(a[i]),.040+.024*math.sin(a[i]),0),(.047+.026*math.cos(a[i+1]),.040+.024*math.sin(a[i+1]),0),.0055,8) for i in range(13)])
    o=[(f(cat(cup,h)),None,CREAM_,'gloss','cup'),(f(tea),None,OAK,'gloss','tea'),(f(lathe([(.0525,.050),(.0535,.050),(.0535,.058),(.0525,.058)],36)),None,WINE,'x','band')]
    if sau:s=lathe([(.001,0),(.045,0),(.088,.016),(.090,.020),(.045,.006),(.001,.006)],40);o.append((trimesh.Trimesh(np.asarray(s.vertices)*CS+np.array(c)-np.array([0,.012,0]),s.faces,process=False),None,CREAM_,'gloss','sau'))
    return o
def her(P,cup=True,c=None,tilt=0,az=0):
    P=dict(dict(sc=.97,sx=.88),**P);R=[pose('f_skin',P,SKM,'skin','fskin'),pose('f_hijab',P,SKYB,'cloth','hijab'),armcut('h_skinc',P,SKM,'skin',lambda c:isarm(c)&(c[:,1]<.13)),armcut('m_slv',P,MUST,'cloth',lambda c:c[:,1]>-9)]
    m=RAW['b_tee'];v=np.asarray(m.vertices,float);R.append((trimesh.Trimesh(poser(P)(v,'b_tee'),m.faces,process=False),v,MUST,'cloth','top'))
    def bib(u,v):
        a=(u-.5)*math.radians(330);sd=abs(math.sin(a));y=lp(.648,.395+.035*sd+.010*math.sin(u*37),v);g=v**.7;Y_=[.36,.42,.48,.53,.57,.60,.63,.65]
        rx=np.interp(y,Y_,[.300,.296,.284,.262,.222,.165,.112,.088]);rz=np.interp(y,Y_,[.196,.196,.192,.178,.150,.122,.104,.096])
        f=(.010*math.sin(a*7+y*22)+.006*math.sin(a*15-y*30))*g;q=.80;return ((rx+f)*math.copysign(sd**q,math.sin(a)),y,(rz+f)*math.copysign(abs(math.cos(a))**q,math.cos(a))-.015)
    b=grid(bib,170,50);bv=np.asarray(b.vertices,float);Z0=(0,0,0);R.append((trimesh.Trimesh(poser(dict(P,shL=Z0,shR=Z0,elL=Z0,elR=Z0))(bv,'b_tee'),b.faces,process=False),bv,SKYB,'cloth','bib'))
    m_,v=lowrobe(P);R+=[(m_,v,MUST,'cloth','robe'),pose('h_boot',P,CREAM_,'x')]
    if cup:R+=cupmesh(c,tilt,az)
    return R
PLS=[((-1.0,1.9,1.6),2.0,.30),((1.50,.30,-.15),1.1,.25),((.0,1.4,2.2),2.4,.35)]    # window light, lamp, front fill
SITW=dict(root=(0,MT+.09,-.16),rroot=(0,0,0),hipL=(-86,0,-6),hipR=(-86,0,6),knL=(84,0,0),knR=(84,0,0),anL=(0,0,0),anR=(0,0,0),waist=(-4,0,0),neck=(6,0,0))
CS=1.28
CUP=np.array([.0,.215,.235])
def hands_(P,c=CUP):
    c=np.asarray(c,float);P=hold(P,c+np.array([.082,-.024,-.004]),'L',dn=.5,down=(-.55,.16,.80));return hold(P,c+np.array([-.082,-.024,-.004]),'R',dn=.5,down=(.55,.16,.80))
CW=camera(-9,9,285,(.10,.33,-.1));CC=camera(-10,20,760,(0,.25,.2));CF=camera(-8,3,900,(0,.715,-.15))
HERID=['fskin','hijab','h_skinc','m_slv','top','robe','bib','h_boot','cup','tea','band','sau']
def lay(d,cam):
    e=d['e'];A=d['PL'][0]*1.3;B_=d['PL'][1]*1.5;F_=d['PL'][2]*1.2;L=np.minimum(A+.6*F_+.8*B_,1.4)
    a=pal_(d,.06+.70*d['v']+.24*np.minimum(L,1))*(np.array((.50,.47,.62))+q8(np.minimum(A,1.1))*np.array((.66,.55,.38))+q8(np.minimum(F_,1.1))*np.array((.16,.15,.17))+q8(np.minimum(B_,1.1))*np.array((.60,.32,.12)))
    a[e]=a[e]*.12+np.array([10,5,12]);nm=np.array(d['names']+['']);p=nm[d['pid']]
    return dict(im=np.clip(a,0,255).astype(np.uint8),sky=(p=='tsky')|~d['m'],her=np.isin(p,HERID),hand=np.isin(p,['h_skinc','cup','tea','band','sau']),cup=np.isin(p,['cup','tea','band','sau']),face=p=='fskin',pic=p=='pic',A=d['A'].astype(np.float32),X=d['X'].astype(np.float32))
def shot(ps,cam,e=1.,mouth=0.,brow=-.3,gaze=0.,gy=0.,aon=12,pf=True):
    d=render(ps,cam,aon=aon,aol=.3,edge=.02 if cam['ppm']<500 else .008,pls=PLS);pf and paint(d,o=e,mouth=mouth,brow=brow,who='fskin',bd=False,gaze=gaze,gy=gy);return lay(d,cam)
if __name__=='__main__':
    base=living()+sofa()
    if 'test' in which:
        P=hands_(SITW);pickle.dump(P,open(A_+'pose.pkl','wb'));o=[]
        from facep import paint as FP
        for cam in(CW,CC,CF):
            q=shot(base+her(P,True,CUP),cam,aon=6,pf=cam is not CF);o.append(FP(q['im'],q['A'],q['face'],worry=.5) if cam is CF else q['im']);print(time.time()-t0,flush=True)
        cv2.imwrite(HERE+'tmp/r.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=1.6,fy=1.6,interpolation=0))

    P=pickle.load(open(A_+'pose.pkl','rb')) if os.path.exists(A_+'pose.pkl') else hands_(SITW)
    RT=[(0,0,(0,0,0))]+[(11,a,(.006*math.cos(a),.010*(i%2),.004)) for i,a in enumerate((0.,2.4,4.4,1.3))]
    sm=lambda o:{k:v for k,v in o.items() if k not in('X',)}
    if 'wide' in which:
        o=[]
        for i,(tl,az,d) in enumerate(RT[:4]):q=sm(shot(base+her(P,True,CUP+np.array(d),tl,az),CW,1. if i!=2 else 1.,.0,-.3 if i==0 else -1.));q.pop('A') if i else 0;o.append(q);print(i,time.time()-t0,flush=True)
        q=sm(shot(base+her(P,True,CUP),CW,0.));q.pop('A');o.append(q)
        f=poser(dict(dict(sc=.97,sx=.88),**P));mk={k:proj(CW,f(np.array([v],float),n))[0,:2].tolist() for k,v,n in(('heart',(.010,.47,.09),'b_tee'),('neck',(0,.615,.05),'f_skin'),('brain',(0,.80,.0),'f_skin'),('elL',(.295,.31,0),'h_skinc'),('elR',(-.295,.31,0),'h_skinc'),('waist',(0,.12,.05),'b_tee'))};mk['cup']=proj(CW,CUP[None]+np.array([0,.09,0]))[0,:2].tolist();print(mk);dump('wide',(o,mk))
    if 'cup' in which:dump('cup',[sm(shot(base+her(P,True,CUP+np.array(d)*.8,tl*.8,az),CC)) for tl,az,d in RT])
    if 'face' in which:dump('face',sm(shot(base+her(P,True,CUP),CF,pf=False,aon=18)))
    for n in('wide','cup','face'):
        if n in which:
            o=pickle.load(open(A_+n+'.pkl','rb'));o=o[0] if n=='wide' else o if n=='cup' else [o];cv2.imwrite(HERE+'tmp/%s.png'%n,cv2.resize(np.concatenate([q['im'] for q in o[:3]],1)[...,::-1],None,fx=1.6,fy=1.6,interpolation=0))
