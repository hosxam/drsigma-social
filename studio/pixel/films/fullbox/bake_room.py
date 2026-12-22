import time;t0=time.time()
from bedr import *
which=sys.argv[1:]
def dump(n,o):pickle.dump(o,open(A_+n+'.pkl','wb'));print(n,round(time.time()-t0,1),flush=True)
FAR=dict(root=(0,-6,0),rroot=(-90,0,0))
def shot(ps,cam,e,mouth=0.,brow=-.6,aon=12,L=True,gaze=0.,gy=0.):
    d=render(ps,cam,aon=aon,aol=.3,edge=.02,pls=PLS);paint(d,o=e,mouth=mouth,brow=brow,who='fskin',bd=False,gaze=gaze,gy=gy);nm=np.array(d['names']+['']);A=d['A'];d['e']=d['e']&~(np.isin(nm[d['pid']],['top','robe'])&(A[...,1]>.42)&(A[...,1]<.535)&(np.abs(A[...,0])<.165)&('robe' in d['names'])&(cam is not CB));o=layers(d,cam);o.pop('X');o['her']=np.isin(nm[d['pid']],['fskin','hijab','h_skinc','m_slv','top','robe']);return o
BR=lambda q:reach(q,(-.012,.818,.098))
def bed_():
    base=room3()+bedp();S2=BR(SITH);o=dict(lie=[],up=[],hold=[],close=[])
    for b in(0,.5,1.):P=dict(LYH,neck=(26+1.2*b,0,0));o['lie'].append(shot(base+herb(P)+quilt1(P,-.42,0,b),CB,0.))
    for q in(.18,.4,.62,.82,.95):P=mix(LYH,S2,q);o['up'].append(shot(base+herb(P)+quilt1(P,lp(-.42,-.12,q)),CB,min(1,q*1.6),.35))
    dump('bed1',o)
    for a in(0,5,9):P=dict(S2);P['waist']=tuple(np.array(P['waist'])+[a*.6,0,0]);P['neck']=tuple(np.array(P['neck'])+[a,0,0]);P=BR(P);o['hold'].append(shot(base+herb(P)+quilt1(P,-.12),CB,.5,.25));o['close'].append(shot(base+herb(P)+quilt1(P,-.12),camera(-10,8,430,(.0,.56,-.4)),.45 if a<9 else 0,.3))
    dump('bed',o)
def tray(x,y,z):
    pl=lathe([(.001,0),(.07,0),(.115,.018),(.118,.018),(.07,-.006),(.001,-.006)],36,None,(x,y+.008,z));cup=lathe([(.03,0),(.042,.075),(.037,.075),(.028,.008),(.001,.008)],24,None,(x+.16,y,z-.05));bread=cat(ball((x-.02,y+.028,z),(.05,.02,.035)),ball((x+.045,y+.026,z+.03),(.03,.018,.03)))
    return [(pl,None,PL_['linen'],'gloss','plate'),(cup,None,PL_['coral'],'gloss','cup'),(bread,None,PL_['honey'],'x','bread')]
def bucket(c,ax=(0,1,0)):
    return [(lathe([(.001,0),(.10,0),(.145,.21),(.155,.215),(.155,.225),(.138,.222),(.095,.012),(.001,.012)],48,None,c),None,PL_['sea'],'gloss','bkt')]
def day_():
    base=room3()+bedp()+quilt1(FAR,-.42)+tray(.76,-.10,-.72);o=dict(sick=[],stand=[]);CSK=camera(-22,20,300,(.52,.20,-.05))
    for w,m in((30,.3),(42,1.),(48,1.),(38,.5)):
        P=dict(root=(.36,MT+.10,.05),rroot=(0,38,0),hipL=(-84,0,-9),hipR=(-84,0,9),knL=(80,0,0),knR=(80,0,0),anL=(0,0,0),anR=(0,0,0),waist=(w,0,0),neck=(w*.45,0,0),shL=(-52+w*.45,0,-2),shR=(-52+w*.45,0,2),elL=(-52,-20,0),elR=(-52,20,0),sc=.97,sx=.88)
        m_,v=lowrobe(P);R0=rot(0,38,0);c=np.array(P['root'])+R0@np.array([0,.07,.36]);P=hold(P,c+R0@np.array([.155,.11,-.02]),'L',down=tuple(R0@np.array([-.25,-.5,.8])));P=hold(P,c+R0@np.array([-.155,.11,-.02]),'R',down=tuple(R0@np.array([.25,-.5,.8])));o['sick'].append(shot(base+herb(P)+[(m_,v,PL_['peri'],'cloth','robe'),pose('h_boot',P,P2['beam'],'x')]+bucket(c),CSK,.0,m))
    CST=camera(-14,12,250,(.62,.22,-.2))
    for a in(0,1,2):
        P=dict(root=(.92,FL_+.86*.97,.10),rroot=(0,-24,0),shL=(2,0,-13),shR=(2,0,13),elL=(-14,0,0),elR=(-14,0,0),neck=(4-3*a,-6+3*a,0),waist=(1.*a,0,0));o['stand'].append(shot(base+herb(P,True),CST,1.,.0,-.5))
    dump('day',o)
def mri_():
    global PLS
    WH=PL_['linen'];th=np.linspace(0,2*np.pi,72,endpoint=False)
    def ring(r0,r1,z0,z1,p=6.):
        # rounded-square shell outside, round hole inside
        so=lambda a:1/((np.abs(np.cos(a))**p+np.abs(np.sin(a))**p)**(1/p));c=[];
        for r,z in((r0,z0),(r0,z1-.10),(r0+.05,z1-.02)):c.append(np.stack([r*np.sin(th),r*np.cos(th),np.full(72,z)],1))
        for k,z in((.96,z1),(1.,z1-.04),(1.,z0)):R=r1*so(th)*k;c.append(np.stack([R*np.sin(th),R*np.cos(th),np.full(72,z)],1))
        return loft(c)
    cy=.30;tr=lambda m,d:trimesh.Trimesh(np.asarray(m.vertices)+np.array(d),m.faces,process=False)
    room=[(BX(-6,4,FL_-.05,FL_,-2.6,4),None,PL_['sea'],'floor','floor'),(BX(-6,4,FL_,4.5,-2.6,-2.5),None,PL_['plum'],'wall','wall'),(tr(ring(.40,.98,-2.2,-.72),(0,cy,0)),None,WH,'gloss','gan'),
      (tr(loft([np.stack([r*np.sin(th),r*np.cos(th),np.full(72,z)],1) for r,z in((.46,-.735),(.50,-.715),(.54,-.735))]),(0,cy,0)),None,PL_['sea'],'gloss','lite'),(BX(-.24,.24,FL_,-.10,-.75,1.5),None,WH,'x','ped')]
    o=[];cam=camera(-30,20,150,(.02,.22,-.05));PLS=[((-1.4,2.2,1.8),2.4,.25),((0,.95,-.60),1.0,.2),((1.4,1.8,1.6),1.8,.3)]
    for i in range(7):
        z=lp(.62,-.42,i/6);P=dict(root=(0,.075,z),rroot=(-90,0,0),neck=(4,0,0),shL=(2,0,-8),shR=(2,0,8),elL=(-10,0,0),elR=(-10,0,0));f=(cat(rbox(-.22,.22,-.10,-.03,z-.98,z+.95,.03,4)),None,PL_['coral'],'cloth','tab');r=robe(dict(P,sc=.97))
        v=np.asarray(r[0].vertices).copy();v[:,1]=np.maximum(v[:,1],-.02);bl=grid(lambda u,w_:((2*u-1)*.33,-.075+.385*math.sqrt(max(0,1-(2*u-1)**4))+.006*math.sin(w_*30+u*9),z+lp(-.02,.955,w_)),40,50);d=render(room+[f]+herb(P)+[(trimesh.Trimesh(v,r[0].faces,process=False),r[1],PL_['peri'],'cloth','robe'),(bl,None,PL_['honey'],'cloth','blk')],cam,aon=9,aol=.35,edge=.02,pls=PLS);paint(d,o=0.,who='fskin',bd=False);q=layers(d,cam);q.pop('X');o.append(q);print(i,flush=True)
    dump('mri',o)
if 'bed' in which:bed_()
if 'day' in which:day_()
if 'mri' in which:mri_()
