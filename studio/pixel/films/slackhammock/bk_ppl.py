"""the terrace cafe and the two friends; the small training room"""
import sys;sys.path.insert(0,'/home/claude/px/vid/slackhammock')
from pset import *
OUT='/home/claude/px/vid/slackhammock/'
def dump(n,o):pickle.dump(o,open(OUT+'a/'+n+'.pkl','wb'));print(n,round(time.time()-t0,1),flush=True)
PC.update(aqua=hx('02201e 063430 0a4c46 12685e 1c8678 30a392 54bba8 80d0be aee4d4 d6f4ea f6fffb'),coral=hx('2e0810 520f1a 7a1a26 a42a32 cc4240 e8604e f88466 fea888 ffc8ae ffe4d4 fff8f0'),
 must=hx('321a04 563006 7e4a0a a86812 cc881c e6a72e f6c04c fdd578 fee6a8 fff4d6 ffffff'),plum=hx('14081e 26103a 3a1a56 502674 683692 804cac 9a68c2 b48ad6 ceaee6 e6d2f4 f8f0ff'),
 stone=hx('241a2a 3e2e42 5c465a 7c6272 9c8088 ba9e9c d2b9ae e4d0c0 f2e4d4 fbf4ea ffffff'),leaf=hx('04160e 082818 0e3e24 185832 267442 3a9054 56aa68 7cc284 a4d6a4 ccead0 f0faf0'))
WHO.update(H=dict(sk=SKA,hj=PC['coral'],dr=PC['aqua'],sc=.93,sx=.80),F=dict(sk=SKB,hj=PC['must'],dr=PC['plum'],sc=.93,sx=.82),T=dict(sk=SKB,hj=PC['cream'],dr=PC['blue'],sc=.96,sx=.80))
WP,HP=420,520;CC=camera(0,9,212,(0,-.02,0));LS=[((-2.2,2.4,2.2),3.6,.32),((1.9,1.6,1.4),2.2,.2)];SY=-.40
TT=-.235
def table():
    top=lathe([(.001,TT),(.30,TT),(.325,TT+.008),(.325,TT+.026),(.30,TT+.034),(.001,TT+.034)],60);leg=cat(cyl((0,FL0+.03,0),(0,TT,0),.030,20),lathe([(.001,FL0),(.20,FL0),(.20,FL0+.02),(.05,FL0+.05),(.001,FL0+.05)],40))
    return [(trimesh.Trimesh(np.asarray(top.vertices)+[0,0,.02],top.faces,process=False),None,PC['must'],'gloss','top'),(trimesh.Trimesh(np.asarray(leg.vertices)+[0,0,.02],leg.faces,process=False),None,PC['tyre'],'gloss','leg')]
def chair(x,z,ry):
    R0=rot(0,ry,0);T_=lambda m:trimesh.Trimesh(np.asarray(m.vertices)@R0.T+np.array([x,0,z]),m.faces,process=False)
    s=cat(rbox(-.23,.23,-.50,-.46,-.22,.22,.02,3),*[rbox(-.21,.21,y,y+.055,-.27,-.235,.012,2) for y in(-.20,-.09,.02)]);l=cat(*[cyl((a*.19,-.47,b*.19),(a*.21,FL0,b*.22),.016,12) for a in(-1,1) for b in(-1,1)],*[cyl((a*.20,-.5,-.23),(a*.20,.08,-.265),.016,12) for a in(-1,1)])
    return [(T_(s),None,PC['stone'],'wood3','seat'),(T_(l),None,PC['tyre'],'gloss','cleg')]
def bcafe():
    r=np.random.default_rng(5);P=[(BX(-5,5,FL0-.05,FL0,-1.5,6),None,PC['stone'][:9],'floor','floor'),(BX(-5,5,FL0,3.4,-1.56,-1.5),None,PC['navy'],'brick','wall'),(BX(-5,5,FL0,-.42,-1.5,-1.47),None,PC['navy'][:7],'x','dado'),(BX(-5,5,-.42,-.37,-1.5,-1.45),None,PC['stone'],'x','rail')]
    # window with a shelf of cakes, warm light inside
    P+=[(cat(BX(-.62,.62,-.16,-.08,-1.5,-1.36),BX(-.62,.62,1.02,1.09,-1.5,-1.43),*[BX(x-.03,x+.03,-.1,1.05,-1.5,-1.43) for x in(-.60,0,.60)]),None,PC['stone'],'x','wfr'),(BX(-.6,.6,-.1,1.05,-1.499,-1.49),None,PC['must'],'flatc','glow')]
    P.append((cat(*[BX(-.57,.57,y,y+.02,-1.49,-1.44) for y in(.22,.56)]),None,PC['oran'],'wood3','shelf'))
    for y,pal,n in((.24,PC['rose'],5),(.58,PC['coral'],6),(-.08,PC['stone'],5)):P.append((cat(*[lathe([(.001,0),(.06,0),(.075,.10),(.055,.13),(.001,.14)],20,None,(x,y,-1.42)) for x in np.linspace(-.46,.46,n)]),None,pal,'gloss','cup'))
    # striped awning
    for i in range(12):
        x0=-1.5+i*.25;P.append((grid(lambda u,v,x0=x0:(x0+.25*u,1.62-.42*v-.05*math.sin(v*3.14)-(.045*abs(math.sin(u*math.pi)) if v>.99 else 0),-1.48+.95*v),6,14),None,PC['coral'] if i%2 else PC['cream'],'x','awn'))
    # hanging lamps on a string
    P.append((cat(*[ball((x,1.02-.12*math.cos(x*1.9)+.06,-.45),(.040,.050,.040)) for x in np.linspace(-1.1,1.1,7)]),None,PC['must'],'flatc','bulb'))
    # plants in pots left and right
    for px in(-1.02,1.02):
        P.append((lathe([(.001,FL0),(.13,FL0),(.17,FL0+.32),(.18,FL0+.33),(.18,FL0+.37),(.15,FL0+.37),(.001,FL0+.34)],32,None,(px,0,-1.12)),None,PC['oran'],'x','pot'));lv=[]
        for i in range(34):
            a=r.uniform(0,6.28);L=r.uniform(.5,1.15);b=r.uniform(.10,.42);w_=r.uniform(.04,.07)
            def f(u,v,a=a,L=L,b=b,w_=w_):q=u*L;rr=b*u**1.5;s=(v-.5)*2*w_*math.sin(math.pi*min(1,u*.97+.03))**.8;return (px+rr*math.cos(a)-s*math.sin(a),FL0+.33+q*(1-.4*u*b)+.25*abs(s),-1.12+rr*math.sin(a)+s*math.cos(a))
            lv.append(grid(f,12,5))
        P.append((cat(*lv),None,PC['leaf'],'gloss','leafs'))
    P+=chair(*CH['H'])+chair(*CH['F']);d=render(P,CC,w=WP,h=HP,aon=12,aol=.5,edge=.04,pls=LS+[((0,.5,-1.0),1.1,.4)]);o=lit(d,CC,'room');o['cam']=1;dump('cafe',o);return [o]
RX=dict(H=(-.47,-.04,52),F=(.47,-.04,-52));CH={k:(v[0]-.0*v[0],v[1]-.02,v[2]) for k,v in RX.items()}
SIT=dict(hipL=(-86,0,-5),hipR=(-86,0,5),knL=(82,0,0),knR=(80,0,0),waist=(4,0,0),neck=(2,0,0),shL=(-22,0,-8),shR=(-22,0,8),elL=(-46,0,0),elR=(-46,0,0))
def seat(who,**kw):x,z,ry=RX[who];return base(who,root=(x,SY,z),rroot=(0,ry,0),**dict(SIT,**kw))
def fpaint(d,who,k=1.,eye=0.,gaze=0.,brow=0.,wide=0.):
    """small face from the rest coordinates: k 0..1 laughing mouth, eye 0 shut arcs .. 1 open; wide = surprised"""
    nm=np.array(d['names']+['']);A=d['A'];x,y,z=A[...,0]+.006,A[...,1],A[...,2];fr=(nm[d['pid']]==who)&(z>.005);px=1/d['ppm'];
    if 'ovm' not in d:d['ovm']=np.zeros(fr.shape,bool);d['ovc']=np.zeros(fr.shape+(3,))
    def S(k_,c):k_=k_&fr;d['ovm'][k_]=True;d['ovc'][k_]=c
    for s in(-1,1):
        e=(x-s*.0365)/.0150
        by=.7835+.003*brow+.004*wide-.0035*e*e;S((np.abs(e)<1.05)&(np.abs(y-by)<max(.0020,px*.5)),(58,28,30))
        if eye<.5:S((np.abs(e)<1.08)&(np.abs(y-(.7665-.0055*e*e))<max(.0024,px*.62)),(36,12,18))
        else:
            hh=.0068+.0018*wide;S((np.abs(e)<1)&(np.abs(y-.764)<max(hh,px*1.0)),(246,240,232));S((np.abs(x-s*.0365-gaze*.0075)<max(.0056,px*.75))&(np.abs(y-.764)<max(hh,px)),(40,18,18));S((np.abs(e)<1.08)&(y>.764+hh)&(y<.764+hh+max(.0026,px)),(34,12,16))
    if k>.1:
        u=x/(.0255+.005*k);top=.7030+.0085*u*u;bot=.7030-(.004+.019*k)*np.sqrt(np.clip(1-u*u,0,1));S((np.abs(u)<1.10)&(y<top+px*.7)&(y>bot-px*.8),(132,34,44));S((np.abs(u)<.95)&(y<top)&(y>bot),(58,8,20));S((np.abs(u)<.80)&(y<top-.0008)&(y>top-max(.0070,px*1.1)),(255,250,240))
        S((np.abs(u)<.5)&(y>bot)&(y<bot+.007*k),(214,84,86))
        for s in(-1,1):S(((x-s*.040)**2+(y-.733)**2<.011**2)&((np.indices(x.shape).sum(0)%2)==0),(236,120,100))
    else:S((np.abs(x)<.019)&(np.abs(y-.6985)<max(.0020,px*.5)),(120,34,42))
def crop_(o,pad=1):
    ys,xs=np.nonzero(o['m']);a,b,c,e=max(0,ys.min()-pad),ys.max()+1+pad,max(0,xs.min()-pad),xs.max()+1+pad;return dict(im=o['im'][a:b,c:e],m=o['m'][a:b,c:e],o=(c,a),pt=o.get('pt'))
def one(who,P,cam,fc={},w=WP,h=HP,sit=True,extra=(),mood='room',pls=LS,aon=11,pts=()):
    L,P=woman(who,P,sit=sit,extra=False);L=list(L)+list(extra);d=render(L,cam,w=w,h=h,aon=aon,aol=.3,edge=.02,pls=pls);fpaint(d,'fskin',**fc);o=lit(d,cam,mood);q=[poser(P)(np.array([[0,.75,.06]]),'f_skin')[0]]+list(pts);o['pt']=[tuple(float(a) for a in proj(cam,np.array([p]),w,h)[0,:2]) for p in q];return crop_(o)
def cross_(P,k=1.):return dict(P,hipL=(-90,0,14*k-5),hipR=(-86-8*k,0,5-17*k),knR=(80+6*k,0,0),knL=(82,0,0))
def bher():
    o={};L=((.13,.15,.36),(-.75,-.1,.6));R=((-.13,.13,.37),(.75,-.1,.6))
    calm=hands_(seat('H'),L=L,R=R);bk=hands_(seat('H',waist=(-9,0,0),neck=(-20,0,4)),L=((.05,.30,.27),(-.7,.35,.3)),R=((-.10,.17,.36),(.6,-.2,.7)));md=hands_(seat('H',waist=(5,0,0),neck=(-9,0,-3)),L=((.05,.28,.28),(-.7,.35,.3)),R=((-.10,.17,.36),(.6,-.2,.7)));fw=hands_(seat('H',waist=(20,0,0),neck=(4,0,3)),L=((.06,.24,.36),(-.7,.35,.3)),R=((-.10,.17,.40),(.6,-.2,.7)))
    st=hands_(seat('H',waist=(15,0,0),neck=(2,-8,0)),L=((.07,.12,.34),(-.75,-.2,.55)),R=((-.07,.10,.36),(.75,-.2,.55)));st=cross_(st)
    for n,P,f in(('back',bk,dict(k=1.)),('mid',md,dict(k=.8)),('fwd',fw,dict(k=1.)),('stop',st,dict(k=0,eye=1,gaze=1.,wide=1.,brow=1)),('calm',calm,dict(k=0,eye=1,gaze=.3)),('smile',calm,dict(k=.45,eye=1,gaze=.3))):o[n]=one('H',P,CC,f);print(n,round(time.time()-t0,1),flush=True)
    dump('her',o);return list(o.values())
def bfri():
    o={}
    calm=hands_(seat('F'),L=((.13,.15,.36),(-.75,-.1,.6)),R=((-.13,.13,.37),(.75,-.1,.6)));bk=hands_(seat('F',waist=(-8,0,0),neck=(-18,0,-4)),R=((-.05,.30,.27),(.7,.35,.3)),L=((.10,.17,.36),(-.6,-.2,.7)));md=hands_(seat('F',waist=(6,0,0),neck=(-8,0,3)),R=((-.05,.28,.28),(.7,.35,.3)),L=((.10,.17,.36),(-.6,-.2,.7)));fw=hands_(seat('F',waist=(20,0,0),neck=(3,0,-3)),R=((-.06,.24,.36),(.7,.35,.3)),L=((.10,.17,.40),(-.6,-.2,.7)))
    of=hands_(seat('F',waist=(14,0,0),neck=(0,0,0)),L=((.02,.30,.56),(-.2,.15,.95)),R=((-.13,.13,.40),(.75,-.1,.6)));c=hpt(of,'L');u=hpt(of,'L',(0,-.05,0))-c;u/=np.linalg.norm(u)+1e-9;p=c+u*.10+np.array([0,.02,0]);b=rbox(-.065,.065,-.045,.045,-.004,.004,.003,3);A=rot(0,-20,0);T_=lambda m:trimesh.Trimesh(np.asarray(m.vertices)@A.T+p,m.faces,process=False);bl=[(T_(b),None,PC['grey'],'gloss','pack'),(T_(cat(*[ball((x,y,.006),(.013,.013,.009)) for x in(-.042,-.014,.014,.042) for y in(-.02,.02)])),None,PC['white'],'gloss','pill')]
    for n,P,f,e in(('back',bk,dict(k=1.),()),('mid',md,dict(k=.8),()),('fwd',fw,dict(k=1.),()),('calm',calm,dict(k=0,eye=1,gaze=-.3),()),('offer',of,dict(k=.45,eye=1,gaze=-.3),bl)):o[n]=one('F',P,CC,f,extra=e,pts=[p]);print(n,round(time.time()-t0,1),flush=True)
    dump('fri',o);return list(o.values())
def btab():
    d=render(table()+[(cat(lathe([(.001,0),(.030,0),(.042,.055),(.038,.055),(.028,.008),(.001,.006)],28,None,(x,TT+.040,.10)),lathe([(.001,0),(.055,0),(.062,.008),(.001,.007)],28,None,(x,TT+.034,.10))),None,PC['white'],'gloss','cup') for x in(-.14,.15)]+[(cat(*[lathe([(.001,.046),(.036,.046),(.001,.047)],24,None,(x,TT+.040,.10)) for x in(-.14,.15)]),None,PC['oran'][:5],'x','cof')],CC,w=WP,h=HP,aon=12,aol=.3,edge=.02,pls=LS);o=lit(d,CC,'room');o['pt']=[tuple(proj(CC,np.array([(x,TT+.1,.10)]),WP,HP)[0,:2]) for x in(-.14,.15)];o=crop_(o);dump('table',o);return [o]
RX.update(P=(-.36,-.10,38))
CT=camera(0,8,196,(0,.06,0));LT=[((-1.9,2.2,2.0),3.4,.32),((1.9,1.6,1.4),2.0,.2)]
def btrain():
    r=np.random.default_rng(8);P=[(BX(-5,5,FL0-.05,FL0,-1.5,6),None,PC['oran'][:8],'wood2','floor'),(BX(-5,5,.0,3.4,-1.56,-1.5),None,PC['cream'],'wall','wall'),(BX(-5,5,FL0,.0,-1.56,-1.49),None,PC['green'],'x','dado'),(BX(-5,5,.0,.05,-1.5,-1.45),None,PC['oran'],'x','rail')]
    P+=[(cat(BX(-.95,-.05,1.28,1.36,-1.5,-1.42),BX(-.95,-.05,.34,.42,-1.5,-1.40),*[BX(x-.03,x+.03,.36,1.34,-1.5,-1.43) for x in(-.93,-.5,-.07)]),None,PC['white'],'x','wfr'),(BX(-.92,-.08,.4,1.3,-1.499,-1.49),None,PC['blue'],'flatc','sky')]
    P.append((cat(*[cyl((.95,y,-1.40),(1.75,y,-1.40),.022,12) for y in np.arange(-.7,1.5,.20)],*[rbox(x-.03,x+.03,FL0,1.55,-1.46,-1.36,.01,2) for x in(.92,1.4)]),None,PC['oran'],'wood3','bars'))
    P.append((cat(*[lathe([(.001,0),(.11,0),(.12,.01),(.12,.03),(.11,.04),(.001,.04)],30,None,(.98+.0*i,FL0+.04*i,-.75)) for i in range(1)]),None,PC['navy'],'x','disc'));P.append((ball((-.98,FL0+.24,-1.0),(.24,.24,.24)),None,PC['coral'],'gloss','gball'))
    P.append((rbox(-.9,.9,FL0,FL0+.02,-.75,.75,.008,2),None,PC['aqua'],'x','mat'));P+=chair(-.36,-.12,38);d=render(P,CT,w=WP,h=HP,aon=12,aol=.5,edge=.04,pls=LT);o=lit(d,CT,'room');o['cam']=1;dump('train',o)
    WHO['P']=dict(WHO['H']);p0=hands_(seat('P'),L=((.13,.15,.36),(-.75,-.1,.6)),R=((-.13,.13,.37),(.75,-.1,.6)));k=[one('P',p0,CT,dict(k=0,eye=1,gaze=.6),pls=LT),one('P',dict(p0,neck=(12,0,0)),CT,dict(k=.45,eye=1,gaze=.6),pls=LT)]
    b=base('T',root=(.50,FL0+.92*.96,-.05),rroot=(0,-34,0),shL=(0,0,-13),shR=(0,0,13),elL=(-14,0,0),elR=(-14,0,0),neck=(8,0,0),waist=(6,0,0))
    for y,f in((.24,0),(.31,.45)):q=hands_(b,L=((.075,y,.34),(-.85,.05,.35),(0,1,0)),R=((-.075,y,.34),(.85,.05,.35),(0,1,0)));k.append(one('T',q,CT,dict(k=f,eye=1,gaze=-.6),sit=False,pls=LT,pts=[(hpt(q,'L')+hpt(q,'R'))/2]))
    dump('trn',k);im=o['im'].copy();S=dict(im=im,m=o['m'],cam=1)
    for a in(k[0],k[2]):x,y=a['o'];z=im[y:y+a['m'].shape[0],x:x+a['m'].shape[1]];z[a['m']]=a['im'][a['m']]
    return [S]+k
if __name__=='__main__':
    R=[]
    for k in sys.argv[1:]:R+=dict(cafe=bcafe,her=bher,fri=bfri,tab=btab,train=btrain)[k]()
    showim(R,'t/pp_%s.png'%sys.argv[1],1.3)
