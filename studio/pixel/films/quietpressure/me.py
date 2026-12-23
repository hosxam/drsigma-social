"""our man (about fifty, grey hair): football kit, home shirt, pyjamas; plus the clinic pair"""
import sys,os;sys.path[:0]=['/home/claude/px/mesh','/home/claude/px/vid/sofastairs','/home/claude/px/vid/hcm']
from room import *
import room,inspect,pickle,math,time
import hbody,hbake
O=room.O
HERE='/home/claude/px/vid/quietpressure/'
s_=inspect.getsource(room.paint).replace('def paint(d,P,','def paint(d,P,SM=0.,').replace('q=y-.7345;','q=y-.7345-SM*(.0080*(np.abs(x)/w)**1.7-.0022);').replace('np.abs(y-.736)','np.abs(y-.736-SM*(.010*(np.abs(x)/.02)**1.7-.003))').replace('(24,12,14)','(70,66,72)')
exec(s_)
HAIRS=hx('121014 1c191e 28242a 363138 484248 5c565c 747074 908c8e aeaaaa cccaca eceaea');SK=room.TAN
YEL=hx('3a1c04 5e3006 8a4c0a b46c10 d88e18 f0ac24 fcc63c ffda66 ffe996 fff5c8 ffffff')
NAV=hx('060a1c 0c1430 142048 1e3062 2a4280 38589e 4c72b8 6a90ce 92b2e0 c0d4f0 eef4fc')
WHT=hbody.WHT;RD=hx('2a0408 4a0a12 74121c 9c1e28 c03036 da4a48 ec6e64 f69a88 fcc4b2 ffe4d8 ffffff')
TEA=hx('04181c 0a2a30 124046 1c585e 2a7276 3c8c8c 58a6a2 7cc0b8 a6d8ce d0ece4 f4fcf8')
LAV=hx('1a1834 2a284e 3e3c6c 56548a 706ea6 8c8cc0 aaaad6 c6c8e8 dee0f4 f0f2fc ffffff')
SLV=.445
def reg(n,m):O._C[n]=[(n,m)]
necks=lambda c:((c[:,0]/.074)**2+((c[:,2]+.015)/.085)**2<1)&(c[:,1]>.585)|((c[:,1]>.635)&(c[:,2]>.035))
tors=lambda c:~isarm(c)
top=lambda c:(c[:,1]>.17)&(c[:,1]<.70)&~necks(c)&~(isarm(c)&(c[:,1]<SLV+.02))
reg('h_skinc',shell(lambda c:~top(c)&((c[:,1]>.40)|isarm(c)|(c[:,1]<-.2)),0.))
reg('h_tro2',shell(lambda c:tors(c)&(c[:,1]>.10)&(c[:,1]<.19),.004))
reg('h_under',shell(top,.0025))
reg('h_tee',shell(lambda c:(isarm(c)&(c[:,1]>SLV))|(tors(c)&(c[:,1]>.118)&(c[:,1]<.70)&~necks(c)),lambda v:.0125-.008*ss_(v[:,1],.20,.13),5))
reg('h_coll',shell(lambda c:(c[:,1]>.575)&(c[:,1]<.70)&~necks(c)&((c[:,0]/.092)**2+((c[:,2]+.015)/.103)**2<1),.0135,2))
reg('h_trim',shell(lambda c:isarm(c)&(c[:,1]>SLV)&(c[:,1]<SLV+.022),.0150,1))
arm1=lambda s,a,b:(lambda c:isarm(c)&(c[:,0]*s>0)&(c[:,1]>a)&(c[:,1]<b))
for s,n in((1,'L'),(-1,'R')):
    reg('h_bp'+n,shell(arm1(s,.335,.440),.0165,3));reg('h_bs'+n,shell(arm1(s,.372,.392),.0190,1))
# long sleeves
reg('h_long',shell(lambda c:(isarm(c)&(c[:,1]>.12))|(tors(c)&(c[:,1]>.0)&(c[:,1]<.70)&~necks(c)),.0145,5))
reg('h_coat',shell(lambda c:(isarm(c)&(c[:,1]>.11))|(tors(c)&(c[:,1]>-.06)&(c[:,1]<.70)&~necks(c)&~((c[:,2]>0)&(np.abs(c[:,0])<.012+.16*np.clip(c[:,1]-.34,0,1)))),.026,5))
def tube(P,r):P=np.array(P,float);return cat(*[cyl(a,b,r) for a,b in zip(P[:-1],P[1:])])
def arcs(s):return [(s*.0,.640,-.10),(s*.060,.650,-.07),(s*.098,.640,-.01),(s*.100,.600,.070),(s*.085,.54,.122),(s*.062,.46,.150),(s*.035,.41,.160)]
reg('h_ste',cat(tube(arcs(1),.0075),tube(arcs(-1),.0075),tube([(.035,.41,.160),(0,.385,.163),(-.035,.41,.160)],.0085),tube([(0,.385,.163),(.004,.31,.162)],.0085)))
reg('h_steb',cyl((.004,.295,.150),(.004,.295,.175),.024))
KTT=hx('02181a 04282a 083c3c 0c5450 126e66 1c8a7c 30a692 54c0a8 84d8c0 bcecd8 ecfcf4');KSH=hx('0c0c18 161828 22253a 30344e 424664 565b7c 707698 9096b4 b4b8ce d6d8e4 f4f4fa')
HEAD=[('h_hair','.',HAIRS,'skin'),('h_brow','.',HAIRS,'x')]
SKL=('h_skinc','.',SK,'skin')
KIT=[SKL,*HEAD,('h_under','.',KTT,'smooth'),('h_shorts','.',KSH,'smooth'),('h_sock','.',KTT,'smooth'),('h_band','.',WHT,'x'),('h_boot','.',RD,'smooth'),('h_tee','.',KTT,'smooth'),('h_trim','.',WHT,'x'),('h_coll','.',WHT,'x')]
CUF=lambda n:[('h_bp'+n,'.',NAV,'bone'),('h_bs'+n,'.',WHT,'x')]
CUFT=lambda n:[('h_bp'+n,'.',TEA,'bone'),('h_bs'+n,'.',WHT,'x')]
HOME=[SKL,*HEAD,('h_under','.',WHT,'smooth'),('h_trou','.',NAV,'bone'),('h_tee','.',LAV,'bone')]
PYJ=[SKL,*HEAD,('h_long','.',LAV,'bone'),('h_coll','.',WHT,'x')]
V_={n:np.asarray(O._C[n][0][1].vertices,float)[::7] for n in('h_skinc','h_boot','h_shorts','h_tee')}
FL_=-.93
def gr(P,up=0.):
    P=dict(P);r=np.array(P.get('root',(0,0,0)),float);f=poser(P);lo=min(f(V_[n],n)[:,1].min() for n in V_);r[1]-=lo-FL_-up;P['root']=r;return P
PT=dict(fore=(0,.850,.080),chest=(.012,.47,.10),heart=(.02,.47,.08),kidL=(.055,.20,.05),kidR=(-.055,.185,.05),eyeL=(.0325,.8095,.085),eyeR=(-.0325,.8095,.085),brain=(.0,.86,.0),elL=(.295,.31,-.02),elR=(-.295,.31,-.02),cufL=(.262,.39,.03),cufR=(-.262,.39,.03),wrL=(.40,.08,-.02),wrR=(-.40,.08,-.02),foL=(.17,-.88,.06),foR=(-.17,-.88,.06),hipL=(.09,.02,.03),hipR=(-.09,.02,.03),neck=(0,.62,.05),shL=(.185,.54,.0),shR=(-.185,.54,.0),knL=(.14,-.41,.05),knR=(-.14,-.41,.05),navel=(0,.12,.1))
def spr(L,P,k=0.,aon=12,SM=.8,mouth=.0,open=.9,brow=0.,beard=False,**cm):
    d=sprite(L,deform=chest(P,k),aol=.08,aon=aon,**cm);paint(d,P,SM=SM,mouth=mouth,open=open,brow=brow,beard=beard);g=poser(P)
    o=dict(im=d['im'],m=d['m'],pid=d['pid'].astype(np.int8),names=d['names'],view=d['view']);o['pts']={n:tuple(float(np.ravel(a)[0]) for a in d['pix'](g(np.array([q],float),'h_hair' if n in('fore','brain','eyeL','eyeR') else 'h_tee')[0])) for n,q in PT.items()};return o
def lerp_seq(kf,ts):
    o=[]
    for t in ts:
        for (a,p),(b,q) in zip(kf,kf[1:]):
            if t<=b:k=(t-a)/(b-a);o.append(mix(p,q,k*k*(3-2*k)));break
        else:o.append(kf[-1][1])
    return o
AO=dict(shL=(-14,0,10),elL=(-62,0,0),shR=(-8,0,-10),elR=(-70,0,0))
BKW=dict(AO,rroot=(-7,0,0),waist=(-10,0,0),neck=(-14,0,0),hipL=(14,0,0),hipR=(8,0,0),knL=(40,0,0),knR=(58,0,0))
HIT=dict(shL=(14,0,4),elL=(-74,0,0),shR=(16,0,-4),elR=(-78,0,0),rroot=(5,0,0),waist=(13,0,0),neck=(8,0,0),hipL=(-14,0,0),hipR=(4,0,0),knL=(34,0,0),knR=(50,0,0))
FOL=dict(HIT,waist=(17,0,0),neck=(-4,0,0),shL=(8,0,0),shR=(10,0,-2))
RDY=dict(AO,rroot=(2,0,0),waist=(2,0,0),neck=(-10,0,0),shL=(-2,0,-6),shR=(2,0,4),elL=(-58,0,0),elR=(-62,0,0),knL=(8,0,0),knR=(12,0,0))
HK=[(0,BKW),(.30,HIT),(.45,FOL),(.85,RDY),(1.0,RDY)]          # seconds
HC=dict(yaw=52,pitch=2,w=300,h=520,ext=1.16,cen=(.02,.56,.06))
B={}
def heads(cuff):
    o=[];L=KIT+(CUF('R')+CUF('L') if cuff else [])
    for t in [0,.06,.12,.18,.24,.30,.36,.45,.55,.65,.75,.85]:
        P=lerp_seq(HK,[t])[0];o.append(spr(L,P,SM=.9,mouth=.0 if t<.3 else .45,open=.25 if .22<t<.42 else .95,**HC))
    for i in range(4):P=dict(RDY);P['waist']=(2+1.2*math.cos(math.pi*i/2),0,0);o.append(spr(L,P,SM=1.,mouth=.45,**HC))
    return o
B['head']=lambda:heads(0);B['headc']=lambda:heads(1)
B['run']=lambda:[spr(KIT,gr(hbake.run(i/12),.055*max(0,math.sin(4*np.pi*(i/12-.14)))),SM=1.,mouth=.3,yaw=66,cen=(0,-.02,.10),ext=1.95,w=430,h=370,pitch=5) for i in range(12)]
ST=dict(shL=(0,0,-13),shR=(0,0,13),elL=(-14,0,0),elR=(-14,0,0),neck=(1,0,0))
def idle(L,P,n=4,**k):
    o=[]
    for i in range(n):a=2*np.pi*i/n;Q=dict(P);w=np.array(P.get('waist',(0,0,0)),float);Q['waist']=w+[1.0*math.cos(a),0,0];q=np.array(P.get('neck',(0,0,0)),float);Q['neck']=q+[-1.0*math.cos(a),0,1.5*math.sin(a)];o.append(spr(L,Q,k=.5+.5*math.cos(a),**k))
    return o
FV=dict(yaw=0,pitch=2,w=300,h=520)
B['half']=lambda:idle(KIT,ST,SM=1.,mouth=.45,ext=1.16,cen=(0,.40,0),**FV)
B['full']=lambda:[spr(KIT,gr(dict(ST,hipL=(0,0,-3),hipR=(0,0,3))),SM=1.,mouth=.45,ext=2.02,cen=(0,-.02,0),**FV)]
def bust(L,s,cy,cx=0.,h=520,w=300):
    d=sprite(L,w=w,h=h,ext=h/s,cen=(cx,cy,0.),yaw=0,pitch=0,aon=20,aol=.03);nm=np.array(d['names']+['']);im=d['im'];r=np.random.default_rng(4)
    hr=nm[d['pid']]=='h_hair';n=gaussian_filter(r.standard_normal(hr.shape),(2.2,.6));n/=n.std();k=hr&(n>.6);im[k]=np.clip(im[k]*1.4+12,0,255).astype(np.uint8);k=hr&(n<-.8);im[k]=(im[k]*.6).astype(np.uint8);return {k:v for k,v in d.items() if k not in('pix','P')}
NB=lambda L:[q for q in L if q[0]!='h_brow']
B['bust']=lambda:[bust(NB(PYJ),1050,.66),bust(NB(KIT),1500,.735),bust(NB(KIT),4300,.8085,.030)]
# at the table: right arm out on the table with the cuff
TB_Y=.235
SIT=dict(waist=(4,0,0),neck=(4,-6,0),shR=(-34,0,20),elR=(-60,0,0),shL=(-22,0,-8),elL=(-74,-14,0),hipL=(-85,0,0),hipR=(-85,0,0),knL=(85,0,0),knR=(85,0,0))
MONB=rbox(-.20,.02,TB_Y+.0,TB_Y+.13,.42,.52,.02,3)
_v=MONB.vertices;_v[:,2]-=.35*(_v[:,1]-TB_Y)
reg('q_table',rbox(-1.2,1.2,TB_Y-.05,TB_Y,.16,1.0,.012,2));reg('q_mon',MONB)
WALN=hx('140806 26100a 3a1a10 502818 683822 804a2e 98603e b07a54 c69872 dab898 eedac2');PEA=hx('30343c 4a505a 686e78 888e96 a6abb2 c0c4ca d6d9dd e8eaec f6f6f8 ffffff ffffff')
TBL=[('q_table','.',WALN,'x'),('q_mon','.',PEA,'cartilage')]
HV=dict(yaw=-10,pitch=13,w=300,h=520,ext=1.12,cen=(-.02,.46,.1))
def table(L):
    o=idle(L+TBL,SIT,SM=1.,mouth=.42,**HV)
    f=o[0]['view'];
    for q in o:
        g=lambda X:tuple(float(a) for a in (((np.array(X)-f['c'])@f['R'].T)[0]*f['s']+f['w']/2,f['h']/2-((np.array(X)-f['c'])@f['R'].T)[1]*f['s']));q['pts']['mon']=g((-.09,TB_Y+.065,.50));q['pts']['monr']=g((.02,TB_Y+.05,.47))
    return o
B['table']=lambda:table(HOME+CUFT('R'))
BLK=HAIR
M2SK=(P_['skin'].astype(float)*.78+P_['skindark']*.22).astype(np.uint8)
GRN_=hx('0a1a10 122a1a 1e4028 2c5a38 3e744a 54905e 70aa76 94c496 b8dab6 daeed8 f6fcf4')
MAN2=[('h_skinc','.',M2SK,'skin'),('h_hair','.',BLK,'skin'),('h_brow','.',BLK,'x'),('h_under','.',WHT,'smooth'),('h_trou','.',NAV,'bone'),('h_tee','.',GRN_,'bone')]
DOC=[('h_skinc','.',room.TAN,'skin'),('h_hair','.',BLK,'skin'),('h_brow','.',BLK,'x'),('h_under','.',NAV,'smooth'),('h_long','.',NAV,'bone'),('h_trou','.',NAV,'bone'),('h_coat','.',WHT,'bone')]
B['man2']=lambda:[*idle(MAN2+TBL+CUFT('R'),dict(SIT,neck=(4,10,0)),beard=True,SM=-.5,mouth=.12,brow=.0,**HV),*idle(MAN2+TBL+CUFT('R'),SIT,beard=True,SM=.8,**HV)]
B['doc']=lambda:idle(DOC,dict(ST,rroot=(0,-24,0),neck=(8,-8,0),shR=(-14,0,12),elR=(-70,-20,0)),2,SM=.4,ext=1.16,cen=(0,.40,0),yaw=0,pitch=6,w=300,h=520)
if __name__=='__main__':
    for k in sys.argv[1:]:
        t=time.time();d=B[k]();pickle.dump(d,open(HERE+f'a/{k}.pkl','wb'));print(k,len(d),round(time.time()-t),flush=True)
        z=[np.where(x['m'][...,None],x['im'],np.uint8([40,110,60])) for x in d];h=max(q.shape[0] for q in z);z=[np.pad(q,((0,h-q.shape[0]),(0,0),(0,0))) for q in z];n=6
        while len(z)%n and len(z)>n:z.append(z[0]*0)
        cv2.imwrite(HERE+f't/{k}.png',np.concatenate([np.concatenate(z[i:i+n],1) for i in range(0,len(z),n)],0)[...,::-1])
