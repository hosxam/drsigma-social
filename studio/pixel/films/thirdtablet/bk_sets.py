"""a pink terrace over the sea, and a small clinic desk; the man (white hair and beard, green shirt), the doctor (hijab, coat)"""
import time;t0=time.time()
from bedr import *
import geo as GG
from geo import FL,mix,camera,proj,render,BX,rbox,cyl,ball,grid,cat,flat,light
which=sys.argv[1:]
_pt=paint
HR=hx('3a3a46 565864 72747f 8c8e98 a6a8b0 bec0c6 d2d4d8 e4e6e8 f0f1f2 fafafa ffffff');P2['hair']=HR;import room as _RM;_RM.P2['hair']=HR
SKO=hx('240e0c 42201a 6a3828 8c5036 ac6c48 c8885e dca47c ecc09a f6d8b8 fcecd4 fffaf0')
def paint(d,*a,**k):
    _pt(d,*a,**k)
    if k.get('who','skin')!='skin':return d
    A=d['A'];y=A[...,1];z=A[...,2];p=np.array(d['names']+[''])[d['pid']];r=np.random.default_rng(3).random(y.shape);hc=d['ovm']&(p=='skin')&(d['ovc'].min(-1)>54)&(np.abs(d['ovc'][...,0].astype(int)-d['ovc'][...,2])<30)
    cut_=hc&(y<.790)&((y<.692+.012*r)|((z<.028)&(y<.742+.03*r))|(z<-.004));d['ovm'][cut_]=False
    n=(p=='hair')&(y<.780)&(z<.05);bb=np.tile(B8,(66,38))[:y.shape[0],:y.shape[1]];ix=np.clip(np.floor(np.clip(d['v']*.95+.10,0,.99)*11+bb*.7),0,10).astype(int);d['ovm'][n]=True;d['ovc'][n]=SKO[ix][n];g=np.random.default_rng(6).standard_normal(y.shape);g=gaussian_filter(g,(1.3,.5));g/=g.std();h_=(p=='hair')&~n;d['ovm'][h_]=True;d['ovc'][h_]=HR[np.clip(np.floor(1.2+7.5*d['v']+.6*g),0,10).astype(int)][h_];return d
def dump(n,o):pickle.dump(o,open(A_+n+'.pkl','wb'));print(n,round(time.time()-t0,1),flush=True)
GRE=hx('04140e 08261a 0e3c28 165438 226e4a 34885c 509f74 78b892 a8d2b4 d8ecda f2faf2');NAV=hx('080c20 0f1632 182246 22305c 2e4074 3c528c 5068a4 6c84b8 90a4cc b8c6de e0e6f0');WHT=hx('343a56 50587a 70799a 919ab6 aeb6cc c8cede dce0ea ebeef4 f7f8fb ffffff ffffff')
PNK=hx('4a0c30 741440 a02452 c83c64 e25a78 f07a8c f89aa0 fdb8b4 fed2ca fee8e0 fff6f2');TUR=hx('04222c 083a46 0e5662 167480 24929a 3caeb0 60c6c2 90dad2 bcebe2 def7f0 ffffff');MAG=hx('2e0432 540a50 80146e aa248c cc40a4 e464b8 f28acc fab2de fdd2ec ffeaf6 ffffff');PAL_=hx('5a4a6a 7c6c88 9c8ea4 b8acbc cec4ce e0d8dc eee8e8 f7f3f0 fdfbf8 ffffff ffffff');LIL=hx('1c1440 2e225e 44347e 5c4a9c 7864b6 9482cc b0a0de cabeec e0d8f6 f2eefc ffffff');CREAM_=hx('4a3a4a 6c5866 907a82 b09a9c cab8b4 dccec6 eae0d8 f4eee6 fcf8f2 ffffff ffffff')
LEAF=GG.Q['leaf'];STL=GG.Q['steel'];SCR=GG.Q['scrub'];WOD=GG.Q['wood'];SEA_=PL_['sea']
def him_(P):return [pose('h_skinc',P,SKO,'skin','skin'),pose('h_hair',P,HR,'hair','hair'),pose('h_brow',P,HR,'x','brow'),pose('b_tee',P,GRE,'cloth','tee'),pose('m_slv',P,GRE,'cloth','tee2'),pose('h_trou',P,NAV,'cloth','trou'),pose('h_boot',P,WHT,'x','sock')]
def lathe_(pr,c,n=30,A=None):
    from room import lathe as L;return L(pr,n,A,c)
XW=-1.10;ZB=-1.25
def flowers(cs,n,sd,rad):
    """bougainvillea: papery three-leaved flowers and leaves in clouds"""
    r=np.random.default_rng(sd);F=[];L=[];B=[]
    for i in range(n):
        c=np.array(cs[int(r.integers(len(cs)))])+r.normal(0,1,3)*np.array(rad);nn=np.array([.8,.5,.6])+r.normal(0,.5,3);nn/=np.linalg.norm(nn);a=np.cross(nn,[.1,1,.2]);a/=np.linalg.norm(a);b=np.cross(nn,a);s=r.uniform(.030,.046);isf=r.random()<.72
        for k in range(3 if isf else 1):
            q=k*2.094+r.uniform(0,.5);d=a*math.cos(q)+b*math.sin(q);e=np.cross(nn,d);f=lambda u,v:c+d*s*1.15*u+e*(v-.5)*s*1.25*math.sin(math.pi*min(1,u*.9+.08))+nn*s*.45*u*(1-.3*abs(v-.5));(F if isf and i%5 else (B if isf else L)).append(grid(f,4,3))
    return [(cat(*F),None,MAG,'x','flo'),(cat(*B),None,PNK,'x','flo2'),(cat(*L),None,LEAF,'x','lvs')]
def terrace(cup=True):
    P=[(cat(*[BX(x,x+.392,FL-.05,FL,z,z+.392) for x in np.arange(-1.10,2.2,.40) for z in np.arange(-1.25,3.,.40)]),None,PAL_,'x','floor'),(BX(-1.2,2.3,FL-.08,FL-.012,ZB,3.),None,PNK,'x','gap')]
    y0,y1,z0,z1=-.05,.95,-.55,.45                 # wall on the left with a shuttered window
    P.append((cat(BX(XW-.1,XW,FL,y0,ZB-.1,1.8),BX(XW-.1,XW,y1,2.6,ZB-.1,1.8),BX(XW-.1,XW,y0,y1,ZB-.1,z0),BX(XW-.1,XW,y0,y1,z1,1.8)),None,PNK,'wall','wall'))
    P.append((cat(*[BX(XW-.05,XW+.012,y0+.03+j*.062,y0+.03+j*.062+.045,z0+.03+k*.49,z0+.03+k*.49+.45) for j in range(15) for k in(0,1)]),None,TUR,'x','slat'));P.append((cat(BX(XW-.06,XW+.02,y0,y1,z0,z0+.04),BX(XW-.06,XW+.02,y0,y1,z1-.04,z1),BX(XW-.06,XW+.02,y0,y1,-.075,-.025),BX(XW-.06,XW+.02,y0,y0+.04,z0,z1),BX(XW-.06,XW+.02,y1-.04,y1,z0,z1),BX(XW-.02,XW+.07,y0-.05,y0,z0-.06,z1+.06)),None,TUR,'gloss','shut'));P.append((BX(XW-.09,XW-.06,y0,y1,z0,z1),None,TUR,'x','sback'))
    ph=FL+.86;P.append((cat(BX(XW,2.3,FL,FL+.10,ZB-.12,ZB),BX(XW,2.3,ph-.08,ph,ZB-.15,ZB+.03),*[lathe_([(.05,0),(.055,.03),(.030,.09),(.062,.28),(.066,.34),(.030,.56),(.052,.66),(.055,.70),(.001,.70)],(x,FL+.09,ZB-.06),16) for x in np.arange(-.95,2.3,.19)]),None,WHT,'x','rail'))
    P+=flowers([(XW+.06,1.18,-1.0),(XW+.08,1.28,-.7),(XW+.05,1.38,-.35),(XW+.06,1.40,.05),(XW+.06,1.30,.40),(-.85,1.34,ZB),(-.60,1.46,ZB+.05),(-.35,1.56,ZB+.05),(XW+.05,.95,-1.12),(XW+.05,.70,-1.15)],420,4,(.06,.08,.12))
    P.append((cat(*[cyl(a,b,.012,8) for a,b in(((XW+.05,FL+.2,-1.12),(XW+.05,.8,-1.15)),((XW+.05,.8,-1.15),(XW+.06,1.3,-.8)),((XW+.05,1.1,-1.0),(-.5,1.45,ZB)))]),None,WOD,'x','stem'))
    P.append((lathe_([(.12,0),(.17,.24),(.185,.24),(.185,.29),(.15,.29),(.001,.27)],(XW+.17,FL,-1.05)),None,TUR,'gloss','pot'))
    ty=FL+.72;tx,tz=.66,.12;P.append((lathe_([(.36,-.03),(.375,-.015),(.375,.0),(.36,.008),(.001,.008)],(tx,ty,tz),60),None,WHT,'gloss','table'));P.append((cat(cyl((tx,ty-.03,tz),(tx,FL+.05,tz),.024),*[cyl((tx,FL+.09,tz),(tx+.24*math.cos(a),FL+.02,tz+.24*math.sin(a)),.018) for a in(.4,2.5,4.6)]),None,TUR,'gloss','tleg'))
    if cup:P.append((lathe_([(.001,0),(.030,0),(.040,.05),(.043,.10),(.039,.10),(.034,.03),(.001,.02)],(tx+.10,ty+.01,tz+.08),28),None,TUR,'gloss','cup'));P.append((rbox(tx-.22,tx-.06,ty+.008,ty+.030,tz-.02,tz+.10,.006,2),None,CREAM_,'x','strip'))
    s,l=GG.chair(.10,-.45);P+=[(s,None,TUR,'gloss','chair'),(l,None,TUR,'x','legs')];return P
KC=camera(-22,17,146,(-.06,.02,.10))
def pj(cam,P,v,n):return proj(cam,poser(P)(np.array([v],float),n))[0,:2].tolist()
def P0(cx=-.45,z=.10):return dict(GG.SITP,root=(cx-.02,GG.SEAT+.085,z))
def sith(lean,k,u,neck=8,ext=0.):
    P=dict(P0(),waist=(lean,0,0),neck=(neck,-10,0),hipR=(-88,0,8),knR=(78-ext,0,0),anR=(4+ext*.2,0,0));f=poser(P);kn=f(np.array([[-.125,-.375,.085]],float),'h_trou')[0]
    if not k:P=hold(P,f(np.array([[-.115,-.26,.095]],float),'h_trou')[0]+np.array([0,.035,.03]),'R',dn=.4,down=(1,-.15,.1));P=hold(P,f(np.array([[.115,-.22,.095]],float),'h_trou')[0]+np.array([0,.03+.006*u,0]),'L',dn=.4,down=(1,-.1,.2))
    else:P=hold(P,kn+np.array([.02,.03+.012*u,.075]),'R',dn=.3,down=(.9,-.5,0));P=hold(P,kn+np.array([-.05,.055,-.055-.02*u]),'L',dn=.3,down=(.7,-.5,.6))
    return P,pj(KC,P,(-.14,-.41,.05),'h_trou')
SUNK=np.array([-.34,-.80,-.52])
def sky(im,m,cam):
    h,w=m.shape;yy,xx=np.mgrid[0:h,0:w].astype(float);hz=proj(cam,np.array([[.5,.55,-1.25]]))[0,1];q=np.random.default_rng(3);n=gaussian_filter(q.standard_normal((h,w)),(4,14));n/=n.std();bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w]
    v=np.clip(.25+.62*yy/hz+.10*np.clip(n-.4,0,2),0,.99);a=hx('2c8ccc 4aa6dc 70c0e8 98d6f0 bce8f4 dcf5f4 f6fcf4')[np.clip(np.floor(v*7+bb*.9),0,6).astype(int)];s=np.clip(.75-.0052*(yy-hz)+.10*np.sin(xx/7+yy*1.7+3*np.sin(yy*.6))*(yy>hz),0,.99);b=hx('0e4a78 146494 1e82ae 34a0c4 58bcd4 8ad6e0 c4f0ee')[np.clip(np.floor(s*7+bb*.9),0,6).astype(int)];k=yy>hz;a[k]=b[k];im[~m]=a[~m];return im
def tshot(ps,cam,o=1.,mouth=0.,brow=0.,gaze=0.,aon=10):
    d=render(ps,cam,aon=aon,aol=.3,edge=.02,shadow=SUNK);paint(d,o,mouth,brow,gaze)
    for k in('im','su'):d[k][d['ovm']]=d['ovc'][d['ovm']]
    im=light(d,sun=SUNK,amb=(.74,.72,.94),key=(1.08,1.02,.92),lit=(d['sh']>0)&(d['N']@(-SUNK/np.linalg.norm(SUNK)@cam['R'].T)>.02));return dict(im=sky(im,d['m'],cam))
def coatw(P,hj=LIL,rb=WHT):
    o=[]
    for m,rest,pal,st,nm in herb(P,True):o.append((m,rest,hj if nm=='hijab' else (rb if nm in('top','robe') or pal is PL_['peri'] else pal),st,nm))
    return o
def clinic():
    P=[(BX(-1.9,2.1,FL-.09,FL,-1.25,6.),None,CREAM_,'x','floor'),(BX(-1.9,2.1,FL,2.6,-1.34,-1.25),None,TUR,'wall','wall'),(BX(-1.9,2.1,FL,FL+.10,-1.25,-1.23),None,WHT,'x','skirt')]
    P.append((cat(BX(-.42,.30,.55,1.45,-1.25,-1.22)),None,WHT,'x','fr'));P+=[(BX(-.38,.26,.95,1.41,-1.22,-1.215),None,PNK,'x','pos'),(BX(-.38,.26,.59,.95,-1.22,-1.215),None,SCR,'x','pos2'),(cat(ball((-.10,1.02,-1.225),(.14,.14,.012)),),None,GG.Q['shirt'],'flatc','pos3')]
    P.append((cat(BX(.62,1.42,.92,.96,-1.25,-1.0),BX(.62,1.42,.52,.56,-1.25,-1.0)),None,WOD,'wood3','sh'));r=np.random.default_rng(5);x=.65;bk=[[],[],[]]
    while x<1.36:w=r.uniform(.03,.06);bk[int(r.integers(3))].append(BX(x,x+w-.004,.96,.96+r.uniform(.2,.29),-1.2,-1.03));x+=w
    P+=[(cat(*b),None,c,'x','bk%d'%i) for i,(b,c) in enumerate(zip(bk,(MAG,LIL,GG.Q['shirt']))) if b];P.append((lathe_([(.06,0),(.085,.14),(.001,.13)],(.80,.56,-1.12)),None,PNK,'gloss','pt'));P+= [(m,None,p,s,'q'+n) for m,_,p,s,n in flowers([(.80,.78,-1.12)],50,7,(.05,.05,.04)) if n!='flo2']
    ty=FL+.76;P.append((cat(rbox(.02,.84,ty-.04,ty,-.55,.62,.012,3)),None,WOD,'wood3','desk'));P.append((cat(BX(.06,.80,FL,ty-.04,-.52,-.48),BX(.06,.80,FL,ty-.04,.56,.60),BX(.40,.44,FL+.3,ty-.04,-.48,.56)),None,WHT,'x','dl'))
    P.append((rbox(.44,.70,ty+.0,ty+.012,.02,.36,.004,2),None,WHT,'x','pap'));P.append((cat(rbox(.18,.40,ty,ty+.02,-.42,-.20,.006,2),cyl((.29,ty,-.31),(.29,ty+.12,-.31),.014),BX(.27,.30,ty+.10,ty+.40,-.50,-.12)),None,NAV,'gloss','mon'))
    s,l=GG.chair(-.50,-.36);P+=[(s,None,PNK,'gloss','chair'),(l,None,STL,'x','legs')];return P
def bagm(c,s=.13,A=None):
    b=rbox(-s*.72,s*.72,0,s*2.0,-s*.34,s*.34,.012,3);v=np.asarray(b.vertices).copy();k=np.clip(v[:,1]/(s*2),0,1);v[:,2]*=1-.75*k**1.5;v[:,0]+=.004*np.sin(v[:,1]*60);A=np.eye(3) if A is None else A
    z0=s*.36;x=cat(BX(-.012,.012,s*.45,s*1.2,-z0,z0),BX(-s*.38,s*.38,s*.82-.012,s*.82+.012,-z0,z0));f=lambda q:trimesh.Trimesh(np.asarray(q.vertices)@A.T+np.array(c),q.faces,process=False)
    return [(f(trimesh.Trimesh(v,b.faces,process=False)),None,WHT,'x','bag'),(f(x),None,GRE,'x','bagx')]
CC_=camera(-14,14,112,(.24,.06,0))
def cshot(ps,cam,aon=10,o=1.,mouth=0.,brow=0.,gaze=0.,dm=.12):
    d=render(ps,cam,aon=aon,aol=.3,edge=.02);paint(d,o,mouth,brow,gaze);im=d['im'];im[d['ovm']]=d['ovc'][d['ovm']];paint(d,1.,dm,.3,0,who='fskin',bd=False);im[d['ovm']]=d['ovc'][d['ovm']];return dict(im=np.clip(im*np.array([1.03,1.,1.]),0,255).astype(np.uint8))
if __name__=='__main__':
    o=[];T_='test' in which;q=5 if T_ else 14
    if 'ter' in which:
        N=1 if T_ else 3;H1=[sith(30,1,u,14) for u in np.linspace(0,1,N)];H2=[sith(6,0,u,0) for u in((0,) if T_ else (0,1.))]
        hu=[tshot(terrace()+him_(P),KC,.95,.35,-1.,aon=q) for P,_ in H1];ca=[tshot(terrace()+him_(P),KC,1.,.05,.5,aon=q) for P,_ in H2]
        if not T_:dump('ter',dict(hurt=hu,calm=ca,kn=[H1[0][1],H2[0][1]],tab=proj(KC,np.array([[.66,FL+.73,.12]]))[0,:2].tolist(),head=pj(KC,H2[0][0],(0,.80,0),'h_hair')))
        o+=ca+hu
    if 'cli' in which:
        L=[];B=[]
        for i in((0,1) if T_ else (0,1,2)):
            M_=dict(P0(-.50,.10),waist=(6,0,0),neck=(4,24,0));f=poser(M_);M_=hold(M_,f(np.array([[.115,-.24,.095]],float),'h_trou')[0]+np.array([0,.03,0]),'L',dn=.4,down=(1,-.1,.2));hb=np.array([-.50,-.30,.37]);M_=hold(M_,hb+np.array([0,.03,0]),'R',dn=.3,down=(.1,-1,0))
            D=dict(P0(1.18,.05),rroot=(0,-90,0),waist=(8,0,0),neck=(4,0,0));D=dict(GG.STAND,root=(1.02,.0,-.10),rroot=(0,-62,0),neck=(8+2*(i==1),0,0));D=hold(dict(dict(sc=.97,sx=.88),**D),np.array([.68,.13,.20]) if i==1 else np.array([.66,-.10,.18]),'L',dn=.5,down=(-1,.3,.2) if i==1 else (-1,-.35,0));D=hold(D,np.array([.80,.06,.14]),'R',dn=.4,down=(-.3,-.3,1))
            L.append(cshot(clinic()+him_(M_)+bagm(hb+np.array([.0,-.27,.0]),.13,rot(0,-20,0))+coatw(D),CC_,aon=q,mouth=(.05,.05,.3)[i],brow=.6,dm=(.12,.45,.12)[i]))
        if not T_:dump('cli',dict(fr=L,bag=proj(CC_,np.array([hb]))[0,:2].tolist(),head=pj(CC_,M_,(0,.80,0),'h_hair')))
        o+=L
    cv2.imwrite(HERE+'t/s_%s.png'%which[0],cv2.resize(np.concatenate([a['im'] for a in o],1)[...,::-1],None,fx=2,fy=2,interpolation=0));print(time.time()-t0)
