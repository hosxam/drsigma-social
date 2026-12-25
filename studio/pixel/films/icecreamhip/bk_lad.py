from ice import *
from scipy.optimize import minimize
T_='t' in sys.argv;AO=5 if T_ else 16
def W1(n,o):
    if not T_:pickle.dump(o,open(A_+n+'.pkl','wb'))
    print(n,round(time.time()-t0,1),flush=True)
def show_(L,n,bg=None,k=1.2):
    o=[]
    for q in L:
        a=np.full((520,300,3),(110,150,190),np.uint8) if bg is None else bg.copy()
        for s in (q if isinstance(q,list) else [q]):paste(a,s)
        o.append(a)
    cv2.imwrite(HERE+f't/{n}.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=k,fy=k,interpolation=0))
def close():
    o={};h=fist();c=np.array([.78,1.15,.34]);T=lambda v:v+c;a=np.radians(20);R=np.array([[np.cos(a),-np.sin(a),0],[np.sin(a),np.cos(a),0],[0,0,1]]);pv=np.array([.78,-.05,.34]);v=(np.asarray(h.vertices)-pv)@np.array(nview(0,0)).T;cam=camera(-60,4,112,(.6,.55,.3));Rc=cam['R'];v=(v@Rc.T@R.T@Rc)+pv;h=trimesh.Trimesh(v,h.faces,process=False)
    K_=dict(aon=AO,aol=.5,edge=.05);s=[(h,None,SKC,'skin','skin')]
    o['hand']=grab(render(s+iparts(T,scoop=False,R=.50,L=2.7),cam,**K_));o['scoop']=grab(render(iparts(T,cone=False),cam,**K_));o['cone']=grab(render(iparts(T,scoop=False,R=.50,L=2.7),cam,**K_))
    m=trimesh.creation.icosphere(5);v=np.asarray(m.vertices);f=m.faces[(m.triangles_center@np.array([-.62,.70,-.40])>.10)];b=trimesh.Trimesh(np.r_[v*.70,v*.665],np.r_[f,f[:,::-1]+len(v)],process=False);b.vertices=np.asarray(b.vertices)+[0,.37,0];u=np.array([-.66,.75,0]);b=cat(b,cyl(tuple(u*.68+[0,.37,0]),tuple(u*1.0+[0,.37,0]),.10,30),cyl(tuple(u*.98+[0,.37,0]),tuple(u*2.6+[0,.37,0]),.135,30))
    cam0=camera(0,0,112,(0,-.6+.0,0));o['bowl']=grab(render([(b,None,Q['steel'],'gloss','bowl')],cam0,**K_));o['rim']=proj(cam,T(np.array([[0,0,0.]]*2)))[0,:2];o['rim0']=proj(cam0,np.array([[0,0,0.]]*2))[0,:2];o['ppm']=112
    W1('close',o);show_([[o['hand'],o['scoop']],[o['cone']],[o['bowl']]],'close')
# ------------------------------------------- walking with the cone
P0=np.array([-.432,.030,.018]);FD=np.array([-.52,-.85,0]);FD/=np.linalg.norm(FD);LD=np.array([-FD[1],FD[0],0])*-1.   # along the closed fist, thumb side
LD=np.array([-.85,.52,0]) if (np.array([-.85,.52,0])@LD)>0 else np.array([-.85,.52,0]);LD/=np.linalg.norm(LD);HC_=P0+np.array([0,0,.026])
def fullP(P):return dict(dict(sc=SC,sx=SX),**P)
def armw(P,q):return poser(fullP(P))(np.asarray(q,float),'k_arm')
def solvecone(P,target,x0=(-20,14,-80,-20,-60)):
    """right arm: fist at the target (world), cone upright"""
    def pose_(a):return dict(P,shR=(a[0],0,a[1]),elR=(a[2],a[3],0),twR=a[4])
    def f(a):
        w=armw(pose_(a),[HC_,HC_+LD*.05]);d=w[1]-w[0];d/=np.linalg.norm(d);return 60*((w[0]-target)**2).sum()+1.4*(1-d[1])+.000006*((a-np.array(x0))**2).sum()+.002*max(0,abs(a[4])-110)
    best=min((minimize(f,x,method='Nelder-Mead',options=dict(maxiter=2500)) for x in(x0,(-35,10,-70,30,60),(-10,20,-95,-40,0),(-30,5,-100,40,-100))),key=lambda r:r.fun);print(best.x.round(0),round(best.fun,4));return pose_(best.x)
def conein(P,sc=.082):
    ex=np.cross(LD,[0,0,1.]);M=np.stack([ex,LD,np.cross(ex,LD)],1);f=lambda v:armw(P,HC_+LD*.105+(v*sc)@M.T);return iparts(f,scoop=False)
def coneinfo(P,cam):
    w=armw(P,[HC_+LD*.105,HC_+LD*.155]);return proj(cam,w)[:,:2]
YW=38
def knee(P,s=1):return poser(fullP(P))(np.array([[s*.150,-.40,.075]]*2),'h_trou')[0]
def solveL(P,target,q=(.445,-.02,.02)):
    def pose_(a):return dict(P,shL=(a[0],0,-a[1]),elL=(a[2],-a[3],0),twL=70)
    r=min((minimize(lambda a:300*((armw(pose_(a),[q,q])[0]-target)**2).sum()+.00002*((a-np.array(x0))**2).sum(),x0,method='Nelder-Mead',options=dict(maxiter=2000)) for x0 in((-25,10,-20,0),(-60,-5,-10,20),(-80,20,-30,40))),key=lambda r:r.fun);print('L',proj(WCAM,armw(pose_(r.x),[q,q]))[0],proj(WCAM,knee(P)[None]),r.x.round(0),round(r.fun,4));return pose_(r.x)
WCAM=camera(0,4,268,(.02,.045,0))
def limp(ph):
    """hurt left leg: short, stiff stance; body tips over it"""
    s=math.sin(2*math.pi*ph);c=math.cos(2*math.pi*ph);st=max(0,math.sin(2*math.pi*(ph-.08)))       # st>0: weight on the sore left leg
    return dict(hipL=(-14*s*.8-2,-10,-3),hipR=(20*s-2,6,3),knL=(6+22*max(0,-c)*(s<.3),0,0),knR=(6+42*max(0,c)*(1 if s<.5 else .6),0,0),anL=(2,0,0),anR=(0,0,0),rroot=(0,YW,-5.5*st),root=(0,-.012*st,0),waist=(5,0,-5*st),neck=(5,-YW*.45,5*st),shL=(12*s,0,-13),elL=(-20,0,0),twL=80)
def walk():
    o={'f':[]};n=8
    base=limp(0);b=rot(0,YW,0);tg=lambda P:np.array([0,.30,0])+b@np.array([-.15,0,.24])
    S0=solvecone(base,tg(base))
    for i in range(n):
        P=dict(limp(i/n),**{k:S0[k] for k in('shR','elR','twR')});d=lshot(P,WCAM,conein(P),frown=.8,aon=AO,arm='c_arm',lid=-.1);q=grab(d);q['cone']=coneinfo(P,WCAM);q['kn']=proj(WCAM,knee(P)[None])[0,:2]
        ft=proj(WCAM,poser(fullP(P))(np.array([[.17,-.93,0],[-.17,-.93,0]]),'h_boot'))[:,:2];q['foot']=ft;o['f'].append(q)
    P=dict(rroot=(0,YW,0),root=(0,-.03,.0),hp=1.,hipL=(-60,-6,-3),knL=(72,0,0),anL=(12,0,0),hipR=(-8,6,3),knR=(10,0,0),waist=(42,0,-12),neck=(-14,-10,4),twL=70);P=solvecone(P,np.array([0,.26,0])+b@np.array([-.22,0,.30]));P=solveL(P,knee(P)+b@np.array([.0,.0,.05]))
    for n_,k in(('p0',dict(lid=-.1,gaze=(.15,-.25))),('p1',dict(lid=1.))):
        d=lshot(P,WCAM,conein(P),frown=1.,aon=AO,arm='c_arm',**k);q=grab(eyem(d),('ey',));q['cone']=coneinfo(P,WCAM);q['kn']=proj(WCAM,knee(P)[None])[0,:2];o[n_]=q
    o['p1']=lashes(o['p1'],o['p0']);[o[k].pop('ey') for k in('p0','p1')];W1('walk',o);show_(o['f'][::2]+[o['p0']],'walk')
# ------------------------------------------- the clinic: pistachio tiles, pink couch
Q.update(pist=hx('16301e 24482e 356442 4a8058 649a70 82b28a 9ec8a2 b8dab8 d0e8ce e6f4e4 f8fcf6'),straw=hx('3c0a20 641434 8c2448 b03a5e cc5676 e0758f ee95a8 f8b5c0 fcd2d8 ffe8ea ffffff'))
def frame_(d,t): return d
RF=-.90
def roomp(floorz=1.6):
    P=[(BX(-2.2,2.2,RF,2.4,-1.36,-1.30),None,Q['pist'],'x','wall'),(BX(-2.2,2.2,RF-.05,RF,-1.30,floorz),None,Q['cream'],'x','floor')]
    P.append((cat(BX(-1.02,-.98,.42,1.52,-1.30,-1.22),BX(-.02,.02,.42,1.52,-1.30,-1.22),BX(-1.02,.02,.40,.46,-1.30,-1.16),BX(-1.02,.02,1.48,1.54,-1.30,-1.22),BX(-.52,-.48,.42,1.52,-1.30,-1.25)),None,Q['white'],'x','wfr'));P.append((BX(-1.,0,.44,1.5,-1.30,-1.296),None,Q['sky'],'x','pane'))
    P.append((BX(.50,.98,.62,1.24,-1.30,-1.285),None,Q['cream'],'x','poster'));return P
def finish(d,plan=False):
    im=d['im'].astype(float);nm=np.array(d['names']+[''])[d['pid']];X=d['X'];h,w=nm.shape;b=np.tile(B8+.5,(66,38))[:h,:w]
    k=nm=='wall';s=.18;u,v=X[...,0]/s+.5*(np.floor(X[...,1]/s)%2),X[...,1]/s;fu,fv=u-np.floor(u),v-np.floor(v);r=np.random.default_rng(4).uniform(-.05,.05,(64,64))[np.floor(v).astype(int)%64,np.floor(u).astype(int)%64];t=.60+r+.10*(X[...,1]-.2)-.24*(1-d['ac']);t=np.where((fu<.07)|(fv>.93),t+.12,t);t=np.where((fu>.93)|(fv<.07),t-.14,t);p=Q['pist'];im[k]=p[np.clip((t*11+(b-.5)*.9).astype(int),0,10)][k]
    band=k&(np.abs(X[...,1]-.20)<.05);p=Q['straw'];im[band]=p[np.clip(((t+.02)*11+(b-.5)*.9).astype(int),0,10)][band]
    k=nm=='floor';u,v=X[...,0]/.30,X[...,2]/.30;ch=(np.floor(u)+np.floor(v))%2;fu,fv=u-np.floor(u),v-np.floor(v);t=.62+.05*r-.42*(1-d['ac'])-.05*ch;pa,pb=Q['cream'],Q['straw'];ix=np.clip((t*11+(b-.5)*.9).astype(int),0,10);c=np.where(ch[...,None]>0,pa[ix],pb[np.clip(ix+1,0,10)]);e=(fu<.03)|(fv<.03);c=np.where(e[...,None],c*.78,c);im[k]=c[k]
    k=nm=='pane';u=(X[...,1]-.44)/1.06;sk=hx('f8f4dc c8ecf0 8cd8ec 58bce2 3a9cd4');im[k]=sk[np.clip(((u*1.5-.35)*5+(b-.5)).astype(int),0,4)][k];q=k&(u<.40);p=hx('0c6a86 1486a0 22a4b4 4cc4c8 a0e6e0');im[q]=p[np.clip(((.5+.35*np.sin(X[...,1]*160)+.3*np.sin(X[...,0]*30+X[...,1]*50))*4+(b-.5)).astype(int),0,4)][q]
    k=nm=='poster';x=(X[...,0]-.74)/.22;y=(X[...,1]-.93)/.30;q=k&((np.abs(x)<.10)&(y<.35)&(y>-.6)|(np.hypot(x,y-.45)<.20)|(np.hypot(x-.0,(y+.62)*1.2)<.24));im[q]=(224,120,130)
    im[~d['m']]=(24,40,34);return im.clip(0,255).astype(np.uint8)
# ------------------------------------------- bend the hip
CT=-.30                                     # couch top
ECAM=camera(-6,40,262,(.10,-.08,.10))
EX=dict(rroot=(-90,0,0),root=(0,CT+.085,.0),hp=.0,waist=(10,0,0),neck=(14,0,0),shL=(4,0,-10),shR=(4,0,10),elL=(-26,-20,0),elR=(-26,20,0),hipL=(0,0,-3),hipR=(0,0,3),knL=(0,0,0),knR=(4,0,0),twL=60,twR=-60)
def legp(a,s):return dict(EX,hipL=(-88*a,34*s,-3*(1-a)+36*s*SG),knL=(86*a,0,0))
SG=-1
def couch():
    return [(rbox(-.40,.40,CT-.12,CT,-.86,1.02,.05,5),None,Q['straw'],'gloss','couch'),(rbox(-.34,.34,CT-.02,CT+.07,-.84,-.50,.04,4),None,Q['white'],'cloth','pillow'),(cat(BX(-.36,.36,CT-.20,CT-.12,-.80,.96),*[cyl((x,CT-.15,z),(x,RF,z),.028) for x in(-.32,.32) for z in(-.70,.86)]),None,Q['steel'],'gloss','cl')]
def exam():
    global SG
    o={};d=render(roomp(2.2)+couch(),ECAM,aon=AO,aol=.35,edge=.02,line=(40,14,34));o['bg']=finish(d);o['f']=[]
    A=[(0,0),(.25,0),(.5,0),(.75,0),(1,0),(1,.25),(1,.5),(1,.75),(1,1)]
    if T_:A=[(0,0),(.5,0),(1,0),(1,.5),(1,1)]
    W0=dict(root=(.72,-.20,.34),rroot=(0,-90,0),waist=(0,0,0),neck=(0,0,0),shL=(-50,0,-6),shR=(-50,0,6),elL=(-20,0,0),elR=(-20,0,0),twL=60,twR=-60);Wp=dict(dict(sc=.95,sx=.86),**W0)
    def reach(P,s,tg):
        sd='L' if s>0 else 'R';q=(s*.44,.0,.02);f=lambda a:dict(P,**{'sh'+sd:(a[0],0,-s*a[1]),'el'+sd:(a[2],-s*a[3],0)});g=lambda a:300*((poser(f(a))(np.array([q,q]),'h_skinc')[0]-tg)**2).sum()+.00003*((a-np.array([-60,0,-20,0]))**2).sum()
        r=min((minimize(g,x0,method='Nelder-Mead',options=dict(maxiter=1500)) for x0 in((-60,0,-20,0),(-40,20,-60,30))),key=lambda r:r.fun);print('w',sd,r.x.round(0),round(r.fun,3));return f(r.x)
    for a,s in A:
        Wp['root']=(.72,-.20,.17+.30*(1-a));P=legp(a,s);d=lshot(P,ECAM,sm=0.,frown=.3,aon=AO,tee='e_tee',lid=-.1,red=.15);q=grab(d);kn=knee(P);an=poser(fullP(P))(np.array([[.17,-.83,-.02]]*2),'h_trou')[0];q['kn']=proj(ECAM,kn[None])[0,:2];q['an']=proj(ECAM,an[None])[0,:2];q['z']=d['z'][q['o'][1]:q['o'][1]+q['m'].shape[0],q['o'][0]:q['o'][0]+q['m'].shape[1]]
        off=s if s else 0;w=reach(Wp,1,kn0+np.array([.10+.16*off,.05+.02*off,0]) if (kn0:=knee(legp(a,0))) is not None else 0);w=reach(w,-1,(poser(fullP(legp(a,0)))(np.array([[.17,-.72,-.02]]*2),'h_trou')[0])+np.array([.10+.16*off,.0+.03*off,.04]))
        e=render([armcut('h_skinc',dict(dict(sc=.95,sx=.86),**w),Q['aqua'],'skin',lambda c:isarm(c)&(c[:,1]<.13)),armcut('m_slv',dict(dict(sc=.95,sx=.86),**w),Q['coat'],'cloth',lambda c:c[:,1]>-9)],ECAM,aon=AO,aol=.25,line=(20,6,16));wq=grab(e);wq['z']=e['z'][wq['o'][1]:wq['o'][1]+wq['m'].shape[0],wq['o'][0]:wq['o'][0]+wq['m'].shape[1]];o['f'].append(dict(k=(a,s),b=q,w=wq))
    W1('exam',o);show_([[f['b'],f['w']] for f in o['f']],'exam',o['bg'],1.2)
# ------------------------------------------- wheelchair
VC=camera(-38,8,262,(.02,-.22,.0));SY=-.46
def tor(c,R,r,ax='x',n=56,m=10):
    f=lambda u,v:(lambda a,b:(c[0]+r*math.sin(b),c[1]+(R+r*math.cos(b))*math.sin(a),c[2]+(R+r*math.cos(b))*math.cos(a)))(2*math.pi*u,2*math.pi*v);return grid(f,n,m)
def wchair(ph):
    s=[];ty=[];fr=[];wy,wz=RF+.29,-.08
    for x in(-.31,.31):
        ty.append(tor((x,wy,wz),.275,.017));fr.append(tor((x*1.09,wy,wz),.225,.008));fr.append(cyl((x-.02,wy,wz),(x+.03*np.sign(x),wy,wz),.024,14))
        for i in range(10):a=2*np.pi*i/10+ph;fr.append(cyl((x,wy,wz),(x,wy+.265*math.sin(a),wz+.265*math.cos(a)),.0035,6))
        ty.append(tor((x*.86,RF+.085,.34),.068,.017,n=30));fr.append(cyl((x*.86,RF+.08,.34),(x*.86,SY-.05,.30),.012))
        fr+=[cyl((x*.86,SY-.04,-.22),(x*.86,SY-.04,.32),.014),cyl((x*.86,SY-.04,-.22),(x*.86,SY+.48,-.27),.014),cyl((x*.86,SY+.48,-.27),(x*.86,SY+.50,-.40),.016),cyl((x*.90,SY+.17,-.22),(x*.90,SY+.17,.18),.013),cyl((x*.90,SY+.17,.18),(x*.86,SY-.04,.20),.012),cyl((x*.86,SY-.04,-.10),(x*.86,wy,wz),.014)]
        s.append(rbox(x*.90-.028,x*.90+.028,SY+.175,SY+.205,-.18,.20,.012,3))
    s+=[rbox(-.26,.26,SY-.05,SY,-.22,.26,.02,4),rbox(-.26,.26,SY+.04,SY+.46,-.285,-.235,.02,4)]
    fr+=[cyl((-.20,SY-.04,.30),(-.17,RF+.14,.44),.012),cyl((.20,SY-.04,.30),(.17,SY-.07,.70),.014)];s+=[rbox(-.24,-.08,RF+.11,RF+.13,.36,.56,.008,3),rbox(.06,.24,SY-.075,SY-.035,.44,.66,.016,4)]
    return [(cat(*s),None,Q['straw'],'gloss','pads'),(cat(*fr),None,Q['steel'],'gloss','frame'),(cat(*ty),None,Q['jog'],'gloss','tyre')]
WP=dict(rroot=(0,0,0),root=(0,SY+.085,-.10),hp=1.,hipL=(-86,0,-3),hipR=(-84,0,5),knL=(6,0,0),anL=(-6,0,0),knR=(80,0,0),waist=(-3,0,0),neck=(4,10,0),shL=(-24,0,-14),shR=(-24,0,14),elL=(-46,-18,0),elR=(-46,18,0),twL=80,twR=-80)
def rest_(P,s,tg):
    sd='L' if s>0 else 'R';q=(s*.445,.0,.0);f=lambda a:dict(P,**{'sh'+sd:(a[0],0,-s*a[1]),'el'+sd:(a[2],-s*a[3],0),'tw'+sd:s*95});g=lambda a:300*((armw(f(a),[q,q])[0]-tg)**2).sum()+.00003*((a-np.array([0,14,-60,0]))**2).sum();r=min((minimize(g,x0,method='Nelder-Mead',options=dict(maxiter=1500)) for x0 in((0,14,-60,0),(-20,20,-40,20))),key=lambda r:r.fun);print('rest',r.x.round(0),round(r.fun,3));return f(r.x)
def wheel():
    global WP;WP=rest_(rest_(WP,1,np.array([.27,SY+.235,.13])),-1,np.array([-.27,SY+.235,.13]))
    o={};d=render(roomp(2.0),VC,aon=AO,aol=.35,edge=.02,line=(40,14,34));o['bg']=finish(d)
    for i,ph in enumerate((0,.21,.42)[:1 if T_ else 3]):
        for n,k in(('w',dict(lid=-.1)),('b',dict(lid=1.))):
            if n=='b' and i:continue
            d=lshot(dict(WP),VC,wchair(ph),sm=.8,aon=AO,tee='s_tee',**k);q=grab(eyem(d),('ey',));an=poser(fullP(WP))(np.array([[.17,-.86,.03]]*2),'h_boot')[0];q['an']=proj(VC,an[None])[0,:2];o[n+str(i)]=q
    o['b0']=lashes(o['b0'],o['w0']);[v.pop('ey',0) for v in o.values() if isinstance(v,dict)];W1('wheel',o);show_([o['w0'],o['b0']],'wheel',o['bg'],1.5)
# ------------------------------------------- glass boy with the real bones and the two nerves
GH=hx('06081e 0c1436 14245a 1e3c80 3264a6 5a98cc 9cd4ee e4faff')
def glass():
    import organ as O;P=dict(STD,rroot=(0,0,0),waist=(0,0,0),neck=(0,0,0),hipL=(0,0,2),hipR=(0,0,-2),shL=(0,0,-6),shR=(0,0,6));o={}
    for nm,cam in(('n',camera(0,0,520,(.03,-.20,.02))),('w',camera(0,2,262,(0,.04,.02)))):
        d=lshot(P,cam,aon=AO,lid=-.1);g=(d['im']@np.array([.3,.59,.11]))/255.;b=np.tile(B8,(66,38))[:520,:300];im=GH[np.clip(np.floor(np.clip(g*.42+.03,0,.99)*8+b*.8),0,7).astype(int)].astype(np.uint8);m=d['m'];e=m&(cv2.erode(m.astype(np.uint8),np.ones((3,3)))==0);im[d['e']]=(60,110,170);im[e]=(150,226,250);q=grab(dict(d,im=im));f=poser(fullP(P));L=[]
        for fn,rx in(('pelvis','compact|sacrum|coccyx'),('knee','^(?!.*(menisc|articular_cart))')):
            for n,me in O.load('hra/%s.glb'%fn):
                if re.search(rx,n):
                    v=np.asarray(me.vertices);L.append((trimesh.Trimesh(f(v,'h_trou'),me.faces,process=False),v,P_['bone'],'x',n))
                    if fn=='knee':v2=v*[-1,1,1];L.append((trimesh.Trimesh(f(v2,'h_trou'),me.faces[:,::-1],process=False),v2,P_['bone'],'x',n+'R'))
        k=render(L,cam,aon=AO,aol=.03,edge=.004);kb=grab(k)
        fe=np.array([(.036,.20,-.02),(.060,.13,.02),(.078,.06,.045),(.090,.02,.045),(.100,-.06,.045),(.112,-.16,.04),(.118,-.27,.04),(.116,-.36,.04),(.112,-.41,.045),(.122,-.44,.05)]);ob=np.array([(.036,.18,-.03),(.046,.10,-.02),(.050,.04,.0),(.052,.0,.015),(.064,-.06,.02),(.082,-.17,.02),(.096,-.28,.02),(.102,-.37,.02),(.106,-.41,.03)])
        pr=lambda a:proj(cam,f(np.asarray(a,float),'h_trou'))[:,:2];o[nm]=dict(g=q,b=kb,fem=pr(fe),obt=pr(ob),hip=pr([[.0951,.0291,0]]*2)[0],knee=pr([[.125,-.41,.03]]*2)[0])
    W1('glass',o);show_([[o['n']['g'],o['n']['b']],[o['w']['g'],o['w']['b']]],'glass',np.full((520,300,3),(12,10,34),np.uint8),1.4)
import re
if __name__=='__main__':
    for n in sys.argv[1:]:
        if n!='t':globals()[n]()
