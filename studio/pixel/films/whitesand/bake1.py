from place import *
t0=time.time()
def dump(n,o):pickle.dump(o,open(A_+n+'.pkl','wb'));print(n,round(time.time()-t0,1),flush=True)
AO=14
def LT(d,k=None):
    o=dict(im=light(d,amb=AMB,key=KEY),m=d['m'],z=d['z'].astype(np.float32));return o
def sp(parts,cam,fx=None,**f):
    d=faceit(render(parts,cam,aon=AO),**f)
    if fx:d=fx(d)
    d['sh'][:]=0;return crop(LT(d))       # people stand in the shade side of the beam: flat ambient
def torch(a,b,on=1):
    a,b=np.array(a),np.array(b);u=(b-a)/np.linalg.norm(b-a);return [(cyl(a-u*.05,a+u*.075,.011,14),None,Q['steel'],'gloss','torch'),(cyl(a+u*.075,a+u*.10,.015,14),None,Q['shirt'],'gloss','lamp')]
WK=lambda q,**k:dict(WALKM(q),**k)
def rooms():
    d=render(waiting(),WC,shadow=SUN,aol=.5,aon=26);r=LT(d);k=~d['m'];r['im'][k]=sea(WC)[k];poster(r['im'],WC,.66,1.30,.26,.72,ZB+.02,art_boat(),d['pid']==d['names'].index('poster'));dump('roomW',r)
    d=render(exam(),EC,shadow=SUN,aol=.5,aon=26);e=LT(d);poster(e['im'],EC,-1.12,-.50,.55,1.15,ZB+.02,art_height(),d['pid']==d['names'].index('poster'));k=~d['m'];w=cv2.resize(cv2.resize(r['im'][120:420,40:260],(44,60),interpolation=cv2.INTER_AREA),(300,520),interpolation=1);w=(np.floor(w/24+np.tile(B8,(66,38))[:520,:300,None]*.8)*24).clip(0,255).astype(np.uint8);e['im'][k]=w[k];e['doors']=[crop(LT(q)) if q['m'].any() else None for q in(render(edoor(a),EC,aon=AO) for a in(78,66,52,38,24,11,0))];dump('roomE',e)
def wpeople():
    o={}
    o['dad']=[sp(man(dict(DADF,neck=(8+a,b,0),waist=(-4+c,0,0)),'navy','steel'),WC,beard) for a,b,c in((0,0,0),(1,2,.6),(2,3,1.2))]
    b=lambda n,w,s,**f:sp(kid(dict(BOYF,neck=n,waist=w,shL=(s,0,-10),shR=(s,0,10))),WC,red=1,**f)
    o['boy']=[b((4+x,y,0),(0,0,0),-10) for x,y in((0,0),(1,3),(2,5),(1,2))];o['cough']=[b((10,0,0),(6,0,0),-14,mouth=.4),b((18,0,0),(14,0,0),-22,mouth=1,open_=0),b((22,0,0),(18,0,0),-26,mouth=1,open_=0),b((14,0,0),(10,0,0),-18,mouth=.6,open_=0),b((6,0,0),(3,0,0),-12)]
    o['mom']=[sp(seated(dict(MOMF,neck=(6+a,b,0),waist=(c,0,0)),'sand','plum'),WC,who='fskin') for a,b,c in((0,0,0),(1,-8,.6),(1,-18,1.2),(1,-26,1.))]
    o['kidL']=[sp(kid(dict(KL,neck=(n,y,0),waist=(w,0,0),knL=(62+k,0,0),knR=(70-k,0,0)),'coral','navy',puff=True),WC,red=1,mouth=m,open_=e) for n,y,w,k,m,e in((4,0,0,0,0,1),(4,4,0,8,0,1),(18,0,14,0,1,0),(10,0,7,0,.5,0))]
    o['kidR']=[sp(kid(dict(KR,neck=(n,y,0),waist=(w,0,0),knL=(62+k,0,0),knR=(70-k,0,0)),'lime','wine',hair='wood'),WC,red=1,mouth=m,open_=e) for n,y,w,k,m,e in((4,0,0,0,0,1),(6,-6,0,-8,0,1),(18,0,14,0,1,0),(10,0,7,0,.5,0))]
    dump('ppW',o)
    o=dict(d=[],b=[])
    for i in range(8):
        q=i/8;w=WK(q);o['d'].append(sp(man(dict(w,rroot=(0,80,0),root=(0,.01*abs(math.sin(6.28*q)),-.45),sx=.93,shR=(-4,0,16),elR=(-10,0,0)),'navy','steel'),WC,beard));o['b'].append(sp(kid(dict(w,rroot=(0,76,0),root=(0,FL+.915*.54+.01*abs(math.sin(6.28*q)),-.08),shL=(-20,0,-14))),WC,red=1))
    dump('walk',o)
DE=dict(LAP,rroot=(0,56,0),root=(-.66,-.30+.085,-.55),sx=.93);BE=dict(BOYF,rroot=(0,62,0),root=(-.44,-.30+.22,-.44))
D1=dict(rroot=(0,-66,0),root=(.38,0.,-.28),waist=(24,0,0),neck=(14,0,0),shR=(-60,0,14),elR=(-42,10,0),shL=(-22,0,-10),elL=(-40,-20,0))
D0=dict(D1,waist=(4,0,0),neck=(8,0,0),shR=(-16,0,14),elR=(-60,20,0),root=(.44,0,-.28))
DR0=dict(rroot=(0,196,0),root=(.40,0,-.62),waist=(8,0,0),neck=(4,0,0),shR=(-64,0,18),elR=(-22,0,0),shL=(-6,0,-13),elL=(-14,0,0));DR1=dict(DR0,root=(.44,0,-.80),waist=(14,0,0),shR=(-74,0,16),elR=(-6,0,0))
D2=dict(D0,rroot=(0,-50,0),shR=(-4,0,14),elR=(-20,0,0),shL=(-4,0,-14),elL=(-20,0,0),waist=(2,0,0),root=(.46,0,-.45))
def docp(P,to=None):
    p=woman(P,hands='glove')
    if to is not None:h=hand(P,-1);p+=torch(h,h+(np.array(to)-h)/np.linalg.norm(np.array(to)-h))
    return p
MB=None
def epeople():
    o={}
    o['dad']=[sp(man(dict(DE,neck=(6+a,b,0),waist=(-4+c,0,0)),'navy','steel'),EC,beard) for a,b,c in((0,0,0),(1,2,.6),(2,3,1.2))]
    o['boy']=[sp(kid(dict(BE,neck=(n,y,0))),EC,red=1,mouth=m) for n,y,m in((2,0,0),(-10,0,.5),(-14,0,1.3),(4,4,0))]
    H=np.array([-.36,.42,-.36]);o['doc']=[sp(docp(mix(D0,D1,k),H),EC,coat,who='fskin') for k in(0,.35,.7,1.,1.03)]
    o['shut']=[sp(docp(mix(DR0,DR1,k)),EC,coat,who='fskin') for k in(0,.25,.5,.75,1)];o['after']=[sp(docp(dict(D2,neck=(8+a,0,0))),EC,coat,who='fskin') for a in(0,2)]
    dump('ppE',o)
def stand():
    SC=camera(0,3,330,(0,-.42,0));P=dict(shL=(2,0,-8),shR=(2,0,8),elL=(-10,0,0),elR=(-10,0,0),root=(0,FL+.915*.62,0));o=[]
    for a in(0,1):
        d=render(kid(dict(P,neck=(0,3*a,0),shL=(2,0,-8-1.5*a),shR=(2,0,8+1.5*a)),shorts=True,sc=.62,tr='jean'),SC,aon=20,aol=.12);d=faceit(d,red=1);r=LT(dict(d,sh=np.zeros_like(d['sh'])));sk=d['pid']==0;A=d['A'];r['ry']=np.where(sk,A[...,1],-9).astype(np.float32);r['rn']=(vn(A,34,21)+.45*vn(A,72,22)).astype(np.float32);r['y']=np.where(d['m'],A[...,1],-9).astype(np.float32);o.append(r)
    dump('stand',o)
def ten():
    TC=camera(0,3,118,(0,.60,0));o=[];S=dict(shL=(2,0,-14),shR=(2,0,14),elL=(-12,0,0),elR=(-12,0,0),neck=(2,0,0));up=lambda s:dict(S,root=(0,.60-.70*s,0))
    W_=[lambda:woman(up(.95),'wine','plum'),lambda:man(dict(up(1.),sx=.93),'coral','jean'),lambda:kid(up(.72),'shirt','jean',sc=.72,puff=True),lambda:man(dict(up(1.),sx=.95),'leaf','jean',hair='steel'),lambda:woman(up(.95),'aqua','sand'),lambda:kid(up(.72),'lime','navy',sc=.72),lambda:man(dict(up(1.),sx=.9),'mint','jean',hair='wood'),lambda:woman(up(.95),'shirt','navy'),lambda:man(dict(up(1.),sx=.96),'violet','jean'),lambda:kid(up(.72),'coral','navy',sc=.72,hair='wood')]
    for i,g in enumerate(W_):
        d=faceit(render(g(),TC,w=62,h=62,aon=20),who='fskin' if i in(0,4,7) else 'skin')
        if i in(1,8):d=beard(d)
        im=d['im'];o.append(dict(im=im,m=d['m'],v=(im@np.array([.3,.59,.11])).astype(np.uint8)))
    dump('ten',o)
def comp(r,*ds):
    im=r['im'].copy();z=r['z'].copy()
    for d in ds:
        if d is None:continue
        x,y=d['o'];h,w=d['m'].shape;k=d['m']&(d['z']>z[y:y+h,x:x+w]);im[y:y+h,x:x+w][k]=d['im'][k];z[y:y+h,x:x+w][k]=d['z'][k]
    return im
B=dict(rooms=rooms,wpeople=wpeople,epeople=epeople,stand=stand,ten=ten)
if __name__=='__main__':
    for k in(sys.argv[1:] or B):B[k]()
    L=lambda n:pickle.load(open(A_+n+'.pkl','rb'));w,e,p,q,wk=L('roomW'),L('roomE'),L('ppW'),L('ppE'),L('walk')
    st=L('stand')[0];a=np.full((520,300,3),60,np.uint8);a[st['m']]=st['im'][st['m']];T=np.full((520,300,3),40,np.uint8)
    for i,d in enumerate(L('ten')):y,x=(i//4)*64,(i%4)*64;T[y:y+62,x:x+62][d['m']]=d['im'][d['m']]
    show([(comp(w,p['dad'][0],p['boy'][0],p['mom'][2],p['kidL'][0],p['kidR'][2]),None),(comp(w,p['mom'][2],wk['d'][1],wk['b'][3]),None),(comp(e,e['doors'][0],q['dad'][0],q['boy'][2],q['doc'][3]),None),(comp(e,e['doors'][3],q['dad'][0],q['boy'][0],q['shut'][2]),None),(a,None),(T,None)],'/home/claude/px/vid/whitesand/st2.png',1.6)
