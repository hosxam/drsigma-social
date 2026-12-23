"""places: the deck (level 1), level 2 with her car, the bus stop, the library, the kitchen table"""
from pset import *
from kit import ImageFont,Image,ImageDraw,noise,VT,SK
H,W=520,300
def dump(n,o):pickle.dump(o,open(A_+n+'.pkl','wb'));print(n,round(time.time()-t0,1),flush=True)
SK_=hx('2a1c4a 432a62 6a3a72 98507a c86a72 ec8c62 f8b264 fcd484 fff0b4')
def sky(w,h,y0,y1,seed=3,day=False):
    """sunset with a plain skyline, y0 top y1 horizon"""
    yy,xx=np.mgrid[0:h,0:w].astype(float);v=np.clip((yy-y0)/(y1-y0),0,1);n=cv2.resize(noise(H,W,9,seed),(w,h));c=cv2.resize(noise(H,W//5,7,seed+1).astype(np.float32),(w,h));im=ramp2(np.clip(.08+.78*v**1.2+.06*c+.03*n,0,.99),SK_)
    r=np.random.default_rng(seed);x=-10
    for lay,(cc,win) in enumerate((((150,72,104),None),((84,44,92),(255,206,120)))):
        x=-10
        while x<w+10:
            bw=int(r.integers(12,30));bh=int((y1-y0)*r.uniform(.18,.62)*(1. if lay else 1.25));x1=min(w,x+bw);a=int(y1-bh);x0=max(0,x)
            if x1>x0:
                im[a:int(y1)+60,x0:x1]=cc;im[a:int(y1)+60,x0:x0+1]=tuple(min(255,q+50) for q in cc)
                if win:
                    for yy_ in range(a+4,int(y1),6):
                        for xx_ in range(x0+3,x1-3,5):
                            if r.random()<.42:im[yy_:yy_+3,xx_:xx_+2]=win
                if r.random()<.3 and a>8:im[a-8:a,(x0+x1)//2:(x0+x1)//2+1]=cc
            x+=bw+int(r.integers(-2,6 if lay else 2))
    return im
def ramp2(v,p):h,w=v.shape;return p[np.clip(np.floor(np.clip(v,0,.999)*len(p)+np.tile(B8,(h//8+1,w//8+1))[:h,:w]*.9),0,len(p)-1).astype(int)].astype(np.uint8)
def comp(P,cam,w,h,pls,mood,skyf,aon=14,edge=.05,keep=()):
    d=render(P,cam,w=w,h=h,aon=aon,aol=.6,edge=edge,pls=pls);o=lit(d,cam,mood,keep);o['im'][~d['m']]=skyf[~d['m']];o['z']=d['z'].astype(np.float32);return o
def paintq(o,cam,w,h,quad,img,al=.9,mask=None):
    q=proj(cam,np.array(quad,float),w,h)[:,:2].astype(np.float32);H_,W__=img.shape[:2];A=cv2.getPerspectiveTransform(np.array([(0,0),(W__,0),(W__,H_),(0,H_)],np.float32),q);a=cv2.warpPerspective(img,A,(w,h),flags=0);k=a.any(-1)
    if mask is not None:k&=mask
    g=(o['im']@np.array([.3,.59,.11]))/150.;o['im'][k]=np.clip(a[k]*np.clip(g[k],.45,1.15)[:,None]*al+o['im'][k]*(1-al),0,255).astype(np.uint8)
def numeral(s,bgc=(24,60,110),fg=(250,244,228)):
    im=np.zeros((96,64,3),np.uint8);im[:]=bgc;I=Image.fromarray(im);d=ImageDraw.Draw(I);d.fontmode='1';d.text((33,60),s,font=VT(96) if 0 else F96,fill=fg,anchor='mm');d.text((32,12),'LEVEL',font=SK,fill=(255,206,90),anchor='mm');return np.array(I)
def board(s):
    im=np.zeros((44,154,3),np.uint8);im[:]=(16,26,58);I=Image.fromarray(im);d=ImageDraw.Draw(I);d.fontmode='1';d.rectangle((2,2,151,41),outline=(236,190,80));d.text((77,22),'LEVEL '+s,font=VT(48),fill=(255,236,190),anchor='mm');return np.array(I)
F96=ImageFont.truetype('/home/claude/px/vt.ttf',96)
WP,HP=640,520
CP=camera(-20,10,120,(.0,.14,-.4));LS=[((-2.4,2.6,2.6),5.6,.35),((3.4,1.3,-7.),7.,.16),((.2,1.6,-1.6),2.2,.3)]
LAY1=[(-2,0,PC['white']),(-1,1,PC['blue']),(0,0,PC['red']),(1,1,PC['grey']),(2,0,PC['yel'])]
def deckP(cars,lampi=None):
    P=deck()
    for i,k,p in cars:P+=car(p,i*2.55+1.275,-3.25,0,k,lamp=(i==lampi))
    return P
def bdeck():
    o=comp(deckP(LAY1),CP,WP,HP,LS,'park',sky(WP,HP,-40,250));
    for i in(-1,0):
        x=i*5.1+2.55;paintq(o,CP,WP,HP,[(x-.19,1.12,-1.14),(x+.19,1.12,-1.14),(x+.19,.52,-1.14),(x-.19,.52,-1.14)],numeral('1',(150,40,44)))
    for x in(-5.1,0,5.1):paintq(o,CP,WP,HP,[(x-.70,2.26,-1.04),(x+.70,2.26,-1.04),(x+.70,1.86,-1.04),(x-.70,1.86,-1.04)],board('1'))
    o['cam']=CP;dump('deck',o);return o
C2=camera(18,10,120,(.45,.14,-.8));LAY2=[(-2,1,PC['grey']),(-1,0,PC['sand']),(0,1,PC['teal']),(1,0,PC['white']),(2,1,PC['rose'])]
def blev2():
    o=comp(deckP(LAY2,0),C2,WP,HP,LS,'park',sky(WP,HP,-40,250,8),keep=('lampon',));
    for i in(-1,0):x=i*5.1+2.55;paintq(o,C2,WP,HP,[(x-.19,1.12,-1.14),(x+.19,1.12,-1.14),(x+.19,.52,-1.14),(x-.19,.52,-1.14)],numeral('2'))
    for x in(-5.1,0,5.1):paintq(o,C2,WP,HP,[(x-.70,2.26,-1.04),(x+.70,2.26,-1.04),(x+.70,1.86,-1.04),(x-.70,1.86,-1.04)],board('2'))
    o['cam']=C2;dump('lev2',o);return o
CB_=camera(-24,12,132,(.1,.12,0))
def bbus():
    P=[(BX(-8,8,FL0-.04,FL0,-1.6,.95),None,PC['floor'],'floor','floor'),(BX(-8,8,FL0-.16,FL0+.005,.95,1.10),None,PC['white'],'x','kerb'),(BX(-8,8,FL0-.17,FL0-.13,1.1,12),None,PC['tyre'],'wall','road')]
    P.append((cat(*[BX(x,x+.7,FL0-.13,FL0-.125,2.0,2.12) for x in np.arange(-6,6,1.4)]),None,PC['yel'],'flatc','line'))
    P.append((cat(BX(-8,8,FL0,-.05,-1.75,-1.6)),None,PC['conc'],'brick','wall'));P.append((BX(-8,8,-.05,.0,-1.8,-1.55),None,PC['white'],'x','cap'))
    # shelter
    P.append((cat(rbox(-1.35,1.75,1.28,1.38,-.95,.45,.03,3)),None,PC['teal'],'gloss','roof'));P.append((cat(*[cyl((x,FL0,z),(x,1.3,z),.032,14) for x in(-1.25,1.65) for z in(-.85,)],cyl((-1.25,.98,-.85),(1.65,.98,-.85),.02),cyl((-1.25,-.72,-.85),(1.65,-.72,-.85),.02),cyl((1.65,FL0,.30),(1.65,1.3,.30),.032,14)),None,PC['grey'],'gloss','post'))
    P.append((BX(-1.22,1.62,-.70,.96,-.87,-.86),None,PC['glass'],'gloss','pane'))
    P.append((cat(*[rbox(-.85,1.25,-.47+.0,-.425,z-.055,z+.055,.012,2) for z in(-.52,-.38,-.24)],*[rbox(-.85,1.25,y,y+.09,-.66,-.625,.012,2) for y in(-.22,-.06)]),None,PC['oran'],'wood3','bench'));P.append((cat(*[BX(x-.025,x+.025,FL0,-.46,-.55,-.20) for x in(-.6,.2,1.0)],*[BX(x-.02,x+.02,-.5,.05,-.67,-.65) for x in(-.6,.2,1.0)]),None,PC['tyre'],'gloss','leg'))
    # stop sign with a bus on it
    P.append((cat(cyl((-1.75,FL0,.45),(-1.75,1.55,.45),.030,14)),None,PC['grey'],'gloss','pole'));P.append((rbox(-1.98,-1.52,1.08,1.60,.42,.48,.03,3),None,PC['blue'],'gloss','sign'))
    o=comp(P,CB_,WP,HP,[((-2.0,1.9,2.2),3.4,.30),((.2,1.2,-.1),1.1,.2)],'park',sky(WP,HP,40,280,5),keep=('pane',));o['pn']=o['pane'].astype(np.uint8);im=np.zeros((64,56,3),np.uint8);im[:]=(24,64,150);I=Image.fromarray(im);d=ImageDraw.Draw(I);W_c=(250,246,232)
    d.rounded_rectangle((8,14,48,50),6,fill=W_c);d.rectangle((12,19,44,34),fill=(24,64,150));d.rectangle((27,19,28,34),fill=W_c);d.ellipse((12,38,18,44),fill=(24,64,150));d.ellipse((38,38,44,44),fill=(24,64,150));d.rectangle((12,50,18,55),fill=W_c);d.rectangle((38,50,44,55),fill=W_c);paintq(o,CB_,WP,HP,[(-1.96,1.58,.49),(-1.54,1.58,.49),(-1.54,1.10,.49),(-1.96,1.10,.49)],np.array(I),1.)
    m=np.zeros((90,70,3),np.uint8);m[:]=(244,236,214);I=Image.fromarray(m);d=ImageDraw.Draw(I);d.rectangle((0,0,69,89),outline=(40,30,60),width=2)
    for L_,c_ in(([(8,16),(26,16),(40,34),(62,34)],(222,60,66)),([(8,70),(24,54),(24,30),(50,12)],(40,120,220)),([(10,46),(34,46),(46,62),(62,62)],(30,160,120))):
        d.line(L_,fill=c_,width=4)
        for p in L_:d.ellipse((p[0]-3,p[1]-3,p[0]+3,p[1]+3),fill=(255,255,250),outline=(40,30,60))
    d.rectangle((8,78,60,80),fill=(120,110,130));paintq(o,CB_,WP,HP,[(.98,.86,-.84),(1.50,.86,-.84),(1.50,.16,-.84),(.98,.16,-.84)],np.array(I),1.,mask=np.isin(o['pn'],1))
    o['cam']=CB_;dump('bus',o);return o
# ------------------------------------------------ her kitchen: hob, table with unopened letters
CK=camera(-18,14,196,(.10,-.02,0))
def kitchen():
    P=[(BX(-4,4,FL0-.05,FL0,-1.5,8),None,PC['cream'][:9],'floor','floor'),(BX(-4,4,.05,2.6,-1.5,-1.44),None,PC['teal'],'wall','wall'),(BX(-4,4,FL0,.05,-1.5,-1.44),None,PC['cream'],'x','tile')]
    P.append((cat(rbox(-2.6,.62,FL0+.08,-.08,-1.44,-.86,.01,2)),None,PC['navy'],'x','unit'));P.append((cat(rbox(-2.65,.66,-.08,-.03,-1.46,-.82,.012,2)),None,PC['cream'],'gloss','top'))
    P.append((cat(rbox(-1.18,-.44,-.03,-.012,-1.36,-.90,.008,2)),None,PC['tyre'],'gloss','hob'));P.append((cat(*[cyl((x,-.012,z),(x,-.004,z),.085,26) for x in(-1.0,-.64) for z in(-1.25,-1.02)]),None,PC['grey'],'x','ring'))
    pot=lathe([(.001,0),(.135,0),(.142,.02),(.142,.15),(.150,.155),(.148,.165),(.10,.185),(.02,.195),(.001,.196)],40,None,(-.86,-.004,-1.12));P.append((cat(pot,ball((-.86,.205,-1.12),(.022,.016,.022)),*[ball((-.86+s*.165,.11,-1.12),(.03,.014,.03)) for s in(-1,1)]),None,PC['red'],'gloss','pot'))
    P.append((cat(*[rbox(x,x+.60,.72,1.40,-1.44,-1.16,.01,2) for x in(-2.4,-1.78)]),None,PC['navy'],'x','cup'));P.append((cat(rbox(-1.05,.05,.62,1.55,-1.46,-1.42,.01,2)),None,PC['cream'],'x','wfr'));P.append((BX(-1.0,0.,.67,1.50,-1.425,-1.418),None,PC['navy'],'x','win'))
    # table
    P.append((cat(rbox(-.75,.95,-.24,-.19,-.10,.62,.015,3),*[rbox(x-.03,x+.03,FL0,-.24,z-.03,z+.03,.008,2) for x in(-.68,.88) for z in(-.04,.55)]),None,PC['oran'],'wood3','table'))
    P.append((cat(rbox(-.56,-.04,-.44,-.40,-.62,-.14,.012,2),*[rbox(x-.02,x+.02,FL0,.16,-.64,-.60,.008,2) for x in(-.53,-.07)],*[rbox(-.53,-.07,y,y+.07,-.64,-.61,.01,2) for y in(-.10,.07)]),None,PC['yel'],'wood3','chair'))
    r=np.random.default_rng(3);E_=[]
    for i in range(9):
        w=.13;b=BX(-w,w,0,.008,-.085,.085);R0=rot(0,float(r.uniform(-40,40)),0);E_.append((trimesh.Trimesh(np.asarray(b.vertices)@R0.T+np.array([.12+r.normal(0,.10),-.188+.009*i,.36+r.normal(0,.07)]),b.faces,process=False),None,PC['white'] if i%3 else PC['rose'],'x','env'))
    P+=E_;return P
# ------------------------------------------------ library
SHY=[-.86+.40*i for i in range(9)];SLOT=(.78,3)      # x of the gap, shelf number
BP_=[PC['red'],PC['teal'],PC['yel'],PC['navy'],PC['green'],PC['rose'],PC['oran'],PC['cream']]
def shelves(empty=0.,seed=4):
    r=np.random.default_rng(seed);W0,W1=-3.4,3.4;D=.30;Z=-1.0;P=[];wood=hx('1a0a0a 2e1410 48201a 643022 80422c 9c5838 b67248 cc8e60 e0ac80 f0caa4 fae4cc')
    P.append((BX(-6,6,FL0-.05,FL0,-1.4,14),None,wood,'wood2','floor'));P.append((BX(W0,W1,FL0,2.9,Z-.05,Z),None,wood[:7],'wood3','back'))
    P.append((cat(*[BX(W0,W1,y-.03,y,Z,Z+D) for y in SHY],*[rbox(x-.045,x+.045,FL0,2.75,Z,Z+D+.03,.012,2) for x in np.arange(-3.4,3.5,1.36)]),None,wood,'wood3','shelf'))
    B={i:[] for i in range(len(BP_))};G=[]
    for si,y in enumerate(SHY):
        x=W0+.05
        while x<W1-.08:
            q=min(abs(x-c) for c in np.arange(-3.4,3.5,1.36))
            w=r.uniform(.045,.085)
            if min(abs(x+w/2-c) for c in np.arange(-3.4,3.5,1.36))<w/2+.05:x+=.03;continue
            if si==SLOT[1] and x+w>SLOT[0]-.055 and x<SLOT[0]+.055:x=SLOT[0]+.0551;continue
            if r.random()<.05:x+=r.uniform(.03,.10);continue
            h=r.uniform(.24,.335);dp=r.uniform(.19,.25);b=rbox(x+.003,x+w-.003,y,y+h,Z+.02,Z+dp,.010,2);i=int(r.integers(len(BP_)))
            if r.random()<.07:v=b.vertices-np.array([x,y,0]);v=v@rot(0,0,-9).T;b=trimesh.Trimesh(v+np.array([x+.02,y+.012,0]),b.faces,process=False);x+=.045
            B[i].append(b)
            for yy in(.05,h-.06):G.append(BX(x+.004,x+w-.004,y+yy,y+yy+.010,Z+dp-.002,Z+dp+.002)) if r.random()<.6 else None
            x+=w
    for i,b in B.items():P.append((cat(*b),None,BP_[i],'gloss','book'))
    P.append((cat(*[g for g in G if g is not None]),None,PC['yel'],'flatc','gold'));return P,wood
def ladder(x):
    z0,z1=-.05,-.62;L=[cyl((x+s*.2,FL0,z0),(x+s*.2,2.2,z1),.024,12) for s in(-1,1)]
    for i in range(11):k=(i+.7)/11.5;y=lp(FL0,2.2,k);z=lp(z0,z1,k);L.append(cyl((x-.2,y,z),(x+.2,y,z),.017,10))
    return [(cat(*L),None,PC['yel'],'wood3','ladder')]
CL_=camera(14,8,142,(.35,.25,-.6))
def desk(x):
    return [(cat(rbox(x-.62,x+.62,-.22,-.16,-.42,.28,.015,3),*[rbox(x+a-.24,x+a+.24,FL0+.02,-.22,-.36,.20,.01,2) for a in(-.35,.35)]),None,hx('1a0a0a 2e1410 48201a 643022 80422c 9c5838 b67248 cc8e60 e0ac80 f0caa4 fae4cc'),'wood3','desk'),(cat(cyl((x-.42,-.16,-.12),(x-.42,-.13,-.12),.09,24),cyl((x-.42,-.14,-.12),(x-.42,.14,-.12),.012)),None,PC['yel'],'gloss','lst'),(ball((x-.42,.17,-.12),(.20,.065,.10)),None,PC['green'],'gloss','lshade'),(cat(rbox(x+.10,x+.36,-.16,-.12,-.22,.02,.01,2),rbox(x+.12,x+.38,-.12,-.07,-.20,.04,.01,2)),None,PC['navy'],'gloss','dbook')]
def blib():
    P,wood=shelves();P+=ladder(-1.35)+desk(2.35);r=[]
    for m,pls in(('room',[((-1.6,1.9,1.5),2.4,.25),((1.93,.10,-.1),1.0,.3)]),('night',[((-1.6,1.9,1.5),2.0,.25),((1.93,.10,-.1),.9,.3)])):r.append(comp(P,CL_,WP,HP,pls,m,np.zeros((HP,WP,3),np.uint8)+np.array([12,8,20],np.uint8),aon=14,edge=.03))
    o=dict(warm=r[0]['im'],cold=r[1]['im'],cam=CL_,slot=proj(CL_,np.array([[SLOT[0],SHY[SLOT[1]]+.15,-.76]]),WP,HP)[0,:2],lamp=proj(CL_,np.array([[1.93,.10,-.12]]),WP,HP)[0,:2]);dump('lib',o);r[0]["cam"]=r[1]["cam"]=1;return dict(cam=1,im=r[0]['im'],m=r[0]['m']),dict(cam=1,im=r[1]['im'],m=r[1]['m'])
if __name__=='__main__':
    os.makedirs(A_,exist_ok=True)
    R=[]
    for k in sys.argv[1:]:
        q=dict(deck=bdeck,lev2=blev2,bus=bbus,lib=blib)[k]();R+=q if isinstance(q,tuple) else [q]
    showim(R,'t/b1.png',1.4 if len(R)<2 else 1.)
