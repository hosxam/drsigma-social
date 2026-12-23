"""rose bedroom, daylight from a window behind; the man (brown hair, blue pyjamas) ill, then sitting up with a lunch tray on his lap"""
import sys;sys.path.insert(0,'/home/claude/px/vid/yellowlunch')
import bedr;from bedr import *
from ward import hold2
import fprops as FP,time
from bk_people2 import SKY_,HAY,STR
t0=time.time();HERE='/home/claude/px/vid/yellowlunch/'
ROSE=hx('2a0a18 48142a 6c2440 903a56 b0546a c8707e dc8e94 eaaaa8 f4c6be fbe0d6 fff4ee');WAL=hx('10060a 22100e 381c14 52301e 6e442a 8a5c3a a4764e bc9268 d2b08a e6cfb0 f8ecd8')
GRQ=hx('041c18 08302a 0e4a40 16665a 227f70 36988a 54b0a0 7ac6b6 a2dacc cceee4 f0fcf8');LIN=hx('38344c 565270 766f8e 968fa8 b4aebf cec9d4 e0dde4 eeecf0 f8f7f8 ffffff ffffff');MUS=hx('3a2006 5c360a 845012 aa6e1e cc8e2c e4ae42 f4ca68 fbdf94 feefc2 fffae6 ffffff')
TRW=hx('2c1408 4c260e 703c18 945426 b46e36 cc8a4e dea66c ecc08e f6d8b2 fdecd4 fffaf0')
PL_['plum']=ROSE;AUB=hx('0c0618 180c2a 261540 362056 482e6c 5e4084 76569c 9274b4 b098ca d0c0e0 ece4f4');PL_['sea']=AUB;PL_['coral']=GRQ;PL_['linen']=LIN;PL_['honey']=MUS;P2['hair']=HAY
import room as RM;RM.P2['hair']=HAY
nx,nz=.80,-.90
def base():
    P=[]
    for q in room3():
        if q[4] in('clk','cface'):continue
        if q[4]=='cur':q=(q[0],q[1],MUS)+tuple(q[3:])
        if q[4]=='rug':q=(q[0],q[1],GRQ)+tuple(q[3:])
        P.append(q)
    P.append((RM.lathe([(.001,0),(.05,0),(.07,.03),(.075,.10),(.05,.16),(.030,.19),(.034,.22),(.028,.22),(.001,.18)],32,None,(nx-.02,-.10,nz)),None,GRQ,'gloss','vase'))
    r=np.random.default_rng(3);st=[];fl=[]
    for i in range(7):
        a=i*.9;p=np.array([nx-.02+.10*math.cos(a)*(1+.3*(i%2)),.36+.05*(i%3),nz+.10*math.sin(a)]);st.append(cyl((nx-.02,.10,nz),p,.006,6));fl+=[ball(p+[.028*math.cos(k*1.257),.010,.028*math.sin(k*1.257)],(.026,.016,.026)) for k in range(5)]
    P.append((cat(*st),None,P2['leaf'],'x','stem'));P.append((cat(*fl),None,LIN,'x','flow'))
    P.append((cat(BX(-1.12,-.78,1.0,1.40,WZ_,WZ_+.03)),None,WAL,'wood3','frm'));P.append((BX(-1.08,-.82,1.04,1.36,WZ_+.03,WZ_+.034),None,GRQ,'wall','pic'))
    return P+bedp()
def him(P):
    p=[pose('h_skinc',P,SKY_,'skin','skin'),pose('h_hair',P,HAY,'hair','hair'),pose('h_brow',P,HAY,'x','brow'),pose('b_tee',P,STR,'cloth','tee'),pose('m_slv',P,STR,'cloth','tee2')];return p
TY=MT+.335;TZ=.255    # tray top, centre
def tray(food=1.,dz=0.,dx=0.):
    z=TZ+dz;y=TY;x=dx;P=[(cat(rbox(x-.335,x+.335,y-.018,y,z-.20,z+.20,.008,2),*[rbox(x+a-.012,x+a+.012,y-.016,y+.035,z-.20,z+.20,.008,2) for a in(-.33,.33)],*[rbox(x-.335,x+.335,y-.016,y+.035,z+b-.010,z+b+.010,.008,2) for b in(-.195,.195)],*[cyl((x+a,y-.02,z+b),(x+a*1.03,MT+.02,z+b),.013) for a in(-.30,.30) for b in(-.17,.17)]),None,TRW,'wood3','tray')]
    # lentil soup, rice with chicken, flat bread, a glass of water
    if food:P+=[(FP.mv(m,(x-.085,y,z-.01),(0,20,0),.86),None,FP.FQ[c],st,'f_'+n) for m,c,st,n in FOOD()]
    P+=[(FP.mv(m,(x+.215,y+.004,z+.045),(0,0,0),.80),None,FP.FQ['bread'],st,'f_'+n) for m,c,st,n in BR]
    P.append((FP.lathe([(.001,.004),(.030,.004),(.036,.11),(.032,.11),(.028,.012),(.001,.012)],28),None,LIN,'gloss','f_cup'));P[-1]=(FP.mv(P[-1][0],(x+.22,y,z-.115)),None,FP.FQ['sil'],'gloss','f_cup')
    return P
def FOOD():
    P=[(FP.lathe([(0,.012),(.13,.014),(.20,.050),(.215,.052),(.15,.0),(0,0)],80),'china','gloss','rp'),(FP.lathe([(0,.115),(.06,.108),(.12,.084),(.165,.052),(.18,.040)],80),'rice','rice','rice')]
    ds=[FP.drum((.070*np.sin(a),.112,.070*np.cos(a)),(14,np.degrees(a)+20,0),0) for a in(.3,2.2,4.2)];P+=[(cat(*[d[1] for d in ds]),'roast','roast','chick'),(cat(*[d[0] for d in ds]),'bone','gloss','bn')]
    P.append((FP.leafs(0,.05,0,.155,.155,12,5,.055),'chive','gloss','leaf'));P.append((cat(*[FP.lemon(.150*np.sin(a),.062,.150*np.cos(a),np.degrees(a),.030) for a in(1.2,3.3,5.4)]),'lem','gloss','lem'));return P
import bk_food as BF
BR=[(m,c,st,n) for m,c,st,n in [(cat(*[FP.mv(ball((0,0,0),(.095,.016,.080)),(.02*np.sin(i*2.2),.012+.017*i,.018*np.cos(i*1.9)),(0,i*50,0)) for i in range(4)]),'bread','rice','flat')]]
SK_=dict(root=(0,.0,-.10),rroot=(-78,0,0),hipL=(-10,0,-3),hipR=(-10,0,3),waist=(46,0,0),neck=(14,0,12),shL=(-10,0,-14),shR=(-20,0,14),elL=(-22,0,0),elR=(-40,0,0))
UP=dict(root=(0,.0,-.10),rroot=(-74,0,0),hipL=(-14,0,-3),hipR=(-14,0,3),waist=(66,0,0),neck=(10,0,0),shL=(-30,0,-14),shR=(-30,0,14),elL=(-60,0,0),elR=(-60,0,0))
def solve():
    f=A_+'poses.pkl'
    if os.path.exists(f):return pickle.load(open(f,'rb'))
    bl=lambda P,v:poser(P)(np.array([v],float),'b_tee')[0];o={}
    K=dict(sc=1.,sx=1.);sk=dict(SK_,**K);p=bl(sk,(-.075,.33,.135));sk=hold2(sk,p,'R',(.7,.4,-.2),(.1,-.8,-.7),seed=1);p=bl(sk,(-.02,.24,.135));o['sick']=hold2(sk,np.array([.33,MT+.13,.05]),'L',(-.2,-.2,.9),(-.1,-1,.1),seed=2)
    u=dict(UP,**K);u=hold2(u,np.array([.335,TY+.055,TZ-.02]),'L',(-.2,-.5,.8),(-.9,-.4,0),seed=3);o['rest']=hold2(u,np.array([-.335,TY+.055,TZ-.02]),'R',(.2,-.5,.8),(.9,-.4,0),seed=3)
    o['reach']=hold2(o['rest'],np.array([-.10,TY+.165,TZ-.03]),'R',(.3,-.5,.8),(.2,-1,.1),seed=4)
    m=poser(dict(u,neck=(18,0,0)))(np.array([[-.012,.728,.125]],float),'f_skin')[0];o['mouth']=hold2(dict(o['rest'],neck=(18,0,0)),m+np.array([-.03,-.045,.045]),'R',(.35,.75,-.5),(.1,.3,-1),seed=5)
    o['wide']=dict(o['rest'])
    pickle.dump(o,open(f,'wb'));print('solved',time.time()-t0,flush=True);return o
CW=camera(-10,17,262,(.02,.31,-.30));CT=camera(-6,24,430,(.0,.40,-.05))
SUNB=np.array([.35,-.80,.75])
PLB=[((-1.2,1.9,1.6),2.2,.30),((.0,1.25,-1.05),1.5,.30)]
def shot(ps,cam,o=1.,mouth=0.,brow=0.,gaze=0.,gy=0.,aon=12):
    d=render(ps,cam,aon=aon,aol=.3,edge=.02,pls=PLB);paint(d,o=o,mouth=mouth,brow=brow,gaze=gaze,gy=gy,bd=False);e=d['e'];p=np.array(d['names']+[''])[d['pid']]
    # pyjama stripes from rest coordinates, short stubble
    A=d['A'];tee=np.isin(p,['tee','tee2']);x,y=A[...,0],A[...,1];s=(p=='tee')&(np.abs((np.abs(x)*26)%1-.5)<.13)|(p=='tee2')&(np.abs((A[...,2]*26)%1-.5)<.13);v=d['v'];LN=LIN;s&=~e
    d['ovm']|=s;d['ovc'][s]=LN[np.clip(np.floor((v*1.0+.05)*11),0,10).astype(int)][s]
    r=np.random.default_rng(4).random(x.shape);jaw=(p=='skin')&(A[...,2]>.0)&(y<.742)&(y>.688)&~((np.abs(x)<.024)&(np.abs(y-.7355)<.010))&(r<.42);jaw|=(p=='skin')&(np.abs(x)<.026)&(np.abs(y-.7505)<.004)&(A[...,2]>.05)&(r<.5);d['ovm']|=jaw;d['ovc'][jaw]=HAY[np.clip((3+5*v),0,9).astype(int)][jaw]
    k=(p=='hair');g=gaussian_filter(np.random.default_rng(6).standard_normal(x.shape),(1.4,.55));g/=g.std();d['ovm']|=k;d['ovc'][k]=HAY[np.clip(np.floor(.4+5.6*v+.95*g),0,10).astype(int)][k]
    o_={}
    for k,(L0,L1,amb) in dict(day=((.62,.56,.50),(.70,.62,.42),(.46,.45,.50)),ill=((.34,.42,.60),(.16,.24,.42),(.30,.34,.48))).items():
        a=pal_(d,.16+.64*d['v']+.20*np.minimum(d['PL'][0]*1.4,1))*(np.array(amb)+q8(np.minimum(d['PL'][0]*1.3,1.25))*np.array(L0)+q8(np.minimum(d['PL'][1]*1.5,1.25))*np.array(L1));a[e]=a[e]*.1+np.array([12,5,14]);o_[k]=np.clip(a,0,255).astype(np.uint8)
    o_['sky']=(p=='tsky')|~d['m'];o_['skin']=(p=='skin')&~e&~d['ovm'];fr=(p=='skin')&d['ovm'];o_['scl']=fr&(d['ovc'].min(-1)>200)&(np.abs(y-.8095)<.02);o_['food']=np.array([str(q).startswith('f_') for q in d['names']]+[False])[d['pid']];o_['tray']=(p=='tray')|o_['food'];o_['him']=np.isin(p,['skin','hair','brow','tee','tee2']);o_['z']=d['z'].astype(np.float32)
    return o_
if __name__=='__main__':
    w=sys.argv[1:];S=solve();B=base();o=[]
    if 'test' in w:
        o=[shot(B+him(S['sick'])+quilt1(S['sick'],-.02),CW,.55,.1,-1.,aon=4),shot(B+him(S['rest'])+quilt1(UP,-.02)+tray(),CW,1.,.1,.4,aon=4),shot(B+him(S['reach'])+quilt1(UP,-.02)+tray(),CW,1.,.1,.4,aon=4),shot(B+him(S['mouth'])+quilt1(UP,-.02)+tray(),CW,1.,.5,.4,aon=4),shot(B+him(S['reach'])+quilt1(UP,-.02)+tray(),CT,1.,.1,.4,gy=-.003,aon=4)]
        cv2.imwrite(HERE+'t/bed.png',cv2.resize(np.concatenate([q['ill' if i==0 else 'day'] for i,q in enumerate(o)],1)[...,::-1],None,fx=1.4,fy=1.4,interpolation=0))
    if 'full' in w:
        R=S['rest'];M=S['mouth'];C=S['reach'];Q1=quilt1(UP,-.02);SQ=S['sick']
        T=lambda P,**k:B+him(P)+Q1+tray(**k);out={}
        out['sick']=[shot(B+him(dict(SQ,waist=(46-2*b,0,0)))+quilt1(SQ,-.02,br=b),CW,op,mo,-1.) for b,op,mo in((0,.55,.12),(1,.55,.25),(0,.05,.12))];print(time.time()-t0,flush=True)
        seq_=[(R,1.,.10,0),(R,.05,.10,0),(mix(R,C,.55),1.,.14,-.002),(C,1.,.16,-.004),(mix(C,M,.5),1.,.30,-.003),(M,1.,.62,0),(M,.9,.12,0)]
        out['up']=[shot(T(P),CW,op,mo,.5,gy=gy) for P,op,mo,gy in seq_];print(time.time()-t0,flush=True)
        out['cl']=[shot(T(P),CT,op,mo,.5,gy=gy) for P,op,mo,gy in seq_];print(time.time()-t0,flush=True)
        pickle.dump(out,open(A_+'bed.pkl','wb'));cv2.imwrite(HERE+'t/bed2.png',np.concatenate([np.concatenate([out['sick'][0]['ill'],out['sick'][1]['day']]+[q['day'] for q in out['up'][2:6]],1),np.concatenate([q['day'] for q in out['cl'][:6]],1)],0)[...,::-1])
    print(time.time()-t0)
