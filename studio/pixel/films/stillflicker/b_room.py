"""the scan room: a dim green room lit by one amber screen; she lies propped up, clothed, dress and scarf on; the doctor sits beyond the couch and holds her hand"""
import sys;sys.path.insert(0,'/home/claude/px/vid/stillflicker')
from ward import *
import ward,time;t0=time.time();HERE='/home/claude/px/vid/stillflicker/'
SK1=hx('32140e 542618 7c402c a25c40 c07a56 d89870 e8b48c f4ceae fce2ca fff2e4 ffffff');SK2=hx('200c08 3a1a12 58301f 784630 966044 b07a5a c89674 dcb294 ecccb4 f8e4d2 ffffff')
G_=dict(wall=hx('06140f 0a2018 102e22 183e2e 22503c 2e644c 40795e 588f74 78a88e a0c4ae d0e4d6'),dado=hx('0a1418 10202a 182e3a 223e4c 2e5060 3e6476 527a8c 6c92a2 8eacb8 b4c8d0 dce6ea'),
 floor=hx('120e14 1c1820 28222e 362e3c 463c4c 584c5e 6c5e70 847488 a08ea2 c0b0c0 e4dce4'),scarf=hx('0c1c34 14304e 1e486a 2e6286 447ea0 629ab4 84b4c6 a8ccd6 cae0e4 e6f2f2 ffffff'),
 dress=hx('200a22 38143a 522252 6c346a 864a82 a0649a b882b0 cea2c6 e2c4da f2e2ee ffffff'),coat=hx('2a3450 445070 646f8e 8890aa a8b0c4 c4cad8 dadee8 ebeef4 f7f9fc ffffff ffffff'),
 dsc=hx('0a1a34 10284c 183a66 224e80 32669a 4a80b0 6a9cc4 90b8d6 b8d2e6 deeaf4 ffffff'),blank=hx('0c2a30 123c42 1a5056 26666a 387e7e 509692 70aea6 96c6ba bedcd0 e2f0e8 ffffff'),
 mach=hx('2a2e3a 3e4452 545c6c 6e7686 8a92a0 a6aeb8 c0c6ce d6dae0 e8ebee f6f8f8 ffffff'),blk=hx('06080e 0a0e16 10151e 181e28 222934 2e3642 3e4754 525c6a 6c7684 90989f c0c6ca'),
 ter=hx('2a0e0a 461a12 66281c 863a28 a44e36 bc664a ce8262 dea080 ecc0a4 f6dcc8 fff4ea'),leaf=hx('04160c 08281a 0e3c26 185434 266c44 3a8656 56a06c 7cba88 a6d2aa d0e8d0 f2fbf2'))
X_=.98;MZ=(.00,.62);MY=(.72,1.20)                          # screen: z and y ranges
TH_=math.radians(0)
def room_(scr=True):
    X=X_;wx=lambda a,b,y0,y1,z0,z1:BX(X+a,X+b,y0,y1,z0,z1);P=[(BX(-6,X,FL_-.05,FL_,-2.6,2.6),None,G_['floor'],'floor','floor')]
    P.append((wx(0,.06,-.05,3.,-2.6,2.6),None,G_['wall'],'wall','wall'));P.append((wx(0,.06,FL_,-.05,-2.6,2.6),None,G_['dado'],'wall','dado'));P.append((cat(wx(-.03,.0,-.08,-.02,-2.6,2.6),wx(-.018,0,FL_,FL_+.10,-2.6,2.6)),None,G_['mach'],'x','trim'))
    cur=lambda z0,z1,n:grid(lambda u,v:(X-.18+.050*np.sin(u*n)+.015*np.sin(u*n*.37+v*2),lp(-.72,1.85,v),lp(z0,z1,u)+.010*np.sin(v*5+u*30)),170,20)
    P.append((cur(-2.6,-1.10,70),None,G_['ter'],'cloth','cur'));P.append((cyl((X-.18,1.89,-2.6),(X-.18,1.89,2.6),.018),None,G_['mach'],'gloss','rail'))
    P.append((cat(BX(-6,X,FL_,3.,-2.1,-2.04)),None,G_['wall'],'wall','wall2'));P.append((cat(rbox(-.52,-.06,.38,1.30,-2.04,-1.99,.012,2)),None,G_['mach'],'x','wf'));P.append((cat(*[BX(-.48,-.10,.43+i*.075,.43+i*.075+.052,-1.99,-1.975) for i in range(11)]),None,G_['scarf'],'x','slat'))
    # picture of a leaf, small shelf with a plant
    P.append((cat(wx(-.03,0,1.12,1.58,-.92,-.56)),None,G_['mach'],'x','pf'));P.append((wx(-.034,-.03,1.15,1.55,-.89,-.59),None,G_['blank'],'x','pic'))
    lf=[]
    for i in range(7):
        s=(-1)**i;y=1.20+i*.045;lf.append(grid(lambda u,v:(X-.038,y+.10*u*.6+(v-.5)*.05*math.sin(math.pi*min(1,u+.05)),-.74+s*u*.11),10,5))
    P.append((cat(*lf,cyl((X-.038,1.17,-.74),(X-.038,1.52,-.74),.005,6)),None,G_['leaf'],'x','pleaf'))
    # the screen on its arm
    z0,z1=MZ;y0,y1=MY;Xs=X-.20
    P.append((cat(rbox(Xs-.05,Xs+.02,y0-.05,y1+.05,z0-.05,z1+.05,.025,3),cyl((Xs,.95,.31),(X,.95,.31),.03),rbox(X-.03,X,.82,1.08,.21,.41,.01,2)),None,G_['blk'],'gloss','frame'));P.append((BX(Xs-.056,Xs-.050,y0,y1,z0,z1),None,G_['blk'],'x','lcd'))
    # the machine at the foot end: console, keys, probe holder
    P.append((cat(rbox(.42,.86,-.06,.02,1.02,1.52,.03,3),rbox(.50,.84,FL_+.12,-.08,1.10,1.46,.03,3)),None,G_['mach'],'gloss','mach'));P.append((cat(rbox(.46,.80,.018,.030,1.07,1.47,.005,1)),None,G_['blk'],'x','keys'))
    P.append((cat(*[ball((.50+.075*i,.034,1.11+.055*j),(.022,.010,.018)) for i in range(4) for j in range(6)]),None,G_['dado'],'gloss','kb'));P.append((ball((.56,.045,1.36),(.045,.035,.045)),None,G_['scarf'],'gloss','trk'))
    return P
def hbed2():
    o=[]
    for q in hbed():
        if q[4] in('pole','ivb'):continue
        c={'matt':G_['dado'],'pill':G_['mach'],'frame':G_['blk'],'leg':G_['mach']}.get(q[4]);o.append(q if c is None else q[:2]+(c,)+q[3:])
    return o
ward.V_['wine']=G_['dress'];ward.PL_['linen']=G_['scarf'];ward.PL_['sea']=G_['coat'];ward.V_['navy']=hx('1a1236 2a2050 3e3270 564890 7060ac 8c7ec4 a89cd6 c2b8e4 dad4f0 eeeaf8 ffffff')
def ladyb(P):
    R=[]
    for q in her(P):R.append(q[:2]+(SK1,)+q[3:] if q[4] in('fskin','h_skinc') else q)
    R.append(bib2(P,G_['scarf']));return R
def bib2(P,pal):
    """the long end of the scarf: over the shoulders and well down the front"""
    P=dict(dict(sc=.98,sx=.88),**P)
    def bib(u,v):
        a=(u-.5)*math.radians(350);sd=abs(math.sin(a));fr=max(0,math.cos(a));y=lp(.660,.485-.10*fr**1.5+.02*sd+.010*math.sin(u*37),v);g=v**.7;Y_=[.36,.42,.48,.53,.57,.60,.63,.67];rx=np.interp(y,Y_,[.262,.262,.255,.232,.180,.130,.100,.082]);rz=np.interp(y,Y_,[.205,.200,.188,.165,.136,.114,.104,.098]);f=(.010*math.sin(a*7+y*40)+.006*math.sin(a*15-y*50))*g;q=.85;return ((rx+f)*math.copysign(sd**q,math.sin(a)),y,(rz+f)*math.copysign(abs(math.cos(a))**q,math.cos(a))-.012)
    b=grid(bib,140,40);v=np.asarray(b.vertices,float);Z=(0,0,0);return (trimesh.Trimesh(poser(dict(P,shL=Z,shR=Z,elL=Z,elR=Z))(v,'b_tee'),b.faces,process=False),v,pal,'cloth','hijab')
def blanket(P):
    """a soft blanket from the waist down"""
    def f(u,v):
        z=lp(.02,1.02,v);x=lp(-.47,.47,u);a=abs(x);bod=.17*(1-v*.55)+.03*math.exp(-((v-.95)/.07)**2)
        y=MT+.02+bod*math.exp(-(x/.21)**4)+.007*math.sin(x*30+z*9)+.006*math.sin(z*26+x*8)
        if a>.40:y-=(a-.40)*3.2
        return (math.copysign(min(a,.43),x),y,z)
    m=grid(f,90,90);h=grid(lambda u,v:(lambda p:(p[0]*1.004,p[1]+.012,.02-.03+.085*v))(f(u,0)),90,8);return [(m,None,G_['blank'],'cloth','blank'),(h,None,G_['mach'],'cloth','hem')]
ward.BA=60
PB=dict(root=(0,.035,-.10),rroot=(-80,0,0),hipL=(-8,0,-3),hipR=(-8,0,3),waist=(53,0,0),neck=(10,0,0),shL=(-4,0,-13),shR=(-4,0,13),elL=(-26,0,0),elR=(-26,0,0),sc=.97,sx=.80)
LAPT=np.array([.09,MT+.275,.07])
def poses():
    """her far hand lies on the blanket, the doctor's hand covers it"""
    f=A_+'poses.pkl'
    if os.path.exists(f):return pickle.load(open(f,'rb'))
    P=hold2(PB,LAPT,'L',(-.35,-.1,.95),(0,-1,0));P=hold2(P,np.array([-.13,MT+.25,.03]),'R',(.45,-.1,.9),(0,-1,0))
    D=dict(root=(.62,FL_+.60,.12),rroot=(0,-96,0),hipL=(-84,0,-6),hipR=(-84,0,6),knL=(82,0,0),knR=(82,0,0),anL=(0,0,0),anR=(0,0,0),waist=(20,0,0),neck=(2,14,0),shL=(-20,0,-10),shR=(-20,0,10),elL=(-40,0,0),elR=(-40,0,0),sc=.95,sx=.80)
    D=hold2(D,LAPT+np.array([.0,.052,.0]),'R',(-.92,-.15,-.25),(0,-1,0));D=hold2(D,np.array([.30,MT+.10,.34]),'L',(-.9,-.2,.1),(0,-1,0));pickle.dump((P,D),open(f,'wb'));return P,D
def docb(D):
    R=[]
    for q in doc(D):
        c={'dskin':SK2,'dhand':SK2,'h_trou':G_['dsc']}.get(q[4]);R.append(q if c is None else q[:2]+(c,)+q[3:])
    return R+[(rbox(.44,.84,FL_+.40,FL_+.47,-.10,.32,.03,3),None,G_['blk'],'x','stool'),(cyl((.64,FL_,.11),(.64,FL_+.42,.11),.03),None,G_['mach'],'gloss','stl')]
PLR=[((-1.6,2.2,1.2),2.4,.35),((.62,.94,.31),1.05,.24)]          # dim room, the screen
def lay2(d,cam):
    e=d['e'];o={};L0=np.minimum(d['PL'][0]*1.2,1.2);L1=np.minimum(d['PL'][1]*1.7,1.5)
    a=pal_(d,.12+.66*d['v']+.14*np.minimum(L0,1))*(np.array((.30,.36,.46))+q8(L0)*np.array((.24,.26,.30)));a[e]=a[e]*.1+np.array([4,5,12]);o['f']=np.clip(a,0,255).astype(np.uint8)
    a=pal_(d,.16+.62*d['v']+.26*np.minimum(L1,1))*(q8(L1)*np.array((1.02,.70,.36)));a[e]=0;o['s']=np.clip(a,0,255).astype(np.uint8);nm=np.array(d['names']+['']);p=nm[d['pid']];o['lcd']=p=='lcd';o['blk']=np.isin(p,['blank','hem']);return o
def shot2(ps,cam,faces,aon=10):
    d=render(ps,cam,aon=aon,aol=.3,edge=.02,pls=PLR);m=c=None
    for who,kw in faces:
        paint(d,**dict(dict(o=1.,mouth=0.,brow=.1,bd=False,gaze=0.,gy=0.),**kw),who=who)
        if m is None:m,c=d['ovm'].copy(),d['ovc'].copy()
        else:k=d['ovm'];m|=k;c[k]=d['ovc'][k]
    if m is not None:d['ovm'],d['ovc']=m,c
    o=lay2(d,cam);Xs=X_-.256;o['q']=proj(cam,np.array([(Xs,MY[1],MZ[0]),(Xs,MY[1],MZ[1]),(Xs,MY[0],MZ[1]),(Xs,MY[0],MZ[0])]))[:,:2];return o
flat2=lambda o,s=1.:np.clip(o['f'].astype(float)+o['s']*float(s),0,255).astype(np.uint8)
CW=camera(76,9,182,(.4,.40,-.12));CP=camera(8,6,520,(.0,.49,-.60));CH=camera(52,34,560,(.08,-.02,.06))
AWAY=dict(neck=(16,-50,-4));TO=dict(neck=(6,26,0))
def nk(P,k,**kw):return dict(P,neck=tuple(lp(np.array(TO['neck'],float),np.array(AWAY['neck'],float),k)),**kw)
def sh(L,f,k=1.6):cv2.imwrite(HERE+f,cv2.resize(np.concatenate(L,1),None,fx=k,fy=k,interpolation=0)[...,::-1])
CT=camera(30,8,300,(.31,.44,-.30))
def talkp(P,D,b=0.):return dict(P,neck=(4,12,0)),dict(D,waist=(20+1.5*b,0,0),neck=(4+3*b,24+4*b,0))
if __name__=='__main__':
    P,D=poses();B=room_()+hbed2()+blanket(P);A=sys.argv[1:];q='q' in A;n=4 if q else 11;tm=lambda *a:print(*a,round(time.time()-t0,1),flush=True)
    F=lambda o=1.,b=.0,**k:('fskin',dict(o=o,brow=b,**k))
    if 'wide' in A:
        o=[]
        for k,e,b in((0,1,.1),(.3,1,0),(.6,.9,-.1),(1.,.75,-.3),(1.,.06,-.3)) if not q else ((0,1,.1),(1,.75,-.3)):o.append(shot2(B+ladyb(nk(P,k))+docb(D),CW,(F(e,b),('dskin',{})),n));tm('w',k)
        if not q:pickle.dump(o,open(A_+'wide.pkl','wb'))
        sh([flat2(a) for a in o],'t/wide.png',1.3)
    if 'hand' in A:
        o=[]
        for b in((0,1,2) if not q else (0,)):o.append(shot2(B+ladyb(nk(P,1))+docb(dict(D,waist=(20+.8*b,0,0))),CH,(),n));tm('h',b)
        if not q:pickle.dump(o,open(A_+'hand.pkl','wb'))
        sh([flat2(a) for a in o],'t/hand.png',1.3)
    if 'talk' in A:
        o=[]
        for b,e in(((0,1),(.5,1),(1,1),(0,.06)) if not q else ((0,1),)):
            p,d=talkp(P,D,b);o.append(shot2(B+ladyb(p)+docb(d),CT,(F(e,-.1),('dskin',dict(brow=.3))),n));tm('t',b)
        if not q:pickle.dump(o,open(A_+'talk.pkl','wb'))
        sh([flat2(a) for a in o],'t/talk.png',1.3)
    if 'bed' in A:
        import bedr
        bedr.PL_.update(plum=hx('0a1226 121c38 1c2a4c 283a62 364c7a 486292 5e7aaa 7a96c0 9cb4d4 c2d2e6 e8eef6'),sea=G_['dado'],linen=G_['mach'],honey=G_['scarf'],peri=G_['blank'])
        d=render(bedr.room3()+bedr.bedp()+bedr.herb(bedr.LYH)+bedr.quilt1(bedr.LYH,-.12),bedr.CB,aon=n,aol=.3,edge=.02,pls=bedr.PLS);paint(d,o=.9,mouth=0.,brow=-.2,who='fskin',bd=False);L=bedr.layers(d,bedr.CB);im=np.clip(L['n']*1.2+L['d']*.25,0,255).astype(np.uint8);sk=L['sky']
        if not q:pickle.dump(dict(im=im,sky=sk),open(A_+'bed.pkl','wb'))
        sh([im],'t/bed.png',1.3);tm('bed')
