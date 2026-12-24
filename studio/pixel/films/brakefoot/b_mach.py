"""the brake room inside her brain: folds of cortex, enamel machine panel, one big alarm gong, one hanging brake pedal, two feet"""
import sys;sys.path.insert(0,'/home/claude/px/vid/brakefoot')
from hbase import *
import time;t0=time.time();HERE='/home/claude/px/vid/brakefoot/'
G=dict(brain=hx('14060e 260c1a 3c142a 56203a 74304a 94485c b46472 ce868a e2aaa6 f2cec4 fff0e6'),enam=hx('03140f 06221a 0a3326 104736 185e48 24785c 389276 5aae94 88c8b2 b8e0d0 e8f8f0'),
 steel=hx('0c1018 181e2a 283040 3a4458 505c72 6a788e 8a98ac acb8c8 ccd6e0 e8eef4 ffffff'),brass=P2['brass'],red=hx('24040a 460812 700e1a 9c1622 c4242c de4238 f06a54 f89a80 fcc4b0 fee4d8 ffffff'),
 rub=hx('06060c 0c0c14 14141e 1e1e2a 2a2a38 383848 4a4a5c 606074 7c7c90 a0a0b2 cacad6'),white=hx('3a4058 565e78 767e98 969eb4 b4bccc ccd2de e0e4ec eff2f6 fafbfd ffffff ffffff'),
 sock=hx('1c1236 2e2050 45336e 5e498c 7a64aa 9680c2 b09cd6 c8b8e6 ded2f2 f0eafa ffffff'),em=hx('04180e 08281a 0e3e28 145838 1e744a 309060 4eac7a 78c69a a6deba d2f0da f2fcf4'),felt=hx('0a1430 122250 1c3472 284a96 3a64b6 5682ce 7aa2e0 a2c2ee c8dcf8 e6f0fc ffffff'),dark=P2['dark'])
PH=62;AS=rot(0,PH,0);ORG=np.array([-.12,.06,-.02])
asm=lambda m:trimesh.Trimesh(np.asarray(m.vertices)@AS.T+ORG,m.faces,process=False)
TL_=36;s35,c35=math.sin(math.radians(TL_)),math.cos(math.radians(TL_));NPD=np.array([0,s35,c35]);UPD=np.array([0,c35,-s35])
PIV=np.array([0,.60,-.14]);PMAX=21
def prs(m,a):
    """turn about the pivot; positive = pressed away from the driver"""
    R=rot(a,0,0);return trimesh.Trimesh((np.asarray(m.vertices)-PIV)@R.T+PIV,m.faces,process=False)
def pads():
    B=np.stack([[1,0,0],UPD,NPD],1);f=lambda m:trimesh.Trimesh(np.asarray(m.vertices)@B.T,m.faces,process=False)
    rub=[rbox(-.27,.27,-.15,.15,-.04,.0,.024,4)]+[rbox(-.245,.245,y-.014,y+.014,-.01,.014,.008,2) for y in(-.108,-.066,-.022,.022,.066,.108)];pl=rbox(-.25,.25,-.135,.135,-.07,-.04,.01,2)
    q=np.array(bez3([(0,.0,-.05),(0,.10,-.13),(0,.36,-.20),tuple(PIV)],14));arm=cat(*[cyl(tuple(q[i]),tuple(q[i+1]),.030,14) for i in range(len(q)-1)],*[ball(tuple(p),(.030,)*3) for p in q]);top=cat(cyl(tuple(PIV),(0,.76,-.10),.022,12),ball((0,.76,-.10),(.036,)*3))
    return f(cat(*rub)),f(pl),cat(arm,top)
def bez3(P,n):
    P=np.array(P,float);u=np.linspace(0,1,n)[:,None];return (1-u)**3*P[0]+3*u*(1-u)**2*P[1]+3*u*u*(1-u)*P[2]+u**3*P[3]
def folds(h=420,w=250,s=0):
    from scipy.ndimage import gaussian_filter as gf
    r=np.random.default_rng(s);a=gf(r.standard_normal((h,w)),3,mode='wrap')
    for i in range(46):a=gf(a,3.4,mode='wrap')-gf(a,6.6,mode='wrap');a=np.tanh(a/a.std()*1.4)
    return gf(a,1.5)
def wall():
    A=folds();h,w=A.shape
    def mk():
        ys=np.linspace(1.75,-1.05,h);xs=np.linspace(-.95,.95,w);X,Y=np.meshgrid(xs,ys);Z=-.62+.075*np.sign(A)*np.abs(A)**.6+.30*np.clip(np.abs(X)-.35,0,1)**1.3;V=np.stack([X,Y,Z],-1).reshape(-1,3);i=np.arange(h*w).reshape(h,w);a,b,c,d=i[:-1,:-1].ravel(),i[:-1,1:].ravel(),i[1:,:-1].ravel(),i[1:,1:].ravel();return trimesh.Trimesh(V,np.concatenate([np.stack([a,c,b],1),np.stack([b,c,d],1)]),process=False)
    return [(mk(),None,G['brain'],'x','cortex')]
GC=np.array([-.20,1.02,-.30]);GR_=.30;DP=np.array([.235,.99,-.26]);PO=np.array([.42,1.10,-.42])
def gong():
    A=rot(90,0,0);f=lambda pr:lathe(pr,64,A,tuple(GC))
    return [(f([(.001,.115),(.06,.113),(.15,.095),(.225,.062),(.275,.020),(.298,-.025),(.300,-.045),(.285,-.045),(.001,-.02)][::-1]),None,G['red'],'gloss','gong'),(f([(.001,.150),(.028,.147),(.042,.130),(.045,.10),(.001,.10)][::-1]),None,G['brass'],'gloss','boss')]
def panel():
    P=[(cat(rbox(-.60,.62,.16,1.46,-.52,-.42,.05,4),rbox(-.42,.20,-.12,.40,-.50,-.40,.04,4)),None,G['enam'],'wall','panel')]
    P.append((cat(*[ball((x,y,-.415),(.017,.017,.010)) for x in(-.55,.57) for y in np.linspace(.22,1.40,7)],*[ball((x,y,-.415),(.017,.017,.010)) for x in np.linspace(-.35,.37,4) for y in(1.41,)]),None,G['brass'],'gloss','riv'))
    P.append((cat(lathe([(.155,0),(.155,.05),(.125,.07),(.112,.05),(.112,0)][::-1],44,rot(90,0,0),tuple(PO)),*[ball(tuple(PO+np.array([.138*math.cos(a),.138*math.sin(a),.062])),(.010,)*3) for a in np.arange(8)*math.pi/4]),None,G['brass'],'gloss','port'))
    P.append((lathe([(.118,.02),(.001,.02)][::-1],44,rot(90,0,0),tuple(PO)),None,G['dark'],'x','moon'))
    # brackets: gong post, hammer box, damper pivot
    P.append((cat(rbox(-.30,-.10,.56,.68,-.44,-.30,.02,3)),None,G['steel'],'gloss','hbox'));P.append((cat(cyl((DP[0],DP[1],-.44),(DP[0],DP[1],-.20),.030,18)),None,G['steel'],'gloss','dpiv'))
    # tread floor
    fl=[BX(-1.2,1.2,-.62,-.58,-.6,1.2)];tr=[]
    for i in range(-10,11):
        for k in range(-4,10):
            c=np.array([i*.11+.055*(k%2),-.578,k*.10]);R=rot(0,45 if (i+k)%2 else -45,0);tr.append(trimesh.Trimesh(np.asarray(rbox(-.034,.034,-.004,.006,-.009,.009,.004,1).vertices)@R.T+c,rbox(-.034,.034,-.004,.006,-.009,.009,.004,1).faces,process=False))
    P.append((cat(*fl),None,G['steel'],'x','floor'));P.append((cat(*tr),None,G['steel'],'gloss','tread'));return P
def pedal(k):
    a=PMAX*k;rub,pl,arm=pads();P=[(asm(prs(rub,a)),None,G['rub'],'gloss','rub'),(asm(prs(pl,a)),None,G['brass'],'gloss','plate'),(asm(prs(arm,a)),None,G['steel'],'gloss','arm')]
    P.append((asm(cat(cyl((-.12,.60,-.14),(.12,.60,-.14),.052,20),rbox(-.13,-.08,.52,.72,-.42,-.08,.015,2),rbox(.08,.13,.52,.72,-.42,-.08,.015,2))),None,G['enam'],'gloss','brk'))
    # return spring from the bracket to the arm
    e=(rot(a,0,0)@(np.array([0,.22,-.19])-PIV))+PIV;b=np.array([0,.26,-.50]);n=130;u=np.linspace(0,1,n);d=e-b;d_=d/np.linalg.norm(d);s1=np.array([1,0,0.]);s2=np.cross(d_,s1);q=b+np.outer(u,d)+.045*np.outer(np.cos(u*2*np.pi*8),s1)+.045*np.outer(np.sin(u*2*np.pi*8),s2);P.append((asm(cat(*[cyl(tuple(q[i]),tuple(q[i+1]),.011,7) for i in range(n-1)])),None,G['steel'],'gloss','spring'))
    # damper: a felt block swings on to the gong; rod from the top of the pedal lever
    an=math.radians(lp(52,0,ss_(np.array(k),.0,.92)));f=lambda v:DP+np.array([v[0]*math.cos(an)+v[1]*math.sin(an),-v[0]*math.sin(an)+v[1]*math.cos(an),v[2]])
    tip=f((-.235,.0,.06));P.append((cat(cyl(tuple(DP+[0,0,.06]),tuple(tip),.018,12),ball(tuple(DP+[0,0,.06]),(.040,.040,.03)),cyl(tuple(DP+[0,0,.06]),tuple(f((.10,.0,.06))),.016,10),ball(tuple(f((.10,.0,.06))),(.024,)*3)),None,G['brass'],'gloss','darm'))
    w=rbox(-.075,.075,-.085,.085,-.04,.05,.025,4);v=np.asarray(w.vertices);v=np.array([f((-.255+x,y,z+.045)) for x,y,z in v]);P.append((trimesh.Trimesh(v,w.faces,process=False),None,G['felt'],'cloth','felt'))
    t=(rot(a,0,0)@(np.array([0,.76,-.10])-PIV)+PIV)@AS.T+ORG;P.append((cat(cyl(tuple(t),tuple(f((.10,0,.06))),.011,8)),None,G['steel'],'gloss','rod'));return P
CM_=camera(0,9,185,(.0,.42,0))
PLM=[((-1.5,2.2,2.0),2.6,.30),(tuple(GC+np.array([0,.02,.45])),.75,.25),((1.4,.4,1.6),1.4,.25)]     # cool key, the gong's red light, warm side lamp
def lay(d):
    e=d['e'];o={};pl=d['PL']
    for k,L,c,amb in(('n',pl[0]*1.45,(.62,.72,.92),(.26,.30,.44)),('r',pl[1]*1.8,(1.35,.24,.16),(.05,.0,.01)),('w',pl[2]*1.5,(.70,.46,.24),(.03,.02,.0))):
        a=pal_(d,.16+.66*d['v']+.24*np.minimum(L,1))*(np.array(amb)+q8(np.minimum(L,1.25))*np.array(c));a[e]=a[e]*.1+np.array([8,4,14])*(k=='n');o[k]=np.clip(a,0,255).astype(np.uint8)
    o['m']=d['m'];return o
def footm(n,off=0,smooth=0):
    m=RAW[n];c=m.triangles_center;q=trimesh.Trimesh(m.vertices,m.faces[c[:,0]>0],process=False);q.remove_unreferenced_vertices();v=np.asarray(q.vertices).copy();return trimesh.Trimesh(v,q.faces,process=False)
AN=np.array([.17,-.915,.035])
def toped(v,sc,x,a=0.,lean=0.):
    """rest foot (sole down, toes +z) -> on the pad; lean bends the shin towards the horizontal"""
    v=np.asarray(v,float);q=v-AN;j=np.array([0,.095,-.075]);w=ss_(q[:,1],.06,.20)[:,None];R=rot(lean,0,0);q=q*(1-w)+((q-j)@R.T+j)*w;q=q*sc;B=np.stack([[-1,0,0],NPD,UPD],1);return (q@B.T+np.array([x,0,0])+NPD*.012)
def leg(lean,dip=0):
    s=1.9;o=[]
    b=footm('h_boot');o.append((asm(trimesh.Trimesh(toped(b.vertices,s,-.125,lean=lean),b.faces,process=False)),np.asarray(b.vertices),G['sock'],'cloth','sock'))
    m=footm('h_trou');k=(m.triangles_center[:,1]<-.02)&(m.triangles_center[:,1]>-.795);m=trimesh.Trimesh(m.vertices,m.faces[k],process=False);v=np.asarray(m.vertices);v2=v.copy();f=1.10+.10*ss_(v[:,1],-.6,-.8);v2[:,0]=.17+(v[:,0]-.17)*f+(.0)*0;v2[:,2]=v[:,2]*f;o.append((asm(trimesh.Trimesh(toped(v2,s,-.125,lean=lean),m.faces,process=False)),v,G['em'],'cloth','leg'));return o
def pillboot():
    """one heavy white boot under one scored tablet"""
    s=2.15;m=footm('h_boot');n=trimesh.Trimesh(m.vertices,m.faces,process=True);v=np.asarray(n.vertices)+np.asarray(n.vertex_normals)*.020;q=trimesh.Trimesh(v,n.faces,process=False);trimesh.smoothing.filter_laplacian(q,lamb=.5,iterations=14);v=np.asarray(q.vertices);k=v[:,1]<-.905;v[k,1]=-.915
    o=[(asm(trimesh.Trimesh(toped(v,s,.125,lean=26),q.faces,process=False)),v,G['white'],'gloss','boot')];sole=v.copy();c=q.triangles_center[:,1]<-.885;z=trimesh.Trimesh(np.concatenate([v*np.array([1.0,1,1.0])]),q.faces[c],process=False)
    J=toped(np.array([[.17,-.76,-.04]]),s,.125,lean=26)[0]@AS.T+ORG;T=J+np.array([.05,.44,.05]);d=(T-J)
    o.append((cat(cyl(tuple(J-d*.12),tuple(J+d*.62),.105,30),lathe([(.001,-.05),(.125,-.05),(.138,-.02),(.138,.03),(.125,.055),(.001,.055)],36,frame_(d),tuple(J+d*.02))),None,G['white'],'gloss','shaft'))
    R=.265;pr=[(.001,.082),(R*.55,.078),(R*.86,.060),(R*.965,.040),(R,.012),(R,-.012),(R*.965,-.040),(R*.86,-.060),(.001,-.08)][::-1];A=rot(90,0,0);A=rot(0,-14,0)@rot(-6,0,0)@A;t=lathe(pr,72,A,(0,0,0));v=np.asarray(t.vertices)@np.linalg.inv(rot(0,-14,0)@rot(-6,0,0)).T
    # fine grid face with a score groove
    n_=96;xs=np.linspace(-R*.93,R*.93,n_);X,Y=np.meshgrid(xs,xs);rr=np.hypot(X,Y);z_=np.interp(rr,[0,R*.55,R*.86,R*.965],[.082,.078,.060,.040])-.030*np.exp(-((X*math.cos(.5)+Y*math.sin(.5))/.016)**2);i=np.arange(n_*n_).reshape(n_,n_);a,b,c,e=i[:-1,:-1].ravel(),i[:-1,1:].ravel(),i[1:,:-1].ravel(),i[1:,1:].ravel();F=np.concatenate([np.stack([a,b,c],1),np.stack([b,e,c],1)]);k=(rr.ravel()[F]<R*.95).all(1);g=trimesh.Trimesh(np.stack([X.ravel(),Y.ravel(),z_.ravel()+.001],1),F[k],process=False)
    t=lathe([(r,y) for r,y in pr if y<.05],72,rot(90,0,0),(0,0,0));t=cat(t,g);t=trimesh.Trimesh(np.asarray(t.vertices)@(rot(0,-16,0)@rot(-7,0,0)).T+T,t.faces,process=False);o.append((t,None,G['white'],'gloss','tablet'));return o,T
def hammer():
    c=np.array([-.20,.62,-.24]);return [(cat(cyl(tuple(c),tuple(c+[.0,.155,.03]),.013,10),ball(tuple(c+[0,.165,.03]),(.044,.044,.044)),cyl(tuple(c-[0,0,.06]),tuple(c+[0,0,.03]),.03,16)),None,G['brass'],'gloss','ham')]
def sh(L,f,k=2,bg=(60,50,80)):
    o=[]
    for a in L:
        im=np.clip(a['n'].astype(float)+.6*a['r']+.7*a['w'],0,255).astype(np.uint8);im[~a['m']]=bg;o.append(im)
    cv2.imwrite(HERE+'t/'+f,cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=k,fy=k,interpolation=0))
def crop_(L):
    ys,xs=np.nonzero(L['m']);a,b,c,e=ys.min(),ys.max()+1,xs.min(),xs.max()+1;return {**{k:L[k][a:b,c:e] for k in('n','r','w','m')},'o':(int(c),int(a))}
if __name__=='__main__':
    q='q' in sys.argv;aon=4 if q else 14;R=lambda P,n=aon:render(P,CM_,aon=n,aol=.22,edge=.022,pls=PLM);st=wall()+panel()+gong();o={}
    ks=(0,1) if q else np.linspace(0,1,11)
    if 'leg' in sys.argv:
        o=pickle.load(open(A_+'mach.pkl','rb'));z=crop_(lay(render(leg(-34),CM_,w=480,aon=14,aol=.22,edge=.022,pls=PLM)));z['o']=(z['o'][0]-90,z['o'][1]);print(z['o'],z['m'].shape);o['leg']=[z];pickle.dump(o,open(A_+'mach.pkl','wb'));sys.exit()
    o['ped']=[]
    for k in ks:
        d=R(st+pedal(float(k)));L=lay(d);nm=np.array(d['names']+[''])[d['pid']];L['moon']=nm=='moon';L['gong']=np.isin(nm,['gong','boss']);L['front']=np.isin(nm,['rub','plate','arm','spring','rod','brk','felt','darm','dpiv']);o['ped'].append(L);print(round(time.time()-t0,1),flush=True)
    W=lambda q:tuple(float(a) for a in proj(CM_,np.array([q]))[0,:2])
    o['pt']=dict(gong=W(GC),port=W(PO),pad=[W((rot(PMAX*k,0,0)@(-PIV)+PIV)@AS.T+ORG) for k in ks],ham=W((-.20,.62,-.24)))
    RW=lambda P:render(P,CM_,w=480,aon=aon,aol=.22,edge=.022,pls=PLM);o['leg']=[lay(RW(leg(-34)))];b,T=pillboot();o['boot']=lay(R(b));o['pt']['tab']=W(T);o['ham']=lay(R(hammer()));print(o['pt'],time.time()-t0)
    def cmp(p,l,b):
        z={k:p[k].copy() for k in('n','r','w')};z['m']=p['m']
        for s in([b] if b else [])+[l]:
            for k in('n','r','w'):z[k][s['m']]=s[k][s['m']]
        return z
    0 and sh([o['ped'][0],cmp(o['ped'][0],o['leg'][0],None),cmp(o['ped'][-1],o['leg'][0],o['boot'])],'mach.png',1.6)
    for k in('leg',):o[k]=[(lambda z:dict(z,o=(z['o'][0]-90,z['o'][1])))(crop_(x)) for x in o[k]]
    o['boot']=crop_(o['boot']);o['ham']=crop_(o['ham'])
    if not q:pickle.dump(o,open(A_+'mach.pkl','wb'))
