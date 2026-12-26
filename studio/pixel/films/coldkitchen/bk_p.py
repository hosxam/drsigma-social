"""her: upright in the bathroom doorway, sliding down the jamb, on the floor; at the doctor's; her glass outline"""
import sys;sys.path[:0]=['/home/claude/px/vid/unsentorder','/home/claude/px']
import bk_ppl as B;from bk_ppl import *
from bk_ppl import _X0
OUT='/home/claude/px/vid/coldkitchen/';A=sys.argv[2:];n=int(sys.argv[1])
HIJ=hx('16030a 2a0614 420c20 5c142e 781e3c 942c4c ac4060 c25c76 d67e90 e8a8b0 f8d6d6');DR=hx('04121e 082236 0e3650 164e6c 22688a 3484a4 50a0bc 7abcd0 a8d6e0 d2ebee f6fcfc')
SKN_=K.SKW;TW_=hx('123038 1c464e 2a6068 3e7c80 5a9896 7cb2ac 9ecac0 bedcd2 d8ebe2 eef7f0 ffffff');TWD=hx('1c1430 2c2246 40345e 584a78 726292 8e7eaa aa9cc0 c6bad4 dcd4e4 eeeaf2 ffffff');ORG=hx('200a14 3e1420 642430 8e3c3a b45a44 d27e56 e8a474 f4c69a fce2c4 fff4e4 ffffff');WHT=hx('30344a 4a5068 686e84 888ea0 a6acba c0c6d0 d6dae2 e8ebf0 f4f6f8 ffffff ffffff')
FL=-.865;HP=lambda P,p,nm='h_trou':poser(P)(np.array(p,float),nm)
def skirt(P):
    """long loose dress from the waist to the ankles, follows both legs, hides the body shape"""
    r=[(0,.34,-.012),(0,.20,-.012),(0,.02,-.005)];a=[HP(P,[q],'b_tee')[0] for q in r]
    for y in(-.20,-.395,-.44,-.62,-.80):a.append(HP(P,[(.15,y,0),(-.15,y,0)]).mean(0))
    a=np.array(a);u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(a,axis=0),axis=1))];u/=u[-1];s_=np.linspace(0,1,80);C=gaussian_filter(np.stack([np.interp(s_,u,a[:,i]) for i in range(3)],1),(2.6,0),mode='nearest');T=np.gradient(C,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);X=rot(*P['rroot'])@np.array([1.,0,0]);th=np.linspace(0,2*np.pi,96,endpoint=False);R_=[]
    for i,s in enumerate(s_):
        n_=np.cross(T[i],X);n_/=np.linalg.norm(n_);rx=np.interp(s,[0,.12,.30,.6,1],[.150,.178,.205,.222,.245]);rn=np.interp(s,[0,.12,.30,.6,1],[.128,.146,.152,.130,.140]);f=(.010*np.sin(th*8+s*5)+.006*np.sin(th*15-s*9))*min(1,s*2.5);R_.append(C[i]+np.outer((rx+f)*np.sin(th),X)+np.outer((rn+f)*np.cos(th),n_))
    m=loft(R_)
    if P['knL'][0]>12:
        # cloth hangs between thigh and calf: soft tent over both legs
        h=trimesh.convex.convex_hull(np.asarray(m.vertices)[96*20:])
        for _ in range(3):h=h.subdivide_to_size(.03) if _==0 else h
        h=trimesh.Trimesh(h.vertices,h.faces,process=True);trimesh.smoothing.filter_laplacian(h,lamb=.5,iterations=6);w=np.asarray(h.vertices);q=(w-np.array(P['root']))@rot(*P['rroot']);w=w+h.vertex_normals*(.009*np.sin(q[:,0]*62+q[:,2]*16+3*np.sin(q[:,1]*7)))[:,None]*ss_(np.array(P['knL'][0]),10.,50.)
        m=cat(m,trimesh.Trimesh(w,h.faces,process=False))
    v=np.asarray(m.vertices).copy();v[:,1]=np.maximum(v[:,1],FL+.012);return trimesh.Trimesh(v,m.faces,process=False)
def she(P):
    P=dict(dict(sc=.95,sx=.80,twL=0.,twR=0.),**P);R=[pose('f_skin',P,SKN_,'skin','fskin'),pose('f_hijab',P,HIJ,'cloth','hijab'),armcut('h_skinc',P,SKN_,'skin',lambda c:isarm(c)&(c[:,1]<.13)),armcut('m_slv',P,DR,'cloth',lambda c:c[:,1]>-9),bibm(P,HIJ,'bib')]
    m=RAW['tunl'];k=m.triangles_center[:,1]>.20;q=trimesh.Trimesh(np.asarray(m.vertices),m.faces[k],process=False);v=np.asarray(q.vertices,float);R.append((trimesh.Trimesh(poser(P)(v,'b_tee'),q.faces,process=False),v,DR,'cloth','top'));R.append(V(DR,skirt(P),'cloth','skirt'));b=pose('h_boot',P,K.SOCK,'x','sock');bv=np.asarray(b[0].vertices).copy();bv[:,1]=np.maximum(bv[:,1],FL+.004);R.append((trimesh.Trimesh(bv,b[0].faces,process=False),)+b[1:]);return R
# ------------------------------------------------ bathroom, doorway to a dim hall
JX,Z0,Z1=.50,-.42,-.26
def bath(binbox=True):
    T=.20;a=[];b=[]
    for i in range(-9,9):
        for k in range(-8,9):(a if (i+k)%2 else b).append(BX(i*T+.004,(i+1)*T-.004,FL-.02,FL,Z1+k*T+.004,Z1+(k+1)*T-.004))
    P=[V(K.STL[:5],BX(-3,3,FL-.06,FL-.006,-2.4,2.),'x','grout'),V(WHT,cat(*[m for m in a if m.vertices[:,2].min()>Z1-.05]),'gloss','ta'),V(TW_,cat(*[m for m in b if m.vertices[:,2].min()>Z1-.05]),'gloss','tb'),V(ORG,BX(-3,3,FL-.01,FL+.001,-2.4,Z0+.02),'wood2','hall')]
    w=[];t=.145
    for x0,x1 in((-2.,-.58),(JX+.08,2.)):
        for i in range(int((x1-x0)/t)+1):
            for j in range(9):
                xa=x0+i*t if x0>0 else x1-(i+1)*t;w.append(rbox(xa+.004,xa+t-.004,FL+j*t+.004,FL+(j+1)*t-.004,Z1-.004,Z1+.012,.004,1))
    P+=[V(TW_,cat(*w),'gloss','wt'),V(TWD,cat(BX(-2.,-.58,FL+9*t,2,Z0,Z1),BX(JX+.08,2.,FL+9*t,2,Z0,Z1),BX(-.6,JX+.1,1.22,2,Z0,Z1)),'wall','wall'),V(K.STL[:6],cat(BX(-2.,-.58,FL,FL+9*t,Z0,Z1),BX(JX+.08,2.,FL,FL+9*t,Z0,Z1)),'x','wb'),V(WHT,cat(BX(-2,-.58,FL+9*t-.02,FL+9*t+.03,Z1,Z1+.03),BX(JX+.08,2,FL+9*t-.02,FL+9*t+.03,Z1,Z1+.03)),'x','trim')]
    P+=[V(WHT,cat(rbox(JX,JX+.09,FL,1.28,Z0-.03,Z1+.045,.012,2),rbox(-.67,-.58,FL,1.28,Z0-.03,Z1+.045,.012,2),rbox(-.67,JX+.09,1.20,1.29,Z0-.03,Z1+.045,.012,2),BX(-.6,JX,FL-.004,FL+.008,Z0,Z1)),'gloss','frame'),V(ORG,cat(BX(-3,3,FL,2,-2.3,-2.2)),'wall','hw'),V(TWD,cat(rbox(-.50,.10,.35,.95,-2.2,-2.17,.012,2)),'x','pic'),V(ORG[4:],BX(-.44,.04,.41,.89,-2.17,-2.165),'x','pic2')]
    x,z=-.80,.02;P+=[V(WHT,cat(lathe([(.001,-.17),(.06,-.17),(.16,-.08),(.20,.0),(.205,.02),(.175,.02),(.15,-.05),(.001,-.10)],44,None,(x,.02,z)),lathe([(.11,FL),(.10,FL+.03),(.06,FL+.12),(.055,-.14),(.001,-.14)],30,None,(x,0,z))),'gloss','basin'),V(K.STL,cat(cyl((x,.03,z-.17),(x,.15,z-.17),.016),cyl((x,.15,z-.17),(x,.13,z-.06),.013)),'gloss','tap')]
    P+=binp(.86,.02) if binbox else [];return P
def binp(x,z):return [V(K.STL,cat(lathe([(.001,FL),(.115,FL),(.118,FL+.01),(.128,FL+.33),(.134,FL+.335),(.134,FL+.35),(.118,FL+.35),(.112,FL+.03),(.001,FL+.03)],44,None,(x,0,z)),rbox(x-.035,x+.035,FL+.008,FL+.03,z+.10,z+.18,.006,2)),'gloss','bin'),V(K.NAV[:4],lathe([(.001,FL+.27),(.114,FL+.27)],30,None,(x,0,z)),'x','binin')]
PLB=[((-.25,1.15,.95),1.9,.30),((-.1,.9,-1.3),1.25,.3),((1.3,.9,1.6),2.2,.4)]
def litb(d):
    e=d['e'];L=[np.minimum(q*g,1.3) for q,g in zip(d['PL'],(1.55,1.6,1.3))];a=pal_(d,.15+.66*d['v']+.22*np.minimum(L[0],1)+.08*L[1]);a=a*(np.array([.46,.50,.66])+q8(L[0])*np.array([.58,.56,.48])+q8(L[1])*np.array([.62,.40,.16])+q8(L[2])*np.array([.10,.20,.30]));a[e]=a[e]*.12+np.array([12,5,18]);nm=np.array(d['names']+['']);return dict(im=np.clip(a,0,255).astype(np.uint8),p=d['pid'].astype(np.int8),names=d['names'],P=d['A'].astype(np.float32) if 0 else None)
def shot(parts,cam,kw):
    d=render(parts,cam,aon=n,aol=.3,edge=.02,pls=PLB);paint(d,**dict(dict(o=1.,mouth=0.,brow=.6,bd=False,gaze=0.,gy=0.),**kw),who='fskin');return litb(d)
CS=camera(-13,7,208,(.10,.17,-.2));CF=camera(-12,17,290,(.06,-.36,-.2));CH=camera(-24,40,285,(.12,-.40,-.1))
L_=.394
def legs_(ry,f):
    H_=max(ry-(FL+.075),.03);d=min(math.hypot(f,H_),2*L_*.9995);b=math.degrees(math.acos(d/(2*L_)));a=math.degrees(math.atan2(f,H_));h=-(a+b);k=2*b;return dict(hipL=(h,0,-3),hipR=(h,0,3),knL=(k,0,0),knR=(k,0,0),anL=(-(h+k),0,0),anR=(-(h+k),0,0))
def slide(u,nod=0.,turn=46,wa=0.):
    ry=lp(0,FL+.150,u);x=lp(.27,.335,min(1,u*3));return dict(root=(x,ry,-.24),rroot=(0,-90,0),waist=(lp(3,9,u)+wa,0,0),neck=(4+16*u+nod,turn,0),shL=(-10,0,-9),shR=(-10,0,9),elL=(-30,0,0),elR=(-30,0,0),sc=.95,sx=.80,twL=0.,twR=0.,**legs_(ry,lp(.03,.57,u**1.2)))
def bel_(P,o=(0,0,0)):return HP(P,[(.02+o[0],.20+o[1],.21+o[2])],'b_tee')[0]
def armsf(P,u,lfloor=True):
    P=ik(P,bel_(P),'R',(-.2,-.2,.95),(1,0,0),key='bR')
    a=bel_(P,(.05,.05,.03));f=np.array([P['root'][0]-.10,FL+.085,P['root'][2]+.27])
    return ik(P,a*(1-u)+f*u if lfloor else a,'L',(-.5-.4*u,-.3+.3*u,-.6+.8*u),(1-u,-u,0),key='bL')
def save(k,o):pickle.dump(o,open(OUT+'a/'+k+'.pkl','wb'));print(k,round(time.time()-t0),flush=True)
def sh_(k,L):cv2.imwrite(OUT+'t/'+k+'.png',np.concatenate([q['im'] for q in L],1)[...,::-1])
Q='q' in A
if 'fall' in A:
    o=[];R=bath()
    for u in((0,.5,1) if Q else np.linspace(0,1,12)):
        P=armsf(slide(u,turn=lp(40,58,u)),ss_(np.array(u),.55,1.).item());o.append(shot(R+she(P),CS,dict(o=lp(.8,.55,u),brow=1.,mouth=.25*u,gaze=0.)))
    save('fall',o);sh_('fall',o)
if 'floor' in A:
    o={'f':[],'s':[],'h':[]};R=bath();bk=[V(K.LEM,lathe([(.001,0),(.10,0),(.135,.15),(.145,.155),(.145,.165),(.125,.165),(.092,.012),(.001,.012)],40,None,(-.20,FL,.22)),'gloss','bucket')]
    for j in range(1 if Q else 3):
        b=math.sin(j*2.09);P=armsf(slide(1.,nod=1.5*b,turn=60,wa=1.2*b),1.);o['f'].append(shot(R+she(P),CF,dict(o=.62,brow=1.2,mouth=.15)))
        P=slide(1.,nod=10+2*b,turn=34,wa=20+1.5*b);P=ik(P,bel_(P,(0,.02,0)),'R',(-.2,-.2,.95),(1,0,0),key='sR');m_=HP(P,[(0,.690,.155)],'f_skin')[0];P=ik(P,m_,'L',(-.3,.6,-.75),(1,0,0),key='sL');o['s'].append(shot(R+bk+she(P),CF,dict(o=.35,brow=1.3)))
        P=armsf(slide(1.,nod=9+1.5*b,turn=52,wa=3+b),1.);o['h'].append(shot(R+bk+she(P),CH,dict(o=.25,brow=1.1)))
    save('floor',o);sh_('floor',[o[k][0] for k in o])
if 'stand' in A:
    o=[];R=bath(False);bn=np.array([-.17,FL+.35,.18]);R+=binp(bn[0],bn[2])
    for j in range(1 if Q else 3):
        b=math.sin(j*2.09);P=dict(root=(.12,0,-.16),rroot=(0,-14,0),waist=(1+.8*b,0,0),neck=(6+b,-8,0),shL=(4,0,-7),shR=(-20,0,8),elL=(-16,0,0),elR=(-50,0,0),hipL=(0,0,-2),hipR=(0,0,2),knL=(1,0,0),knR=(1,0,0),anL=(0,0,0),anR=(0,0,0),sc=.95,sx=.80,twL=0.,twR=0.)
        h=np.array([-.13,.10+.006*b,.12]);P=ik(P,h,'R',(-.15,-.75,.6),(1,-.2,0),key='st');c=h+[-.0,-.055,.02];bx=[V(WHT,rbox(c[0]-.030,c[0]+.030,c[1]-.05,c[1]+.05,c[2]-.075,c[2]+.075,.005,2),'gloss','box'),V(K.MINT,rbox(c[0]-.032,c[0]+.032,c[1]-.052,c[1]-.028,c[2]-.077,c[2]+.077,.005,2),'gloss','bx2')];o.append(shot(R+bx+she(P),CS,dict(o=1.05,brow=.7,mouth=0.,gy=-.002)))
    save('stand',o);sh_('stand',o)
if 'doc' in A:
    o=[];S0=dict(SIT);import builtins
    for j in range(1 if Q else 3):
        b=math.sin(j*2.09);S=dict(S0,waist=(8+b,0,0),neck=(4+b,30,0));S=ik(ik(S,knee(S,'R',(.0,.05,.02)),'R',(.2,-.2,.9),(0,-1,0),key='dR'),knee(S,'L',(-.02,.05,.02)),'L',(-.2,-.2,.9),(0,-1,0),key='dL')
        D=dict(root=(.72,-.09,.14),rroot=(0,-62,0),hipL=(-86,0,-6),hipR=(-86,0,6),knL=(80,0,0),knR=(80,0,0),anL=(4,0,0),anR=(4,0,0),waist=(10-b,0,0),neck=(4,6,0),shL=(-30,0,-10),shR=(-30,0,10),elL=(-50,0,0),elR=(-50,0,0),sc=1.,sx=.92,twL=0.,twR=0.);D=ik(D,np.array([.38,.14,.36]),'R',(-.9,.1,.1),(0,.9,.2),key='gR')
        st=[V(K.MINT,lathe([(.001,-.07),(.17,-.07),(.18,-.05),(.18,-.02),(.15,0),(.001,0)],36,None,(.74,-.19,.13)),'cloth','stl'),V(K.STL,cyl((.74,-.25,.13),(.74,FLR,.13),.03),'gloss','stp')]
        se=[q for q in seated(S,tun=DR,hij=HIJ,tr=DR[:8])];d=render(room1(False)+couch()+plant(-.78,-.80)+se+doctor(D,skirt=False)+st,CT,aon=n,aol=.3,edge=.02,pls=[((-1.8,2.3,2.0),2.0,.32),((.0,1.2,2.6),.9,.25),((1.9,1.2,.6),1.2,.2)]);dn=list(d['names']);paint(d,o=1.,mouth=0.,brow=.1,bd=False,gaze=0.,gy=0.,who='fskin');m1,c1=d['ovm'].copy(),d['ovc'].copy();d['names']=[('skin' if q=='skinD' else q) for q in dn];faceit(d,1.,0.,who='skin');d['names']=dn;d['ovm']|=m1;d['ovc'][m1]=c1[m1];o.append(lit1(d))
    save('doc',[dict(im=q['im']) for q in o]);sh_('doc',o)
if 'glass' in A:
    K.HIJ[:]=HIJ;c=camera(0,0,560,(0,.53,0));r,m,v=glass(c,300,520);save('glass',dict(rim=r,m=m,v=v));cv2.imwrite(OUT+'t/glass.png',(r*255).astype(np.uint8))
