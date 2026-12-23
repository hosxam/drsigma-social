"""fridge from inside, the family at the table, the scanner, the tablets"""
from dad import *
FKL=[((.1,1.15,1.0),1.5,.35),((1.2,.6,1.2),1.2,.2)]
ICE=hx('16303c 224454 325c6e 467688 5e90a0 7caab6 9cc2ca bcd8dc d8eaea eef6f4 ffffff')
CF=camera(16,14,560,(0,.30,0))
def fridge():
    """open fridge, front at z=.25"""
    X=.40;P=[(BX(-X-.05,-X,-.45,.95,-.38,.22),None,ICE,'x','sl'),(BX(X,X+.05,-.45,.95,-.38,.22),None,ICE,'x','sr'),(BX(-X,X,-.45,.95,-.42,-.38),None,ICE,'x','bk'),(cat(*[rbox(-X,X,y,y+.016,-.36,.18,.006,2) for y in(.02,.44)]),None,PC['white'],'gloss','sh'),(cat(*[rbox(-X,X,y-.004,y+.022,.172,.19,.006,2) for y in(.02,.44)]),None,PC['grey'],'gloss','rim')]
    P.append((rbox(-.13,.13,.86,.92,-.32,-.16,.02,3),None,PC['yel'][5:],'flatc','lamp'))
    bot=lambda x,z,y=.036:(lathe([(.001,0),(.062,0),(.066,.01),(.066,.19),(.030,.262),(.030,.292),(.001,.292)],30,None,(x,y,z)),lathe([(.001,.29),(.034,.29),(.034,.322),(.001,.323)],24,None,(x,y,z)),lathe([(.0675,.055),(.0675,.150)],30,None,(x,y,z)))
    a,b,c=bot(-.17,-.02);P+=[(a,None,PC['white'],'gloss','milk'),(b,None,PC['blue'],'gloss','cap'),(c,None,PC['blue'],'x','lab')]
    jar=lathe([(.001,0),(.055,0),(.058,.01),(.058,.10),(.048,.12),(.001,.12)],26,None,(-.31,.036,-.16));P+=[(jar,None,PC['red'],'gloss','jam'),(cyl((-.31,.155,-.16),(-.31,.178,-.16),.052,24),None,PC['yel'],'gloss','jl')]
    P.append((cat(rbox(.10,.36,.036,.10,-.30,-.12,.015,3)),None,PC['oran'],'x','box'));P.append((cat(*[ball((.14+.062*i,.125,-.25+.08*j),(.028,.036,.028)) for i in range(4) for j in range(2)]),None,PC['cream'],'gloss','egg'))
    P.append((cat(*[ball((x,.50,z),(.052,.050,.052)) for x,z in((-.30,-.05),(-.19,-.06),(-.25,-.16))]),None,PC['red'],'gloss','tom'));P.append((cat(cyl((.02,.456,-.12),(.02,.53,-.12),.10,34)),None,PC['yel'],'x','cheese'));P.append((rbox(.18,.36,.456,.64,-.24,-.06,.02,3),None,PC['teal'],'x','tub'))
    P.append((cat(rbox(-.36,.36,-.42,-.05,-.30,.16,.02,3)),None,PC['glass'][3:],'gloss','draw'));P.append((rbox(-.12,.12,-.16,-.13,.155,.185,.01,2),None,PC['white'],'gloss','dh'))
    return P
def bfridge():
    F=fridge();o=[];B=dict(DD,root=(.62,-.28,.95),rroot=(0,196,0),waist=(4,0,0),neck=(6,0,0),shL=(-4,0,-13),shR=(-4,0,13),elL=(-18,0,0),elR=(-18,0,0))
    KP=np.array([.045,.20,.03])      # where the ring lies
    end=KP+np.array([-.06,.06,.05]);B=dict(B,root=tuple(end+np.array([.30,-.50,.62])));PE=ik(B,'R',end,(-.7,-.25,-.75),(0,-1,.1))
    for i,k in enumerate((0.,.35,.7,1.,1.,.55)):
        q=lp(end+np.array([.34,.10,.25]),end,k);Pz=dict(PE,root=tuple(np.array(PE['root'])+q-end));L=[z for z in dad(Pz,specs_=False) if z[4] in('skin','card')]
        # only the arm comes into the picture
        L=[armcut('h_skinc',Pz,SKD,'skin',lambda c:isarm(c)&(c[:,0]<0)&(c[:,1]<.13)),armcut('card',Pz,CARD,'cloth',lambda c:isarm(c)&(c[:,0]<0))]
        kk=hpt(Pz,'R')+np.array([-.02,-.03,-.01]) if i<4 else KP+np.array([0,-.0,0]);K_=keys_(tuple(kk),(0,-1,0),1.15)
        if i>=4:                                     # keys lie flat on the shelf beside the milk
            K_=[(trimesh.Trimesh((np.asarray(m.vertices)-kk)@rot(90,25,0).T*1.1+np.array([.035,.050,.02]),m.faces,process=False),r_,p_,s_,n_) for m,r_,p_,s_,n_ in K_]
        d=render(F+L+K_,CF,w=300,h=520,aon=10,aol=.2,edge=.012,pls=FKL);u=lit(d,CF,'day');u['im'][~d['m']]=(24,40,52);u['key']=tuple(proj(CF,np.array([[.04,.05,.05]]) if i>=4 else np.array([kk]),300,520)[0,:2]);u['cam']=1;o.append(u);print('fr',i,round(time.time()-t0,1),flush=True)
    d=render(F+K_,CF,w=300,h=520,aon=10,aol=.2,edge=.012,pls=FKL);u=lit(d,CF,'day');u['im'][~d['m']]=(24,40,52);u['key']=o[-1]['key'];u['cam']=1;o.append(u);dump('fridge',o);return o
CT_=camera(-26,10,205,(.02,.22,-.5));TLS=[((-1.6,1.9,1.5),2.2,.25),((.9,1.4,.4),1.1,.15)]
def rest(who,root,ry,**kw):
    P=base(who,root=(root[0],FL0+.915*WHO[who]['sc'],root[1]),rroot=(0,ry,0),shL=(0,0,-13),shR=(0,0,13),elL=(-14,0,0),elR=(-14,0,0),neck=(1,0,0),waist=(5,0,0));P.update(kw);return P
def bfam():
    """he sits at the kitchen table, tired; his daughter talks over his head"""
    K=[q for q in kitch() if q[4] not in('cup_',)]+cdoor(0);WHO['D'].update(dr=PC['blue'],hj=PC['yel']);T=[(cat(rbox(-.55,.95,-.24,-.19,-.02,.62,.015,3),*[rbox(x-.03,x+.03,FL0,-.24,z-.03,z+.03,.008,2) for x in(-.48,.88) for z in(.05,.55)]),None,OAK,'wood3','table'),(cat(rbox(-.02,.46,-.50,-.45,-.66,-.18,.012,2),*[rbox(x-.02,x+.02,FL0,.14,-.68,-.64,.008,2) for x in(.01,.43)],*[rbox(.01,.43,y,y+.07,-.68,-.65,.01,2) for y in(-.12,.05)]),None,PC['red'],'wood3','chair')]
    S=dict(DD,root=(.22,-.38,-.42),rroot=(0,6,0),waist=(16,0,0),neck=(16,0,4),shL=(-26,0,-8),shR=(-26,0,8),elL=(-52,0,0),elR=(-52,0,0),hipL=(-86,0,-4),hipR=(-86,0,4),knL=(82,0,0),knR=(80,0,0));S=ik(S,'L',(.34,-.165,.22),(-.8,0,.5),(0,-1,0));S=ik(S,'R',(.06,-.165,.24),(.8,0,.5),(0,-1,0))
    dd=rest('D',(-.42,-.46),24,waist=(4,0,0),neck=(2,26,0));d1=hands_(dd,R=((-.24,.36,.34),(-.45,.35,.7)),L=((.16,.16,.26),(-.7,-.1,.6)));o=[]
    for i,(m,mv,e) in enumerate(((0.,0,.55),(1.,1,.5),(.5,.5,.10))):
        L2,_=woman('D',dict(d1,neck=(2,26,3*mv)));o.append(shotk(K+T+dad(S)+L2,CT_,w=380,mood='room',aon=9,pls=TLS,faces=[('skin',dict(o=e,brow=-.3)),('fskin',dict(mouth=m,brow=.5,gaze=.002))]));print('fam',i,round(time.time()-t0,1),flush=True)
    dump('fam',o);return o
CS=camera(-34,12,205,(.05,.10,.2))
def bscan():
    """a CT ring, feet towards us, he lies calm and clothed"""
    Z=-.62;th=np.linspace(0,2*np.pi,72);o=[];ring=lathe([(.46,-.20),(.92,-.22),(1.0,-.16),(1.0,.16),(.92,.22),(.50,.20),(.44,.12),(.44,-.12),(.46,-.20)],72);v=np.asarray(ring.vertices);ring=trimesh.Trimesh(np.stack([v[:,0],v[:,2]+.10,v[:,1]+Z],1),np.asarray(ring.faces)[:,::-1],process=False)
    G_=[(BX(-5,5,FL0-.05,FL0,-3,8),None,PC['teal'],'floor','floor'),(BX(-5,5,FL0,3,-2.1,-2.0),None,PC['sand'],'wall','wall'),(cat(BX(-5,5,.10,.16,-2.0,-1.98)),None,PC['oran'],'x','stripe'),(ring,None,PC['white'],'gloss','ring'),(cat(rbox(-1.0,1.0,FL0,-.62,Z-.20,Z+.20,.05,3)),None,PC['white'],'gloss','foot')]
    a=np.linspace(0,2*np.pi,60);G_.append((cat(*[cyl((.56*math.cos(p),.10+.56*math.sin(p),Z+.215),(.56*math.cos(q),.10+.56*math.sin(q),Z+.215),.014,8) for p,q in zip(a,a[1:])]),None,PC['yel'][4:],'flatc','glow'))
    G_.append((cat(rbox(.70,.86,.34,.62,Z+.20,Z+.25,.02,2)),None,PC['navy'],'gloss','panel'))
    for i,dz in enumerate((.70,.50,.30,.12)):
        tb=[(rbox(-.24,.24,-.20,-.14,-1.0+dz,1.25+dz,.03,3),None,PC['blue'],'x','tab'),(rbox(-.17,.17,FL0,-.20,.35,1.35,.03,3),None,PC['white'],'gloss','ped'),(rbox(-.15,.15,-.14,-.06,-.98+dz,-.66+dz,.035,3),None,PC['white'],'cloth','pil')]
        Q_=dict(DD,root=(0,-.035,-.05+dz),rroot=(-90,0,0),neck=(8,0,0),waist=(2,0,0),shL=(-4,0,-15),shR=(-4,0,15),elL=(-14,0,0),elR=(-14,0,0));o.append(shotk(G_+tb+dad(Q_),CS,w=360,mood='day',aon=9,pls=[((-1.6,2.2,2.4),3.0,.3),((0,.10,Z+.5),.7,.2)],faces=[('skin',dict(o=.8))]));print('ct',i,round(time.time()-t0,1),flush=True)
    dump('scan',o);return o
def btabs():
    """a plain tablet bottle and tablets on the oak top"""
    cam=camera(-16,20,620,(0,.10,0));r=np.random.default_rng(4);T=lathe([(.001,-.010),(.024,-.010),(.028,-.005),(.028,.005),(.024,.010),(.001,.010)],26);q=[]
    for i in range(16):a=r.uniform(-.2,3.4);d=r.uniform(.12,.25);R0=rot(r.normal(0,5),r.uniform(0,360),r.normal(0,5));q.append(trimesh.Trimesh(np.asarray(T.vertices)@R0.T+np.array([d*math.cos(a),.012,d*math.sin(a)*.8]),T.faces,process=False))
    P=[(BX(-3,3,-.06,0,-3,3),None,OAK,'wood3','top'),(lathe([(.001,0),(.085,0),(.09,.01),(.09,.20),(.075,.225),(.070,.24),(.001,.24)],44),None,PC['oran'],'gloss','bot'),(lathe([(.0915,.045),(.0915,.165)],44),None,PC['white'],'x','lab'),(lathe([(.001,.235),(.082,.235),(.084,.24),(.084,.285),(.078,.292),(.001,.293)],44),None,PC['white'],'gloss','cap'),(cat(*q),None,PC['red'],'gloss','t')]
    d=render(P,cam,w=300,h=520,aon=14,aol=.12,edge=.006,pls=[((-1.,1.4,1.2),1.8,.25),((.6,.4,.5),.5,.1)]);o=lit(d,cam,'day');o['cam']=1;dump('tabs',o);return [o]
if __name__=='__main__':
    R=[]
    for k in sys.argv[1:]:R=dict(fr=bfridge,fam=bfam,ct=bscan,tabs=btabs)[k]();[r.update(cam=1) for r in R];showim(R,'t/m_%s.png'%k,.9)
