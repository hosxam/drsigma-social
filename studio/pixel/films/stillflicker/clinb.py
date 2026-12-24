"""the pregnant woman (clothed, hijab) on the edge of her bed at night; own bedroom: tiled floor, arched window"""
import sys;sys.path.insert(0,'/home/claude/px/vid/stillflicker')
from ward import *
import time;t0=time.time();HERE='/home/claude/px/vid/stillflicker/'
FT_=[m for _,m in O._load(A_+'footh.glb')][0];_f=np.asarray(FT_.vertices);RAW['foot2']=trimesh.Trimesh(np.concatenate([_f,_f*[-1,1,1]]),np.concatenate([np.asarray(FT_.faces),np.asarray(FT_.faces)[:,::-1]+len(_f)]),process=False)
SKW=hx('2a0e0c 48201a 6c3828 8e5038 ae6c4c c88862 dca47c ecc09c f6d8bc fceedc ffffff')
C_=dict(hij=hx('3a2430 5a3c44 7e5c5c a07e76 bea090 d6bca8 e8d4be f4e6d4 fcf4e8 ffffff ffffff'),dress=hx('2a0418 480a2a 6c1240 901e54 b2306a cc4a80 e06a98 ee90b2 f8b8ce fee0ea ffffff'),
 wall=hx('081426 0c1e36 122a48 1a385c 244872 305a88 42709e 5c8ab4 80a8c8 aac8dc d8e8f0'),low=hx('0a1022 101a34 182648 22345e 2e4474 3c568a 4e6c9e 6a88b4 8eaaca b8cce0 e2ecf4'),
 tile=hx('04202a 08303c 0c4450 125a66 1c727a 2c8a8e 46a4a2 6cbcb6 98d2ca c4e6de eef8f4'),bed=hx('141230 201e48 302e64 444282 5a5a9c 7476b4 9094c8 aeb2da ccd0ea e6e8f6 ffffff'),
 wood=hx('1a0a0c 2e1414 48221c 643426 824a34 9e6446 b8805c ce9e78 e2bc9a f2dac0 fcf0e2'),gold=hx('4a2604 784408 a8660a d0880c eca818 fac22c ffd64a ffe678 fff2aa fffad8 ffffff'),lin=PL_['linen'],dark=P2['dark'])
RAW['m_slv']=shell(lambda c:isarm(c)&(c[:,1]>.105)&(c[:,1]<.60),lambda v:.007+.007*(1-ss_(v[:,1],.12,.25))-.004*ss_(v[:,1],.50,.58),10)
RAW['b_tee']=shell(lambda c:(isarm(c)&(c[:,1]>.36))|(tors(c)&(c[:,1]>-.03)&(c[:,1]<.632-.05*np.clip(c[:,2]/.1,0,1)*(np.abs(c[:,0])<.08))),lambda v:.004+.014*np.clip((.40-v[:,1])/.3,0,1),6)
FLR=-.585;BZ=-.02
def bump(v,A=.150):
    v=np.asarray(v,float).copy();k=v[:,2]>-.02;w=np.exp(-((v[:,0]/.128)**2+((v[:,1]-.175)/.125)**2))*k;v[:,2]+=A*w;v[:,1]+=-.012*w;return v
def lap(P):
    s_=np.linspace(0,1,60);pth=lambda s:np.array([0,np.interp(s,[0,.12,.5,.68,1],[.13,.03,.035,.0,-.24]),np.interp(s,[0,.12,.5,.68,1],[-.01,.03,.36,.455,.50])]);C=gaussian_filter(np.array([pth(s) for s in s_]),(2.5,0),mode='nearest');T=np.gradient(C,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);th=np.linspace(0,2*np.pi,80,endpoint=False);R_=[]
    for i,s in enumerate(s_):
        n=np.cross(T[i],[1,0,0]);n/=np.linalg.norm(n);rx_=np.interp(s,[0,.15,.5,1],[.18,.205,.215,.232]);rn=np.interp(s,[0,.15,.5,1],[.13,.118,.100,.105]);f=(.010*np.sin(th*8+s*5)+.006*np.sin(th*15-s*9))*min(1,s*3);R_.append(C[i]+np.outer((rx_+f)*np.sin(th),[1,0,0])+np.outer((rn+f)*np.cos(th),n))
    m=loft(R_);v=np.asarray(m.vertices);return trimesh.Trimesh(P.get('sc',1.)*(v*np.array([P.get('sx',1),1,1])@rot(*P['rroot']).T)+np.array(P['root']),m.faces,process=False),v
def lady(P,hij=None,dr=None,preg=True,feet=True,skn=SKW,nm='',shoe=None):
    hij=C_['hij'] if hij is None else hij;dr=C_['dress'] if dr is None else dr
    P=dict(dict(sc=.95,sx=.78,twL=0.,twR=0.),**P);R=[pose('f_skin',P,skn,'skin','fskin'+nm),pose('f_hijab',P,hij,'cloth','hijab'+nm),armcut('h_skinc',P,skn,'skin',lambda c:isarm(c)&(c[:,1]<.13)),armcut('m_slv',P,dr,'cloth',lambda c:c[:,1]>-9),bibm(P,hij,'bib'+nm)]
    m=RAW['b_tee'];v=np.asarray(m.vertices,float);v2=bump(v) if preg else v;R.append((trimesh.Trimesh(poser(P)(v2,'b_tee'),m.faces,process=False),v,dr,'cloth','top'+nm))
    a,b=lap(P);R.append((a,b,dr,'cloth','lap'+nm));R.append(pose('h_trou',P,dr,'cloth','trou'+nm))
    R.append(pose('foot2',P,skn,'skin','foot'+nm) if feet else pose('h_boot',P,C_['dark'] if shoe is None else shoe,'x','shoe'+nm));return R
def tiles():
    """glazed floor tiles, each with a small star"""
    T=.26;b=[];s=[]
    for i in range(-9,10):
        for k in range(-5,10):
            x,z=i*T,k*T;b.append(BX(x+.006,x+T-.006,FLR-.02,FLR,z+.006,z+T-.006))
            c=np.array([x+T/2,FLR+.0015,z+T/2]);r1,r2=.085,.046;a=np.arange(16)*np.pi/8;P=np.stack([np.where(np.arange(16)%2,r2,r1)*np.cos(a),0*a,np.where(np.arange(16)%2,r2,r1)*np.sin(a)],1)+c;s.append(trimesh.Trimesh(np.concatenate([P,c[None]]),[[j,16,(j+1)%16] for j in range(16)],process=False))
    return [(BX(-3,3,FLR-.06,FLR-.006,-1.4,2.6),None,C_['dark'],'x','grout'),(cat(*b),None,C_['tile'],'gloss','tile'),(cat(*s),None,C_['low'],'gloss','star')]
WXA,WXB,WYA,WYB=-.98,-.38,.50,1.20;WB=-1.10
def room_():
    P=tiles();X0,X1=-3,3
    # wall with an arched opening
    cx=(WXA+WXB)/2;r=(WXB-WXA)/2;th=np.linspace(0,np.pi,22);arch=[(cx-r*np.cos(a),WYB+r*np.sin(a)) for a in th]
    P.append((cat(BX(X0,WXA,FLR,3,WB-.12,WB),BX(WXB,X1,FLR,3,WB-.12,WB),BX(WXA,WXB,FLR,WYA,WB-.12,WB),*[BX(arch[i][0],arch[i+1][0],min(arch[i][1],arch[i+1][1]),3,WB-.12,WB) for i in range(21)]),None,C_['wall'],'wall','wall'))
    P.append((cat(*[cyl((arch[i][0],arch[i][1],WB),(arch[i+1][0],arch[i+1][1],WB),.030,10) for i in range(21)],cyl((WXA,WYA,WB),(WXA,WYB,WB),.030,10),cyl((WXB,WYA,WB),(WXB,WYB,WB),.030,10),rbox(WXA-.08,WXB+.08,WYA-.05,WYA,WB-.05,WB+.09,.01,2),BX(cx-.012,cx+.012,WYA,WYB+r,WB-.07,WB-.04),BX(WXA,WXB,WYB-.012,WYB+.012,WB-.07,WB-.04)),None,C_['lin'],'x','frame'))
    P.append((cat(BX(X0,X1,FLR,FLR+.10,WB,WB+.02)),None,C_['lin'],'x','skirt'))
    # bed, long side to us
    P.append((rbox(-1.15,1.0,MT-.18,MT,-1.0,BZ+.05,.05,5),None,C_['lin'],'x','matt'))
    def cov(u,v):x=lp(-.55,1.03,u);s=v*1.40;z=-1.0+s if s<1.04 else BZ+.065+.008*math.sin(x*26);y=MT+.018+.006*math.sin(x*19+z*7)+.005*math.sin(z*23+x*6) if s<1.0 else MT+.018-max(0,s-1.04)*1.0-.01*(s-1.0);return (x,y,z)
    P.append((grid(cov,110,90),None,C_['bed'],'cloth','cover'))
    P.append((cat(rbox(-1.18,1.03,MT-.30,MT-.17,-1.02,BZ+.03,.012,2),*[BX(x-.04,x+.04,FLR,MT-.2,z-.04,z+.04) for x in(-1.10,.95) for z in(-.95,BZ-.02)]),None,C_['wood'],'wood3','bframe'));P.append((rbox(-1.24,-1.16,FLR,.42,-1.03,BZ+.05,.03,4),None,C_['wood'],'wood3','head'))
    def pil(u,v):x=lp(-1.10,-.66,u);z=lp(-.86,-.14,v);e=(1-abs(2*u-1)**5)*(1-abs(2*v-1)**4);return (x,MT+.01+.14*max(0,e)**.6+.005*math.sin(x*40+z*30),z)
    P.append((grid(pil,50,60),None,PL_['peri'],'cloth','pil'))
    return P
def ntable(x=1.32,z=-.35):
    P=[(cat(rbox(x-.22,x+.22,-.06,-.02,z-.22,z+.22,.012,2),*[cyl((x+a*.17,FLR,z+b*.17),(x+a*.13,-.06,z+b*.13),.018) for a in(-1,1) for b in(-1,1)]),None,C_['wood'],'wood3','ntab')]
    P.append((lathe([(.001,0),(.055,0),(.062,.02),(.05,.12),(.02,.15),(.018,.17),(.001,.17)],28,None,(x+.06,-.02,z-.06)),None,C_['tile'],'gloss','lamp'));P.append((lathe([(.13,.17),(.085,.34),(.001,.34)],36,None,(x+.06,-.02,z-.06)),None,C_['gold'],'x','shade'))
    P.append((lathe([(.028,0),(.034,.10),(.030,.10),(.026,.01),(.001,.01)],18,None,(x-.11,-.02,z+.10)),None,C_['lin'],'gloss','glass'));return P
SITB=dict(root=(.12,MT+.10,BZ-.02),rroot=(0,-6,0),hipL=(-86,0,-4),hipR=(-86,0,4),knL=(80,0,0),knR=(80,0,0),anL=(0,0,0),anR=(0,0,0),waist=(10,0,0),neck=(20,4,0),shL=(4,0,-16),shR=(-20,0,10),elL=(-8,0,0),elR=(-40,0,0),sc=.95,sx=.78)
PLN=[((-1.9,2.3,1.6),2.2,.30),((-.68,1.5,-.9),1.3,.15),((1.38,.35,-.1),1.0,.25),((.12,-.50,.75),.55,.45)]   # fill, moon, lamp, heat of the toes
CWD=camera(-26,15,206,(.20,.17,0));CMD=camera(-62,9,400,(.12,.40,.10))
def layn(d,cam):
    e=d['e'];o={};pl=d['PL']
    for k,L,c,amb in(('n',pl[0]*1.3,(.40,.48,.80),(.30,.33,.55)),('m',pl[1]*1.6,(.46,.66,1.0),(0,0,.02)),('l',pl[2]*1.5,(1.2,.78,.36),(.03,.02,.0)),('h',pl[3]*1.7,(1.5,.50,.12),(0,0,0))):
        a=pal_(d,.20+.64*d['v']+.24*np.minimum(L,1))*(np.array(amb)+q8(np.minimum(L,1.25))*np.array(c));a[e]=a[e]*.1+np.array([7,4,12])*(k=='n');o[k]=np.clip(a,0,255).astype(np.uint8)
    o['sky']=~d['m'];nm=np.array(d['names']+['']);p=nm[d['pid']];o['her']=np.isin(p,['fskin','hijab','h_skinc','m_slv','bib','top','lap','trou','foot']);o['foot']=p=='foot';return o
def go(parts,cam,aon=10,**kw):
    d=render(parts,cam,aon=aon,aol=.3,edge=.02,pls=PLN);paint(d,**dict(dict(o=1.,mouth=0.,brow=-.6,who='fskin',bd=False,gaze=0.,gy=-.003),**kw));return layn(d,cam)
flatn=lambda o,w=(1,.7,.8,.5):np.clip(sum(o[k].astype(float)*q for k,q in zip('nmlh',w)),0,255).astype(np.uint8)
def showl(L,f,k=1.6):cv2.imwrite(HERE+f,cv2.resize(np.concatenate([flatn(o) for o in L],1)[...,::-1],None,fx=k,fy=k,interpolation=0))
def handbel(P,side,s=.03,y=.13,o=.03):
    P=dict(P);f=poser(P);p=bump(np.array([[s,y,.13]]));q=f(p,'b_tee')[0];p2=bump(np.array([[s,y,.23]]));q2=f(p2,'b_tee')[0];n=(q2-q)/np.linalg.norm(q2-q);sg=1 if side=='L' else -1;return hold2(P,q+n*o,side,(-sg,-.25,.15),-n)
def legs(P,a):return dict(P,knL=(80-a,0,0),knR=(80-a*.9,0,0),anL=(-.4*a,0,0),anR=(-.4*a,0,0),hipL=(-86-a*.12,0,-4),hipR=(-86-a*.12,0,4))
# ------------------------------------------------ the clinic by day
def clinic():
    P=[(BX(-3,3,FLR-.05,FLR,-1.6,3),None,C_['tile'],'floor','floor'),(BX(-3,3,FLR,3,-1.35,-1.25),None,hx('0c2a26 143c36 1e5048 2c665a 3e7e6e 569684 74ae9a 96c6b2 bcdccc deeee4 f6fcf8'),'wall','wall'),(BX(-3,3,FLR,-.0,-1.25,-1.235),None,C_['tile'],'x','dado'),(BX(-3,3,-.01,.03,-1.25,-1.22),None,C_['lin'],'x','rail')]
    P.append((rbox(-.02,.52,.02,.07,-.62,.02,.014,3),None,C_['wood'],'wood3','desk'));P.append((rbox(.10,.40,FLR,.02,-.52,-.12,.012,2),None,C_['wood'],'wood3','ped'))
    P.append((cat(BX(-.16,.46,.66,1.40,-1.25,-1.22)),None,C_['lin'],'x','pfr'));P.append((BX(-.12,.42,.70,1.36,-1.222,-1.215),None,C_['low'],'x','poster'))
    P.append((cat(BX(.62,1.35,.55,1.45,-1.25,-1.21)),None,C_['lin'],'x','wfr'));P.append((cat(BX(.66,.96,.59,1.41,-1.212,-1.205),BX(.99,1.31,.59,1.41,-1.212,-1.205)),None,hx('5a9ac0 6aaace 7ab8da 8ac6e4 9cd2ec b0dcf2 c4e6f6 d6eefa e6f6fc f4fbfe ffffff'),'flatc','pane'))
    for x,s in((-.36,1),(.76,-1)):
        P.append((rbox(x-.24,x+.24,-.17,-.115,-.24,.24,.03,4),None,C_['bed'] if s>0 else C_['low'],'cloth','seat'));P.append((rbox(x-s*.27-.03,x-s*.27+.03,-.10,.42,-.22,.22,.03,4),None,C_['bed'] if s>0 else C_['low'],'cloth','bk'));P.append((cat(*[cyl((x+a*.2,-.15,b*.2),(x+a*.22,FLR,b*.2),.016) for a in(-1,1) for b in(-1,1)]),None,C_['lin'],'gloss','legs'))
    P.append((cat(rbox(.12,.34,.07,.078,-.36,-.08,.003,2)),None,C_['lin'],'x','paper'));P.append((lathe([(.001,0),(.05,0),(.055,.11),(.05,.11),(.045,.02),(.001,.02)],24,None,(.44,.07,-.46)),None,C_['gold'],'gloss','mug'));return P
CCL=camera(0,8,214,(.20,.27,0));PLD=[((-1.9,2.4,2.2),2.6,.32),((.9,1.4,-.3),1.6,.25),((.2,1.6,1.6),1.8,.4),((9,9,9),.01,0.)]
def clin(k,eye=1.):
    w=dict(SITB,root=(-.36,MT+.095,0),rroot=(0,52,0),neck=(6-6*k,-8,0),waist=(6+4*k,0,0));w=hands_(w,R=((.05,.02,.36),(.5,-.3,1.)),L=((.02,.06,.33),(-.2,-.3,1.))) if 0 else dict(w,shL=(-30,0,-8),elL=(-52-10*k,0,0),shR=(-20-10*k,0,6),elR=(-40-34*k,20,0))
    d=dict(SITB,root=(.76,MT+.095,0),rroot=(0,-50,0),neck=(6+5*k,8,0),waist=(12+3*k,0,0),shL=(-22,0,-6),elL=(-46,-20,0),shR=(-22,0,6),elR=(-46,20,0))
    WH=hx('2a3450 445070 646f8e 8890aa a8b0c4 c4cad8 dade e8 ebeef4 f7f9fc ffffff ffffff'.replace('dade e8','dadee8'))
    L=clinic()+lady(w,feet=False,shoe=C_['wood'])+[q[:4]+(q[4] if q[4]!='h_skinc' else 'dsk',) for q in lady(d,hij=C_['tile'],dr=WH,preg=False,feet=False,nm='D')]
    r=render(L,CCL,aon=10,aol=.3,edge=.02,pls=PLD);m=c=None
    for who,kw in(('fskin',dict(o=eye,brow=-.8,mouth=.5*k)),('fskinD',dict(o=1.,brow=.1,mouth=0))):
        r2=dict(r);nm=[('fskin' if n==who else 'zz' if n=='fskin' else n) for n in r['names']];r2['names']=nm;paint(r2,**dict(dict(mouth=0.,bd=False,gaze=0.,gy=0.),**kw),who='fskin')
        if m is None:m,c=r2['ovm'].copy(),r2['ovc'].copy()
        else:q=r2['ovm'];m|=q;c[q]=r2['ovc'][q]
    r['ovm'],r['ovc']=m,c;e=r['e'];v=pal_(r,.12+.72*r['v']+.16*np.minimum(r['PL'][0]*1.4,1)+.10*np.minimum(r['PL'][1],1));v=v*(np.array([.70,.72,.78])+q8(np.minimum(r['PL'][0]*1.3,1.2))*np.array([.42,.36,.26]));v[e]=(14,10,24);return np.clip(v,0,255).astype(np.uint8)


SK1=hx('32140e 542618 7c402c a25c40 c07a56 d89870 e8b48c f4ceae fce2ca fff2e4 ffffff');SK2=hx('200c08 3a1a12 58301f 784630 966044 b07a5a c89674 dcb294 ecccb4 f8e4d2 ffffff')
RAS=hx('22041a 420a30 641446 88205a ac3270 c84c86 dc6e9e ea94b8 f4b8d0 fbdae6 fff4f8');MNT=hx('2a4a54 44707a 62929a 82b0b4 a2cac8 bedcd8 d4eae4 e6f4ee f4fbf6 ffffff ffffff')
TEA=hx('04161c 08262e 0e3a44 16505c 206a74 34868c 52a2a2 7abeb8 a6d8ce ceece2 f2fbf6');NAV=hx('06081c 0c1030 141c48 1e2c62 2c407e 40589a 5a76b2 7c98c8 a4badc ccdaee f2f6fc')
WALLM=hx('1c3a3c 2c5452 407068 5a8c80 76a896 94c2ac b2d8c2 cce8d6 e0f2e4 f0f9f0 ffffff');FLM=hx('3a2430 5a3c44 7e5c5c a07e76 bea090 d6bca8 e8d4be f4e6d4 fcf4e8 ffffff ffffff');SUN=hx('4a2604 784408 a8660a d0880c eca818 fac22c ffd64a ffe678 fff2aa fffad8 ffffff')
C_.update(lin=hx('2a3450 445070 646f8e 8890aa a8b0c4 c4cad8 dadee8 ebeef4 f7f9fc ffffff ffffff'),bed=SUN,low=hx('0a1838 142a58 20407c 305a9c 4676b8 6494ce 8ab0e0 b0ccee d4e4f8 eef6fe ffffff'))
_c0=clinic
def clinic():
    o=[]
    for q in _c0():
        if q[4]=='wall':q=q[:2]+(WALLM,)+q[3:]
        if q[4]=='floor':q=q[:2]+(FLM,)+q[3:]
        if q[4]=='dado':q=q[:2]+(hx('2a0c1c 48162e 682442 883658 a64e6e c06a86 d48aa0 e6acba f2cad2 fae4e6 fff6f6'),)+q[3:]
        if q[4] in('desk','ped'):continue
        if q[4] in('mug','paper'):continue
        o.append(q)
    return o
def bmp(v,A=.105):
    v=np.asarray(v,float).copy();k=v[:,2]>-.02;w=np.exp(-((v[:,0]/.135)**2+((v[:,1]-.17)/.14)**2))*k;v[:,2]+=A*w;return v
bump=bmp
def clin2(b,eye=1.,q=False):
    w=dict(SITB,root=(-.30,MT+.095,0),rroot=(0,50,0),neck=(8,-6,0),waist=(4,0,0));d=dict(SITB,root=(.50,MT+.095,.02),rroot=(0,-52,0),neck=(8+3*b,6,0),waist=(16+1.5*b,0,0))
    f=A_+'cp.pkl'
    if os.path.exists(f):PW,PD=pickle.load(open(f,'rb'))
    else:
        t=np.array([.055,.075,.33]);PW=hold2(w,t,'L',(.8,-.25,.35),(0,-1.,0));PW=handbel(PW,'R',-.03,.13,.03);PD=hold2(d,t+np.array([.01,.045,.0]),'R',(-.8,-.2,.35),(0,-1.,.0));PD=hold2(PD,np.array([.36,-.005,.40]),'L',(-.6,-.2,.7),(0,-1.,0));pickle.dump((PW,PD),open(f,'wb'))
    PW=dict(PW,neck=w['neck']);PD=dict(PD,neck=d['neck'])
    L=clinic()+lady(PW,hij=MNT,dr=RAS,feet=False,shoe=NAV,skn=SK1)+[r[:4]+(r[4] if r[4]!='h_skinc' else 'dsk',) for r in lady(PD,hij=NAV,dr=TEA,preg=False,feet=False,nm='D',skn=SK2,shoe=C_['lin'])]
    r=render(L,CCL,aon=5 if q else 10,aol=.3,edge=.02,pls=PLD);m=c=None
    for who,kw in(('fskin',dict(o=eye,brow=.3)),('fskinD',dict(o=1.,brow=.4))):
        r2=dict(r);nm=[('fskin' if n==who else 'zz' if n=='fskin' else n) for n in r['names']];r2['names']=nm;paint(r2,**dict(dict(mouth=0.,bd=False,gaze=0.,gy=0.),**kw),who='fskin')
        if m is None:m,c=r2['ovm'].copy(),r2['ovc'].copy()
        else:k=r2['ovm'];m|=k;c[k]=r2['ovc'][k]
    r['ovm'],r['ovc']=m,c;e=r['e'];v=pal_(r,.12+.72*r['v']+.16*np.minimum(r['PL'][0]*1.4,1)+.10*np.minimum(r['PL'][1],1));v=v*(np.array([.72,.74,.78])+q8(np.minimum(r['PL'][0]*1.3,1.2))*np.array([.42,.36,.26]));v[e]=(14,10,24);return np.clip(v,0,255).astype(np.uint8)
CCL=camera(0,8,262,(.10,.27,0))
if __name__=='__main__':
    q='q' in sys.argv;o=[clin2(b,e,q) for b,e in(((0,1.),) if q else ((0,1.),(.5,1.),(1.,1.),(0,.05)))]
    if not q:pickle.dump(dict(fr=o,pos=[tuple(float(a) for a in proj(CCL,np.array([(x,y,-1.215)]))[0,:2]) for x,y in((-.12,1.36),(.42,.70))]),open(A_+'clin.pkl','wb'))
    cv2.imwrite(HERE+'t/clin.png',cv2.resize(np.concatenate(o,1),None,fx=1.5,fy=1.5,interpolation=0)[...,::-1])
