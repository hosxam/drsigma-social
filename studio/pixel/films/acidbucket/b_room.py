"""her bedroom in morning light: rose wall, arched window, indigo quilt, red enamel bucket on the boards (woman always clothed, scarf on)"""
from ward import *
A_='/home/claude/px/vid/acidbucket/a/'
G_=dict(rose=hx('1c0c18 321628 4c2238 683248 844656 9e5c66 b67678 cc928e deb0a8 eed0c6 fbece4'),dado=hx('1a0a1a 2c122a 421c3a 5a2a4c 743c5e 8c5270 a46c84 ba8a9c d0aab6 e4cad2 f6e8ec'),pine=hx('200c06 3a180c 562814 743c1e 925228 ac6a38 c4864e d8a26c e8be90 f4dab8 fdf2e0'),
 teal=hx('04161a 08262c 0e3a42 16525a 226c72 34868a 50a0a0 78bab6 a4d4cc ccebe4 f0faf6'),lil=hx('2a2a48 40406a 585a88 7276a2 8c92b8 a4accc bac2dc ced6ea e0e6f4 f0f4fb ffffff'),ind=hx('05061a 0a0d2c 111644 1a2160 262f7c 364294 4a58aa 6472bc 8490cc aab4de d4daf0'),
 white=PL_['linen'],pil=hx('4a4a66 66688a 8486a6 a0a4be b8bcd2 cccfe0 dcdfea e9ebf3 f5f6fa ffffff ffffff'),red=hx('26040a 460812 6c0e1a 941824 ba2630 d83c3c ee5c50 fa8470 ffae98 ffd8c8 fff4ec'),enam=hx('3a4258 566078 748098 929eb2 aebac8 c6d0da dae2e8 eaf0f3 f8fafb ffffff ffffff'),steel=hx('20242e 363c48 505866 6c7684 8a94a0 a6b0ba c0c8d0 d8dee2 ecf0f2 ffffff ffffff'),leaf=hx('04160e 082818 0e3e24 185832 267442 3a9054 56aa68 7cc284 a4d6a4 ccead0 f0faf0'))
X=XW_;wx=lambda a,b,y0,y1,z0,z1:BX(X+a,X+b,y0,y1,z0,z1)
AZ_,AR,AY0,AY1=.16,.36,.42,1.02                    # arched window: centre z, radius, sill, spring line
def room_():
    P=[(cat(*[BX(-6,X,FL_-.05,FL_,z,z+.134) for z in np.arange(-3.,3.,.142)]),None,G_['pine'],'wood3','floor'),(BX(-6,X,FL_-.08,FL_-.02,-3,3),None,P2['dark'],'x','gap')]
    # wall with an arched hole : strips
    n=36;S=[wx(0,.08,.30,3.,-3,AZ_-AR),wx(0,.08,.30,3.,AZ_+AR,3),wx(0,.08,.30,AY0,AZ_-AR,AZ_+AR)]
    for i in range(n):
        a,b=-1+2*i/n,-1+2*(i+1)/n;m=(a+b)/2;S.append(wx(0,.08,AY1+AR*math.sqrt(1-m*m),3.,AZ_+a*AR,AZ_+b*AR))
    P.append((cat(*S),None,G_['rose'],'wall','wall'));P.append((wx(0,.08,FL_,.30,-3,3),None,G_['dado'],'wall','dado'))
    P.append((cat(wx(-.03,0,.26,.31,-3,3),wx(-.02,0,FL_,FL_+.11,-3,3)),None,G_['white'],'x','trim'))
    th=np.linspace(0,math.pi,40);ar=[cyl((X-.005,AY1+(AR+.02)*math.sin(p),AZ_+(AR+.02)*math.cos(p)),(X-.005,AY1+(AR+.02)*math.sin(q),AZ_+(AR+.02)*math.cos(q)),.028,10) for p,q in zip(th,th[1:])]
    P.append((cat(*ar,wx(-.03,.03,AY0,AY1,AZ_-AR-.045,AZ_-AR),wx(-.03,.03,AY0,AY1,AZ_+AR,AZ_+AR+.045),wx(-.13,.04,AY0-.05,AY0,AZ_-AR-.10,AZ_+AR+.10),wx(.03,.05,AY0,AY1+AR,AZ_-.013,AZ_+.013),wx(.03,.05,AY1-.014,AY1+.014,AZ_-AR,AZ_+AR),wx(.03,.05,.74,.766,AZ_-AR,AZ_+AR)),None,G_['white'],'x','wf'))
    P.append((wx(.075,.08,AY0-.02,AY1+AR+.03,AZ_-AR-.03,AZ_+AR+.03),None,G_['white'],'x','tsky'))
    P.append((lathe([(.001,0),(.045,0),(.065,.11),(.070,.11),(.055,.10),(.001,.10)],26,None,(X-.075,AY0,AZ_+.24)),None,G_['teal'],'gloss','pot'));r=np.random.default_rng(3);lv=[]
    for i in range(15):
        a=r.uniform(0,6.28);L=r.uniform(.13,.27)
        def f(u,v,a=a,L=L):s=(v-.5)*.055*np.sin(np.pi*min(1,u*.95+.05));q=u*L;return (X-.09+q*.45*np.cos(a)-s*np.sin(a),AY0+.10+.24*np.sin(u*2.3)*L/.2-.05*u*u,AZ_+.24+q*np.sin(a)+s*np.cos(a))
        lv.append(grid(f,9,4))
    P.append((cat(*lv),None,G_['leaf'],'x','leaf'))
    # oval mirror-less picture: three small frames
    for k,(z,y,h) in enumerate(((-.62,1.10,.13),(-.98,1.22,.10))):P.append((cat(wx(-.03,0,y-h-.025,y+h+.025,z-h*.8-.025,z+h*.8+.025)),None,G_['pine'],'x','fr'));P.append((wx(-.034,-.03,y-h,y+h,z-h*.8,z+h*.8),None,(G_['teal'],G_['dado'])[k],'x','pic'));P.append((cat(*[ball((X-.036,y+h*.45*math.cos(j*1.05),z+h*.38*math.sin(j*1.05)),(.004,h*.30,h*.24)) for j in range(6)]),None,(G_['pil'],G_['rose'])[k],'x','flo'))
    return P
def bed_():
    W=W_-.04;m=rbox(-W,W,MT-.15,MT,-1.02,1.06,.05,5);m=trimesh.Trimesh(m.vertices,m.faces,process=False);P=[(m,None,G_['white'],'x','matt')]
    P.append((cat(rbox(-W-.03,W+.03,FL_+.10,MT-.14,-1.06,1.10,.02,2),*[rbox(sx*(W-.03)-.035,sx*(W-.03)+.035,FL_,FL_+.12,z-.035,z+.035,.01,2) for sx in(-1,1) for z in(-.95,1.0)]),None,G_['pine'],'wood3','frame'))
    hb=[];n=26
    for i in range(n):
        a,b=-1+2*i/n,-1+2*(i+1)/n;q=(a+b)/2;hb.append(BX(a*(W+.06),b*(W+.06)+.001,FL_+.05,.42+.17*math.sqrt(max(0,1-q*q)),-1.16,-1.09))
    P.append((cat(*hb),None,G_['pine'],'wood3','head'))
    # a pile of pillows for her back
    def pil(x0,x1,z0,z1,y0,h,tilt,cy,cz):
        g=[]
        for s in(1,-1):
            def f(u,v):e=max(0,(1-abs(2*u-1)**4)*(1-abs(2*v-1)**4))**.5;return (lp(x0,x1,u),y0+s*h*e+.004*math.sin(u*31+v*17),lp(z0,z1,v))
            g.append(grid(f,46,36))
        q=cat(*g);v=np.asarray(q.vertices)-np.array([0,cy,cz]);a=math.radians(tilt);v=np.stack([v[:,0],v[:,1]*math.cos(a)-v[:,2]*math.sin(a),v[:,1]*math.sin(a)+v[:,2]*math.cos(a)],1)+np.array([0,cy,cz]);return trimesh.Trimesh(v,q.faces,process=False)
    P.append((pil(-.46,.46,-1.08,-.42,MT+.10,.11,0,0,0),None,G_['teal'],'x','pl1'));P.append((pil(-.44,.44,-1.02,-.36,MT+.13,.10,36,MT+.13,-.40),None,G_['pil'],'x','pl2'));P.append((pil(-.38,.38,-1.10,-.62,MT+.24,.075,46,MT+.16,-.44),None,G_['pil'],'x','pl3'))
    return P
def lady(P,z0=-.03,seed=0.):
    P=dict(dict(sc=.97,sx=.88),**P);R=[]
    for m,v,p,s,n in her(P):R.append((m,v,G_['teal'] if n=='hijab' else G_['lil'] if n in('m_slv','top') else p,s,n))
    R.append(bibm(P,G_['teal'],'bib'))
    for q in quilt1(P,z0,seed):R.append((q[0],q[1],G_['ind'] if q[4]=='quilt' else G_['white'],q[3],q[4]))
    m=RAW['h_trou'];v=np.asarray(m.vertices,float);n=np.asarray(m.vertex_normals);R.append((trimesh.Trimesh(poser(P)(v+n*.014,'h_trou'),m.faces,process=False),v,G_['lil'],'cloth','top'));return R
BC=np.array([-.80,FL_,-.22]);BR0,BR1,BH=.125,.185,.30
def bucket(c=BC,s=1.,ha=0.):
    pr=[(.001,.012),(BR0-.004,.012),(BR0,0),(BR0+.004,.004),(BR1,BH),(BR1+.010,BH+.004),(BR1+.010,BH+.014),(BR1-.002,BH+.012)];ins=[(BR1-.004,BH+.010),(BR0-.004,.020),(.001,.020)]
    L=lambda q:lathe([(r*s,y*s) for r,y in q],64,None,c);P=[(L(pr[:5]),None,G_['red'],'gloss','bk'),(L(pr[4:]),None,G_['ind'],'gloss','rim'),(L(ins),None,G_['enam'],'gloss','bin')]
    # handle: folded down to the front, ears
    t=np.linspace(0,math.pi,30);h=[]
    for a in t:
        x=math.cos(a)*(BR1+.018);y=BH-.03;q=math.sin(a)*(BR1+.03);h.append(np.array([q*-math.cos(ha),y+q*math.sin(ha),x])*s+np.array(c))
    P.append((cat(*[cyl(a,b,.006*s,8) for a,b in zip(h,h[1:])],*[ball(np.array([0,BH-.03,sg*(BR1+.012)])*s+np.array(c),np.array([.018,.022,.010])*s) for sg in(-1,1)]),None,G_['steel'],'gloss','hdl'))
    return P
RP=dict(root=(0,.055,-.12),rroot=(-80,0,0),hipL=(-8,0,-3),hipR=(-8,0,3),waist=(36,0,0),neck=(10,-34,4),shR=(6,0,13),elR=(-16,0,0),shL=(6,0,-17),elL=(-12,0,0))
UPR=dict(shR=(-74,0,16),elR=(-34,0,0))
CW=camera(62,19,205,(.0,.16,-.20));CB=camera(62,33,560,(BC[0],FL_+.16,BC[2]));CP=camera(62,17,330,(.10,.40,-.50));CA=camera(62,17,250,(.05,.40,-.22))
GL=lambda :(tuple(BC+np.array([-.02,.42,.0])),.55,.35)
PLS=[((-2.2,2.4,.6),2.6,.35),((X-.25,1.20,.25),1.6,.18),GL()]
def lay(d,cam):
    e=d['e'];o={}
    for k,L,c,amb in(('f',d['PL'][0]*1.35,(.64,.60,.64),(.40,.36,.44)),('s',d['PL'][1]*1.7,(1.10,.80,.52),(0,0,0)),('g',d['PL'][2]*1.5,(.62,1.05,.16),(0,0,0))):
        a=pal_(d,.18+.66*d['v']+.24*np.minimum(L,1))*(np.array(amb)+q8(np.minimum(L,1.25))*np.array(c));a[e]=a[e]*.1+(np.array([10,5,14]) if k=='f' else 0);o[k]=np.clip(a,0,255).astype(np.uint8)
    nm=np.array(d['names']+['']);p=nm[d['pid']];o['sky']=(p=='tsky')|~d['m'];o['bin']=p=='bin';o['bk']=np.isin(p,['bk','rim','bin','hdl']);o['hdl']=np.isin(p,['hdl','rim','bk']);o['her']=np.isin(p,['fskin','hijab','h_skinc','m_slv','top','bib','quilt','hem']);o['face']=p=='fskin'
    c=proj(cam,np.array([BC,BC+[0,BH,0],BC+[0,0,1.]]));o['bc']=c;th=np.linspace(0,2*np.pi,72,endpoint=False);o['rings']=[proj(cam,BC+np.stack([(lp(BR0,BR1,h)-.004)*np.cos(th),np.full(72,BH*h+.01),(lp(BR0,BR1,h)-.004)*np.sin(th)],1))[:,:2].astype(np.float32) for h in np.linspace(.06,.97,24)]
    q=np.array([(X+.05,AY1+AR,AZ_-AR),(X+.05,AY0,AZ_+AR)]);o['win']=proj(cam,q)[:,:2];return o
def shot_(ps,cam,ao,**kw):
    d=render(ps,cam,aon=ao,aol=.3,edge=.02*205/cam['ppm'] if cam['ppm']>400 else .02,pls=PLS)
    if 'fskin' in d['names']:paint(d,**dict(dict(o=.62,mouth=0.,brow=-.5,who='fskin',bd=False,gaze=0.,gy=0.),**kw))
    return lay(d,cam)
def fv(o,w=(1,.8,.6)):return np.clip(o['f']*float(w[0])+o['s']*float(w[1])+o['g']*float(w[2]),0,255).astype(np.uint8)
if __name__=='__main__':
    A=sys.argv[1:];q='q' in A;ao=3 if q else 11;B=room_()+bed_()
    def save(n,L):
        if not q:pickle.dump(L,open(A_+n+'.pkl','wb'))
        cv2.imwrite(HERE+'t/'+n+'.png',cv2.resize(np.concatenate([fv(o) for o in L],1)[...,::-1],None,fx=1.6,fy=1.6,interpolation=0));print(n,round(time.time()-t0,1),flush=True)
    L_=lady(RP)
    if 'wide' in A:save('wide',[shot_(B+L_+(bucket() if b else []),CW,ao,**kw) for b,kw in(((1,{}),) if q else ((1,{}),(0,{}),(1,dict(o=.08)),(1,dict(o=1.,brow=.15,mouth=0.)),(0,dict(o=1.,brow=.15))))])
    if 'buck' in A:save('buck',[shot_(B+L_+(bucket() if b else []),CB,ao) for b in((1,) if q else (1,0))])
    if 'arm' in A:
        o=[]
        for k in((0,1) if q else np.linspace(0,1,7)):P=dict(RP,shR=tuple(lp(np.array(RP['shR'],float),np.array(UPR['shR'],float),k)),elR=tuple(lp(np.array(RP['elR'],float),np.array(UPR['elR'],float),k)));o.append(shot_(B+lady(P)+bucket(),CA,ao,o=lp(.35,.7,k)))
        save('arm',o)
