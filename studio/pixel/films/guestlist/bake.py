from props import *
import time
"""HAND"""
SRC=open('/home/claude/px/mesh/hand.py').read().split("if __na"+"me__")[0]
def hand(curl,spr):
    s=re.sub(r"curl=\{.*?\};spr=\{.*?\}","curl=CU;spr=SP",SRC);g={};exec(s,g);g['SG']=-1;g['CU']=curl;g['SP']=spr;m,r,I=g['build']();return m,I
def norm(m,I):
    u=I['u'];n=I['n'];l=np.cross(u,n);A=np.stack([l,u,n]);f=lambda p:(np.asarray(p)-I['wr'])@A.T;return trimesh.Trimesh(f(m.vertices),m.faces,process=False),{k:[f(p) for p in q] for k,q in I['jp'].items()}
T0=time.time()
def dump(n,o):pickle.dump(o,open(A_+n+'.pkl','wb'));print(n,round(time.time()-T0,1),flush=True)
KEEP=('im','m','z','pid','names')
def keep(d,sh=False):o=dict(im=d['im'],m=d['m'],pid=d['pid'].astype(np.int8),names=d['names'],z=d['z'].astype(np.float32));return o
def crp(d):
    ys,xs=np.nonzero(d['m']);a,b,c,e=max(0,ys.min()-1),ys.max()+2,max(0,xs.min()-1),xs.max()+2;return dict(im=d['im'][a:b,c:e],m=d['m'][a:b,c:e],o=(int(c),int(a)))
ST=dict(shL=(2,0,-17),shR=(2,0,17),elL=(-12,0,0),elR=(-12,0,0))
HOLD=dict(shL=(4,0,-16),shR=(-8,0,14),elL=(-14,0,0),elR=(-78,30,0),neck=(2,0,0))
BEND=dict(waist=(38,0,-3),neck=(6,0,-4),shL=(6,0,-20),shR=(6,0,20),elL=(-62,-74,0),elR=(-62,74,0),drop=.10,root=(0,-.10,0))
B={}
HC=camera(-24,9,186,(.03,-.02,0))
def man_():
    o=[]
    for i in range(12):
        k=i/11;P=mix2(HOLD,BEND,ss_(np.array(k),0,1));o.append(crp(trim(faceit(render(kman(P),HC,aon=12),open_=1. if k<.55 else 0.,mouth=.5 if k>.3 else 0),False)))
    for i in range(6):
        s=math.sin(6.283*i/6);P=dict(BEND,waist=(38+2.5*s,0,-3+1.5*math.cos(6.283*i/6)),neck=(6+3*s,0,-4));o.append(crp(trim(faceit(render(kman(P),HC,aon=12),open_=0.,mouth=.5),False)))
    dump('man',o)
    pl=[]
    for i in range(8):
        k=i/7;R0=(-10+70*k,0,-6+64*k);b=[(plate(0,0,0,.125),None,FQ['china'],'gloss','china')]+(bones(0,0,0,5,2) if i<3 else []);
        b=[(mv(a,(0,0,0),R0),r_,c,s,n) for a,r_,c,s,n in b];pl.append(crp(render(b,camera(-24,12,250,(0,0,0)),w=110,h=110,aon=8,aol=.06,edge=.008)))
    dump('plate',pl)
B['man']=man_
TBC=camera(0,19,176,(0,.05,0))
SEATS=[(-.62,-.62,34),(0.,-.98,0),(.62,-.62,-34)]
def tset(sick):
    P=[table(-.155,.80,0,.05),dallah(.02,-.155,-.16,1.25,150)]
    for i,(x,z,ry) in enumerate(((-.40,-.10,0),(.02,.17,0),(.42,-.08,0),(-.32,.42,0),(.36,.44,0))):P+=[P_china(plate(x,-.155,z,.150))]+bones(x,-.155,z,11+i,3,1)
    P+=[cupq(-.20,-.155,.06,1.3),cupq(.22,-.155,.12,1.3),cupq(.17,-.155,-.30,1.3)]
    return P
def group(sick,q):
    s=math.sin(6.283*q);c=math.cos(6.283*q);R_=[]
    base=dict(root=(0,-.36,0),hipL=(-88,0,-6),hipR=(-88,0,6),shL=(-14,0,-14),shR=(-14,0,14),elL=(-62,-30,0),elR=(-62,30,0),neck=(3,0,0),drop=.36)
    for i,(x,z,ry) in enumerate(SEATS):
        p=dict(base,root=(x,-.36,z),rroot=(0,ry,0),neck=(3+2*math.sin(6.283*q+i),6*math.sin(6.283*q+i*2)*(0 if sick else 1),0),waist=(1.5*math.sin(6.283*q+i*1.7),0,0))
        if sick:p=dict(p,waist=(30+3*math.sin(6.283*q+i*1.7),0,(5,-4,3)[i]),neck=(8+3*math.sin(6.283*q+i),0,(8,-6,-6)[i]),shL=(-6,0,-20),shR=(-6,0,20),elL=(-58,-60,0),elR=(-58,60,0))
        if sick:R_.append((kman(p,'kan','ivo'),0) if i in(0,) else (kman(p,'ivo','kan',skin=SKM),0) if i==2 else (lady(dict(p,waist=(17+3*math.sin(6.283*q+2),0,-3),neck=(10,0,-7)),'rose','ivo'),1))
        else:R_.append((lady(p,'plum','rose'),1) if i==0 else (kman(p,'kan','ivo'),0) if i==1 else (lady(p,'blue','ivo',skin=SKB),1))
    return R_
def tabs():
    for nm,sick in(('well',0),('sick',1)):
        o=[]
        for f in range(4):
            G=group(sick,f/4);ps=[];ids=[]
            for i,(p,w) in enumerate(G):ps+=[(a,b,c,s,n+f'#{i}') for a,b,c,s,n in p];ids.append(w)
            T_=tset(sick);d=render(ps+T_,TBC,aon=14);full=d['names'];im=d['im'].copy()
            for i,w in enumerate(ids):           # paint faces person by person
                nm_=[n.split('#')[0] if n.endswith(f'#{i}') else '-' for n in full];e=dict(d,names=nm_,im=im,su=d['su']);faceit(e,open_=1. if not sick else 0.,mouth=.35 if sick else 0.,who='fskin' if w else 'skin');trim(e,bool(w),0. if sick else 1.);im=e['im']
            pp=np.array([('#' in n) for n in full]+[False])[d['pid']];o.append(dict(im=im,m=d['m'],who=pp,pl=np.isin(np.array(full+[''])[d['pid']],['china','bone','meat'])))
        dump(nm,o)
        show([(x['im'],x['m']) for x in o[:2]],f'/tmp/gl/{nm}.png')
B['tabs']=tabs
def food():
    o={}
    o['bird']=keep(render(platter(yaw=20),camera(28,30,395,(0,.10,0)),w=300,h=300,aon=24,aol=.12,edge=.012))
    o['bowl']=keep(render(bowl(),camera(0,34,560,(0,.085,0)),w=300,h=300,aon=24,aol=.08,edge=.010))
    r=np.random.default_rng(2)
    fr=[P_china(mv(lathe([(0,0),(.08,0),(.05,.03),(.06,.06),(.20,.10),(.25,.14),(.255,.142),(.21,.09),(0,.08)],70),(0,0,0)))]
    pt=[]
    for i in range(400):
        a=r.uniform(0,6.28);q=.17*np.sqrt(r.uniform());p=np.array([q*np.sin(a),.155+.09*(1-(q/.17)**2),q*np.cos(a)])
        if all(np.linalg.norm(p-u)>.078 for u in pt):pt.append(p)
    FQ['ora']=hx('3a1002 6a2204 9a3a06 c85a0a e87a14 fa9a28 ffb850 ffd080 ffe6b0 fff4dc ffffff')
    for j,cn in enumerate(('ora','ora','lem')):fr.append((cat(*[ball(p,(.045,.045,.045)) for i,p in enumerate(pt) if i%3==j]+[ball((0,-9,0),(.01,)*3)]),None,FQ[cn],'gloss','fruit'))
    def at(ps,x,z,y=0.):return [(mv(m,(x,y,z)),(None if rr is None else rr),c,s,n) for m,rr,c,s,n in ps]
    rice=[P_china(lathe([(0,.0),(.12,0),(.19,.07),(.215,.12),(.22,.122),(.19,.06),(0,.02)],80)),(lathe([(0,.21),(.06,.20),(.13,.16),(.19,.115),(.205,.10)],80),None,FQ['rice'],'rice','rice'),(cat(*[drum((.09*np.sin(a),.205-.02,.09*np.cos(a)),(20,np.degrees(a)+30,0),0)[1] for a in(0,2.1,4.2)]),None,FQ['roast'],'roast','lamb')]
    dt=[P_china(plate(0,0,0,.20)),(cat(*[mv(ball((0,0,0),(.022,.020,.040)),(.10*np.sqrt(r.uniform())*np.sin(a*2.4),.025+.012*(i%3),.10*np.sqrt(r.uniform())*np.cos(a*2.4)),(0,a*50,0)) for i,a in enumerate(range(26))]),None,GQ['gold']*0+np.clip(FQ['roast']*.55,0,255).astype(np.uint8),'gloss','date')]
    def cloth():
        f=lambda u,v:(-1.+2*u,-.004+.004*np.sin(u*40)*np.sin(v*30),-1.9+3.8*v);return (grid(f,60,60),None,FQ['cloth'],'x','cloth')
    BC=camera(0,44,232,(0,.03,.02));its=[at(platter(yaw=25,s=.86),-.27,-.36),at(bowl(s=1.05),.33,-.30),at(rice,-.31,.36),at(fr,.32,.40),at(dt,.02,.02)]
    d=render(sum(its,[])+[cloth()],BC,aon=22,aol=.2,edge=.014);o['buffet']=keep(d);o['bpos']=[tuple(map(float,proj(BC,np.array([x,.08,z]))[:2])) for x,z in((-.27,-.36),(.33,-.30),(-.31,.36),(.32,.40))]
    # macro: inside the salad
    c,m,k=salad(120,9,.34,.030);d=render([(m,None,FQ['mayo'],'mayo','mayo'),(c,None,FQ['pot'],'mayo','potato'),(k,None,FQ['chive'],'gloss','chive')],camera(10,62,1150,(0,.05,0)),aon=24,aol=.05,edge=.006);o['macro']=keep(d)
    dump('food',o);show([(o[k]['im'],o[k]['m']) for k in('bird','bowl','buffet','macro')],'/tmp/gl/food.png',1)
B['food']=food
def tools():
    o={}
    dome=[(lathe([(.232,0),(.236,.006),(.228,.012)]+[(.222*np.cos(q),.014+.182*np.sin(q)) for q in np.linspace(0,np.pi/2,40)],90),None,FQ['sil'],'gloss','dome'),(cat(cyl((0,.19,0),(0,.215,0),.012),ball((0,.228,0),(.024,.018,.024))),None,GQ['gold'],'gloss','knob')]
    m,Jn=norm(*hand({2:(30,34,20),3:(31,35,20),4:(32,36,20),5:(33,37,20),1:(30,34,24)},{2:4,3:1,4:-2,5:-5,1:-14}))
    s=.175;tip=np.mean([Jn[f][3] for f in(1,2,3)],0);RR=(180,0,0)
    v=(np.asarray(m.vertices)-tip)*s@rot(*RR).T@rot(-16,160,0).T+np.array([.022,.222,.045]);h=trimesh.Trimesh(v,m.faces[np.asarray(m.vertices)[m.faces][:,:,1].min(1)>-.75],process=False)
    a_=np.linspace(0,2*np.pi,40,endpoint=False);arm=np.asarray(m.vertices);R_=[]
    for y in np.linspace(-.45,-3.6,14):
        q=arm[np.abs(arm[:,1]-max(y,-1.6))<.12];cc=(q.max(0)+q.min(0))/2;ex=(q.max(0)-q.min(0))/2;f=.10+.02*np.sin(a_*5+y*6);R_.append(np.stack([cc[0]+(ex[0]+f)*np.sin(a_),np.full(40,y),cc[2]+(ex[2]+f)*np.cos(a_)],1))
    sl=loft(R_);slv=(trimesh.Trimesh((np.asarray(sl.vertices)-tip)*s@rot(*RR).T@rot(-16,160,0).T+np.array([.022,.222,.045]),sl.faces,process=False),None,GQ['kan'],'cloth','sleeve')
    hc=(h,None,FQ['glove'],'skin','glove');C_=camera(0,34,560,(0,.20,0))
    o['lid']=keep(render(dome+[hc,slv],C_,w=300,h=400,aon=20,aol=.1,edge=.010));o['lid0']=tuple(map(float,proj(C_,np.array([0.,0.,0.]),300,400)[:2]))
    L_=[salad(11,5+i,.043,.0135) for i in range(6)];hh_=[.004+.016*i for i in range(6)];jar=[(cat(*[mv(l[0],(0,q,0),(0,60*i,0)) for i,(l,q) in enumerate(zip(L_,hh_))]),None,FQ['pot'],'mayo','potato'),(lathe([(0,.004),(.040,.004),(.044,.012),(.044,.090),(0,.110)],60),None,FQ['mayo'],'mayo','mayo'),(cat(*[mv(l[2],(0,q,0),(0,60*i,0)) for i,(l,q) in enumerate(zip(L_,hh_))]),None,FQ['chive'],'gloss','chive')]
    lidj=[(lathe([(0,.168),(.058,.168),(.064,.164),(.064,.136),(.060,.134)],60),None,FQ['glove'],'gloss','jlid')]
    CJ=camera(0,12,1050,(0,.085,0));o['jar']=keep(render(jar,CJ,w=200,h=260,aon=18,aol=.05,edge=.006));o['jlid']=keep(render(lidj,CJ,w=200,h=260,aon=10,aol=.05,edge=.006))
    dump('tools',o);show([(o[k]['im'],o[k]['m']) for k in('lid','jar','jlid')],'/tmp/gl/tools.png',2)
B['tools']=tools
def small():
    o={}
    for z in(1.,1.35,1.8,2.5,3.4):
        ppm=35*z;C_=camera(0,33,ppm,(0,-.30,0));w=int(74*z);h=int(62*z);T_=[table(-.45,.80,0,0),dallah(0,-.45,-.05,1.9,150)]
        T_[0]=(lambda m:(trimesh.Trimesh(np.where((np.asarray(m[0].vertices)[:,1:2]<-.47)&(np.arange(3)[None]==1),-.45+(np.asarray(m[0].vertices)+.45)*.55,np.asarray(m[0].vertices)),m[0].faces,process=False),)+m[1:])(T_[0])
        for i in range(10):
            a=np.radians(18+36*i);T_.append(P_china(plate(.58*np.cos(a),-.45,.58*np.sin(a),.115)))
        for i,(x,zz) in enumerate(((-.27,-.02),(.27,.05))):
            if i==0:T_+=[(mv(m,(0,0,0)),None if r is None else r,c,s,n) for m,r,c,s,n in platter(x,-.45,zz,.62,30)]
            else:T_+=[(mv(m,(0,0,0)),r,c,s,n) for m,r,c,s,n in bowl(x,-.45,zz,.95,30)]
        d=render(T_,C_,w=w,h=h,aon=12,aol=.2,edge=.035/z**.5);o[z]=dict(im=d['im'],m=d['m'],c=tuple(map(float,proj(C_,np.array([0,-.86,0.]),w,h)[:2])))
    dump('small',o);show([(o[k]['im'],o[k]['m']) for k in o],'/tmp/gl/small.png',2)
B['small']=small
def micro():
    G=FQ['sil'];W=GQ['kan'];K=GQ['ink'];P=[(rbox(-.17,.17,0,.05,-.16,.20,.02,4),None,K,'gloss','base'),(cat(rbox(-.05,.05,.04,.46,-.15,-.06,.02,4),rbox(-.045,.045,.40,.50,-.15,.08,.02,4)),None,W,'gloss','arm'),(rbox(-.12,.12,.20,.225,-.09,.15,.008,3),None,K,'gloss','stage')]
    P+=[(cat(cyl((0,.34,.055),(0,.56,.055),.038,30),cyl((0,.27,.055),(0,.35,.055),.020,24),cyl((.02,.29,.075),(.045,.35,.085),.015,20)),None,G,'gloss','tube'),(cat(cyl((0,.55,.055),(0,.63,.055),.030,30)),None,K,'gloss','eye'),(cat(cyl((.05,.16,-.10),(.085,.16,-.10),.035,30),cyl((-.085,.16,-.10),(-.05,.16,-.10),.035,30)),None,G,'gloss','knob'),(BX(-.05,.05,.225,.231,.02,.10),None,FQ['glove'],'gloss','slide')]
    r=np.random.default_rng(3);px,pz=.30,.10;P+=[P_china(lathe([(0,.004),(.105,.004),(.112,.03),(.108,.03),(.102,.012),(0,.012)],60)) and (mv(lathe([(0,.004),(.105,.004),(.112,.03),(.108,.03),(.102,.012),(0,.012)],60),(px,0,pz)),None,FQ['cloth'],'gloss','dish'),(mv(lathe([(0,.016),(.101,.015)],60),(px,0,pz)),None,FQ['lem'],'gloss','agar'),(cat(*[ball((px+.085*np.sqrt(r.uniform())*np.sin(a),.017,pz+.085*np.sqrt(r.uniform())*np.cos(a)),(.008,.005,.008)) for a in r.uniform(0,6.28,16)]),None,FQ['mayo'],'gloss','col')]
    d=render(P,camera(-28,16,440,(.08,.27,.02)),w=300,h=360,aon=20,aol=.15,edge=.012);pickle.dump(keep(d),open(A_+'micro.pkl','wb'));show([(d['im'],d['m'])],'/tmp/gl/micro.png',2);print('micro')
B['micro']=micro
if __name__=='__main__':
    for k in(sys.argv[1:] or B):B[k]()
