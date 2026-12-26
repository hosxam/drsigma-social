"""liver, duodenum, pancreas (HRA meshes) + bile tree modelled on their landmarks; three states of back-up; and the way in: gullet, stomach, gut in a clothed body"""
s=open('/home/claude/px/vid/leaningpipe/bk_org.py').read().split('MC=np.array')[0];exec(s)
from scipy.spatial import cKDTree
Q='/home/claude/px/vid/greenflood/'
LV=hx('1c060c 3c0e16 621a1e 8c2c28 b04232 cc5e44 e2805e f0a888 f8ccb2 fee8d8 ffffff')
GLA=hx('0a0a1c 141830 202848 2e3c62 40547e 587098 7690b2 9ab0ca c0d0e0 e2eaf2 fafcff')
BIL=hx('06200e 0c3a14 14581a 24801e 48a826 7ecc34 b2e650 dcf684 f6ffc8 ffffff ffffff')
STG=hx('041408 08240e 103814 1c5018 306a1c 4c8622 70a22e 9abe48 c8da80 f0f6c8 ffffff')
PAN=hx('3a1408 602810 8a421c b0622c ce8444 e4a464 f2c48c fadcb4 fff0d8 fffaf0 ffffff');DUO=P_['gut']
def ducts(k):
    f=1+.95*k;ms=[tube(P,np.linspace(a,b,len(P))*f,n=12,cap=False)[0] for P,a,b in TREE]
    ms.append(tube(CBP,np.array([.0036,.0037,.0038,.0039,.0038,.0036,.0022])*np.array([f,f,f,f,f,f,1]),cap=False)[0]);ms.append(tube(CY,np.array([.0040,.0026,.0030,.0025,.0028,.0026])*(1+.45*k))[0]);O._C['tree']=[('d',trimesh.util.concatenate(ms))];O._C['gbx']=[('g',tube(AX,rprof()*(1+.18*k),n=40,cap=False)[0])]
FAR=dict(w=300,h=520,ext=.30,cen=(-.036,.345,.03),yaw=9,pitch=-9,aon=16);NEAR=dict(FAR,ext=.165,cen=(-.036,.322,.03),aol=.016)
BODY=dict(w=300,h=520,ext=.66,cen=(0,.560,0),yaw=0,pitch=-4,aon=14)
GUL=[(-.004,.694,.075),(-.004,.700,.040),(-.004,.690,.006),(-.004,.655,-.008),(-.002,.600,-.014),(.002,.540,-.016),(.008,.480,-.010),(.020,.436,.004)]
d=[m for n,m in O._load('sbowel') if 'duoden' in n];V=np.concatenate([np.asarray(m.vertices) for m in d]);print('duo',V.min(0),V.max(0),[n for n,m in O._load('sbowel') if 'duoden' in n])
STO=[(.040,.470,.000),(.058,.458,.004),(.076,.428,.018),(.082,.392,.036),(.070,.356,.052),(.044,.336,.062),(.020,.334,.063),(.004,.342,.060)]
O._C['gul']=[('g',tube(GUL+[(.036,.424,.012),(.058,.414,.020)],[.0085,.0085,.008,.0075,.0075,.0075,.008,.009,.011],cap=False)[0])]
O._C['sto']=[('s',tube(STO,[.012,.026,.034,.034,.029,.022,.016,.011],n=40,cap=True)[0])]
if __name__=='__main__':
    o={};T=[('sbowel','duoden',DUO,'tube'),('pancreas','.',PAN,'lobe')]
    for n,K in(('far',FAR),('near',NEAR)):
        q=dict(liv=f_([('liver','capsule|round|falci|caudate|porta|bare|quadrate|lobe',LV,'lobe')],K) if 0 else None)
        L=lambda P:('liver','capsule|round|falci|caudate|porta|bare|quadrate|lobe',P,'lobe');g=lambda l,K_=K:(lambda d:dict(im=d['im'],m=d['m']))(sprite(l,**K_))
        q=dict(liv=g([L(LV)]),livg=g([L(GLA)]),org=g(T));q['duct']=[];q['gb']=[]
        for k in(0,.5,1.):
            ducts(k)
            for P in((BIL,STG) if k else (BIL,)):q['duct'].append(g([('tree','.',P,'wet')]));q['gb'].append(g([('gbx','.',P,'wet')]))
        pix=sprite([('gbx','.',BIL,'x')],**dict(K,aon=1))['pix'];px=lambda L:[tuple(float(x) for x in pix(np.array(p,float))) for p in L];q['p']=dict(cb=px(CBP),cy=px(CY),ax=px(AX),tree=[(px(P),float(a)) for P,a,b in TREE]);o[n]=q;print(n,np.round(q['p']['cb']).tolist(),flush=True)
    K=BODY;ducts(0);g=lambda l:(lambda d:dict(im=d['im'],m=d['m']))(sprite(l,**K));q=dict(gut=g([('gul','.',DUO,'tube'),('sto','.',DUO,'tube'),('sbowel','duoden',DUO,'tube')]),pan=g([('pancreas','.',PAN,'lobe')]),liv=g([L(LV)]),duct=g([('tree','.',BIL,'wet'),('gbx','.',BIL,'wet')]))
    pix=sprite([('gbx','.',BIL,'x')],**dict(K,aon=1))['pix'];px=lambda L:[tuple(float(x) for x in pix(np.array(p,float))) for p in L]
    # way down the gullet, through the stomach, round the first bend to the little door
    q['way']=px(GUL+STO[2:]+[(-.018,.352,.052),(-.040,.350,.044),(-.050,.332,.040),(-.046,.310,.040)]);q['p']=dict(cb=px(CBP));o['body']=q
    pickle.dump(o,open(Q+'a/org.pkl','wb'))
    show([o['far']['liv'],o['far']['livg'],o['far']['org'],o['far']['duct'][0],o['near']['duct'][4],q['gut'],q['duct']],Q+'t/org.png',k=1)
