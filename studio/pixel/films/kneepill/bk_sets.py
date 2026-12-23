"""lemon kitchen with a blue tiled floor, hospital bay, pharmacy; the man (dark beard, burgundy jumper)"""
import time;t0=time.time()
from bedr import *
import geo as GG
from geo import FL,mix,show,light,camera,proj,render,BX,rbox,cyl,ball,grid,cat,flat
from bk_room import pillow
which=sys.argv[1:]
_pt=paint
def paint(d,*a,**k):
    _pt(d,*a,**k)
    if k.get('who','skin')!='skin':return d
    A=d['A'];y=A[...,1];z=A[...,2];p=np.array(d['names']+[''])[d['pid']];r=np.random.default_rng(3).random(y.shape);dark=d['ovc'].max(-1)<120
    cut_=d['ovm']&(p=='skin')&dark&(y<.790)&((y<.692+.012*r)|((z<.028)&(y<.742+.03*r))|(z<-.004));d['ovm'][cut_]=False
    n=(p=='hair')&(y<.780)&(z<.05);ix=np.clip(np.floor(np.clip(d['v']*.95+.10,0,.99)*11+np.tile(B8,(66,38))[:y.shape[0],:y.shape[1]]*.7),0,10).astype(int);d['ovm'][n]=True;d['ovc'][n]=SKO[ix][n];g=np.random.default_rng(6).standard_normal(y.shape);g=gaussian_filter(g,(1.3,.5));g/=g.std();h_=(p=='hair')&~n;d['ovm'][h_]=True;d['ovc'][h_]=HR[np.clip(np.floor(.6+5.2*d['v']+.45*g),0,10).astype(int)][h_];return d
def dump(n,o):pickle.dump(o,open(A_+n+'.pkl','wb'));print(n,round(time.time()-t0,1),flush=True)
LEM=hx('4a2c08 744c10 a0741c c89a30 e4bc4c f4d468 fce488 fff0ac fff8cc fffce4 ffffff');BUR=hx('16040c 2a0814 440e20 60182e 7c243c 98364c b04e5e c66c76 da9094 ecb8b6 fae2de')
COB=hx('060c2c 0c1748 142468 1e368a 2c4cac 4066c6 5c84da 80a4e8 a8c4f2 d0e0fa f4f8ff');MIN=hx('08201e 103430 1a4c46 28665e 3a8278 529c90 70b6a8 94cec0 b8e2d6 daf2ea f6fdfa');WHT=hx('343a56 50587a 70799a 919ab6 aeb6cc c8cede dce0ea ebeef4 f7f8fb ffffff ffffff')
STL=GG.Q['steel'];WOD=GG.Q['wood'];TERR=GG.Q['terra'];PEA=hx('3a1610 5e2a1c 86442e ac6244 ca825e e0a27c f0be9a f8d6b8 fde8d4 fff6ec ffffff')
SKO=(P_['skin']*.70+P_['skindark']*.30).astype(np.uint8);HR=hx('120a0a 1e1210 2c1b16 3c261e 4e3228 624234 785444 8e6a58 a88672 c4a896 e0ccbe');P2['hair']=HR;import room as _RM;_RM.P2['hair']=HR
def him_(P,tr=COB):return [pose('h_skinc',P,SKO,'skin','skin'),pose('h_hair',P,HR,'hair','hair'),pose('h_brow',P,HR,'x','brow'),pose('b_tee',P,BUR,'cloth','tee'),pose('m_slv',P,BUR,'cloth','tee2'),pose('h_trou',P,tr,'cloth','trou'),pose('h_boot',P,WHT,'x','sock')]
def lathe_(pr,c,n=30,A=None):
    from room import lathe as L;return L(pr,n,A,c)
def cupm(c,A=None,s=1.):return lathe_([(r*s,y*s) for r,y in((.001,0),(.026,0),(.028,.008),(.040,.045),(.044,.095),(.040,.095),(.034,.03),(.001,.02))],c,28,A)
WINL=(-.85,.55,.30,1.70)
def kitchen(cup='table'):
    XW=-1.10;ZB=-1.25;TH=.09;z0,z1,y0,y1=WINL;P=[(BX(XW-TH,2.1,FL-.09,FL,ZB,6.),None,WHT,'x','floor')]
    P.append((cat(BX(XW-TH,XW,FL,y0,ZB,1.6),BX(XW-TH,XW,y1,2.6,ZB,1.6),BX(XW-TH,XW,y0,y1,ZB,z0),BX(XW-TH,XW,y0,y1,z1,1.6),BX(XW-TH,2.1,FL,2.6,ZB-TH,ZB)),None,LEM,'wall','wall'))
    fr=[BX(XW-TH,XW+.035,y0-.05,y0,z0-.05,z1+.05),BX(XW-TH,XW+.03,y1,y1+.05,z0-.05,z1+.05),BX(XW-TH,XW+.03,y0,y1,z0-.05,z0),BX(XW-TH,XW+.03,y0,y1,z1,z1+.05),BX(XW-.01,XW+.10,y0-.08,y0-.05,z0-.1,z1+.1)]
    for i in(1,2):fr+=[BX(XW-.05,XW-.02,y0,y1,z0+(z1-z0)*i/3-.018,z0+(z1-z0)*i/3+.018),BX(XW-.05,XW-.02,y0+(y1-y0)*i/3-.018,y0+(y1-y0)*i/3+.018,z0,z1)]
    P.append((cat(*fr),None,WHT,'x','win'));P.append((cat(BX(XW,XW+.015,FL,FL+.09,ZB,1.6),BX(XW,2.1,FL,FL+.09,ZB,ZB+.015)),None,WHT,'x','skirt'))
    # units along the back wall
    ct=FL+.90;P.append((BX(-.70,2.1,FL+.08,ct-.04,ZB,ZB+.50),None,MIN,'x','unit'));P.append((BX(-.74,2.1,ct-.04,ct,ZB,ZB+.55),None,WOD,'wood3','top'))
    P.append((cat(*[rbox(-.68+i*.46,-.68+i*.46+.42,FL+.13,ct-.09,ZB+.50,ZB+.52,.006,2) for i in range(6)],*[rbox(-.68+i*.46,-.68+i*.46+.42,1.10,1.78,ZB+.30,ZB+.32,.006,2) for i in range(1,6)],BX(-.24,2.1,1.08,1.80,ZB,ZB+.30)),None,MIN,'x','doors'))
    P.append((cat(*[ball((-.32+i*.46,ct-.16,ZB+.535),.016) for i in range(5)],*[ball((-.12+i*.46,1.17,ZB+.335),.015) for i in range(5)]),None,P2['brass'],'gloss','knob'))
    P.append((cat(*[BX(-.70+i*.12,-.585+i*.12,ct+j*.12,ct+.115+j*.12,ZB,ZB+.012) for i in range(24) for j in range(4)]),None,COB,'gloss','splash'))
    P.append((lathe_([(.001,0),(.10,0),(.115,.06),(.10,.15),(.05,.19),(.02,.20),(.02,.23),(.001,.23)],(.42,ct,ZB+.28)),None,TERR,'gloss','kettle'));P.append((cat(cyl((.50,ct+.10,ZB+.28),(.60,ct+.17,ZB+.30),.016),grid(lambda u,v:(.42+.10*np.cos(np.pi*u)+.008*np.cos(6.28*v),ct+.17+.11*np.sin(np.pi*u)+.008*np.sin(6.28*v),ZB+.28),16,8)),None,P2['dark'],'gloss','kh'))
    P.append((cat(*[lathe_([(.001,0),(.05,0),(.05,.13+.03*i),(.001,.13+.03*i)],(-.45+i*.13,ct,ZB+.20)) for i in range(3)]),None,WHT,'gloss','jars'))
    P.append((cyl((-.47,1.42,ZB),(-.47,1.42,ZB+.04),.17,40),None,TERR,'gloss','clk'));P.append((cyl((-.47,1.42,ZB+.04),(-.47,1.42,ZB+.045),.145,40),None,WHT,'flatc','clkf'))
    # table and chair
    ty=FL+.74;P.append((cat(rbox(.18,1.02,ty-.035,ty,-.38,.52,.015,3),*[cyl((x,ty-.03,z),(x,FL,z),.024) for x in(.25,.95) for z in(-.31,.45)]),None,WOD,'wood','table'))
    s,l=GG.chair(.10,-.45);P+=[(s,None,TERR,'gloss','chair'),(l,None,WOD,'x','legs')]
    r=np.random.default_rng(4);px,pz=-.92,-.98;P.append((lathe_([(.10,0),(.14,.26),(.155,.26),(.155,.30),(.12,.30),(.001,.28)],(px,FL,pz)),None,COB,'gloss','pot'));lv=[]
    for i in range(24):
        a=r.uniform(0,6.28);L=r.uniform(.22,.44);b=r.uniform(.1,.36);w_=r.uniform(.03,.05)
        def f(u,v,a=a,L=L,b=b,w_=w_):q=u*L;rr=b*u**1.6;s=(v-.5)*2*w_*np.sin(np.pi*min(1,u*.97+.03))**.8;return (px+rr*np.cos(a)-s*np.sin(a),FL+.29+q*(1-.35*u*b)+.25*abs(s),pz+rr*np.sin(a)+s*np.cos(a))
        lv.append(grid(f,12,5))
    P.append((cat(*lv),None,GG.Q['leaf'],'gloss','leaf'))
    rg=lambda c,A=None:cat(*[lathe_([(r-.004,y0),(r+.0025,y0),(r+.0025,y1),(r-.004,y1)],c,28,A) for r,y0,y1 in((.0415,.060,.074),(.0365,.030,.036))])
    if cup=='table':P+=[(cupm((.42,ty,.24)),None,WHT,'gloss','cup'),(rg((.42,ty,.24)),None,COB,'x','cupb')]
    if cup=='floor':P.append((cupm((.16,FL+.045,.84),rot(12,25,-86)),None,WHT,'gloss','cup'));P.append((rg((.16,FL+.045,.84),rot(12,25,-86)),None,COB,'x','cupb'))
    return P
def tiles(d,which=('im','su'),lit=None):
    """blue and white patterned tiles painted into the floor"""
    p=np.array(d['names']+[''])[d['pid']]=='floor';u=d['X'][...,0]/.46;w=d['X'][...,2]/.46;a=u-np.floor(u)-.5;b=w-np.floor(w)-.5;r=np.hypot(a,b);th=np.arctan2(b,a);c=np.hypot(np.abs(a)-.5,np.abs(b)-.5)
    blue=(r<.30+.09*np.cos(4*th))&(r>.13)|(np.abs(c-.30)<.045)|(c<.12);gold=(r<.075);gr=(np.maximum(np.abs(a),np.abs(b))>.480)
    for k in which:
        im=d[k].astype(float);g=np.clip(im.mean(-1,keepdims=True)/255.,0,1);im[p&blue]=(g*np.array([62,104,214])*1.22+4)[p&blue];im[p&gold]=(g*np.array([244,186,70])*1.1)[p&gold];im[p&gr]=(im*np.array([.72,.74,.82]))[p&gr];im[d['e']&p]=(40,40,70);d[k]=np.clip(im,0,255).astype(np.uint8)
    return d
SUNK=np.array([.80,-.72,.10])
def kshot(ps,cam,o=1.,mouth=0.,brow=0.,gaze=0.,aon=10):
    GG.WIN=WINL;d=render(ps,cam,aon=aon,aol=.3,edge=.02,shadow=SUNK);paint(d,o,mouth,brow,gaze)
    for k in('im','su'):d[k][d['ovm']]=d['ovc'][d['ovm']]
    tiles(d);im=light(d,sun=SUNK,amb=(.90,.86,.88),key=(1.16,1.06,.84));p=np.array(d['names']+[''])[d['pid']];im[~d['m']]=(150,206,240);return dict(im=im,sky=~d['m'])
def P0(cx=-.45,z=.10):return dict(GG.SITP,root=(cx-.02,GG.SEAT+.085,z))
KC=camera(-22,20,146,(-.06,-.02,.10))
def pj(cam,P,v,n):return proj(cam,poser(P)(np.array([v],float),n))[0,:2].tolist()
def sith(lean,k,u,neck=8,ext=0.):
    """hands round the knee nearer to us (his right)"""
    P=dict(P0(),waist=(lean,0,0),neck=(neck,-10,0),hipR=(-88,0,8),knR=(78-ext,0,0),anR=(4+ext*.2,0,0));f=poser(P);kn=f(np.array([[-.125,-.375,.085]],float),'h_trou')[0]
    if not k:
        P=hold(P,f(np.array([[-.115,-.26,.095]],float),'h_trou')[0]+np.array([0,.035,.03]),'R',dn=.4,down=(1,-.15,.1));P=hold(P,f(np.array([[.115,-.22,.095]],float),'h_trou')[0]+np.array([0,.03,0]),'L',dn=.4,down=(1,-.1,.2))
    if k:
        P=hold(P,kn+np.array([.02,.03+.012*u,.075]),'R',dn=.3,down=(.9,-.5,0));P=hold(P,kn+np.array([-.05,.055,-.055-.02*u]),'L',dn=.3,down=(.7,-.5,.6))
    return P,pj(KC,P,(-.14,-.41,.05),'h_trou')
def hosp():
    P=[(BX(-1.9,2.1,FL-.09,FL,-1.25,6.),None,PEA,'x','floor'),(BX(-1.9,2.1,FL,.10,-1.34,-1.25),None,MIN,'wall','dado'),(BX(-1.9,2.1,.10,2.6,-1.34,-1.25),None,WHT,'wall','wall'),(cat(BX(-1.9,2.1,.08,.13,-1.25,-1.225),BX(-1.9,2.1,FL,FL+.09,-1.25,-1.235)),None,MIN,'x','rail')]
    cur=grid(lambda u,v:(-1.15+.03*np.sin(u*40)+.02*np.sin(v*5+u*9),lp(FL+.2,1.75,v),lp(-1.2,.9,u)),90,14);P.append((cur,None,COB,'cloth','cur'));P.append((cyl((-1.15,1.77,-1.25),(-1.15,1.77,1.),.014),None,STL,'gloss','rod'))
    # panel, monitor, drip
    P.append((BX(-.55,.75,.62,.80,-1.25,-1.20),None,STL,'x','panel'));P.append((rbox(-.72,-.22,.95,1.32,-1.20,-1.12,.02,3),None,STL,'gloss','mon'));P.append((BX(-.68,-.26,1.0,1.28,-1.12,-1.115),None,P2['dark'],'x','scr'))
    dx,dz=-.62,-.55;P.append((cat(cyl((dx,FL+.05,dz),(dx,1.42,dz),.013),cyl((dx-.10,1.42,dz),(dx+.10,1.42,dz),.010),*[cyl((dx,FL+.06,dz),(dx+.2*np.cos(a),FL+.03,dz+.2*np.sin(a)),.014) for a in np.arange(5)*1.2566]),None,STL,'gloss','pole'))
    P.append((rbox(dx+.03,dx+.15,1.10,1.36,dz-.03,dz+.03,.028,4),None,GG.Q['scrub'],'gloss','bag'))
    # bed: head on the left, back raised
    P.append((rbox(-.46,1.36,-.44,-.30,-.42,.38,.045,4),None,WHT,'cloth','matt'));b=rbox(-.70,.08,-.06,.06,-.42,.38,.045,4);R0=rot(0,0,-52);v=(np.asarray(b.vertices)-np.array([.08,0,0]))@R0.T+np.array([-.42,-.34,0])+np.array([.10,0,0]);P.append((trimesh.Trimesh(v,b.faces,process=False),None,WHT,'cloth','back'))
    P.append((cat(BX(-.50,1.40,-.52,-.45,-.40,.36),*[cyl((x,-.5,z),(x,FL+.06,z),.022) for x in(-.38,1.28) for z in(-.34,.30)],rbox(1.36,1.42,-.60,-.02,-.42,.38,.02,3)),None,STL,'gloss','bed'));P.append((cat(*[ball((x,FL+.05,z),(.05,.05,.02)) for x in(-.38,1.28) for z in(-.34,.30)]),None,P2['dark'],'gloss','whl'))
    return P
def coatw(P,hj=MIN,rb=WHT):
    R=herb(P,True);o=[]
    for m,rest,pal,st,nm in R:o.append((m,rest,hj if nm=='hijab' else (rb if nm in('top','robe') or pal is PL_['peri'] else pal),st,nm))
    return o
def gshot(ps,cam,tint=(1,1,1),who=(),aon=10,**k):
    d=render(ps,cam,aon=aon,aol=.3,edge=.02);paint(d,**k);im=d['im'];im[d['ovm']]=d['ovc'][d['ovm']]
    if who:
        paint(d,1.,.12,.3,0,who='fskin',bd=False);im[d['ovm']]=d['ovc'][d['ovm']]
    p=np.array(d['names']+[''])[d['pid']];return dict(im=np.clip(im*np.array(tint),0,255).astype(np.uint8),m=d['m'],p=p,d=d)
HC_=camera(-20,16,120,(.34,.06,0))
def bedman(nk=10,br=0.):
    P=dict(root=(.00,-.20,-.02),rroot=(-90,90,0),waist=(50-br,0,0),neck=(nk,0,0),hipL=(-6,0,-4),hipR=(-6,0,4),knL=(8,0,0),knR=(8,0,0),shL=(-8,0,-10),shR=(-8,0,10),elL=(-34,0,0),elR=(-34,0,0));return P
def pharm(stop=0):
    r=np.random.default_rng(8);P=[(BX(-1.9,2.1,FL-.09,FL,-1.25,6.),None,STL,'x','floor'),(BX(-1.9,2.1,FL,2.6,-1.34,-1.25),None,MIN,'wall','wall')];cols=[COB,TERR,LEM,WHT,BUR,PEA];bk=[[] for _ in cols]
    for j in range(6):
        y=-.42+j*.36;P.append((BX(-1.2,1.9,y-.03,y,-1.25,-.96),None,WHT,'x','sh%d'%j));x=-1.16
        while x<1.85:
            w=r.uniform(.07,.17);h=r.uniform(.12,.26);n=int(r.integers(1,4));i=int(r.integers(6))
            for q in range(n):
                if x+w>1.88:break
                bk[i].append(BX(x,x+w-.008,y,y+h,-1.16,-1.0));x+=w
            x+=r.uniform(.0,.05)
    P+=[(cat(*b),None,c,'x','bx%d'%i) for i,(b,c) in enumerate(zip(bk,cols)) if b];P.append((cat(*[BX(x-.02,x+.02,FL,1.75,-1.25,-.95) for x in(-1.2,-.17,.86,1.88)]),None,WHT,'x','post'))
    P.append((cat(BX(-.08,.42,FL+.05,.02,-1.0,1.6)),None,LEM,'wall','cnt'));P.append((BX(-.13,.47,.02,.06,-1.0,1.6),None,WOD,'wood3','cntt'));P.append((cat(*[BX(-.095,-.08,FL+.12,-.04,-.95+i*.42,-.60+i*.42) for i in range(6)]),None,WHT,'x','pan'))
    P.append((rbox(.03,.24,.06,.15,.02,.18,.004,2),None,WHT,'x','ibx'));P.append((BX(.028,.242,.085,.125,.018,.182),None,TERR,'x','ibs'));return P
PC_=camera(-20,16,122,(.17,.10,0))
if __name__=='__main__':
    o=[];q=5 if 'test' in which else 14
    if 'kit' in which:
        N=1 if q==5 else 3;H1=[sith(30,1,u,14) for u in np.linspace(0,1,N)];H2=[sith(8,0,0,2,e) for e in((0,40) if q==5 else (0,14,28,42))]
        hu=[kshot(kitchen()+him_(P),KC,.95,.35,-1.,aon=q) for P,_ in H1];print(time.time()-t0,flush=True)
        be=[kshot(kitchen('floor')+him_(P),KC,1.,.16,.7,aon=q) for P,_ in H2];em=[kshot(kitchen(),camera(-10,6,230,(-.30,1.02,0)),aon=q)]
        ck=proj(camera(-10,6,230,(-.30,1.02,0)),np.array([[-.47,1.42,-1.20]]))[0,:2].tolist();
        if q>5:dump('kit',dict(hurt=hu,better=be,wall=em[0],clock=ck,kn=[H1[0][1]]+[k for _,k in H2],cup=proj(KC,np.array([[.16,FL+.03,.84]]))[0,:2].tolist()))
        o+=hu+be+em
    if 'hosp' in which:
        DR=dict(root=(.80,.0,-.74),rroot=(0,-34,0),shL=(-34,0,-10),shR=(-30,0,10),elL=(-66,20,0),elR=(-60,-20,0),neck=(10,0,0));L=[]
        for br in((0,) if q==5 else (0,2.)):L.append(gshot(hosp()+[(pillow(-.60,.12,-.02,0,sz=.24,sx=.10,h=.20),None,WHT,'cloth','pil')]+him_(bedman(br=br))+coatw(DR),HC_,who=1,o=.55,mouth=.1,brow=-1.,aon=q))
        if q>5:dump('hosp',dict(fr=[dict(im=a['im']) for a in L],scr=proj(HC_,np.array([[-.68,1.28,-1.1],[-.26,1.0,-1.1]]))[:,:2].tolist(),bag=proj(HC_,np.array([[-.53,1.2,-.5]]))[0,:2].tolist()))
        o+=L
    if 'phar' in which:
        M_=dict(GG.STAND,root=(-.58,.0,.16),rroot=(0,66,0),shR=(-38,0,12),elR=(-52,0,0),neck=(8,0,0),shL=(-4,0,-12));L=[]
        for st in((1,) if q==5 else (0,1)):
            D=dict(root=(.90,.0,.0),rroot=(0,-52,0),shL=(-8,0,-10),shR=(-10,0,10),elL=(-30,0,0),elR=(-30,0,0),neck=(6,0,0));D=hold(dict(dict(sc=.97,sx=.88),**D),np.array([.28,.17,.10]) if not st else np.array([.42,.62,.16]),'L',dn=.5,down=(-1,0,0) if not st else (-.2,1,0));L.append(gshot(pharm()+him_(M_)+coatw(D,COB),PC_,who=1,o=1.,mouth=.08,brow=.4,aon=q))
        if q>5:dump('phar',dict(fr=[dict(im=a['im']) for a in L],box=proj(PC_,np.array([[.13,.11,.18]]))[0,:2].tolist()))
        o+=L
    cv2.imwrite(HERE+'t/s_%s.png'%which[0],cv2.resize(np.concatenate([a['im'] for a in o],1)[...,::-1],None,fx=1.5,fy=1.5,interpolation=0));print(time.time()-t0)
