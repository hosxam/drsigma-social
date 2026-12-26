"""shyneedle: the same man in two rooms (mint clinic / plum evening living room), the white coat, the woman, props. Uses the finished openchart people kit, read only."""
import sys,os;sys.dont_write_bytecode=True;ARG=sys.argv[1:];sys.argv=[sys.argv[0]]+(['test'] if 'test' in ARG else [])
sys.path.insert(0,'/home/claude/px/vid/openchart')
from oset import *
import oset as OS,pset as PS
MY='/home/claude/px/vid/shyneedle/';AO=4 if T else 13;OS.AO=AO;PS.A_=MY+'a/'
F0=-.915
Z_=dict(mint=hx('14322e 1e4640 2a5c54 3a746a 508e82 6aa89a 88c0b0 a6d4c4 c4e6d8 def4ea f6fefa'),teal=hx('041a22 082832 0e3a46 164e5c 206472 2e7c8a 44969f 66b0b4 92cbca c2e4e0 f0fbf8'),
 plum=hx('12081e 1e1030 2e1a46 40265e 543478 684692 7e5caa 987ac0 b49cd4 d2c2e8 f0eafa'),must=hx('3a1a04 5c2e08 82460e a86216 cc8220 e8a032 f8bc50 fed47c fee6aa fff4d4 ffffff'),
 burg=hx('22040c 3c0814 5a0e1e 7a162a 9a2038 b83248 d04e5c e27478 f09e9a fac8c0 fff0ea'),jean=hx('080e24 0e1838 162650 20366a 2c4a86 3c60a0 547ab8 7698cc 9cb6de c6d6ee f4f8fe'),
 wht=hx('5a6a78 7a8a98 98a8b4 b4c2cc ced8e0 e0e8ee eef4f6 f8fbfc ffffff ffffff ffffff'),wood=G_['desk'],navy=hx('060a1c 0c1430 142048 1e3062 2a4280 38589e 4c72b8 6a90ce 92b2e0 c0d4f0 eef4fc'),
 flc=hx('26323a 36464e 485c64 5e747c 768e94 90a6aa acbec0 c4d2d2 dae4e2 ecf2f0 ffffff'),flh=hx('16060e 2a0e18 421a22 5e2a2c 7a3e38 965444 b06e54 c88c6c dcac8c eeceb2 fcf0e0'),grn=hx('04160e 082818 0e3e24 185832 267442 3a9054 56aa68 7cc284 a4d6a4 ccead0 f0faf0'),
 hair=hx('0c0c12 16161e 22222c 30303c 40404c 52525e 666670 7e7e88 9a9aa2 b8b8be dadade'),dark=G_['dark'],cream=G_['cream'],brass=G_['brass'],sky=G_['sky'],red=K_['red'],grey=G_['grey'])
WHO['D']=dict(sk=SKH,hj=G_['lav'],dr=Z_['navy'],sc=.99,sx=.84);WHO['P']=dict(sk=SKB,hj=hx('0a2a1c 124030 1c5844 2a725a 3e8c70 58a688 78bea0 9cd2b8 c0e4d0 e0f4e8 ffffff'),dr=hx('2a0a30 421448 5e2264 7a3480 96489a b062b0 c680c4 d8a0d6 e8c2e6 f4e0f2 ffffff'),sc=.96,sx=.80)
necks=lambda c:((c[:,0]/.076)**2+((c[:,2]+.015)/.088)**2<1)&(c[:,1]>.585)|((c[:,1]>.635)&(c[:,2]>.035))
RAW['q_tee']=shell(lambda c:(isarm(c)&(c[:,1]>.432))|(tors(c)&(c[:,1]>-.04)&(c[:,1]<.70)&~necks(c)),lambda v:.016+.016*np.clip((.42-v[:,1])/.3,0,1),16)
RAW['q_col']=shell(lambda c:(c[:,1]>.580)&(c[:,1]<.70)&~necks(c)&((c[:,0]/.094)**2+((c[:,2]+.015)/.106)**2<1),.021,2)
a1=lambda s,a,b:(lambda c:isarm(c)&(c[:,0]*s>0)&(c[:,1]>a)&(c[:,1]<b))
for s,n in((1,'L'),(-1,'R')):
    RAW['q_cw'+n]=shell(a1(s,.315,.425),.036,6);RAW['q_ct'+n]=shell(a1(s,.362,.384),.0395,1);RAW['q_cf'+n]=shell(a1(s,.325,.425),.022,4);RAW['q_cs'+n]=shell(a1(s,.366,.384),.0245,1)
def cuffw(P,s='R'):return [pose('q_cw'+s,P,Z_['must'],'cloth','cuff'),pose('q_ct'+s,P,Z_['wht'],'x','cstr')]
def cuff(P,s='R',pal='navy'):return [pose('q_cf'+s,P,Z_[pal],'cloth','cuff'),pose('q_cs'+s,P,Z_['wht'],'x','cstr')]
def guy(P,cf='R',sh='burg'):
    P=dict(dict(sc=1.,sx=.92,twL=0.,twR=0.),**P)
    R=[pose('h_skinc',P,SKM_,'skin','skin'),pose('h_hair',P,Z_['hair'],'hair','hair'),pose('h_brow',P,Z_['hair'],'x','brow'),pose('q_tee',P,Z_[sh],'cloth','tee'),pose('q_col',P,Z_['wht'],'x','col'),pose('h_trou',P,Z_['jean'],'cloth','trou'),pose('h_boot',P,Z_['dark'],'x','shoe')]
    return R+(cuff(P,cf) if cf else [])
RT=(-.06,-.415,.0)
LH=hands_(dict(sc=1.,sx=.92,twL=0.,twR=0.,root=RT,rroot=(0,6,0),waist=(-3,0,0),neck=(4,0,0)),L=((.115,.100,.27),(-.15,-.12,1.),(0,-1.,-.1)))
def sitp(k=0.,**q):
    """seated, right forearm out on a rest"""
    return dict(dict(root=RT,rroot=(0,6,0),waist=(-3+1.2*k,0,0),neck=(4,0,0),hipL=(-86,0,5),hipR=(-86,0,-5),knL=(86,0,0),knR=(86,0,0),shR=(-34,0,-20),elR=(-52,0,0),shL=LH['shL'],elL=LH['elL'],twL=LH['twL']),**q)
_w=poser(dict(dict(sc=1.,sx=.92,twL=0.,twR=0.),**sitp()))(np.array([[-.36,.17,-.02],[-.40,.08,-.02],[-.44,-.05,0.]],float),'h_skinc');ARM=_w.mean(0);AY=_w[:,1].min()-.045
def lamp(x,z,h=1.45,pal='must'):return [(cat(cyl((x,F0,z),(x,F0+h,z),.013),lathe([(.13,0),(.13,.018),(.02,.035),(.001,.035)],28,None,(x,F0,z))),None,Z_['brass'],'gloss','lpole'),(lathe([(.17,0),(.115,.27)],36,None,(x,F0+h-.05,z)),None,Z_[pal][4:].repeat(2,0)[:11],'x','lshade')]
ZW=-1.42;DX0,DX1,DH=.20,.98,1.16
def door(a):
    """leaf hinged at the right, swinging into the corridor"""
    w=DX1-DX0-.02;m=rbox(-w,0,F0+.01,DH-.01,-.022,.022,.006,2);g=rbox(-w*.66,-w*.34,.30,.86,-.026,.026,.004,2);k=cat(cyl((-w+.07,.06,-.06),(-w+.07,.06,.06),.014),rbox(-w+.06,-w+.17,.048,.072,.045,.062,.006,2));kp=rbox(-w+.03,-.03,F0+.03,F0+.26,.022,.026,.002,1);R=rot(0,-a,0);t=(DX1-.01,0,ZW-.03)
    return [(mv(m,R,t),None,Z_['jean'],'x','door'),(mv(g,R,t),None,Z_['sky'],'gloss','dglass'),(mv(cat(k),R,t),None,Z_['wht'],'gloss','dknob'),(mv(kp,R,t),None,Z_['grey'],'gloss','dkick')]
def clinic(a=0.,man=True):
    f=lambda *q:BX(*q);P=[(f(-2.4,2.4,F0-.05,F0,ZW-1.8,2.),None,Z_['flc'],'floor','floor')]
    P.append((cat(f(-2.4,DX0,F0+.95,2.6,ZW-.06,ZW),f(DX1,2.4,F0+.95,2.6,ZW-.06,ZW),f(DX0,DX1,DH,2.6,ZW-.06,ZW)),None,Z_['mint'],'wall','wall'));P.append((cat(f(-2.4,DX0,F0,F0+.95,ZW-.06,ZW),f(DX1,2.4,F0,F0+.95,ZW-.06,ZW)),None,Z_['teal'],'wall','dado'))
    P.append((cat(f(-2.4,DX0,F0+.93,F0+.97,ZW,ZW+.02),f(DX0-.06,DX0,F0,DH+.06,ZW-.04,ZW+.03),f(DX1,DX1+.06,F0,DH+.06,ZW-.04,ZW+.03),f(DX0-.06,DX1+.06,DH,DH+.06,ZW-.04,ZW+.03)),None,Z_['wht'],'x','trim'));P.append((f(-.5,2.4,F0,2.4,ZW-1.3,ZW-1.25),None,G_['sky'],'wall','corr'))
    if man:
        P.append((cat(rbox(-.46,.50,-.62,-.485,-.62,.20,.04,4)),None,Z_['navy'],'gloss','couch'));P.append((BX(-.20,.28,-.487,-.480,-.60,.205),None,Z_['wht'],'x','paper'));P.append((cat(*[cyl((x,F0,z),(x,-.6,z),.020) for x in(-.40,.44) for z in(-.55,.12)]),None,Z_['grey'],'gloss','cleg'))
        x,y,z=ARM[0]-.03,AY,ARM[2];P.append((cat(rbox(x-.17,x+.15,y-.03,y,z-.22,z+.18,.012,3),rbox(x-.17,x+.15,F0+.20,F0+.23,z-.2,z+.16,.01,2)),None,Z_['wht'],'gloss','trol'));P.append((cat(*[cyl((x+a_,F0+.05,z+b_),(x+a_,y,z+b_),.011) for a_ in(-.15,.13) for b_ in(-.2,.16)]),None,Z_['grey'],'gloss','tleg'))
    return P+door(a)
def home(man=True):
    P=[(BX(-2.6,2.6,F0-.05,F0,ZW,2.4),None,Z_['flh'],'floor','floor'),(BX(-2.6,2.6,F0,2.6,ZW-.06,ZW),None,Z_['plum'],'wall','wall'),(BX(-2.6,2.6,F0,F0+.11,ZW,ZW+.02),None,Z_['cream'],'x','trim')]
    x0,x1=ARM[0]-.02,.92;ya=AY;b=lambda x0,x1,y0,y1,z0,z1,r=.05:rbox(x0,x1,y0,y1,z0,z1,r,4);m=(x0+.10+x1)/2
    P.append((cat(b(x0,x1,F0+.10,-.60,-.66,.14),b(x0,x1+.10,F0+.12,.10,-.80,-.55,.07),b(x0-.13,x0+.10,F0+.10,ya,-.70,.20,.05),b(x1-.02,x1+.20,F0+.10,ya,-.70,.20,.05)),None,Z_['must'],'cloth','sofa'));P.append((cat(b(x0+.10,m,-.64,-.485,-.6,.18,.045),b(m,x1,-.64,-.485,-.6,.18,.045)),None,Z_['must'],'cloth','seat'));P.append((cat(b(x0+.11,m,-.46,.03,-.60,-.34,.08),b(m,x1,-.46,.03,-.60,-.34,.08)),None,Z_['must'],'cloth','bcu'))
    P.append((mv(b(-.17,.17,-.16,.16,-.06,.06,.055),rot(-14,-8,18),(.70,-.27,-.26)),None,Z_['teal'],'cloth','pil'));P+=lamp(1.02,-1.05,1.72)
    a,c,y0,y1=.12,.72,.50,1.16;P.append((cat(BX(a-.05,c+.05,y0-.05,y0,ZW,ZW+.05),BX(a-.05,c+.05,y1,y1+.05,ZW,ZW+.05),BX(a-.05,a,y0,y1,ZW,ZW+.05),BX(c,c+.05,y0,y1,ZW,ZW+.05),BX((a+c)/2-.012,(a+c)/2+.012,y0,y1,ZW,ZW+.04)),None,Z_['cream'],'x','win'));P.append((BX(a,c,y0,y1,ZW,ZW+.01),None,Z_['cream'],'x','tsky'))
    P.append((rbox(-1.02,-.62,.42,.76,ZW,ZW+.03,.01,2),None,Z_['brass'],'gloss','frm'));P.append((BX(-.99,-.65,.45,.73,ZW+.03,ZW+.035),None,Z_['cream'],'x','pict'));P.append((BX(-1.1,1.1,F0,F0+.012,.0,1.1),None,Z_['teal'],'cloth','rug'));return P
DAY_=dict(g=(1.15,1.05,.6),cols=((.62,.62,.62),(.40,.42,.44),(.5,.5,.42)),amb=(.56,.60,.62))
EVE=dict(g=(.8,.9,1.7),cols=((.40,.34,.44),(.34,.30,.42),(1.15,.74,.34)),amb=(.44,.40,.54));PEV=[((-2.2,2.4,1.4),2.7,.30),((-.6,1.7,1.9),2.1,.25),((.95,.70,-.75),1.25,.18)]
C1=camera(-6,7,226,(.13,.08,-.2))
def px(cam,P,q,n='h_skinc'):return tuple(float(a) for a in proj(cam,poser(dict(dict(sc=1.,sx=.92,twL=0.,twR=0.),**P))(np.array([q],float),n))[0,:2])
def keep(d,**k):return dict(im=d['im'],m=d['m'],**k)
def sv(n,o,pics,k=1.2):
    pickle.dump(o,open(MY+f'a/{n}{"_t" if T else ""}.pkl','wb'),4);pics=[np.where(q['m'][...,None],q['im'],np.uint8([60,150,90])) for q in pics];cv2.imwrite(MY+f't/{n}.png',cv2.resize(np.concatenate(pics,1)[...,::-1],None,fx=k,fy=k,interpolation=0));print(n,round(time.time()-t0,1),flush=True)
FT=dict(brow=.2)
def docwalk(q,x,z,ry=0,**k):return dict(PP.walkp(q,x=x,z=z,ry=ry),**k)
def b_clin():
    o=dict(f=[],i=[]);N=2 if T else 9
    for j in range(N):
        u=j/(N-1);e=ss_(u,0,1);P=sitp(neck=(3,-14*ss_(u,.2,.8),0));r,_=doctor(base('D',**docwalk(.1+u*.75,lp(.66,.56,e),lp(-2.0,-.72,e),-8)),ph=.1+u*.75)
        d=shoto(clinic(lp(0,96,ss_(u,0,.55)))+guy(P)+r,C1,(('skin',dict(FT,o=lp(.8,1.15,e),brow=.2+.8*e,gaze=.004*e)),('fskinD',dict(brow=.1))),**DAY_);o['f'].append(keep(d))
    P0=P;r,_=doctor(hands_(base('D',root=(.56,0,-.72),rroot=(0,-14,0),neck=(8,-6,0),waist=(2,0,0),shL=(2,0,-12),elL=(-18,0,0)),R=((-.05,.20,.24),(.8,.35,.3),(0,.2,-1.))))
    pad=[(mv(rbox(-.11,.11,-.15,.15,-.006,.006,.004,2),rot(-24,-14,0),(.56,.24,-.42)),None,Z_['burg'],'x','clip')]
    for j,(b,kk) in enumerate(((0,1.15),(1,1.15),(1,.05))):
        P=sitp(b,neck=(3+b,-14,0));d=shoto(clinic(96)+guy(P)+r+pad,C1,(('skin',dict(FT,o=kk,brow=1.,gaze=.004)),('fskinD',dict(brow=.1,smile=1,mouth=.25*(j==1)))),**DAY_);o['i'].append(keep(d))
    o['cuf']=px(C1,P0,(-.285,.37,.03));o['chest']=px(C1,P0,(.02,.46,.1));sv('clin',o,(o['f'][::4] if not T else o['f'])+o['i'][:1])
def b_home():
    o=dict(i=[])
    for b,kk in(((0,.9),) if T else((0,.9),(1,.9),(1,.05))):
        d=shoto(home()+guy(sitp(b,neck=(6,-4,0),waist=(-8+1.2*b,0,0))),C1,(('skin',dict(FT,o=kk,brow=.0,smile=1)),),pls=PEV,**EVE);o['i'].append(keep(d))
    o['cuf']=px(C1,sitp(neck=(6,-4,0),waist=(-8,0,0)),(-.285,.37,.03));sv('home',o,o['i'][:1])
def b_walkin():
    """the coat comes straight at us: loop of 10 steps, no room"""
    o=dict(f=[]);cam=camera(0,-3,268,(0,-.02,0))
    for j in range(2 if T else 10):
        q=j/10;r,_=doctor(base('D',**docwalk(q,0,0,0,neck=(3,0,0),twL=1.,twR=-1.)),ph=q);d=shoto(r,cam,(('fskinD',dict(brow=.1,smile=1)),),aon=4 if T else 9,**DAY_);o['f'].append(keep(d))
    d=shoto(clinic(96,False),camera(0,4,250,((DX0+DX1)/2,.10,0)),(),**DAY_);o['bg']=d['im'];sv('walkin',o,o['f'][:2]+[dict(im=o['bg'],m=d['m'])])
def b_bust():
    o={}
    for k,Q,f,L in(('w',dict(waist=(4,0,0),neck=(-2,-10,0)),[dict(o=1.2,brow=1.2,mouth=.25,gaze=.004),dict(o=1.2,brow=1.,mouth=.1,gaze=.004),dict(o=.05,brow=.8)],DAY_),('r',dict(waist=(-6,0,0),neck=(4,8,0)),[dict(o=.85,brow=0.,smile=1),dict(o=.05,brow=0.,smile=1)],EVE)):
        P=sitp(**Q);c=poser(dict(dict(sc=1.,sx=.92),**P))(np.array([[0,.70,0]],float),'h_skinc')[0];cam=camera(-6,3,560,(c[0],c[1]-.04,c[2]));bg=clinic(96) if k=='w' else home();o[k]=[keep(shoto(bg+guy(P),cam,(('skin',dict(FT,**x)),),pls=PLW_ if k=='w' else PEV,**L)) for x in(f[:1] if T else f)]
    sv('bust',o,[o['w'][0],o['r'][0]])
def b_home2():
    """same evening from the other side of the room: legs out, glass of tea"""
    o=dict(i=[]);cam=camera(38,12,232,(.10,-.12,-.1));tbl=[(cat(rbox(.32,.80,-.53,-.49,.42,.86,.015,3),*[cyl((a,F0,b),(a,-.52,b),.016) for a in(.37,.75) for b in(.47,.81)]),None,Z_['wood'],'wood3','ctab'),(lathe([(.030,0),(.040,.10),(.036,.10),(.028,.012),(.001,.012)],22,None,(.50,-.49,.60)),None,Z_['brass'],'gloss','tea'),(lathe([(.001,0),(.062,.004),(.066,.012),(.001,.010)],26,None,(.50,-.494,.60)),None,Z_['wht'],'gloss','sauc')]
    for b in((0,) if T else (0,1)):
        P=sitp(b,neck=(2,22,0),waist=(-12+1.2*b,0,0));d=shoto(home()+guy(P)+tbl,cam,(('skin',dict(FT,o=.9,brow=0.,smile=1)),),pls=PEV,**EVE);o['i'].append(keep(d))
    o['cuf']=px(cam,P,(-.285,.37,.03));o['tea']=tuple(float(a) for a in proj(cam,np.array([(.50,-.38,.60)]))[0,:2]);sv('home2',o,o['i'][:1])
WS=dict(root=RT,rroot=(0,-8,0),waist=(2,0,0),neck=(4,0,0),hipL=(-86,0,3),hipR=(-86,0,-3),knL=(86,0,0),knR=(86,0,0))
def wom(P,cf='R',stand=False,ph=0.,am=0.):
    if stand:r,P=PP.W('P',P,ph,am)
    else:r,P=PS.woman('P',P,sit=True,extra=False)
    return r+(cuffw(P,cf) if cf else []),P
def b_wcl():
    o=dict(i=[]);cam=camera(-12,7,262,(-.03,.02,-.1));w=WHO['P'];P=dict(WS,sc=w['sc'],sx=w['sx'],twL=0.,twR=0.);P=hands_(P,L=((.10,.10,.27),(-.3,-.1,1.),(0,-1.,-.1)),R=((-.33,.16,.24),(-.15,-.1,1.),(0,-1,0)))
    x,y,z=np.array(RT)+[-.36,.10,.20];tr=[(rbox(x-.15,x+.15,y-.03,y,z-.25,z+.16,.012,3),None,Z_['wht'],'gloss','trol'),(cat(*[cyl((x+a_,F0+.05,z+b_),(x+a_,y,z+b_),.011) for a_ in(-.13,.13) for b_ in(-.2,.12)]),None,Z_['grey'],'gloss','tleg')]
    bg=[q for q in clinic(0) if q[4] not in('trol','tleg')]
    for n,b in((0,1.),)if T else ((0,1.),(1,1.),(0,.05)):
        r,P1=wom(dict(P,waist=(2+n,0,0)));d=shoto(bg+tr+r,cam,(('fskin',dict(o=b,brow=0.,smile=1)),),**DAY_);o['i'].append(keep(d))
    o['cuf']=tuple(float(a) for a in proj(cam,poser(P1)(np.array([(-.285,.37,.04)]),'h_skinc'))[0,:2]);sv('wcl',o,o['i'][:1])
def b_desk():
    """her desk by the window, late; traffic outside is painted in the film"""
    o=dict(i=[]);cam=camera(-14,9,262,(.02,.10,-.1));w=WHO['P'];P=dict(WS,rroot=(0,0,0),waist=(10,0,0),neck=(12,-6,0),sc=w['sc'],sx=w['sx'],twL=0.,twR=0.);P=hands_(P,L=((.13,.30,.36),(-.4,-.2,1.),(0,-1.,0)),R=((-.13,.30,.36),(.4,-.2,1.),(0,-1.,0)));Y=RT[1]+.265
    bg=[(BX(-2.4,2.4,F0-.05,F0,ZW,2.),None,Z_['flh'],'floor','floor'),(BX(-2.4,2.4,F0,2.6,ZW-.06,ZW),None,Z_['navy'],'wall','wall'),(BX(-.95,.95,.02,1.25,ZW,ZW+.01),None,Z_['sky'],'x','pane'),(cat(*[BX(a-.02,a+.02,.0,1.27,ZW,ZW+.05) for a in(-.95,-.32,.32,.95)],BX(-.97,.97,-.03,.02,ZW,ZW+.09),BX(-.97,.97,1.25,1.29,ZW,ZW+.05)),None,Z_['grey'],'x','win')]
    dk=[(cat(rbox(-.85,.85,Y-.045,Y,.22,.80,.012,3),rbox(-.80,.80,F0+.1,Y-.05,.70,.73,.01,2)),None,Z_['wood'],'wood3','desk'),(cat(rbox(-.17,.17,Y,Y+.014,.30,.54,.006,2),mv(rbox(-.17,.17,0,.22,-.006,.006,.006,2),rot(14,0,0),(0,Y+.012,.54))),None,Z_['grey'],'gloss','lap'),(lathe([(.034,0),(.038,.09),(.034,.09),(.030,.01),(.001,.01)],22,None,(.33,Y,.45)),None,Z_['red'],'gloss','mug'),(cat(*[rbox(-.50+.01*i,-.27+.01*(i%2),Y+.022*i,Y+.022*i+.02,.34,.62,.003,2) for i in range(5)]),None,Z_['cream'],'x','pap')]+lamp(.62,.40,.50) 
    dk[-2]=(cyl((.62,Y,.40),(.62,Y+.30,.40),.010),None,Z_['brass'],'gloss','lpole');dk[-1]=(lathe([(.11,.26),(.06,.40)],32,None,(.62,Y,.40)),None,Z_['must'][4:].repeat(2,0)[:11],'x','lshade');pl=[((-2.2,2.4,1.4),2.7,.30),((-.6,1.7,1.9),2.1,.25),((.60,.35,.42),1.15,.15)]
    for n,b in((0,.8),) if T else ((0,.8),(1,.8),(0,.05)):
        r,P1=wom(dict(P,waist=(10+1.5*n,0,0)));d=shoto(bg+dk+r,cam,(('fskin',dict(o=b,brow=.7,mouth=.1)),),pls=pl,**EVE);o['i'].append(keep(d));o['pane']=d['name']=='pane'
    o['cuf']=tuple(float(a) for a in proj(cam,poser(P1)(np.array([(-.285,.37,.04)]),'h_skinc'))[0,:2]);sv('desk',o,o['i'][:1])
def b_kit():
    """kitchen: she stirs a pot, cuff on"""
    o=dict(i=[]);cam=camera(52,10,250,(.05,.16,.14));Y=.0;w=WHO['P'];yel=hx('3a2204 5e3a08 885a10 b07c1c d09c30 e6b84c f4cf70 fce098 fef0c4 fffae6 ffffff')
    bg=[(BX(-2.4,2.4,F0-.05,F0,-2.2,2.),None,Z_['flc'],'floor','floor'),(BX(.94,1.0,F0,2.6,-2.2,2.4),None,yel,'wall','wall'),(cat(rbox(-1.2,.94,Y-.04,Y,.24,.86,.012,3)),None,Z_['wood'],'wood3','top'),(BX(-1.2,.94,F0+.08,Y-.04,.27,.82),None,Z_['grn'],'x','cab'),(BX(-.10,.42,Y,Y+.012,.30,.80),None,Z_['dark'],'gloss','hob'),(cat(rbox(.78,.94,.66,1.14,-1.3,-.42,.012,2),rbox(.78,.94,.66,1.14,-.39,.50,.012,2)),None,Z_['grn'],'x','cab2'),(lathe([(.001,0),(.125,0),(.130,.03),(.130,.15),(.120,.15),(.118,.02),(.001,.02)],40,None,(.12,Y+.014,.52)),None,Z_['red'],'gloss','pot'),(lathe([(.001,.11),(.119,.11)],40,None,(.12,Y+.014,.52)),None,Z_['must'],'gloss','soup'),(cat(*[lathe([(.040,0),(.046,.11),(.030,.13),(.001,.13)],20,None,(.52+.13*i,Y,.72)) for i in range(3)]),None,Z_['cream'],'gloss','jars')]
    B0=base('P',root=(.06,0,-.02),rroot=(0,0,0),waist=(8,0,0),neck=(14,-4,0),shL=(-6,0,-12),elL=(-40,0,0))
    for n in range(1 if T else 6):
        a=n/6*2*math.pi;c=np.array([.12+.05*math.cos(a),0,.50+.05*math.sin(a)]);h=np.array([.10+.02*math.cos(a),.36,.36+.02*math.sin(a)]);P=hands_(B0,L=((.16,.20,.36),(-.3,-.5,.8),(-.8,-.3,-.2)));P=hands_(P,R=(tuple(h-np.array([.06,0,-.02])),(.3,-.8,.45)));r,P1=wom(P,stand=True);sp=[(cat(cyl(tuple(h+[-.03,.05,0]),tuple(c+[0,.10,0]),.008)),None,Z_['brass'],'gloss','spoon')]
        d=shoto(bg+r+sp,cam,(('fskinP',dict(o=.8,brow=.9,mouth=.05)),),**dict(DAY_,amb=(.60,.52,.50)));o['i'].append(keep(d))
    o['cuf']=tuple(float(a) for a in proj(cam,poser(P1)(np.array([(-.285,.37,.04)]),'h_skinc'))[0,:2]);o['pot']=tuple(float(a) for a in proj(cam,np.array([(.12,.17,.52)]))[0,:2]);sv('kit',o,o['i'][:1])
def recd(P):
    """small recorder on his belt, tube up to the cuff"""
    P=dict(dict(sc=1.,sx=.92,twL=0.,twR=0.),**P);f=poser(P);q=f(np.array([(-.13,.045,.150),(-.17,.30,.185),(-.235,.40,.10)],float),'b_tee');R0=rot(*P['rroot']);b=rbox(-.045,.045,-.055,.055,-.02,.02,.012,3)
    return [(trimesh.Trimesh(np.asarray(b.vertices)@R0.T+q[0],b.faces,process=False),None,Z_['grey'],'gloss','rec'),(mv(rbox(-.030,.030,-.005,.035,.018,.022,.002,2),R0,q[0]),None,Z_['sky'],'gloss','rlcd'),(tube(bz([q[0]+[0,.05,0],q[1]+[0,-.03,.02],q[1]+[-.03,.10,.02],q[2]],30),.008,8),None,Z_['dark'],'gloss','tub')]
def b_walk():
    o=dict(f=[]);cam=camera(0,4,178,(0,0,0));N=2 if T else 12
    for j in range(N):
        a=2*math.pi*j/12;P=dict(rroot=(0,48,0),root=(0,0,0),waist=(3,4*math.sin(a),0),neck=(2,0,0),shL=(22*math.sin(a),0,-9),shR=(-22*math.sin(a),0,9),elL=(-24-10*math.sin(a),0,0),elR=(-24+10*math.sin(a),0,0))
        for s,p in(('L',a+math.pi),('R',a)):h=-25*math.sin(p);k=8+48*max(0,math.cos(p))**1.4;P['hip'+s]=(h,0,0);P['kn'+s]=(k,0,0);P['an'+s]=(-(h+k)*.75,0,0)
        P1=dict(dict(sc=1.,sx=.92,twL=0.,twR=0.),**P);lo=min(poser(P1)(np.asarray(RAW['h_boot'].vertices,float),'h_boot')[:,1].min(),9);P['root']=(0,F0-lo,0)
        d=shoto(guy(P,'R','grn')+recd(P),cam,(('skin',dict(FT,o=.95,brow=.1,smile=1)),),aon=4 if T else 9,**DAY_);o['f'].append(keep(d))
    sv('walk',o,o['f'][:4])
def b_sleep():
    WD_.BA=14;WD_.V_.update(apri=Z_['plum'],dado=Z_['plum'],cur=Z_['must'],floor=Z_['flh']);E_.update(qh=Z_['teal']);P=dict(dict(sc=1.,sx=.92,twL=0.,twR=0.),**dict(PRP,root=(0,.035,-.10),waist=(12,0,0),neck=(10,-34,4),shR=(6,0,22),elR=(-22,0,0),shL=(4,0,-14),elL=(-20,0,0)))
    r=[q if q[4]!='trou' else q[:4]+('htrou',) for q in guy(P,'R','grn') if q[4]!='shoe'];w=[q for q in WD_.ward() if q[4] in('floor','wall','dado')];bd=[q for q in WD_.hbed() if q[4] not in('pole','ivb','wheel')];X=XW;w.append((rbox(X-.035,X,.86,1.26,-.95,-.45,.012,3),None,K_['brass'],'gloss','frm'));w.append((BX(X-.040,X-.034,.90,1.22,-.91,-.49),None,K_['pap'],'x','pict'))
    bl=blanket([q for q in r],'qh',-.10,1.,cap=.25);o=dict(i=[]);cam=camera(72,20,244,(.25,.08,-.66))
    for b in((0,) if T else (0,1)):
        v=np.asarray(bl[0][0].vertices).copy();v[:,1]+=.010*b*np.exp(-((v[:,2]+.1)/.3)**2);B2=[(trimesh.Trimesh(v,bl[0][0].faces,process=False),)+bl[0][1:],bl[1]];d=shoto(w+bd+r+B2,cam,(('skin',dict(FT,o=.05,brow=0.,smile=1)),),g=(.7,.8,.5),cols=((.24,.30,.52),(.22,.28,.50),(.3,.3,.5)),amb=(.36,.40,.70));o['i'].append(keep(d))
    o['cuf']=px(cam,P,(-.285,.37,.03));sv('sleep',o,o['i'][:1])
def b_props():
    o={};cam=camera(-16,34,640,(0,.04,0));L=dict(g=(1.15,1.05,.6),cols=((.62,.62,.62),(.40,.42,.44),(.5,.5,.42)),amb=(.52,.54,.58))
    top=[(BX(-2,2,-.06,0,-2,2),None,Z_['wood'],'wood3','top')]
    def rcuff(c,R=np.eye(3)):
        s=np.linspace(0,2*np.pi*1.25,90);sp=lambda s,o:(.058+.004*s+o);V=[];n=len(s);ys=np.linspace(-.07,.07,8)
        def f(u,v):a=u*2*np.pi*1.25;r=.062+.0035*a+.005*math.sin(v*math.pi);return (r*math.cos(a),lp(-.07,.07,v),r*math.sin(a))
        m=grid(f,120,16);m2=trimesh.Trimesh(np.asarray(m.vertices)*np.array([.88,1,.88]),np.asarray(m.faces)[:,::-1],process=False);w=grid(lambda u,v:tuple(np.array(f(u*.8+.1,lp(.42,.58,v)))*np.array([1.03,1,1.03])),100,4);g=lambda q:mv(q,R,c);return [(g(cat(m,m2)),None,Z_['navy'],'cloth','rc'),(g(w),None,Z_['wht'],'x','rs')]
    ab=top+rcuff((-.10,.075,-.02))+[(rbox(.06,.17,0,.034,-.02,.13,.012,3),None,Z_['grey'],'gloss','rec'),(rbox(.078,.152,.033,.037,.05,.11,.002,2),None,Z_['sky'],'gloss','rlcd'),(rbox(.095,.135,.033,.040,.005,.03,.004,2),None,Z_['grn'],'gloss','rbt'),(tube(bz([(-.05,.05,.04),(-.02,.01,.20),(.10,.01,.25),(.115,.016,.125)],40),.007,8),None,Z_['dark'],'gloss','tub'),(tube(bz([(.165,.016,.02),(.27,.01,.0),(.22,.01,-.20),(.02,.008,-.22),(-.14,.008,-.18)],50),.009,8),None,Z_['red'],'cloth','strap')]
    d=shoto(ab,cam,(),**L);o['kit']=keep(d)
    hm=top+rcuff((-.13,.075,-.05))+[(mv(rbox(-.095,.095,0,.07,-.075,.075,.018,4),rot(14,0,0),(.09,.012,.05)),None,Z_['wht'],'gloss','mon'),(mv(rbox(-.070,.035,.068,.072,-.060,.050,.003,2),rot(14,0,0),(.09,.012,.05)),None,Z_['dark'],'x','mlcd'),(mv(lathe([(.001,.076),(.020,.074),(.022,.068)],24,None,(.062,0,.01)),rot(14,0,0),(.09,.012,.05)),None,Z_['grn'],'gloss','mbt'),(tube(bz([(-.08,.04,.0),(-.06,.01,.16),(-.02,.01,.14),(.0,.03,.08)],40),.007,8),None,Z_['dark'],'gloss','tub')]
    d=shoto(hm,cam,(),**L);o['mon']=keep(d,lcd=[tuple(map(float,q)) for q in proj(cam,mv(trimesh.Trimesh([(-.065,.073,-.055),(.030,.073,-.055),(.030,.073,.045),(-.065,.073,.045)],[[0,1,2]],process=False),rot(14,0,0),(.09,.012,.05)).vertices)[:,:2]])
    def blis():
        P=[(rbox(-.075,.075,0,.004,-.045,.045,.002,2),None,Z_['grey'],'gloss','foil')];b=[]
        for i in range(5):
            for j in range(2):b.append(lathe([(.012,0),(.0115,.006),(.007,.010),(.001,.0105)],20,None,(-.058+.029*i,.003,-.021+.042*j)))
        return P+[(cat(*b),None,Z_['wht'],'gloss','pil')]
    R=rot(0,24,0);tb=top+[(mv(q[0],R,(-.05,0,.10),1.25),)+tuple(q[1:]) for q in blis()]+[(rbox(-.05,.17,0,.075,-.13,-.03,.004,3),None,Z_['wht'],'x','bx'),(rbox(-.052,.172,.012,.030,-.132,-.028,.003,3),None,Z_['teal'],'x','bxb'),(lathe([(.034,0),(.042,.13),(.038,.13),(.031,.012),(.001,.012)],28,None,(-.17,0,-.04)),None,Z_['sky'],'gloss','glass')]
    d=shoto(tb,cam,(),**L);o['tab']=keep(d);sv('props',o,[o[k] for k in('kit','mon','tab')])
def b_bin():
    """a strip of tablets on its way into the bin, and back out"""
    o=dict(f=[]);cam=camera(-18,30,520,(0,.02,0));GB=[(BX(-2,2,-.52,-.5,-2,2),None,Z_['flh'],'floor','floor'),(lathe([(.001,-.5),(.15,-.5),(.185,-.06),(.195,-.05),(.195,-.03),(.178,-.03),(.170,-.06),(.138,-.48),(.001,-.48)],44,None,(-.02,0,0)),None,Z_['grey'],'gloss','bin')]
    for j in range(2 if T else 6):
        k=j/(1 if T else 5);R=rot(lp(-10,62,k),lp(20,-10,k),lp(10,-30,k));t=(lp(.16,.0,k),lp(.26,.03,k),lp(.02,.02,k));P=[(rbox(-.075,.075,0,.004,-.045,.045,.002,2),None,Z_['grey'],'gloss','foil'),(cat(*[lathe([(.012,0),(.0115,.006),(.007,.010),(.001,.0105)],20,None,(-.058+.029*a,.003,-.021+.042*b)) for a in range(5) for b in range(2)]),None,Z_['wht'],'gloss','pil')]
        d=shoto(GB+[(mv(q[0],R,t,1.5),)+tuple(q[1:]) for q in P],cam,(),**DAY_);o['f'].append(keep(d))
    sv('bin',o,o['f'][::5] if not T else o['f'])
def b_ves():
    """a small artery outside the tissue: muscle cells wrapped round it like fingers, cut end towards us. f = open .. tight"""
    o=dict(f=[]);RD=hx('2a0408 4e0812 78101e a01c2a c42e38 dc4a4a ec6e62 f69680 fcbea2 ffe0cc ffffff');MU=hx('2c0614 500e26 781c3a a02e4e c24866 da687c ea8c94 f4aeac fbd0c6 ffece2 ffffff');EN=hx('3a0a10 641420 8c2430 b03c40 cc5a54 e07c6c f0a08a f8c2a8 fde0ca fff4e8 ffffff');cam=camera(-38,16,262,(0,-.02,.18))
    for j in range(2 if T else 9):
        k=j/8 if not T else j;ro=lp(.250,.185,k);ri=lp(.185,.080,k);L0,L1=-1.9,.62;f=[]
        def tb(u,v,rr=ro-.02):a=2*math.pi*u;z=lp(L0,L1,v);return (rr*math.cos(a),rr*math.sin(a),z)
        A=[(grid(lambda u,v:tb(u,v),80,60),None,MU,'cloth','wall')];sp=.112;fib=[]
        for i,z in enumerate(np.arange(L0,L1-.03,sp)):
            for h in(0,1):
                a0=i*2.4+h*math.pi;th=np.linspace(0,math.pi*1.06,34);r_=ro+.004;C=np.stack([r_*np.cos(th+a0),r_*np.sin(th+a0),z+.030*np.sin(th*1.0+i)],1);w=(.018+lp(.034,.046,k)*np.sin(np.clip(th/(math.pi*1.06),0,1)*math.pi)**.6);fib.append(tube(C,w,10))
        A.append((cat(*fib),None,RD,'gloss','fib'))
        def cap(u,v):a=2*math.pi*u;r=lp(ri,ro+.012,v);w=1+.05*(1-v)*math.sin(a*lp(9,14,0))*(.4+1.6*k);return (r*w*math.cos(a),r*w*math.sin(a),L1+.02*math.sin(v*math.pi))
        A.append((grid(cap,140,12),None,EN,'gloss','cap'))
        A.append((trimesh.Trimesh(*(lambda m:(np.asarray(m.vertices),np.asarray(m.faces)[:,::-1]))(grid(lambda u,v:(ri*(1+.05*math.sin(2*math.pi*u*9)*(.4+1.6*k))*math.cos(2*math.pi*u),ri*(1+.05*math.sin(2*math.pi*u*9)*(.4+1.6*k))*math.sin(2*math.pi*u),lp(L0,L1,v)),140,20)),process=False),None,RD,'gloss','lum'))
        d=shoto(A,cam,(),aon=4 if T else 12,g=(1.1,1.,.5),cols=((.66,.60,.56),(.40,.36,.40),(.5,.4,.4)),amb=(.50,.46,.52));o['f'].append(keep(d,lum=d['name']=='lum'))
    o['mouth']=tuple(float(a) for a in proj(cam,np.array([(0,0,L1)]))[0,:2]);sv('ves',o,o['f'][::8] if not T else o['f'])
if __name__=='__main__':
    for n in ARG:
        if n!='test':globals()['b_'+n]()
