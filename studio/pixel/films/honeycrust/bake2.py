"""faces, arm with blisters, glass girl with organs, glass feet, tube of ointment"""
from girl import *
T_='t' in sys.argv;AO=5 if T_ else 16;t0=time.time()
def W1(n,o):pickle.dump(o,open(A_+n+'.pkl','wb'));print(n,round(time.time()-t0,1),flush=True)
MANY=CR+[(-.47,6.72,.085,.075,4),(-.40,6.98,.060,.050,5),(.46,6.90,.080,.070,6),(.36,6.62,.065,.055,7),(-.20,6.33,.075,.050,8),(.14,6.30,.055,.045,9),(-.30,6.55,.045,.040,10),(.60,7.18,.055,.055,11),(.05,7.62,.060,.045,12),(-.58,7.05,.045,.045,13)]
def faces():
    o={};P=dict(STP,neck=(4,0,-3));c=fcam(P,980,-3,3,(0,-.075,0))
    for n,(p,k) in dict(l=(dict(P,neck=(4,14,-4)),dict(gaze=(.22,0),sm=.6)),lb=(dict(P,neck=(4,14,-4)),dict(lid=1.,sm=.6)),s=(P,dict(sm=1.3)),sb=(P,dict(sm=1.3,lid=1.)),m=(P,dict(sm=.2,spots=MANY)),mb=(P,dict(sm=.2,lid=1.,spots=MANY)),u=(dict(P,neck=(12,0,9)),dict(sm=0,frown=.9,lid=.32,red=1.25,gaze=(0,-.2))),ub=(dict(P,neck=(13,0,9)),dict(sm=0,frown=.9,lid=1.,red=1.25))).items():o[n]=gshot(p,c,aon=AO,**dict(dict(lid=OP),**k))
    for b,a in(('lb','l'),('sb','s'),('mb','m'),('ub','u')):lashes(o[b],o[a])
    W1('faces',o);show_([o[k] for k in('l','s','sb','m','u','ub')],'faces')
def near():
    o={};P=STP;c=fcam(P,2500,-3,2,(0,-.040,0));
    o['n']=gshot(P,c,lid=OP,sm=1.1,aon=AO);o['nb']=gshot(P,c,lid=1.,sm=1.1,aon=AO);lashes(o['nb'],o['n']);c=fcam(P,6400,-3,2,(0,-.0425,.0));o['x']=gshot(P,c,lid=OP,sm=1.1,aon=AO);W1('near',o);show_([o['n'],o['nb'],o['x'],dict(o['x'],ci=o['x']['im'])],'near')
def arm():
    P=dict(STP,shL=(0,0,8),elL=(-6,0,-10));f=poser(dict(P));q=f(np.array([[.325,.22,0]]*2),'h_skinc')[0];d=shot(kid(P),camera(0,0,1750,tuple(q)),i=0,f=dict(lid=OP),aon=AO,edge=.012);W1('arm',grab(d));show_([grab(d)],'arm')
GH=hx('0a0a34 14125a 2a2488 4a40b4 7468d8 a89cf0 dcd4fc fbf8ff')
def glassy(d):
    g=(d['im']@np.array([.3,.59,.11]))/255.;h,w=g.shape;b=np.tile(B8,(h//8+1,w//8+1))[:h,:w];im=GH[np.clip(np.floor(np.clip(g*.44+.04,0,.99)*8+b*.9),0,7).astype(int)].astype(np.uint8);im[d['e']]=(150,140,240);m=d['m'];e=m&(cv2.erode(m.astype(np.uint8),np.ones((3,3)))==0);im[e]=(206,198,255);return im
def ghost():
    import organ as O;os.chdir('/home/claude/px/mesh');from scipy.interpolate import CubicSpline;bs=open('/home/claude/px/vid/battery/bake_body.py').read();sw=dict(globals());exec(bs[bs.index('def sweep'):bs.index('RB=.0165')],sw);BB=type('B',(),dict(sweep=staticmethod(sw['sweep'])))
    src=open('/home/claude/px/vid/nightbiscuit/bake_glass.py').read();src=src[src.index('SP=Cubic'):src.index("O._C['sto']")].rstrip(';');ns=dict(globals(),CubicSpline=CubicSpline,BB=BB);exec(src,ns);STO,ESO,ES,SP=[ns[k] for k in('STO','ESO','ES','SP')]
    P=dict(STP,neck=(0,0,0),waist=(0,0,0),shL=(4,0,-6),shR=(4,0,6));f=poser(P);g=lambda v:f(np.asarray(v,float),'h_shirt');w,h=340,1000;ppm=930;top=tow(P,np.array([[0,8.8,0.]]))[0][1];cam=camera(0,2,ppm,(0,top-h/2/ppm+.03,0));o=dict(cam=cam,w=w,h=h)
    d=shot(kid(P,OP),cam,w=w,h=h,i=0,f=dict(lid=OP),aon=AO);o['g']=grab(dict(d,im=glassy(d)));ci,cm=crusts(d);o['cr']=grab(dict(m=(cm==2),im=ci))
    def org(L,aol=.05):
        L=[(trimesh.Trimesh(g(m.vertices),m.faces,process=False),np.asarray(m.vertices),p,s,n) for n,m,p,s in L];return grab(render(L,cam,w,h,aon=AO,aol=aol,edge=.008))
    pk_=lambda fn,rx,p,s:[(n,m,p,s) for n,m in O.load('/home/claude/px/mesh/hra/%s.glb'%fn) if re.search(rx,n)]
    o['liver']=org(pk_('liver','lobe|segment',P_['liver'],'x'));o['colon']=org(pk_('colon','^(?!.*(rect|anal|anus|sigm)).*$',P_['colon'],'x'));o['sb']=org(pk_('sbowel','.',P_['gut'],'x'));o['sto']=org([('sto',STO,P_['gut'],'gloss'),('eso',ESO,P_['gut'],'gloss')])
    pr=lambda q:proj(cam,q,w,h)[:,:2];mo=tow(P,np.array([[0,6.62,1.5],[0,6.62,.9],[0,6.45,.35],[0,6.1,.2]]));o['path']=np.concatenate([pr(mo),pr(g(np.array([ES(u) for u in np.linspace(.12,1,40)]))),pr(g(np.array([SP(u) for u in np.linspace(.25,.55,12)])))]);o['stoc']=pr(g(np.array([SP(.42)])))[0]
    a=np.zeros((h,w,3),np.uint8)+np.array([14,10,40],np.uint8)
    for k in('g','liver','colon','sb','sto'):q=o[k];y,x=q['o'][1],q['o'][0];hh,ww=q['m'].shape;a[y:y+hh,x:x+ww][q['m']]=q['im'][q['m']]
    cv2.polylines(a,[o['path'].astype(np.int32)],False,(90,255,90),1);cv2.imwrite(HERE+'t/ghost.png',a[...,::-1]);W1('ghost',o)
def feet():
    m=trimesh.load('/home/claude/px/vid/burningtoes/a/footh.glb',force='mesh');v=np.asarray(m.vertices);mm=m;cam=camera(0,50,1500,(.205,-.85,.03));d=render([(mm,v,Q['skinw'],'skin','ft')],cam,aon=AO,aol=.12,edge=.02);o=grab(dict(d,im=glassy(d)))
    W1('feet',o);a=np.zeros((520,300,3),np.uint8)+20;q=o;y,x=q['o'][1],q['o'][0];hh,ww=q['m'].shape;a[y:y+hh,x:x+ww][q['m']]=q['im'][q['m']];cv2.imwrite(HERE+'t/feet.png',cv2.resize(a[...,::-1],None,fx=1.6,fy=1.6,interpolation=0))
import re
def tube():
    src=open('/home/claude/px/vid/fourdayskin/bake2.py').read();a=src[src.index('WH=hx'):src.index("o['strong']")];from PIL import Image,ImageDraw,ImageFont;ns=dict(globals(),Image=Image,ImageDraw=ImageDraw,VT=lambda s:ImageFont.truetype('/home/claude/px/vt.ttf',s),ao_=AO)
    _r=render
    def rv(*b,**k):d=_r(*b,**k);d['v']=(d['im']@np.array([.3,.59,.11]))/255.;return d
    ns['render']=rv;exec(a,ns);G=hx('04201c 083a30 0e5a48 147a60 209a7a 3cb894 66d0ac 98e4c8 c6f2e0 e8fcf4 ffffff');o=dict(t=ns['tube_'](G,G,('ANTIBIOTIC','OINTMENT'),.080,.200,ppm=1000),s=ns['tube_'](G,G,('ANTIBIOTIC','OINTMENT'),.080,.200,ppm=1000,sq=1.));W1('tube',o);cv2.imwrite(HERE+'t/tube.png',np.concatenate([x['im'] for x in o.values()],1)[...,::-1])
if __name__=='__main__':
    for n in sys.argv[1:]:
        if n!='t':globals()[n]()
