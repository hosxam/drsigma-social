"""therapy room, the stairs down, crisis box, empty strip, daily tablet with a calendar"""
import sys;sys.path.insert(0,'/home/claude/px/vid/brakefoot')
import bk_ppl as BP_
from bk_ppl import *
from b_bed import E_,herb4
HERE='/home/claude/px/vid/brakefoot/';q='q' in sys.argv;A=[a for a in sys.argv[1:] if a!='q'];t0=time.time();BP_.ao=5 if q else 12
def save(n,o):pickle.dump(o,open(A_+n+'.pkl','wb')) if not q else None;print(n,round(time.time()-t0,1),flush=True)
def pv(n,L,k=1.4,bg=(60,50,90)):
    o=[]
    for a,m in L:b=a.copy();b[~m]=bg;o.append(b)
    cv2.imwrite(HERE+'t/'+n+'.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=k,fy=k,interpolation=0))
def lite(d,amb,cs,g=(1.4,1.6,1.4)):
    e=d['e'];Ls=[np.minimum(p*k,1.3) for p,k in zip(d['PL'],g)];a=pal_(d,.15+.66*d['v']+.20*np.minimum(Ls[0],1)+.08*np.minimum(Ls[1],1));w=np.array(amb,float)+sum(q8(l)*np.array(c) for l,c in zip(Ls,cs));a=a*w;a[e]=a[e]*.12+np.array([8,5,14]);return np.clip(a,0,255).astype(np.uint8)
def tabl(c,r,th,nrm=(0,1,0),ry=25):
    n_=60;xs=np.linspace(-r*.95,r*.95,n_);X,Y=np.meshgrid(xs,xs);rr=np.hypot(X,Y)/r;z=th*np.interp(rr,[0,.55,.86,.965],[1,.95,.74,.5])-th*.40*np.exp(-(X/(r*.06))**2);i=np.arange(n_*n_).reshape(n_,n_);a,b,cc,e=i[:-1,:-1].ravel(),i[:-1,1:].ravel(),i[1:,:-1].ravel(),i[1:,1:].ravel();F=np.concatenate([np.stack([a,cc,b],1),np.stack([b,cc,e],1)]);k=(rr.ravel()[F]<.95).all(1)
    top=trimesh.Trimesh(np.stack([X.ravel(),z.ravel()+.0005,Y.ravel()],1),F[k],process=False);bd=lathe([(.001,-th),(r*.86,-th*.74),(r*.965,-th*.5),(r,-th*.12),(r,th*.12),(r*.965,th*.5),(r*.88,th*.70)],48);m=cat(bd,top);return trimesh.Trimesh(np.asarray(m.vertices)@rot(0,ry,0).T@frame_(nrm).T+np.array(c),m.faces,process=False)
if 'talk' in A:
    L=[talk(k) for k in((0,1) if q else (0,.33,.66,1))];g=lambda a,b:proj(CK_,np.array([(a,b,WB+.035)]))[0,:2];p0,p1=g(-.34,1.30),g(.38,.76);save('talk',[dict(im=a['im'],m=a['m'],pic=(int(p0[0]),int(p0[1]),int(p1[0])+1,int(p1[1])+1)) for a in L]);print(p0,p1);pv('talk',[(a['im'],a['m']) for a in L])
RUN,RISE=.40,.17
CST=camera(-14,10,128,(1.0,.0,0));SW,SH=560,640
PLT=[((-1.0,3.0,3.0),3.4,.32),((3.6,.6,1.2),2.2,.2),((.0,2.2,.5),1.6,.2)]
def step(i):return np.array([i*RUN,-i*RISE])
if 'stair' in A:
    P=[]
    for i in range(-3,9):
        x,y=step(i);P.append((rbox(x-.02,x+RUN+.03,FLR+y-.045,FLR+y,-.75,.55,.012,2),None,K.WOOD,'wood3','trd%d'%i));P.append((BX(x,x+RUN+.0,FLR+y-4.,FLR+y-.045,-.73,.52),None,K.DADO,'wall','ris%d'%i))
    P.append((BX(-3,6,-3.5,3.4,-.86,-.76),None,K.WALL,'wall','wall'))
    a=np.array([-3*RUN,FLR+.80+3*RISE,-.66]);b=np.array([9*RUN,FLR+.80-9*RISE,-.66]);P.append((cat(cyl(tuple(a),tuple(b),.030,16),*[cyl((x+RUN/2,FLR+.80-(x/RUN+.5)*RISE,-.66),(x+RUN/2,FLR+.80-(x/RUN+.5)*RISE,-.76),.014,8) for x in np.arange(-2,9,2)*RUN]),None,K.GOLDP,'gloss','rail'))
    for i in range(4):x=-.1+i*.95;y=1.12-i*.95/RUN*RISE;P.append((cat(BX(x-.17,x+.17,y-.22,y+.22,-.76,-.73)),None,K.WOOD,'wood3','fr%d'%i));P.append((BX(x-.13,x+.13,y-.18,y+.18,-.73,-.725),None,(K.HIJ,K.MINT,K.TUN,K.ROS)[i],'wall','pc%d'%i))
    d=render(P,CST,w=SW,h=SH,aon=4 if q else 12,aol=.35,edge=.03,pls=PLT);bg=lite(d,(.34,.38,.58),((.50,.46,.52),(.75,.46,.20),(.2,.2,.3)))
    def stand(P0,who):
        """long dress to the floor: she glides, a small bob is enough"""
        if who=='h':
            P0=dict(dict(sc=.97,sx=.84,twL=0.,twR=0.),**P0);R=[p for p in herb4(P0) if p[4]!='top'];m=RAW['b_tee'];t=trimesh.Trimesh(m.vertices,m.faces[m.triangles_center[:,1]>.50],process=False);v=np.asarray(t.vertices,float);R.append((trimesh.Trimesh(poser(P0)(v,'b_tee'),t.faces,process=False),v,E_['em'],'cloth','top'));r=robe(P0,P0.get('ph'),P0.get('amp',0.));R.append((r[0],r[1],E_['em'],'cloth','robe'));return R
        R=[]
        for p in doctor(P0):
            if p[4]=='coatD':
                m=RAW['coat'];v=np.asarray(m.vertices,float);v2=v.copy();w=ss_(v[:,1],.34,.10);v2[:,0]*=1+.22*w;v2[:,2]=(v[:,2]+.012)*(1+.42*w)-.012;PP=dict(dict(sc=1.,sx=.92,twL=0.,twR=0.),**P0);PP=dict(PP,hipL=(0,0,0),hipR=(0,0,0),knL=(0,0,0),knR=(0,0,0));p=(trimesh.Trimesh(poser(PP)(v2,'b_tee'),m.faces,process=False),)+p[1:]
            R.append(p)
        return R
    H0=.915*.97;o={'her':[],'doc':[]};DC=.915
    for k in(0,.5):
        s=math.sin(k*2*math.pi+.9);w=dict(root=(0,H0+0.,.02),rroot=(0,52,0),neck=(12,-14,0),waist=(3,0,0),shR=(-14+8*s,0,14),elR=(-22,0,0),shL=(-30,0,-14),elL=(-34,-10,0),ph=.15+k,amp=.55)
        dd=dict(root=(0,DC,-.28),rroot=(0,44,0),neck=(8,18,0),waist=(3,0,0),shL=(-8-10*s,0,-12),elL=(-24,0,0),shR=(-24,0,14),elR=(-46,14,0),hipL=(-10*s-4,0,-2),hipR=(10*s-4,0,2),knL=(8+8*max(0,s),0,0),knR=(8+8*max(0,-s),0,0),sc=1.,sx=.92)
        for n,p in(('her',w),('doc',dd)):
            c=dict(CST,c=np.array([0,.92,0.]));e=render(stand(p,n[0]),c,w=170,h=280,aon=4 if q else 12,aol=.3,edge=.02,pls=[((-1.0,3.4,3.0),3.4,.32),((2.6,1.5,1.2),2.2,.2),((0,3.2,.5),1.6,.2)])
            if n=='her':paint(e,o=1.,mouth=0.,brow=.9,bd=False,who='fskin')
            else:
                nm=e['names'];e['names']=[('skin' if z=='skinD' else z) for z in nm];faceit(e,1.,0.,who='skin');e['names']=nm
            o[n].append(dict(im=lite(e,(.42,.44,.58),((.52,.48,.50),(.60,.38,.18),(.2,.2,.3))),m=e['m']))
    o['bg']=bg;o['bm']=d['m'];g=lambda x,y,z:proj(CST,np.array([(x,y,z)]),SW,SH)[0,:2];o['s']=[g(i*RUN+.20,FLR-i*RISE,0) for i in range(-3,9)];save('stair',o);cv2.imwrite(HERE+'t/stair.png',bg[...,::-1]);pv('walk',[(a['im'],a['m']) for a in o['her']+o['doc']],2);print(o['s'])
if 'box' in A:
    cam=camera(-14,8,455,(.0,.02,0));B=[(BX(-.6,.6,-.7,.7,-.12,-.10),None,K.DADO,'wall','wall')];b=[];x,y,z=.19,.26,.13
    B.append((cat(rbox(-x-.03,-x,-y-.03,y+.03,-.10,z,.008,2),rbox(x,x+.03,-y-.03,y+.03,-.10,z,.008,2),rbox(-x,x,y,y+.03,-.10,z,.008,2),rbox(-x,x,-y-.03,-y,-.10,z,.008,2),BX(-x,x,-y,y,-.10,-.09)),None,G_['red'] if 0 else hx('24040a 460812 700e1a 9c1622 c4242c de4238 f06a54 f89a80 fcc4b0 fee4d8 ffffff'),'gloss','box'));B.append((rbox(-x+.0,x-.0,y+.045,y+.125,-.08,.02,.012,2),None,K.LEM,'x','sign'))
    B.append((lathe([(.001,0),(.085,0),(.09,.012),(.03,.03),(.024,.10),(.075,.115),(.08,.125),(.001,.125)],40,None,(0,-.20,.02)),None,K.GOLDP,'gloss','std'));t=tabl((0,-.055+.045,.05),.082,.026,(0,.30,1.),20);B.append((t,None,K.COAT,'gloss','tab'))
    B.append((cat(ball((x-.012,.0,z+.012),(.012,.03,.014)),cyl((-x-.02,.18,z),(-x-.02,.12,z),.010,8),cyl((-x-.02,-.18,z),(-x-.02,-.12,z),.010,8)),None,K.GOLDP,'gloss','kn'))
    pl=[((-.8,1.0,1.2),1.1,.3),((0,.21,.12),.30,.2),((.8,-.2,.8),.8,.2)];d=render(B,cam,aon=5 if q else 14,aol=.08,edge=.010,pls=pl);im=lite(d,(.34,.38,.52),((.56,.56,.58),(.9,.74,.4),(.24,.20,.3)));g=lambda a,b,c:tuple(float(v) for v in proj(cam,np.array([(a,b,c)]))[0,:2]);save('box',dict(im=im,door=[g(-x,y,z),g(x,y,z),g(x,-y,z),g(-x,-y,z)],sign=g(0,y+.085,.02),tab=g(0,-.01,.05)));pv('box',[(im,d['m'])],1.6)
if 'strip' in A:
    cam=camera(-22,52,640,(.0,0,.0));B=[(BX(-.6,.6,-.05,-.012,-.6,.6),None,K.WOOD,'wood3','top')];n,mm=5,2;S=.075
    fl=rbox(-.21,.21,-.004,.004,-.10,.10,.003,3);B.append((fl,None,K.STL,'gloss','foil'));cu=[];tr=[];r=np.random.default_rng(4)
    for i in range(n):
        for j in range(mm):
            c=np.array([(i-2)*S,.004,(j-.5)*.085]);cu.append(lathe([(.031,0),(.029,.012),(.024,.0165),(.012,.013),(.001,.010)],26,None,tuple(c)));a=r.uniform(0,6.28)
            for k in range(5):th=a+k*1.2566;p=[(.010*math.cos(th-.5),.012,.010*math.sin(th-.5)),(.010*math.cos(th+.5),.012,.010*math.sin(th+.5)),(.020*math.cos(th),.020+.006*r.random(),.020*math.sin(th))];tr.append(trimesh.Trimesh(np.array(p)+c,[[0,1,2],[2,1,0]],process=False))
    B.append((cat(*cu),None,K.STL,'gloss','cup'));B.append((cat(*[lathe([(.0125,.0125),(.001,.0130)][::-1],14,None,((i-2)*S,.004,(j-.5)*.085)) for i in range(n) for j in range(mm)]),None,P2['dark'],'x','hole'));B.append((cat(*tr),None,K.STL,'gloss','torn'))
    B=[(b if b[4]=='top' else (trimesh.Trimesh(np.asarray(b[0].vertices)@rot(0,-24,0).T,b[0].faces,process=False),)+b[1:]) for b in B];B.append((lathe([(.055,0),(.066,.20),(.060,.20),(.050,.012),(.001,.012)],36,None,(.13,-.012,-.27)),None,K.LEM,'gloss','glass'))
    d=render(B,cam,aon=5 if q else 14,aol=.05,edge=.006,pls=[((-.6,.8,.4),.8,.25),((.3,.9,-.6),.9,.1),((.8,.3,.5),.8,.2)]);im=lite(d,(.28,.30,.46),((.52,.46,.62),(.85,.30,.24),(.2,.2,.3)));save('strip',dict(im=im));pv('strip',[(im,d['m'])],1.6)
if 'daily' in A:
    cam=camera(-12,16,400,(.0,.16,0));B=[(BX(-.7,.7,-.05,0,-.35,.6),None,K.WOOD,'wood3','top'),(BX(-1,1,-1,1.2,-.42,-.35),None,K.WALL,'wall','wall')]
    B.append((cat(rbox(-.27,.27,.13,.62,-.30,-.28,.006,2),rbox(-.27,.27,.60,.68,-.305,-.27,.01,2)),None,K.LEM,'x','cal'));B.append((rbox(-.275,.275,.595,.685,-.29,-.262,.008,2),None,K.DADO,'gloss','hd'));B.append((cat(cyl((-.2,0,-.30),(-.2,.15,-.30),.012,10),cyl((.2,0,-.30),(.2,.15,-.30),.012,10)),None,K.WOOD,'wood3','lg'))
    B.append((lathe([(.001,.0),(.07,.0),(.115,.028),(.110,.030),(.066,.008),(.001,.008)],48,None,(-.09,0,.12)),None,K.ROS,'gloss','dish'));B.append((tabl((-.09,.022,.12),.040,.013,(0,1,.25),35),None,K.STL if 0 else hx('0c2440 163c68 245a90 387cb4 569cd0 7ebae4 a8d4f2 cee8fa eaf6fe ffffff ffffff'),'gloss','tab'));B.append((lathe([(.046,0),(.056,.17),(.051,.17),(.042,.012),(.001,.012)],36,None,(.16,0,.10)),None,K.COAT,'gloss','glass'))
    d=render(B,cam,aon=5 if q else 14,aol=.12,edge=.010,pls=[((-1.0,1.2,.9),1.3,.25),((.9,.8,.3),1.,.2),((0,.5,1.),.9,.3)]);im=lite(d,(.46,.44,.54),((.66,.56,.42),(.40,.28,.16),(.12,.12,.16)));g=lambda a,b:tuple(float(v) for v in proj(cam,np.array([(a,b,-.28)]))[0,:2]);save('daily',dict(im=im,quad=[g(-.25,.585),g(.25,.585),g(.25,.15),g(-.25,.15)],hd=tuple(float(v) for v in proj(cam,np.array([(0,.64,-.262)]))[0,:2]),tab=tuple(float(v) for v in proj(cam,np.array([(-.09,.03,.12)]))[0,:2])));pv('daily',[(im,d['m'])],1.6)
