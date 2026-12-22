from geo import *
t0=time.time()
def dump(n,o):pickle.dump(o,open(A_+n+'.pkl','wb'));print(n,round(time.time()-t0,1),flush=True)
def beam(cam,z,sun=SUN,n=48,w=300,h=520):
    """how much lit air each view ray crosses, in three depth slabs"""
    X,Y=np.meshgrid((np.arange(w)+.5-w/2)/cam['ppm'],-(np.arange(h)+.5-h/2)/cam['ppm']);o=[]
    Z=np.linspace(-1.5,1.9,n)
    zz=np.where(z>-50,z,9.) ;zz=np.where(z>-50,z,-9.)
    acc=[np.zeros((h,w)) for _ in range(3)]
    for i,q in enumerate(Z):
        P=np.stack([X,Y,np.full_like(X,q)],-1)@cam['R']+cam['c'];k=inbeam(P,sun)&(q>zz)&(P[...,0]>XW)&(P[...,0]<1.9)&(P[...,1]>FL)&(P[...,2]>ZB)&(P[...,2]<1.2);acc[min(2,i*3//n)]+=k
    return [np.clip(a/n*3.4/.9,0,1).astype(np.float32) for a in acc]
def sky(cam,im,m,k=0.,w=300,h=520):
    X,Y=X2,Y2=np.meshgrid(np.arange(w),np.arange(h));o=im.copy();q=proj(cam,np.array([(XW-.09,y,z) for y in(WIN[2]-.06,WIN[3]+.06) for z in(WIN[0]-.1,WIN[1]+.1)]));k_=np.zeros((h,w),np.uint8);cv2.fillConvexPoly(k_,cv2.convexHull(q[:,:2].astype(np.int32)),1)
    v=np.clip(.92-.55*(q[:,1].max()-Y)/np.ptp(q[:,1])+.05*vn(np.stack([X/40.,Y/14.,0*X],-1),1.,3)*2,0,.99);P1=hx('4a4a86 7a5c96 b0708e e08c78 f6b070 ffd486 fff0b8');b=np.tile(B8,(h//8+1,w//8+1))[:h,:w];s_=P1[np.clip((v*7+b*.9).astype(int),0,6)]
    o[~m]=(10,10,22);j=(~m)&(k_>0);o[j]=(s_*np.array([1,1-.18*k,1-.10*k]))[j];return o
def pack(d,cam,sun=SUN,amb=(.52,.55,.78),key=(1.30,1.06,.74),k=0.):
    return dict(im=sky(cam,light(d,sun=sun,amb=amb,key=key),d['m'],k),z=d['z'].astype(np.float32),b=beam(cam,d['z'],sun))
CORR=lambda:[(BX(-1.2,1.9,FL,.75,-2.45,-2.40),None,Q['ivory'],'wall','cw')]
WS=lambda cam,h:(lambda ls:ls)([])
B={}
def rooms():
    d=render(waiting(),MD,shadow=SUN,aol=.5,aon=28);dump('roomM',pack(d,MD))
    d=render(waiting(dr=False)+CORR(),WD,shadow=SUN,aol=.5,aon=28);r=pack(d,WD);r['doors']=[]
    for i in range(7):
        a,b,g=door(-84*i/6*-1);q=render([(a,None,Q['wood'],'wood','door'),(b,None,Q['steel'],'gloss','handle'),(g,None,Q['jean'],'gloss','glass')],WD);r['doors'].append(crop(LITE(q)))
    dump('roomW',r)
B['rooms']=rooms
def suns(i,n=10):
    k=i/(n-1);return np.array([.80,lp(-.95,-.50,k),lp(-.10,.22,k)]),k
def lapse():
    o=[]
    for i in range(10):
        s,k=suns(i);d=render(waiting(),WD,shadow=s,aol=.5,aon=14);o.append(dict(pack(d,WD,s,amb=(lp(.52,.42,k),lp(.55,.42,k),lp(.78,.74,k)),key=(1.30,lp(1.06,.86,k),lp(.74,.60,k)),k=k),sun=s))
    dump('lapse',o)
B['lapse']=lapse
G_=lambda P,cam,**f:crop(LITE(faceit(render(girl(P),cam),red=1,**f)))
M_=lambda P,cam,**f:crop(LITE(faceit(render(man(dict(P,sx=.93)),cam),**f)))
def men():
    KF=[(0,MST),(.30,MDROP),(.62,MSQ),(1,MSIT)];o={}
    o['drop']=[M_(seq(KF,q),MD) for q in np.linspace(0,1,13)]
    o['sit']=[M_(mix(MSIT,dict(MSIT,waist=(-3,0,0),neck=(10,0,0),shL=(-22,0,-9),shR=(-22,0,9)),k),MD,mouth=.0,open_=op) for k,op in((0,1),(.33,1),(.66,1),(1,1),(0,0))]
    o['back']=[M_(dict(WALKM(i/8),rroot=(0,90,0),root=(CHX+.30,0,HZ)),MD) for i in range(8)]
    o['look']=[M_(dict(MSIT,neck=(4,a,0)),MD) for a in(-14,-30,-46)]
    o['sitW']=[M_(MSIT,WD)]
    dump('men',o)
B['men']=men
def girls():
    o={};CG=dict(GSIT,waist=(20,0,0),neck=(18,-14,0),shL=(-26,0,-4),shR=(-26,0,4))
    sw=lambda q:dict(GSIT,knL=(66+9*math.sin(6.28*q),0,0),knR=(58-9*math.sin(6.28*q),0,0),neck=(6+2*math.sin(6.28*q),-20,3*math.cos(6.28*q)))
    o['sit']=[G_(sw(i/6),MD,open_=1) for i in range(6)];o['cough']=[G_(mix(GSIT,CG,k),MD,mouth=m,open_=e) for k,m,e in((.25,.3,1),(.7,1,0),(1,1,0),(.8,.7,0),(.4,.2,1))]
    f=lambda P,cam:crop(LITE(faceit(render(mother(P),cam),who='fskin')));MO=dict(STAND,root=(CHX+.10,-.045,-.34),rroot=(0,48,0),neck=(14,0,0),shR=(-8,0,14),elR=(-20,0,0))
    o['mom']=[f(dict(MO,neck=(14+a,b,0),waist=(1.2*c,0,0)),MD) for a,b,c in((0,0,0),(2,2,.6),(3,4,1),(2,2,.6))]
    dump('girlM',o)
    o=dict(g=[],m=[],gu=[],mu=[])
    for i in range(8):
        w_=WALKM(i/8);wm={k:v for k,v in w_.items() if k[:2] in('sh','el')};wm['shR']=(-16,0,10)
        for nm,ry in(('',112),('u',160)):
            gw=dict(w_,rroot=(0,ry,0),root=(0,FL+.915*.62+.012*abs(math.sin(6.28*i/8)),0),shL=(-34,0,-16),elL=(-10,0,0));o['g'+nm].append(crop(LITE(faceit(render(girl(gw)+[skirt(gw,i/8)],WD),red=1))));o['m'+nm].append(f(dict(wm,rroot=(0,ry,0),neck=(12,0,0),root=(0,FL+.86*.95+.01*abs(math.sin(6.28*i/8)),0)),WD) if 0 else crop(LITE(faceit(render(mother(dict(wm,rroot=(0,ry,0),neck=(12,0,0),root=(0,FL+.86*.95+.01*abs(math.sin(6.28*i/8)),0)),i/8,1.),WD),who='fskin'))))
    dump('walk',o)
B['girls']=girls
def isos():
    A1=(.86,.95,.98);o={};nl=lambda d:light(d,lit=np.zeros_like(d['m']),amb=A1)
    d=render(iso(dr=False),IS,aol=.5,aon=28);im=nl(d);im[~d['m']]=(10,10,22);o['room']=dict(im=im,z=d['z'].astype(np.float32));o['door']=[]
    full=iso();dr_=[p for p in full if p[4] in('door','handle','glass')]
    for i in range(7):
        ps=[p for p in iso(-88*i/6) if p[4] in('door','handle','glass')];q=render(ps,IS);q=LITE(q);q['im']=(q['im']*np.array(A1)).astype(np.uint8);o['door'].append(crop(q))
    f=lambda P,m_,c=girl:(lambda q:crop(q))((lambda r:dict(LITE(r),im=(r['im']*np.array(A1)*1.12).clip(0,255).astype(np.uint8)))(maskit(faceit(render(c(P),IS),red=c is girl),m_)))
    GB=dict(GSIT,rroot=(0,14,0),root=(.62,-.36+.055,-.22),neck=(4,0,0));o['g']=[f(dict(GB,knL=(66+8*s,0,0),knR=(62-8*s,0,0),neck=(4+s,3*s,0)),Q['mint']) for s in(-1,0,1,0)]
    N0=dict(STAND,rroot=(0,64,0),root=(-.08,0,.10),neck=(14,0,0),shL=(-30,0,-10),elL=(-46,0,0));o['n']=[f(dict(N0,neck=(14+2*s,0,0),shL=(-30-4*s,0,-10)),Q['white'],nurseman) for s in(-1,0,1,0)]
    dump('iso',o)
def nurseman(P):return man(dict(P,sx=.93),'scrub','scrub')
B['isos']=isos
def ten():
    TC=camera(0,4,56,(0,-.02,0));o=[]
    S=dict(shL=(2,0,-15),shR=(2,0,15),elL=(-12,0,0),elR=(-12,0,0))
    W_=[lambda:man(dict(S,sx=.93)),lambda:mother(dict(S,root=(0,-.05,0))),lambda:man(dict(S,sx=.9,sc=.96),'mint','legg'),lambda:girl(dict(S,root=(0,-.34,0))),lambda:man(dict(S,sx=.95),'coral','jean',hair='steel'),lambda:nurseman(S),lambda:mother(dict(S,root=(0,-.05,0))),lambda:man(dict(S,sx=.86,sc=.80,root=(0,-.18,0)),'leaf','jean'),lambda:man(dict(S,sx=.93),'violet','legg'),lambda:man(dict(S,sx=.95,sc=.98),'ivory','wood')]
    rec=[None]*6+[('ivory','violet','terra','leaf')]+[None]*3
    for i,g in enumerate(W_):
        ps=g()
        if i==6:ps=[(a,b,Q['violet'] if n=='hijab' else Q['mint'] if n in('robe','m_slv') else c,s,n) for a,b,c,s,n in ps]
        d=faceit(render(ps,TC,w=60,h=116),who='fskin' if i in(1,6) else 'skin');o.append(dict(im=d['im'],m=d['m'],v=(d['im']@np.array([.3,.59,.11])).astype(np.uint8)))
    dump('ten',o)
B['ten']=ten
if __name__=='__main__':
    for k in(sys.argv[1:] or B):B[k]()
