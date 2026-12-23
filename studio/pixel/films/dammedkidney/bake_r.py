"""her night corner: indigo majlis sofa, arched window with the moon, brass lantern, rose wool blanket (always clothed, scarf on)"""
import time;t0=time.time()
from bedr import *
which=sys.argv[1:]
def dump(n,o):pickle.dump(o,open(A_+n+'.pkl','wb'));print(n,round(time.time()-t0,1),flush=True)
NIGHT=hx('050c18 0a1626 102238 18304c 224062 2e527a 3e6892 5482aa 749ec0 9cbed6 c8dcea')
INDI=hx('0a0820 140f34 20184c 2e2468 3e3286 5044a2 665cba 8278ce a49ce0 c8c2ee eae8fa')
ROSE=hx('2a0412 4c0a20 741432 9c2246 c2385c de5876 f07e92 faa4ac fcc6c4 fee2dc fff6f2')
PEARL=hx('2a2c40 42465e 5e647e 7c849c 9aa2b6 b6bdcc ced3de e0e4ea eff1f4 fafbfc ffffff')
GOLDP=hx('2a1402 502c06 7c4a0c a86c14 cc9024 e6b240 f6ce66 fce294 fef0c0 fffae4 ffffff')
PLUMD=hx('0c0a1c 181430 242046 342e5e 464076 5a548e 726ca6 9088bc b0aad0 d2cee6 f2f0fa')
SX_=1.10;Z=-.95;AX0,AX1,AY0,AY1=-.70,-.12,.50,1.08    # window: straight part, then a half circle on top
AC_=((AX0+AX1)/2,AY1);AR=(AX1-AX0)/2
def sofa():
    P=[];S0=MT
    P.append((cat(*[rbox(a+.006,b-.006,S0-.16,S0,-.58,.32,.05,4) for a,b in((-SX_,0),(0,SX_))]),None,INDI,'cloth','seat'))
    def back(x0,x1):
        def f(u,v):
            x=lp(x0,x1,u);y=lp(S0-.02,.36,v);e=(1-abs(2*u-1)**6)*(1-abs(2*v-1)**6);b=-.035*np.exp(-(((u-.5)/.05)**2+((v-.55)/.08)**2));return (x,y+.015*np.sin(math.pi*u),-.50+.14*max(0,e)**.45-.10*v+b)
        return grid(f,50,40)
    P.append((cat(*[back(a,a+.725) for a in(-SX_,-SX_+.735,-SX_+1.47)]),None,INDI,'cloth','back'))
    P.append((cat(rbox(-SX_-.1,SX_+.1,FL_+.06,S0-.14,-.70,.30,.03,3)),None,PLUMD,'cloth','sframe'))
    P.append((cat(*[BX(-SX_-.1,SX_+.1,FL_+y,FL_+y+.03,.30,.312) for y in(.16,.36)]),None,GOLDP,'x','piping'))
    for (x,y,a,b,c,p) in((.70,.12,-18,24,10,ROSE),(-.74,.11,-18,-22,-8,GOLDP)):q=rbox(-.18,.18,-.18,.18,-.05,.05,.05,4);P.append((trimesh.Trimesh(np.asarray(q.vertices)@rot(a,b,c).T+np.array([x,y,-.24]),q.faces,process=False),None,p,'cloth','cush%d'%(x>0)))
    return P
def corner():
    P=[(cat(*[BX(-2.4,2.4,FL_-.05,FL_,z,z+.142) for z in np.arange(Z,1.9,.15)]),None,P2['plank'],'wood2','floor')]
    c=[BX(-2.4,AX0,FL_,2.8,Z-.06,Z),BX(AX1,2.4,FL_,2.8,Z-.06,Z),BX(AX0,AX1,FL_,AY0,Z-.06,Z)]
    n=44
    for i in range(n):x=lp(AX0,AX1,i/n);x2=lp(AX0,AX1,(i+1)/n);h=AY1+math.sqrt(max(0,AR**2-((x+x2)/2-AC_[0])**2));c.append(BX(x,x2,h,2.8,Z-.06,Z))
    P.append((cat(*c),None,NIGHT,'wall','wall'));P.append((BX(AX0-.05,AX1+.05,AY0-.05,AY1+AR+.05,Z-.10,Z-.09),None,PEARL,'x','tsky'))
    fr=[]
    for r0,w in((AR+.03,.045),):
        a=np.linspace(0,math.pi,40);pts=[(AC_[0]+r0*math.cos(q),AC_[1]+r0*math.sin(q),Z+.01) for q in a];pts=[(AX1+.03,AY0-.03,Z+.01)]+pts+[(AX0-.03,AY0-.03,Z+.01)];fr+=[cyl(p,q,w*.6,10) for p,q in zip(pts,pts[1:])]
    fr.append(BX(AX0-.10,AX1+.10,AY0-.07,AY0-.02,Z-.04,Z+.09))
    P.append((cat(*fr),None,P2['beam'],'wood3','win'))
    lt=[cyl((AC_[0],AY0,Z-.02),(AC_[0],AY1+AR,Z-.02),.013,8),cyl((AX0,AY1,Z-.02),(AX1,AY1,Z-.02),.013,8)]
    for i in range(1,8):x=lp(AX0,AX1,i/8);lt.append(cyl((x,AY0,Z-.02),(x,AY0+.20,Z-.02),.008,6))
    lt+=[cyl((AX0,AY0+y,Z-.02),(AX1,AY0+y,Z-.02),.009,6) for y in(.07,.14,.20)]
    P.append((cat(*lt),None,P2['beam'],'x','lat'))
    P.append((cat(BX(-2.4,2.4,FL_,FL_+.12,Z,Z+.02),*[BX(-2.4,2.4,y,y+.02,Z,Z+.014) for y in(.385,)]),None,PLUMD,'x','trim'))
    # hanging brass lantern
    lx,ly,lz=.45,1.13,-.55;f=lambda pr,n=8:lathe(pr,n,None,(lx,ly,lz))
    P.append((cat(cyl((lx,ly+.36,lz),(lx,2.8,lz),.006,6),f([(.001,.36),(.02,.33),(.05,.28),(.115,.21),(.125,.19),(.001,.19)]),f([(.001,-.24),(.03,-.22),(.10,-.15),(.115,-.13),(.001,-.13)]),*[cyl((lx+.112*math.cos(a),ly-.14,lz+.112*math.sin(a)),(lx+.112*math.cos(a),ly+.20,lz+.112*math.sin(a)),.009,6) for a in np.arange(8)*math.pi/4],*[cyl((lx+.112*math.cos(a),ly+y,lz+.112*math.sin(a)),(lx+.112*math.cos(a+math.pi/4),ly+y,lz+.112*math.sin(a+math.pi/4)),.006,6) for a in np.arange(8)*math.pi/4 for y in(-.03,.09)]),None,GOLDP,'gloss','lant'))
    P.append((f([(.104,-.13),(.104,.19)],24),None,GOLDP,'flatc','lglass'))
    # small table with a glass of water and tablets-free tray
    tx,tz=.98,.42;P.append((cat(cyl((tx,-.30,tz),(tx,-.265,tz),.22,40),*[cyl((tx+.16*math.cos(a),-.30,tz+.16*math.sin(a)),(tx+.20*math.cos(a),FL_,tz+.20*math.sin(a)),.014) for a in(0.5,2.6,4.7)]),None,GOLDP,'gloss','tab'))
    P.append((lathe([(.034,0),(.042,.12),(.038,.12),(.032,.01),(.001,.01)],24,None,(tx-.05,-.265,tz+.02)),None,NIGHT,'gloss','glass'));P.append((lathe([(.001,0),(.05,0),(.07,.03),(.075,.09),(.045,.14),(.02,.15),(.012,.18),(.001,.18)],28,None,(tx+.09,-.265,tz-.05)),None,ROSE,'gloss','pot'))
    P.append((grid(lambda u,v:(1.9*math.cos(6.2832*u)*v,FL_+.012,.6+1.0*math.sin(6.2832*u)*v),90,24),None,ROSE,'rug','rug'));return P
def blanket(P,k,ph=0.):
    """k 0 = slipped down round her waist, 1 = pulled up to the chin"""
    Zr=(0,0,0);top=lp(.30,.655,k);PQ=dict(P,shL=Zr,shR=Zr,elL=Zr,elR=Zr)
    def f(u,v):
        a=.10+(u-.5)*math.radians(384);w=u;sd=abs(math.sin(a));y=lp(top+.015*math.sin(u*31+ph)-.055*math.exp(-(a/.5)**2)*k,-.03,v);Y_=[-.05,.10,.30,.42,.50,.56,.60,.64]
        rx=np.interp(y,Y_,[.330,.340,.340,.330,.310,.272,.205,.118]);rz=np.interp(y,Y_,[.270,.262,.262,.255,.225,.190,.150,.112]);g=min(1,.15+v*1.6)
        fo=(.014*math.sin(a*6+y*17+ph)+.007*math.sin(a*13-y*26+1.3*ph))*g+.022*w-.012;q=.86;lip=.018*math.exp(-(v/.035)**2)
        return ((rx+fo+lip)*math.copysign(sd**q,math.sin(a)),y,(rz+fo+lip)*math.copysign(abs(math.cos(a))**q,math.cos(a))-.02)
    nu,nv=210,90;m=grid(f,nu,nv);v=np.asarray(m.vertices,float);V=poser(PQ)(v,'b_tee');F=np.asarray(m.faces);vj=(F%nv).max(1)/(nv-1);y=v[F].mean(1)[:,1];s=lambda y:(np.abs((y+.02)%.21-.05)<.017)|(np.abs((y+.02)%.21-.10)<.007)
    b=s(y)|(vj<.045);o=[(trimesh.Trimesh(V,F[~b],process=False),v,ROSE,'cloth','blk'),(trimesh.Trimesh(V,F[b],process=False),v,PEARL,'cloth','blks')]
    r,rv=lowrobe(P);c=np.array(P['root'],float);RV=np.asarray(r.vertices).copy();n=r.vertex_normals;RV=RV-n*.035;F=np.asarray(r.faces);R_=70;row=np.minimum(F//R_,59).min(1);row=row*1.;keep=row<46;b=(np.abs((row)%11-3)<1.3)|(np.abs(row%11-6)<.6)|(row>43)
    o+=[(trimesh.Trimesh(RV,F[~b&keep],process=False),rv,ROSE,'cloth','blk2'),(trimesh.Trimesh(RV,F[b&keep],process=False),rv,PEARL,'cloth','blks2')];return o
def her(P,k,ph=0.):
    P=dict(dict(sc=.97,sx=.88),**P);R=[pose('f_skin',P,SKM,'skin','fskin'),pose('f_hijab',P,PEARL,'cloth','hijab'),armcut('h_skinc',P,SKM,'skin',lambda c:isarm(c)&(c[:,1]<.13)),armcut('m_slv',P,PLUMD,'cloth',lambda c:c[:,1]>-9)]
    m=RAW['b_tee'];v=np.asarray(m.vertices,float);R.append((trimesh.Trimesh(poser(P)(v,'b_tee'),m.faces,process=False),v,PLUMD,'cloth','top'))
    def bib(u,v):
        a=(u-.5)*math.radians(330);sd=abs(math.sin(a));y=lp(.648,.415+.035*sd+.010*math.sin(u*37),v);g=v**.7;Y_=[.36,.42,.48,.53,.57,.60,.63,.65]
        rx=np.interp(y,Y_,[.280,.276,.264,.242,.202,.150,.108,.088]);rz=np.interp(y,Y_,[.186,.186,.182,.168,.145,.120,.104,.096]);f=(.010*math.sin(a*7+y*22)+.006*math.sin(a*15-y*30))*g;q=.80;return ((rx+f)*math.copysign(sd**q,math.sin(a)),y,(rz+f)*math.copysign(abs(math.cos(a))**q,math.cos(a))-.015)
    b=grid(bib,150,44);bv=np.asarray(b.vertices,float);Z0=(0,0,0);R.append((trimesh.Trimesh(poser(dict(P,shL=Z0,shR=Z0,elL=Z0,elR=Z0))(bv,'b_tee'),b.faces,process=False),bv,PEARL,'cloth','bib'))
    m_,v=lowrobe(P);R+=[(m_,v,PLUMD,'cloth','robe'),pose('h_boot',P,GOLDP,'x')];
    if k>.9:R=[q for q in R if q[4] not in('h_skinc','m_slv','bib','top')]
    elif k>.5:R=[q for q in R if q[4] not in('h_skinc','m_slv','top')]
    return R+blanket(P,k,ph)
PLS=[((-1.3,2.0,.6),2.0,.18),((.45,1.13,-.45),1.15,.20),((.2,1.5,2.2),2.3,.35)]    # moon, lantern, front fill
SITW=dict(root=(0,MT+.09,-.14),rroot=(0,0,0),hipL=(-86,0,-6),hipR=(-86,0,6),knL=(84,0,0),knR=(84,0,0),anL=(0,0,0),anR=(0,0,0),waist=(2,0,0),neck=(6,0,0))
HUNCH=dict(SITW,waist=(17,0,0),neck=(16,0,0))
def hands_(P,k):
    c=lp(np.array([0,.10,.24]),np.array([.0,.385,.235]),k);w=np.array(P['waist'][0]);c=c+np.array([0,-.01,.0])+np.array([0,-.035,.085])*float(w)/17*k
    P=hold(P,c+np.array([.050,.01,.0]),'L',dn=.5,down=(-.9,.35,.35));return hold(P,c+np.array([-.050,-.035,.0]),'R',dn=.5,down=(.9,.35,.35))
CW=camera(-9,8,214,(-.02,.46,-.1));CM=camera(-6,6,520,(.0,.56,-.05))
HERID=['fskin','hijab','h_skinc','m_slv','top','robe','bib','h_boot','blk','blks','blk2','blks2']
def lay(d,cam):
    e=d['e'];A=d['PL'][0]*1.35;B_=d['PL'][1]*1.6;F_=d['PL'][2]*1.2;L=np.minimum(.8*A+.7*F_+.9*B_,1.4);nm=np.array(d['names']+['']);p=nm[d['pid']]
    a=pal_(d,.05+.70*d['v']+.24*np.minimum(L,1))*(np.array((.40,.44,.62))+q8(np.minimum(A,1.1))*np.array((.30,.46,.62))+q8(np.minimum(F_,1.1))*np.array((.20,.18,.20))+q8(np.minimum(B_,1.15))*np.array((.84,.50,.14)))
    a[e]=a[e]*.12+np.array([6,5,16]);k=p=='lglass';a[k]=np.array([255,206,96])*(.80+.2*d['v'][k][:,None]);a[k&(np.abs(d['X'][...,1]-1.13)<.07)]=(255,240,176);a[e&k]=(90,50,10)
    return dict(im=np.clip(a,0,255).astype(np.uint8),sky=(p=='tsky')|~d['m'],her=np.isin(p,HERID),face=p=='fskin',A=d['A'].astype(np.float32),X=d['X'].astype(np.float32))
def shot(ps,cam,e=1.,mouth=0.,brow=-.3,gaze=0.,gy=0.,aon=12):
    d=render(ps,cam,aon=aon,aol=.3,edge=.02,pls=PLS);paint(d,o=e,mouth=mouth,brow=brow,who='fskin',bd=False,gaze=gaze,gy=gy);return lay(d,cam)
if __name__=='__main__':
    base=corner()+sofa();o=[]
    PH=lambda i:HUNCH if i>=3 else mix(SITW,HUNCH,i/3)
    if 'pose' in which:pickle.dump([hands_(PH(i),i/3) for i in range(4)],open(A_+'pose.pkl','wb'));print('pose',time.time()-t0,flush=True)
    PO=pickle.load(open(A_+'pose.pkl','rb'))
    if 'test' in which:
        for i in(0,3):o.append(shot(base+her(PO[i],i/3),CW,1 if i==0 else .7,.0 if i==0 else .6,.5 if i==0 else -1.,aon=5));print(time.time()-t0,flush=True)
        cv2.imwrite(HERE+'t/r.png',cv2.resize(np.concatenate([q['im'] for q in o],1)[...,::-1],None,fx=1.8,fy=1.8,interpolation=0))
    sm=lambda q:{k:v for k,v in q.items() if k in('im','sky','her','face')}
    if 'wide' in which:
        for i in range(4):o.append(sm(shot(base+her(PO[i],i/3),CW,1. if i<2 else .8,[0,.3,.7,.5][i],[.5,-.4,-1,-1][i],aon=14)));print(i,time.time()-t0,flush=True)
        for j,(a,b,e,mo) in enumerate(((3,-2,.45,1.),(-2,2,.1,.6))):P=dict(PO[3],waist=(17+a,0,b*.6),neck=(16+a,b*2,0));o.append(sm(shot(base+her(P,1.,1.1*(j+1)),CW,e,mo,-1.,aon=14)));print('s',j,time.time()-t0,flush=True)
        o.append(sm(shot(base+her(PO[0],0),CW,.05,0.,.5,aon=14)))
        f=poser(dict(dict(sc=.97,sx=.88),**PO[3]));mk={k:proj(CW,f(np.array([v],float),'b_tee'))[0,:2].tolist() for k,v in dict(flank=(.115,.17,.05),chest=(.01,.45,.15),belly=(0,.1,.16)).items()};mk['moon']=proj(CW,np.array([[-.50,1.14,Z-.09]]))[0,:2].tolist();mk['lant']=proj(CW,np.array([[.45,1.13,-.55]]))[0,:2].tolist();mk['win']=proj(CW,np.array([[AX0,AY0,Z-.09],[AX1,AY1+AR,Z-.09]]))[:,:2].tolist();print(mk);dump('wide',(o,mk))
    if 'fix2' in which:o,mk=pickle.load(open(A_+'wide.pkl','rb'));o[2]=sm(shot(base+her(PO[2],2/3),CW,.8,.7,-1,aon=14));dump('wide',(o,mk))
