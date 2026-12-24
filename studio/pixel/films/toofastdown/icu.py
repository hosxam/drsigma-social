"""night bay in intensive care: a man (pyjamas, blanket) propped up in bed, big screen above him, window on the runway side, his nurse (scarf, tunic) at the pump"""
from ward import *
MEp='/home/claude/px/vid/toofastdown/'
IC=dict(wall=hx('080a1e 0e1230 161c46 20295c 2c3872 3b4a88 5060a0 6a7ab6 8b99cc b2bde2 dce2f4'),dado=hx('06161c 0a242c 10343e 184852 225e66 2f767c 429092 60aaa6 88c4bc b6dcd2 e4f2ec'),
 pj=hx('1c2a44 2a3e60 3c567e 52709a 6c8ab2 88a4c6 a4bcd6 bed0e4 d6e2ee eaf0f6 ffffff'),bl=hx('2a0e2e 421646 5c2260 763078 90448e a85ea2 be7cb6 d29cca e2bcdc f0dcec fcf4fa'),
 tun=hx('06201e 0a3432 104c48 186660 22807a 309a92 4cb2a6 72c8ba 9edccf c8ece2 f0faf6'),amb=hx('2e1604 4e2a08 744410 9a6218 bc8226 d8a23c ecbe5c f8d684 fdeab0 fff7da ffffff'),wh=PL_['linen'])
SKD=hx('200c08 3a1a12 58301f 784630 966044 b07a5a c89674 dcb294 ecccb4 f8e4d2 ffffff')
HRM=hx('0c0a0e 16131a 221e28 302b36 403a46 544d58 6a626c 827a82 9c949a b8b0b4 d6d0d0')
M0,M1,MY0,MY1=-.86,-.02,.72,1.28       # the screen above him
WA,WB,WC,WD_=.18,1.10,.50,1.50           # window
def bay():
    X=XW_;wx=lambda a,b,y0,y1,z0,z1:BX(X+a,X+b,y0,y1,z0,z1)
    P=[(BX(-6,X,FL_-.05,FL_,-2.6,2.6),None,V_['floor'],'floor','floor')]
    P.append((cat(wx(0,.06,.30,WC,-2.6,2.6),wx(0,.06,WD_,3.,-2.6,2.6),wx(0,.06,WC,WD_,-2.6,WA),wx(0,.06,WC,WD_,WB,2.6)),None,IC['wall'],'wall','wall'));P.append((wx(0,.06,FL_,.30,-2.6,2.6),None,IC['dado'],'wall','dado'))
    P.append((cat(wx(-.03,.0,.27,.33,-2.6,2.6),wx(-.018,0,FL_,FL_+.10,-2.6,2.6)),None,IC['wh'],'x','trim'))
    P.append((cat(wx(-.03,.05,WC-.05,WC,WA-.05,WB+.05),wx(-.03,.05,WD_,WD_+.05,WA-.05,WB+.05),wx(-.03,.05,WC,WD_,WA-.05,WA),wx(-.03,.05,WC,WD_,WB,WB+.05),wx(-.10,.0,WC-.075,WC-.045,WA-.10,WB+.10)),None,IC['wh'],'x','win'));P.append((wx(.068,.072,WC-.04,WD_+.04,WA-.04,WB+.04),None,IC['wh'],'x','tsky'))
    P.append((rbox(X-.12,X-.02,MY0-.05,MY1+.06,M0-.05,M1+.05,.03,3),None,IC['wh'],'gloss','unit'));P.append((wx(-.134,-.124,MY0,MY1,M0,M1),None,P2['dark'],'x','lcd'))
    P.append((rbox(X-.07,X,.40,.58,-1.2,-.10,.014,2),None,IC['wh'],'x','gas'))
    cur=lambda z0,z1,n:grid(lambda u,v:(X-.16+.045*np.sin(u*n)+.015*np.sin(u*n*.37+v*2),lp(-.62,1.72,v),lp(z0,z1,u)+.010*np.sin(v*5+u*30)),150,20)
    P.append((cat(cur(1.24,2.5,52),cur(-2.5,-1.34,44)),None,IC['tun'],'cloth','cur'));P.append((cyl((X-.16,1.76,-2.5),(X-.16,1.76,2.5),.018),None,IC['wh'],'gloss','rail'));return P
def bed_():
    P=hbed();o=[]
    for q in P:
        if q[4]in('pole','ivb'):continue
        o.append(q[:2]+((IC['pj'] if q[4]=='pill' else q[2]),)+q[3:])
    return o
PZ=-1.10
def drip(x=.56,k=0.):
    """pole, bag, chamber, and the pump with a real knob"""
    P=[(cat(cyl((x,FL_,PZ),(x,1.50,PZ),.013),cyl((x,1.50,PZ-.10),(x,1.50,PZ+.10),.010),*[cyl((x,FL_+.05,PZ),(x+.24*np.cos(a),FL_+.03,PZ+.24*np.sin(a)),.012) for a in np.arange(5)*1.2566]),None,IC['wh'],'gloss','pole')]
    P.append((rbox(x-.03,x+.03,1.12,1.42,PZ+.02,PZ+.20,.022,3),None,IC['pj'],'gloss','ivb'));P.append((rbox(x-.10,x+.04,.30,.62,PZ-.14,PZ+.16,.03,3),None,IC['tun'],'gloss','pump'));P.append((BX(x-.108,x-.10,.48,.58,PZ-.09,PZ+.11),None,P2['dark'],'x','plcd'));P.append((cyl((x-.10,.395,PZ+.01),(x-.145,.395,PZ+.01),.052,26),None,IC['amb'],'gloss','knob'));return P
MPR=dict(root=(0,.050,-.10),rroot=(-80,0,0),hipL=(-8,0,-3),hipR=(-8,0,3),waist=(40,0,0),neck=(14,-34,4),shL=(-2,0,-15),shR=(-2,0,15),elL=(-24,0,0),elR=(-24,0,0))
def him(P):
    P=dict(dict(sc=.98,sx=.95),**P);return [pose('h_skinc',P,SKD,'skin','skin'),pose('h_hair',P,HRM,'hair','hair'),pose('h_trou',P,IC['pj'],'cloth'),pose('h_shirt',P,IC['pj'],'cloth','top'),armcut('m_slv',P,IC['pj'],'cloth',lambda c:c[:,1]>-9)]
def nurse_(P):
    P=dict(dict(sc=.98,sx=.88),**P);o=[q[:2]+((IC['wh'] if q[4]in('hijab','dhij') else IC['tun'] if q[4] in('dslv','dtop','h_trou') else q[2]),)+q[3:] for q in doc(P) if q[4] not in('h_trou','dtop')];r=robe(P);return o+[(r[0],r[1],IC['tun'],'cloth','robe')]
RED_=dict(navy=None)
def cover(P):
    q=quilt(P,.02,arms=False);b=[a[0] for a in q if a[4]!='q_hem'];h=[a for a in q if a[4]=='q_hem'][0];return [(cat(*b),None,IC['amb'],'cloth','quilt'),(h[0],None,IC['wh'],'cloth','hem')]
IPL=[((-2.2,2.4,.4),2.7,.35),((.55,1.00,-.42),1.0,.15),((.45,1.15,.95),1.1,.2)]      # soft room light / glow of the screen / runway side
def lay4(d,cam):
    e=d['e'];o={}
    for k,L,c,amb in(('f',d['PL'][0]*1.35,(.50,.54,.80),(.24,.26,.46)),('s',d['PL'][1]*1.5,(.42,1.0,.86),(0,0,0)),('r',d['PL'][2]*1.5,(1.2,.72,.30),(.0,.0,.0))):
        a=pal_(d,.18+.66*d['v']+.24*np.minimum(L,1))*(np.array(amb)+q8(np.minimum(L,1.25))*np.array(c));a[e]=a[e]*.1+np.array([5,3,10])/1.;o[k]=np.clip(a,0,255).astype(np.uint8)
    p=np.array(d['names']+[''])[d['pid']];qd=lambda y0,y1,z0,z1,x:proj(cam,np.array([(x,y1,z0),(x,y1,z1),(x,y0,z1),(x,y0,z0)]))[:,:2]
    o['lcd']=qd(MY0,MY1,M0,M1,XW_-.134);o['win']=qd(WC,WD_,WA,WB,XW_+.07);o['plcd']=qd(.48,.58,PZ-.09,PZ+.11,.56-.108);o['mlcd']=p=='lcd';o['msky']=(p=='tsky')|~d['m'];o['mplcd']=p=='plcd'
    o['knob']=proj(cam,np.array([(.56-.14,.395,PZ+.01)]))[0,:2];o['z']=d['z'].astype(np.float32);o['man']=np.isin(p,['skin','hair','top','m_slv']);return o
def shoti(ps,cam,faces=(),aon=10,w=300,h=520):
    d=render(ps,cam,w=w,h=h,aon=aon,aol=.3,edge=.02,pls=IPL);m=c=None
    for who,kw in faces:
        paint(d,**dict(dict(o=1.,mouth=0.,brow=0.,bd=who=='skin',gaze=0.,gy=0.),**kw),who=who)
        if m is None:m,c=d['ovm'].copy(),d['ovc'].copy()
        else:k=d['ovm'];m|=k;c[k]=d['ovc'][k]
    if m is not None:d['ovm'],d['ovc']=m,c
    return lay4(d,cam)
def flat3(o,w=(1.,.8,.7)):return np.clip(o['f']*float(w[0])+o['s']*float(w[1])+o['r']*float(w[2]),0,255).astype(np.uint8)
CA_=camera(76,9,232,(.4,.56,-.40));CB_=camera(70,12,158,(.3,.44,-.72));CC_=camera(76,9,232,(.4,.56,-.40))
def bre(P,b):return dict(P,waist=(40-1.3*b,0,0),neck=(P['neck'][0]-1.*b,)+tuple(P['neck'][1:]))
MGR=dict(MPR,shR=(-74,0,18),elR=(-22,0,0),shL=(-58,0,-14),elL=(-34,0,0),neck=(2,-24,-4))
if __name__=='__main__':
    Q_='q' in sys.argv;ao=4 if Q_ else 11;base=bay()+bed_();O_={};A=sys.argv[1:]
    def say(n):print(n,round(time.time()-t0,1),flush=True)
    if 'bed' in A:
        fx=dict(o=1.05,brow=.5)
        for k,b,f in(('b0',0,fx),('b1',.5,fx),('b2',1.,fx),('bl',.5,dict(fx,o=0.))):
            P=bre(MPR,b);O_[k]=shoti(base+him(P)+cover(MPR)+drip(),CA_,(('skin',f),),ao);say(k)
        for k,d_ in(('g0',0),('g1',1.)):
            P=dict(MGR,shR=(-62+7*d_,6*d_,14-6*d_),shL=(-46-6*d_,-6*d_,-10),neck=(2,-24+18*d_,-4));O_[k]=shoti(base+him(P)+cover(MPR)+drip(),CA_,(('skin',dict(o=1.2,brow=.9,mouth=.35,gaze=.004)),),ao);say(k)
    if 'nur' in A:
        for k,b in(('n0',0.),('n1',1.)):
            N_=dict(root=(-.12,FL_+.90,-1.36),rroot=(0,62,0),waist=(0,0,0),neck=(10,-4-10*b,0),shL=(-10,0,-10),elL=(-46,0,0),shR=(-20,0,10),elR=(-40,0,0),sc=.98,sx=.88);N_=hold(N_,np.array([.56-.17,.40+.012*b,PZ-.01]),'L',down=(1.,-.05,.25),dn=.06);O_[k]=shoti(base+him(bre(MPR,b))+cover(MPR)+drip(),CB_,(('skin',dict(o=1.,brow=.3)),),ao) if 0 else shoti(base+him(bre(MPR,b))+cover(MPR)+drip()+nurse_(N_),CB_,(('skin',dict(o=1.,brow=.3)),('dskin',dict())),ao);say(k)
    n='bed' if 'bed' in A else 'nur';pickle.dump(O_,open(MEp+'a/%s.pkl'%n,'wb'));L=list(O_.values())
    cv2.imwrite(MEp+'t/%s.png'%n,np.concatenate([flat3(a) for a in L],1)[...,::-1])
