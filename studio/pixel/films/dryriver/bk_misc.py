import sys,re,os
D='/home/claude/px/vid/dryriver/';V='/home/claude/px/vid/'
w=sys.argv[1]
if w=='room':        # saltbrake's bed scene, re-dressed: sunlit plaster room, blue work shirt, well-built arms, drip stand
    sys.path.insert(0,V+'saltbrake');s=open(V+'saltbrake/bk_ward.py').read()
    def rp(a,b,n=1):
        global s
        assert a in s,a[:50];s=s.replace(a,b)
    rp("from base import _ax","from base import _ax\nimport base as BS_;OUT='%sa/';BS_.OUT=OUT;BS_.TT_='%st/';BLUE=hx('081030 0c1a48 122660 1a347a 244492 3056a8 406abc 5480cc 709ada 94b6e6 bcd2f2')"%(D,D))
    s=re.sub(r"K\['rose'\]=hx\('[^']*'\);K\['plum'\]=hx\('[^']*'\)","K['rose']=hx('3a1c14 5e3222 865034 a8704a c69064 dcae80 eac79c f4dcba fbecd6 fff8ec');K['plum']=hx('2a0e0c 44180f 5e2616 7a3820 964c2c b0643c c67e52 d89a70 e8b894 f4d6bc fff0e2')",s)
    s=re.sub(r"K\['bottle'\]=hx\('[^']*'\);K\['grey'\]=hx\('[^']*'\)","K['bottle']=hx('14302a 1e463c 2c6052 40806c 5a9e86 7ab8a0 9cd0ba bee4d2 dcf2e6 f4fcf6 ffffff');K['grey']=hx('0a080a 141012 201a1c 2e2628 3c3234 4a4042 5a5052 6c6264 80767a 968e92 b0a8ac')",s)
    s=s.replace("A(cat(*[rbox(PX-.15,PX+.15,y,y+.145","0 and A(cat(*[rbox(PX-.15,PX+.15,y,y+.145").replace("A(cat(*[BX(PX-.12,PX+.05","0 and A(cat(*[BX(PX-.12,PX+.05").replace("rbox(PX+.03,PX+.15,1.13,1.40,PZ,PZ+.05,.025,4)","rbox(PX+.03,PX+.04,1.38,1.40,PZ,PZ+.05,.004,2)")
    rp("pose('gown',LY,K['gown'],'cloth','gown')","pose('gown',LY,BLUE,'cloth','gown')")
    rp("W0=-1.5;","A(cat(BX(-1.10,-.24,1.54,1.60,-1.76,-1.66),BX(-1.10,-.24,.62,.68,-1.76,-1.62),BX(-1.10,-1.04,.64,1.58,-1.76,-1.66),BX(-.30,-.24,.64,1.58,-1.76,-1.66),BX(-.69,-.65,.64,1.58,-1.76,-1.68),BX(-1.08,-.26,1.08,1.12,-1.76,-1.68)),'linen','x','wfr');A(BX(-1.05,-.29,.66,1.56,-1.752,-1.742),'butter','x','sky')\nA(cat(cyl((-.66,FL,-.12),(-.66,FL+.27,-.12),.135,24),),'gown','gloss','buck');A(cyl((-.66,FL+.265,-.12),(-.66,FL+.276,-.12),.116,24),'navy','x','buckin');W0=-1.5;")
    s=re.sub(r"k=pick\(d,'gown'\);u=np\.floor.*?\n","""k=pick(d,'gown');yy_=d['A'][...,1];bd=k&(np.abs(yy_-.375)<.022);a[bd]=a[bd]*.3+np.array([236,226,120])*.62;ed=k&(np.abs(np.abs(yy_-.375)-.022)<.004);a[ed]*=.6;pl=k&(np.abs(d['A'][...,0])<.003)&(yy_>.33);a[pl]*=.55
    S=pick(d,'sky');yv=np.clip((X[...,1]-.8)/.95,0,1);q=np.hypot(X[...,0]+.50,X[...,1]-1.30);bb=BBt(*S.shape);sk=np.array([[255,214,132],[255,226,150],[255,236,176],[255,244,206],[255,252,236]]);a[S]=sk[np.clip(np.floor((1.05-q*1.0+.12*yv)*5+bb*.9),0,4).astype(int)][S]*.99
""",s)
    rp("k=pick(d,'dado');t=k&","wl=pick(d,'wall','dado','floor','blk','hem','sheet','pill','matt');zz=X[...,2]+1.75;xs=X[...,0]-zz*.50;ys=X[...,1]+zz*.62;be=wl&(xs>-1.05)&(xs<-.29)&(ys>.66)&(ys<1.56)&(zz>.03)&(np.abs(xs+.67)>.02)&(np.abs(ys-1.10)>.02);a[be]=np.minimum(255,a[be]*1.32+np.array([26,18,2]))\n    k=pick(d,'dado');t=k&")
    rp("(.52,.45,.60),[(.42,.40,.36),(.40,.35,.29)]","(.62,.54,.52),[(.46,.42,.32),(.42,.36,.28)]")
    rp("two(CM[n],.55,b,","two(CM[n],.12,b,");rp("save('ward',o)","save('room',o)");rp("shw('ward.png'","shw('room.png'")
    rp("lambda v:.013+.010*","lambda v:.021+.016*");rp("K=dict" if 0 else "g=H[3];v=g[1]","g=H[3];g=(trimesh.smoothing.filter_laplacian(trimesh.Trimesh(g[0].vertices,g[0].faces,process=False),iterations=0),)+g[1:];v=g[1]")
    rp("q[:,2]+=.012*br*w","q[:,2]+=.012*br*w+.030*np.exp(-((y-.26)/.15)**2)*np.clip(v[:,2]*12+.5,0,1)*(1-np.clip(np.abs(v[:,0])/.2,0,1)**2);q[:,2]=np.where((~ar)&(v[:,2]>.0)&(y<.5),np.maximum(q[:,2],(.118+.012*br)*np.sqrt(np.clip(1-(v[:,0]/.235)**2,0,1))+.004*np.sin(y*70+v[:,0]*30)),q[:,2])")
    if len(sys.argv)>2:                   # before the drip: no stand, no line
        s=s.replace("(-.66,FL","(.64,FL").replace(",-.12),",",-.30),");s=s.replace("A(cat(cyl((PX,FL,PZ)","0 and A(cat(cyl((PX,FL,PZ)").replace("A(cat(rbox(PX-.15,PX-.02,1.10","0 and A(cat(rbox(PX-.15,PX-.02,1.10").replace("A(tube(bz((PX,","0 and A(tube(bz((PX,").replace("save('room'","save('room0'").replace("room.png","room0.png")
    s=s.replace("him(LY,k,br),cam,aon=14","him(LY,k,br),cam,aon=12")
    exec(compile(s,'room','exec'))
if w=='kid':         # strawgland's front view, plus the great artery and the two rivers it sends to the kidneys
    sys.path.insert(0,V+'strawgland');s=open(V+'strawgland/kid.py').read()
    s=s.replace("from an import *","from an import *\nHERE='%s'"%D).replace("KID=hx","AO=spl([(.002,.42,-.022),(.003,.30,-.022),(.002,.19,-.020)]);RL=spl([(.004,.312,-.018),(.022,.312,-.016),(.040,.308,-.018),(.056,.304,-.020)]);RR=spl([(-.002,.306,-.018),(-.024,.302,-.018),(-.040,.298,-.012),(-.052,.294,-.006)]);KID=hx",1)
    s=s.replace(";g=gland(1.);",";O._C['ao']=[('ao',trimesh.util.concatenate([loft(AO,.0095),loft(RL,.0042),loft(RR,.0042)]))];g=gland(1.);",1)
    s=s.replace("base=sprite([","base=sprite([('ao','.',hx('2a0408 560a12 88141c b82630 d8423e ea6a58 f69880 fcc8b2 fff0e6 ffffff'),'tube'),",1).replace("range(16)","range(8)").replace("i/15","i/7").replace("(0,8,15)","(0,4,7)").replace("ur=pt(UR_))","ur=pt(UR_),rl=pt(RL),rr=pt(RR),ao=pt(AO))").replace("'w/kid.png'","'t/kid.png'")
    exec(compile(s,'kid','exec'))
if w=='sec':
    sys.path.insert(0,V+'strawgland');import an;import pickle
    pickle.dump(an.bake(2.4,340,560,170,400,12,3),open(D+'a/far.pkl','wb'))
