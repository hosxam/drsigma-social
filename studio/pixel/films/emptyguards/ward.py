"""a bright ward by day: apricot wall, big tear-off calendar, thermometer screen, the woman (clothed, scarf on) propped up in bed, her doctor"""
from bedr import *
import time;t0=time.time()
V_=dict(cur=hx('04201e 08322e 0e4842 165f56 22776a 33907f 4aa895 68bfab 90d4c1 bce7d8 e6f8f0'),coral=hx('2a0812 480f1c 6c1a28 922a34 b4403e d05c4c e67e62 f4a080 fbc4a6 fee4d0 fff6ec'),wine=hx('16040e 2c0a1c 45112c 60193c 7c254c 98365f b04e74 c66e8c d994a8 eabec8 f8e4e8'),apri=hx('1a1630 28224a 383062 4a407a 5e5292 7466a8 8c80bc a69ace c2b8de dcd6ee f4f0fa'),dado=hx('0e0c22 181636 24204c 322c62 423a78 544c8e 6a62a4 847cba a29cce c4c0e2 eae8f6'),
 indigo=hx('0a0a26 14143e 20205a 2e2e78 403f96 5654b0 706ec6 8f8dd8 b1b0e6 d3d2f2 f2f2fe'),lilac=hx('2c2440 443a5e 5e527c 7a6c98 9688b0 b0a4c6 c8bed8 dcd4e6 ece8f2 f8f6fa ffffff'),
 mari=hx('3a1604 5e2a06 88440a b06210 d08220 e69e38 f4b85a fccf82 fee2ac fff2d4 fffcf2'),blank=hx('06242c 0a3a44 10525c 1a6c74 28888c 3ea2a0 60bab2 8ad0c4 b4e2d8 d8f2ea f6fefa'),
 floor=hx('2c2832 464050 605a6a 7c7584 978f9c b0a9b2 c6c0c6 d8d4d8 e8e4e6 f4f2f2 ffffff'),navy=hx('06101e 0c1c32 142c4a 1e3e64 2c5280 40689a 5a82b2 7c9ec6 a2bcd8 c8d8e8 eef4fa'))
XW_=.92;BP=-.17;BA=48
CZ0,CZ1,CY0,CY1=-.66,.06,.80,1.62           # calendar
UZ0,UZ1,UY0,UY1=-.16,.44,.80,1.22         # thermometer screen
W0,W1,Wy0,Wy1=.50,1.22,.86,1.66
def ward():
    X=XW_;wx=lambda a,b,y0,y1,z0,z1:BX(X+a,X+b,y0,y1,z0,z1)
    P=[(BX(-6,X,FL_-.05,FL_,-2.6,2.6),None,V_['floor'],'floor','floor')]
    P.append((wx(0,.06,.30,3.,-2.6,2.6),None,V_['apri'],'wall','wall'));P.append((wx(0,.06,FL_,.30,-2.6,2.6),None,V_['dado'],'wall','dado'))
    P.append((cat(wx(-.03,.0,.27,.33,-2.6,2.6),wx(-.018,0,FL_,FL_+.10,-2.6,2.6)),None,PL_['linen'],'x','trim'))
    # the pleated curtain on its rail, both sides of the bay
    cur=lambda z0,z1,n:grid(lambda u,v:(X-.16+.045*np.sin(u*n)+.015*np.sin(u*n*.37+v*2),lp(-.62,1.62,v),lp(z0,z1,u)+.010*np.sin(v*5+u*30)),150,20)
    P.append((cat(cur(.62,2.4,62),cur(-2.4,-1.18,44)),None,V_['cur'],'cloth','cur'));P.append((cyl((X-.16,1.66,-2.5),(X-.16,1.66,2.5),.018),None,PL_['linen'],'gloss','rail'))
    # monitor on an arm, gas outlets, a clock
    P.append((rbox(X-.11,X-.02,UY0-.04,UY1+.05,UZ0-.05,UZ1+.05,.03,3),None,PL_['linen'],'gloss','unit'));P.append((wx(-.124,-.116,UY0,UY1,UZ0,UZ1),None,P2['dark'],'x','lcd'))
    P.append((cat(rbox(X-.05,X,.42,.56,-.78,-.42,.012,2)),None,PL_['linen'],'x','gas'));P.append((cat(*[cyl((X-.085,.49,z),(X-.04,.49,z),.028,18) for z in(-.70,-.60,-.50)]),None,V_['coral'],'gloss','outl'))
    P.append((cyl((X-.03,1.42,-.55),(X,1.42,-.55),.13,36),None,PL_['linen'],'x','clkf'));P.append((cat(cyl((X-.04,1.42,-.55),(X-.04,1.51,-.52),.006,6),cyl((X-.04,1.42,-.55),(X-.04,1.44,-.62),.008,6)),None,P2['dark'],'x','clkh'))
    return P
def back(q):
    """head end of the mattress turned up by BA degrees about the pivot"""
    a=np.radians(BA);v=np.asarray(q,float).copy();y,z=v[:,1]-MT,v[:,2]-BP;w=ss_(-z,-.04,.10);aa=a*w;v[:,1]=MT+y*np.cos(aa)-z*np.sin(aa);v[:,2]=BP+y*np.sin(aa)+z*np.cos(aa);return v
def hbed():
    W=W_-.06;m=rbox(-W,W,MT-.13,MT,-1.02,1.04,.04,5);m=trimesh.Trimesh(back(m.vertices),m.faces,process=False);P=[(m,None,PL_['linen'],'x','matt')]
    P.append((cat(rbox(-W-.02,W+.02,MT-.21,MT-.15,-.98,1.06,.012,2),rbox(-W-.03,W+.03,MT-.24,MT+.20,1.07,1.12,.03,3),rbox(-W-.03,W+.03,MT-.24,MT+.62,-1.08,-1.03,.03,3)),None,V_['dado'],'gloss','frame'))
    P.append((cat(*[cyl((sx*.30,MT-.2,sz*.86),(sx*.30,FL_+.09,sz*.86),.022) for sx in(-1,1) for sz in(-1,1)],cyl((-.30,FL_+.2,-.86),(-.30,FL_+.2,.86),.014),cyl((.30,FL_+.2,-.86),(.30,FL_+.2,.86),.014)),None,PL_['linen'],'gloss','leg'));P.append((cat(*[ball((sx*.30,FL_+.055,sz*.86),(.026,.055,.055)) for sx in(-1,1) for sz in(-1,1)]),None,P2['dark'],'gloss','wheel'))
    def pill(u,v):x=lp(-.33,.33,u);z=lp(-1.0,-.60,v);e=(1-abs(2*u-1)**5)*(1-abs(2*v-1)**4);return (x,MT+.004+.085*max(0,e)**.6-.050*np.exp(-((x/.12)**2+((z+.80)/.12)**2))+.005*np.sin(x*50+z*30),z)
    p=grid(pill,70,50);P.append((trimesh.Trimesh(back(p.vertices),p.faces,process=False),None,PL_['peri'],'x','pill'))
    P.append((cat(cyl((.55,FL_,-1.0),(.55,1.62,-1.0),.012),cyl((.55,1.62,-1.10),(.55,1.62,-.90),.010)),None,PL_['linen'],'gloss','pole'));P.append((rbox(.535,.565,1.28,1.56,-.98,-.82,.014,3),None,PL_['peri'],'gloss','ivb'));return P
def her(P,legs=False,ph=None,amp=0.):
    P=dict(dict(sc=.97,sx=.88),**P);R=[pose('f_skin',P,SKM,'skin','fskin'),pose('f_hijab',P,PL_['linen'],'cloth','hijab'),armcut('h_skinc',P,SKM,'skin',lambda c:isarm(c)&(c[:,1]<.13)),armcut('m_slv',P,V_['wine'],'cloth',lambda c:c[:,1]>-9)]
    m=RAW['b_tee'];q=trimesh.Trimesh(np.asarray(m.vertices),m.faces[m.triangles_center[:,1]>(.50 if legs else -9)],process=False);v=np.asarray(q.vertices,float);R.append((trimesh.Trimesh(poser(P)(v,'b_tee'),q.faces,process=False),v,V_['wine'],'cloth','top'))
    if legs:
        r=robe(P,ph,amp);R.append((r[0],r[1],V_['wine'],'cloth','robe'))
        for s in(-1,1):
            k=math.sin((ph or 0)*2*math.pi)*s;lift=max(0,math.cos((ph or 0)*2*math.pi)*s);R.append((rbox(s*.085-.04,s*.085+.04,-.90+.05*lift*amp,-.845+.05*lift*amp,-.09+.17*k*amp,.13+.17*k*amp,.025,3),None,PL_['linen'],'x','slip'))
        for i in(-1,-2):R[i]=(trimesh.Trimesh(np.asarray(R[i][0].vertices)*.97+np.array(P['root']),R[i][0].faces,process=False),)+R[i][1:]
    return R
PRP=dict(root=(0,.035,-.10),rroot=(-80,0,0),hipL=(-8,0,-3),hipR=(-8,0,3),waist=(40,0,0),neck=(12,-40,4),shL=(-4,0,-13),shR=(-4,0,13),elL=(-26,0,0),elR=(-26,0,0))
def bel(P,x=.0,y=.13,o=0.):
    """a point on the front of her belly in the room"""
    P=dict(dict(sc=.97,sx=.88),**P);return poser(P)(np.array([[x,y,.155+o]],float),'b_tee')[0]
def handon(P,side,x=.03,o=.0,dn=.2):Q_=dict(dict(sc=.97,sx=.88),**P);s=1 if side=='L' else -1;return hold(Q_,bel(P,x,.13,o),side,dn=dn,down=(-s*1.,-.1,.35))
def doc(P):
    P=dict(dict(sc=.98,sx=.88),**P);return [pose('f_skin',P,SKM,'skin','fskin'),pose('f_hijab',P,V_['navy'],'cloth','dhij'),armcut('h_skinc',P,SKM,'skin',lambda c:isarm(c)&(c[:,1]<.13))[:4]+('dhand',),armcut('m_slv',P,PL_['sea'],'cloth',lambda c:c[:,1]>-9)[:4]+('dslv',),pose('b_tee',P,PL_['sea'],'cloth','dtop'),pose('h_trou',P,PL_['sea'],'cloth'),pose('h_boot',P,PL_['linen'],'x')]
def dpose(b):
    DP=dict(root=(.50,FL_+.90,-.02),rroot=(0,-90,0),waist=(38+3*b,0,0),neck=(-6,16,0),shL=(-20,0,-10),shR=(-20,0,10),elL=(-40,0,0),elR=(-40,0,0),sc=.98,sx=.88);t=bel(PRP,.02,.10,.055-.040*b);DP=hold(DP,t,'R',down=(-1,-.25,-.35),dn=.08);return hold(DP,np.array([.24,MT+.16,.26]),'L',down=(-1,-.3,.2),dn=.08)
def dip(q,b):
    """the hand presses the soft belly in"""
    c=bel(PRP,.02,.10,0);v=np.asarray(q.vertices).copy();w=np.exp(-((v[:,0]-c[0])**2+(v[:,2]-c[2])**2)/(2*.085**2));v[:,1]-=.045*b*w;return trimesh.Trimesh(v,q.faces,process=False)
CMID=camera(76,9,214,(.4,.64,-.30));CWID=camera(76,11,136,(.4,.42,.08));CDOC=camera(66,14,230,(.3,.42,-.20))
PLW=[((-2.2,2.6,.6),2.6,.35),((.2,1.7,1.9),1.7,.10),((-.4,1.5,-1.5),1.4,.2)]     # soft room light, sun from the window side, evening glow
def lay3(d,cam):
    e=d['e'];o={}
    for k,L,c,amb in(('f',d['PL'][0]*1.25,(.62,.62,.70),(.36,.37,.44)),('s',d['PL'][1]*1.5,(1.05,.82,.52),(0,0,0)),('r',d['PL'][2]*1.4,(1.1,.34,.34),(.05,.0,.02))):
        a=pal_(d,.18+.66*d['v']+.24*np.minimum(L,1))*(np.array(amb)+q8(np.minimum(L,1.25))*np.array(c));a[e]=a[e]*.1+np.array([5,3,10])/1.;o[k]=np.clip(a,0,255).astype(np.uint8)
    nm=np.array(d['names']+['']);p=nm[d['pid']];o['sky']=(p=='tsky')|~d['m'];q=lambda y0,y1,z0,z1,x:proj(cam,np.array([(x,y1,z0),(x,y1,z1),(x,y0,z1),(x,y0,z0)]))[:,:2];o['cal']=q(CY0,CY1,CZ0,CZ1,XW_-.042);o['lcd']=q(UY0,UY1,UZ0,UZ1,XW_-.084);o['win']=q(Wy0,Wy1,W0,W1,XW_+.07);o['mcal']=p=='cal';o['mlcd']=p=='lcd'
    o['her']=np.isin(p,['fskin','hijab','h_skinc','m_slv','top','robe','slip']);o['z']=d['z'].astype(np.float32);return o
def shot(ps,cam,e=1.,mouth=0.,brow=0.,aon=12,gaze=0.,gy=0.,doc_=False,pt=None,faces=()):
    d=render(ps,cam,aon=aon,aol=.3,edge=.02,pls=PLW)
    if doc_:
        paint(d,o=1.,mouth=0.,brow=.1,who='dskin',bd=False);m,c=d['ovm'].copy(),d['ovc'].copy();paint(d,o=e,mouth=mouth,brow=brow,who='fskin',bd=False,gaze=gaze,gy=gy);k=d['ovm'];m|=k;c[k]=d['ovc'][k];d['ovm'],d['ovc']=m,c
    elif 'fskin' in d['names']:paint(d,o=e,mouth=mouth,brow=brow,who='fskin',bd=False,gaze=gaze,gy=gy)
    if faces:
        m=c=None
        for who,kw in faces:
            paint(d,**dict(dict(o=1.,mouth=0.,brow=.1,bd=False,gaze=0.,gy=0.),**kw),who=who)
            if m is None:m,c=d['ovm'].copy(),d['ovc'].copy()
            else:k=d['ovm'];m|=k;c[k]=d['ovc'][k]
        d['ovm'],d['ovc']=m,c
    import ent0 as E0;o=lay3(d,cam);nm_=np.array(d['names']+['']);[o.__setitem__(k,E0.beard(o[k],d,nm_[d['pid']])) for k in('f','s','r')];o['pt']=None if pt is None else proj(cam,np.array([pt]))[0,:2];return o
def dump(n,o):pickle.dump(o,open(A_+n+'.pkl','wb'));print(n,round(time.time()-t0,1),flush=True)
def flatv(o,w=(1,.8,0)):return np.clip(o['f']*float(w[0])+o['s']*float(w[1])+o['r']*float(w[2]),0,255).astype(np.uint8)
def showo(L,f,w=(1,.8,0)):cv2.imwrite(HERE+f,cv2.resize(np.concatenate([flatv(o,w) for o in L],1)[...,::-1],None,fx=1.6,fy=1.6,interpolation=0))

from bedr import _c,minimize,gaussian_filter
def hold2(P,pt,side,down,palm,seed=0,x0=None,dn=.30,pn=.30):
    """palm of one hand on a point of the room; fingers along down, palm facing palm"""
    s=-1 if side=='R' else 1;H_=_c*np.array([-s,1,1]);tip=H_[H_[:,1]<np.quantile(H_[:,1],.12)].mean(0);wr=H_[H_[:,1]>np.quantile(H_[:,1],.90)].mean(0);mid=lp(wr,tip,.55);A=np.stack([wr,mid,tip,mid+[0,0,.05]]);u=lambda q:np.array(q,float)/np.linalg.norm(q);d0=u(down);n0=u(palm);x0=np.array([-45,0,0,-60,-10*s,0,0],float) if x0 is None else np.array(x0,float);P=dict(dict(sc=.97,sx=.88),**P)
    def f(x):
        q=poser(dict(P,**{'sh'+side:x[:3],'el'+side:x[3:6],'tw'+side:x[6]}))(A,'h_skinc');return 900*((q[1]-pt)**2).sum()+dn*(1-u(q[2]-q[0])@d0)+pn*(1-u(q[3]-q[1])@n0)+.00003*((x-x0)**2).sum()
    r=min((minimize(f,x0+np.random.default_rng(seed+i).normal(0,28,7)*(i>0),method='Nelder-Mead',options=dict(maxiter=2600,maxfev=2600,adaptive=True)) for i in range(5)),key=lambda r:r.fun);x=r.x;print('hold2',side,round(r.fun,4),x.round(0).tolist(),flush=True);return dict(P,**{'sh'+side:tuple(x[:3]),'el'+side:tuple(x[3:6]),'tw'+side:float(x[6])})
def beln(P,x,y=.15):a=bel(P,x,y,0);b=bel(P,x,y,.1);return (b-a)/np.linalg.norm(b-a)
def clutch(P,y=.15,o=.030):
    """both hands spread over her own belly"""
    n=-beln(P,0,y);X_=lambda s:hold2(P,bel(P,s*.055,y+.015*s,o),'L' if s>0 else 'R',(-s,-.10,.12),n)
    a=X_(1);b=X_(-1);return dict(a,shR=b['shR'],elR=b['elR'],twR=b['twR'])
def bibm(P,pal,nm):
    P=dict(dict(sc=.98,sx=.88),**P)
    def bib(u,v):
        a=(u-.5)*math.radians(350);sd=abs(math.sin(a));y=lp(.660,.500+.03*sd+.008*math.sin(u*37),v);g=v**.7;Y_=[.48,.53,.57,.60,.63,.67];rx=np.interp(y,Y_,[.225,.205,.165,.125,.098,.082]);rz=np.interp(y,Y_,[.185,.160,.132,.112,.104,.098]);f=(.009*math.sin(a*7+y*40)+.005*math.sin(a*15-y*50))*g;q=.85;return ((rx+f)*math.copysign(sd**q,math.sin(a)),y,(rz+f)*math.copysign(abs(math.cos(a))**q,math.cos(a))-.012)
    b=grid(bib,120,30);v=np.asarray(b.vertices,float);Z=(0,0,0);return (trimesh.Trimesh(poser(dict(P,shL=Z,shR=Z,elL=Z,elR=Z))(v,'b_tee'),b.faces,process=False),v,pal,'cloth',nm)
_doc0=doc
def doc(P):return [q if q[4]!='fskin' else q[:4]+('dskin',) for q in _doc0(P)]+[bibm(P,V_['navy'],'dhij')]
def dpose(b,PRP):
    """doctor leans in, one flat hand on the middle of the belly"""
    DP=dict(root=(.50,FL_+.90,-.02),rroot=(0,-90,0),waist=(44+3*b,0,0),neck=(-8,14,0),shL=(-20,0,-10),shR=(-20,0,10),elL=(-40,0,0),elR=(-40,0,0),sc=.98,sx=.88);t=bel(PRP,.0,.17,.040-.045*b);n=-beln(PRP,0,.17);DP=hold2(DP,t,'R',(-.75,-.1,-.65),n);return dict(DP,shL=(-30,0,-14),elL=(-30,0,0),twL=70.)
def dip(q,b,PRP):
    c=bel(PRP,.0,.17,0);v=np.asarray(q.vertices).copy();n=beln(PRP,0,.17);r=((v-c)**2).sum(1);v-=n*(.050*b*np.exp(-r/(2*.085**2)))[:,None];return trimesh.Trimesh(v,q.faces,process=False)
if __name__=='__main__':
    A=sys.argv[1:];base=ward()+hbed();Z0=dict(root=(0,-6,0),rroot=(-90,0,0))
    # curled up round the pain: knees up, both hands on the belly
    CUR=dict(PRP,waist=(66,0,0),neck=(26,-40,8));QK=dict(PRP)
    def legs_up(P,k):return dict(P,hipL=(-8-62*k,0,-4),hipR=(-8-52*k,0,4),knL=(96*k,0,0),knR=(82*k,0,0),anL=(10*k,0,0),anR=(10*k,0,0))
    def low(P):
        """dress over the legs, follows the knees"""
        R=[];q=dict(dict(sc=.97,sx=.88),**P);f=poser(q);m=RAW['h_trou'];v=np.asarray(m.vertices,float).copy();n=np.asarray(m.vertex_normals);v2=v+n*(.022+.006*np.sin(v[:,1:2]*40+v[:,0:1]*30));R.append((trimesh.Trimesh(f(v2,'h_trou'),m.faces,process=False),v,V_['wine'],'cloth','robe'));R.append(pose('h_boot',q,PL_['peri'],'x','slip'));return R
    CDOC=camera(72,20,300,(.30,.40,-.06))
    PR=dict(PRP,shR=(6,0,12),elR=(-14,0,0),shL=(6,0,-16),elL=(-10,0,0))
    ARM=('shL','elL','twL','shR','elR','twR')
    ARM=('shL','elL','twL','shR','elR','twR');mix=lambda a,b,k:{q:(tuple(lp(np.array(a.get(q,(0,0,0)),float),np.array(b.get(q,(0,0,0)),float),k)) if not np.isscalar(a.get(q,b.get(q))) else lp(float(a.get(q,0.)),float(b.get(q,0.)),k)) for q in set(a)|set(b)}
    CM=camera(76,9,214,(.4,.43,-.26));cf=lambda P,m,e,br:shot(base+her(P)+low(P),CM,aon=10,mouth=m,e=e,brow=br,pt=bel(P,0,.15))
    if 'mid' in A:
        C1=clutch(legs_up(CUR,.62));pickle.dump(C1,open(A_+'c1.pkl','wb'));S=dict(dict(sc=.97,sx=.88,twL=0.,twR=0.),**PR);o=[cf(S,.0,1.,-.2)];print(time.time()-t0,flush=True)
        for k,m in((.4,.5),(.8,1.),(1.,1.)):o.append(cf(mix(S,C1,k),m,1.1 if k<1 else .45,-1.));print(time.time()-t0,flush=True)
        for dw,dn_,k,m,e in((7,10,.80,.75,.12),(3,-14,.52,1.,.5)):P=legs_up(dict(C1,waist=(66+dw,0,0),neck=(26+dn_,-40,8+dn_*.4)),k);P=dict(P,**{q:C1[q] for q in ARM});o.append(cf(P,m,e,-1.));print(time.time()-t0,flush=True)
        dump('mid',o);showo([o[0],o[2],o[3],o[4],o[5]],'t/mid.png')
    if 'doc' in A:
        BA=14;base=ward()+hbed();PF=dict(PRP,rroot=(-85,0,0),waist=(12,0,0),neck=(10,-34,4),hipL=(-4,0,-3),hipR=(-4,0,3),shR=(4,0,14),elR=(-10,0,0),shL=(4,0,-18),elL=(-8,0,0));CDOC=camera(74,24,262,(.30,.33,-.16));o=[]
        for b in((0,.5,1.) if 'q' not in A else (1.,)):D_=dpose(b,PF);h_=[(dip(m[0],b,PF),)+m[1:] if m[4]=='top' else m for m in her(PF)];o.append(shot(base+h_+low(PF)+doc(D_),CDOC,aon=10 if 'q' not in A else 5,faces=(('dskin',dict(brow=.4)),)));print(b,time.time()-t0,flush=True)
        dump('doc',o);showo(o,'t/doc.png')
    if 'relax' in A:
        C1=pickle.load(open(A_+'c1.pkl','rb'));CR=camera(76,10,128,(.4,.36,.34));o=[]
        for k in(0.,1.):
            a=doc(dict(root=(.48,FL_+.90,.78),rroot=(0,-60,0),waist=(6-10*k,0,0),neck=(6-14*k,-10,8*k),shL=(-34+26*k,0,-10),shR=(-34+26*k,0,10),elL=(-70+58*k,0,0),elR=(-70+58*k,0,0)));b=[(m,v,V_['coral'] if n in('dslv','dtop','h_trou') else PL_['linen'] if n=='dhij' else p_,st,'n'+n) for m,v,p_,st,n in doc(dict(root=(.40,FL_+.86,1.30),rroot=(0,-118,0),waist=(6-10*k,0,0),neck=(4-12*k,8,-6*k),shL=(-40+30*k,0,-10),shR=(-40+30*k,0,10),elL=(-60+48*k,0,0),elR=(-60+48*k,0,0),sc=.94))]
            o.append(shot(base+her(C1)+low(C1)+a+b,CR,aon=9,faces=(('fskin',dict(o=.4,mouth=1.,brow=-1.)),('dskin',dict(brow=.6*k)),('ndskin',dict(brow=.6*k)))));print(time.time()-t0,flush=True)
        dump('relax',o);showo(o,'t/relax.png')
