from bake_p import *
Q['scr']=Q['scrub']
def bagm(P,s=-1):
    """airway bag in the hand"""
    h=hand(P,s)if P.get('sc') is None else hand(P,s);x,y,z=h;b=rbox(x-.17,x+.17,y-.34,y-.08,z-.09,z+.09,.03,4);hd=cat(cyl((x-.07,y-.09,z),(x-.05,y-.01,z),.012),cyl((x+.07,y-.09,z),(x+.05,y-.01,z),.012),cyl((x-.05,y-.01,z),(x+.05,y-.01,z),.012));c=cat(BX(x-.05,x+.05,y-.225,y-.195,z+.088,z+.10),BX(x-.015,x+.015,y-.26,y-.16,z+.088,z+.10));return [(b,None,Q['coral'],'cloth','bag'),(hd,None,Q['navy'],'x','bh'),(c,None,Q['white'],'x','cr')]
def team():
    o=dict(a=[],b=[],as_=[],bs=[]);Y=28
    for i in range(8):
        q=i/8;w=WALKM(q);bob=.01*abs(math.sin(6.28*q))
        PA=dict(w,rroot=(0,Y,0),root=(-.80,bob,-.5),neck=(6,10,0));o['a'].append(pk(coatgo(PA,q)))
        PB=dict(w,rroot=(0,Y,0),root=(-1.20,bob,-.68),sx=.93,neck=(4,10,0));PB['shR']=(4,0,14);PB['elR']=(-8,0,0);o['b'].append(pk(bgo(PB)))
    PA=dict(rroot=(0,50,0),root=(-.80,0,-.5),waist=(14,0,0),neck=(10,0,0),shL=(-30,0,-12),shR=(-16,0,12),elL=(-40,-20,0),elR=(-30,20,0));PB=dict(rroot=(0,38,0),root=(-1.20,0,-.68),sx=.93,neck=(10,10,0),shR=(4,0,14),elR=(-8,0,0),shL=(2,0,-14),elL=(-12,0,0))
    for a in(0,1.2):o['as_'].append(pk(coatgo(dict(PA,waist=(14+a,0,0)))));o['bs'].append(pk(bgo(dict(PB,neck=(10+a,10,0)))))
    dump('team',o)
def coatgo(P,q=None):
    d=render(woman(P,'emer','scr',None,q,.8 if q is not None else 0.),RC,**SUNK);d=mface(d,.85,.25,(.2,-.1));r=LT(d);r['im']=lamp(r['im'],d['X'],d['m']);return r
def bgo(P):
    d=render(man(P,'scr','scr',hair='hairp')+bagm(dict(P,sc=1.)),RC,**SUNK);d=faceit(d);r=LT(d);r['im']=lamp(r['im'],d['X'],d['m']);return r
# the other child : barking cough, and still drinking
KB=dict(rroot=(0,14,0),root=(0,0,0),waist=(2,0,0),neck=(0,0,0),shL=(-8,0,-10),shR=(-8,0,10),elL=(-14,0,0),elR=(-14,0,0),twL=60,twR=-60)
HB_=hx('050407 0c090c 171116 261b20 3a2a2e 564044 7a6264');TB=hx('4a2a04 8c5a0c c88c1c f0bc40 fce08c fff6d0')
KC_=camera(0,3,900,tuple(toworld(KB,np.array([[0,6.75,.5]]))[0]+np.array([0,-.02,0])))
def cup(c,tilt):
    th=np.linspace(0,2*np.pi,36,endpoint=False);L=[(.0,0),(.030,0),(.034,.01),(.041,.085),(.0435,.088),(.0395,.088),(.034,.02),(0,.018)];m=loft([np.stack([r*np.sin(th),np.full(36,y),r*np.cos(th)],1) for r,y in L]);R0=rot(tilt,0,0);v=(m.vertices-np.array([0,.085,-.038]))@R0.T
    return (trimesh.Trimesh(v@rot(0,14,0).T+np.array(c),m.faces,process=False),None,Q['shirt'],'gloss','cup')
def croup():
    o=dict(cough=[],drink=[]);kw=dict(hair=HB_)
    def one(P,f,extra=(),hj=0):
        g={k:v for k,v in f.items() if k in('cry','lid','jaw')};r=go(kid4(P,'lime','plum',hair=HB_,tie=TB,**g)+list(extra),KC_,dict(f,red=.45),False,**kw);return pk(r)
    for w,n,f in((0,0,dict(cry=0,lid=-.1,jaw=0.)),(6,4,dict(cry=.2,lid=.5,jaw=.45)),(14,10,dict(cry=.35,lid=1.,jaw=.6)),(10,6,dict(cry=.3,lid=1.,jaw=.5)),(4,2,dict(cry=.1,lid=.4,jaw=.2))):
        P=dict(KB,waist=(2+w,0,0),neck=(n,0,0));o['cough'].append(one(P,f))
    for k,(tl,ld) in enumerate(((0,-.1),(-20,-.05),(-42,.35),(-46,.45))):
        P=dict(KB,neck=(-4*k,0,0));lip=toworld(P,np.array([[0,6.60,1.56]]))[0]+(np.array([0,-.105,.05]) if k==0 else np.array([0,-.004,.004]))
        for s in(1,-1):P=solve(P,s,lip+rot(0,14,0)@np.array([s*.052,-.045,.035]),True,(-40,-8,-90,-30))
        P.update(twL=70,twR=-70);o['drink'].append(one(P,dict(cry=0,lid=ld,jaw=.05),[cup(lip,-tl*-1 if 0 else tl)]))
    dump('croup',o)
def home():
    import b_room as BR
    P=[];L=bwall((-1.30,-.50,.10,1.15),None);P=shellroom([],L,'emer','wood','ivory');f,_=arch(-1.30,-.50,.10,1.15,ZB+.01,.03);P.append((cat(f,BX(-.915,-.885,.10,1.14,ZB-.03,ZB),BX(-1.30,-.50,.60,.63,ZB-.03,ZB),BX(-1.38,-.42,.04,.10,ZB-.02,ZB+.10)),None,Q['cream'],'x','win'))
    P.append((flat(cyl((-.05,FL,-.05),(-.05,FL+.014,-.05),.92,60)),None,Q['wine'],'cloth','rug'));P.append((flat(cyl((-.05,FL+.014,-.05),(-.05,FL+.030,-.05),.72,60)),None,Q['sand'],'cloth','rug2'))
    P.append((BX(.25,.85,.62,1.12,ZB,ZB+.03),None,Q['wood'],'wood','frame'));P.append((BX(.30,.80,.67,1.07,ZB+.03,ZB+.034),None,Q['sand'],'wall','pic'))
    ch=armchair();ch[0]=(ch[0][0],None,Q['coral'],'cloth','chair');r=go(P+ch,RC,None,False);k=~r['m'];Y,X=np.mgrid[0:520,0:300];n=np.random.default_rng(2).random((520,300));sky=hx('0a1030 121c48 1e2c64 304282')[np.clip(((Y-60)/60+np.tile(B8,(66,38))[:520,:300]*.9).astype(int),0,3)].astype(np.uint8);sky[n>.994]=(240,236,200);r['im'][k]=sky[k];dump('home',dict(im=r['im'],z=r['z'],win=k,wall=r['m']))
if __name__=='__main__':
    for k in(sys.argv[1:] or('team','croup','home')):globals()[k]()
    L=lambda n:pickle.load(open(A_+n+'.pkl','rb'))
    def cp(bg,*qs):
        im=bg.copy()
        for q in qs:x,y=q['o'];h,w=q['m'].shape;im[y:y+h,x:x+w][q['m']]=q['im'][q['m']]
        return im
    r=L('rooms');p=L('pairs');t=L('team');c=L('croup');h=L('home');g=np.full((520,300,3),(50,80,90),np.uint8)
    o=[cp(r['R']['im'],p['R'][0],t['b'][2],t['a'][1]),cp(r['R']['im'],p['R'][0],t['bs'][0],t['as_'][0]),cp(h['im'],p['R'][0])]+[cp(g,c['cough'][i]) for i in(0,2)]+[cp(g,c['drink'][i]) for i in(0,2)]
    q=L('prof');o+=[cp(r['P']['im'],q[i]) for i in(0,3,5,12)]+[o[0]*0]*3
    cv2.imwrite(A_+'../ref/bq.png',np.concatenate([np.concatenate(o[i:i+7],1) for i in range(0,len(o),7)])[...,::-1])
