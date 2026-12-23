import sys;sys.path.insert(0,'/home/claude/px/vid/brokentoys')
from geo import *
import geo as G
from skimage.measure import marching_cubes
D_='/home/claude/px/vid/brokentoys/';FAST=len(sys.argv)>2;AO=5 if FAST else 16
Q.update(tile=hx('0a2a2c 124042 1c5a5a 2a7874 42968e 62b0a4 86c8b8 acdccc cdece0 e6f7f0 ffffff'),brass=hx('1e0c06 3a1a08 5e300c 844a12 aa681c cc8a2c e4aa44 f4c868 fce29a fff4d0 ffffff'),
 iron=hx('0a0610 160c1a 261628 3a2438 52364a 6c4c5e 886674 a4848c c0a4a6 dcc8c4 f4ece4'),marrow=hx('14020a 28040e 420816 600e1e 801826 a22830 c03e3c d85c4e e88068 f4aa8c fcd6bc'),
 bone=hx('3a1a1c 5e3430 865448 aa7a64 c89e80 deBe9c ecd6b6 f6e8cc fcf4e0 ffffff ffffff'),belt=hx('08060e 100c18 1a1624 262032 342c42 443a54 584c68 6e627c 887c92 a69cac c8c0c8'),
 mred=hx('1c0208 38060e 5c0c16 84141e ac2028 cc3634 e2544a f07c66 faa88c fed2ba fff2e6'),mgold=hx('200c02 401c04 683208 924c0c ba6a14 da8c22 f0ae3c fac864 fee096 fff2c8 fffcec'),mblue=hx('060a24 0c1640 14265e 203c80 3056a2 4674c0 6694d8 8eb4ea b6d2f6 dcecfc ffffff'),
 purp=hx('0e0420 1e0a3a 321458 4a2078 643298 804ab4 9c68cc b88ae0 d2aef0 ead4fa ffffff'),porc=hx('5a6a7a 78889a 98a8b6 b6c4cc cfd9dc e2e8e8 f0f3f0 fafaf6 ffffff ffffff ffffff'),pink=hx('4a0a2c 74143e a02656 c84272 e46a90 f294ac fabac6 fdd8dc ffeef0 ffffff ffffff'),rubber=hx('04060c 0a0e18 121826 1c2436 28324a 384462 4c5a7c 667498 8896b4 b0bcd2 dce4f0'))
ringp=lambda rx,rz,y,cx=0,cz=0,n=64,p=2.:np.stack([cx+rx*np.sign(np.sin(a:=np.linspace(0,2*np.pi,n,endpoint=False)))*np.abs(np.sin(a))**(2/p),np.full(n,float(y)),cz+rz*np.sign(np.cos(a))*np.abs(np.cos(a))**(2/p)],1)
def tr(m,R=np.eye(3),t=(0,0,0),s=1.):return trimesh.Trimesh(np.asarray(m.vertices)*s@R.T+np.array(t),m.faces,process=False)
def tubep(P,r,n=12):return cat(*[cyl(a,b,r,n) for a,b in zip(P[:-1],P[1:])],*[ball(p,(r,r,r)) for p in P[1:-1]])
def save(n,o):pickle.dump(o,open(A_+n+'.pkl','wb'))
def lite(d,lit=True):return dict(im=d['im'],m=d['m'],z=d['z'].astype(np.float32),pid=d['pid'].astype(np.int8),X=d['X'].astype(np.float32),names=d['names'],e=d['e'])
# ------------------------------------------------- bathroom basin seen from her side
BC=camera(-14,52,150,(0,.0,.02))
def brush(R=np.eye(3),t=(0,0,0)):
    h=[];n=22;c=[(-.52+1.0*i/(n-1),.02*np.sin(i/(n-1)*5),0) for i in range(n)];w=[.040+.020*np.exp(-((q[0]+.30)/.16)**2)-.016*np.exp(-((q[0]-.18)/.10)**2)+.006 for q in c]
    L=loft([np.stack([np.full(18,q[0]),q[1]+.026*np.cos(a:=np.linspace(0,2*np.pi,18,endpoint=False)),q[2]+ww*np.sin(a)],1) for q,ww in zip(c,w)]);b=[];g=[]
    for i in range(7):
        for j in range(4):(g if (i+j)%3==0 else b).append(cyl((.29+i*.028,.02,-.030+j*.020),(.29+i*.028+.004*(i-3),.135+.008*((i+j)%2),-.032+j*.0213),.0095,6))
    gr=cat(*[ball((-.40+i*.05,.024,0),(.012,.010,.030)) for i in range(5)])
    return [(tr(L,R,t),None,Q['coral'],'gloss','brush'),(tr(cat(*b),R,t),None,Q['porc'],'x','bris'),(tr(cat(*g),R,t),None,Q['mblue'],'x','bris2'),(tr(gr,R,t),None,Q['mgold'],'gloss','grip')]
def bowl():
    pr=[(.98,.76,0),(1.0,.78,.03),(.96,.74,.045),(.90,.69,.030),(.86,.655,-.03),(.80,.60,-.13),(.68,.50,-.24),(.50,.37,-.315),(.30,.22,-.35),(.10,.08,-.362),(.001,.001,-.364)]
    return loft([ringp(a,b,y,0,.12,90,2.5) for a,b,y in pr])
def basin(full=True):
    P=[(loft([ringp(.93,.71,-.10,0,.12,120,2.5),ringp(.93,.71,0,0,.12,120,2.5),ringp(2.3,2.0,0,0,.6,120,14),ringp(2.3,2.0,-.12,0,.6,120,14)]),None,Q['wood'],'wood','top'),(bowl(),None,Q['porc'],'gloss','bowl')]
    P.append((BX(-2,2,0,2.2,-1.15,-1.05),None,Q['tile'],'wall','tile'))
    P.append((cat(cyl((0,-.33,.12),(0,-.352,.12),.085,30)),None,Q['steel'],'gloss','drain'));P.append((cyl((0,-.324,.12),(0,-.33,.12),.050,24),None,Q['rubber'],'x','hole'))
    tp=[(0,.02,-.80),(0,.42,-.80),(0,.52,-.74),(0,.56,-.62),(0,.53,-.48),(0,.44,-.42)];P.append((cat(tubep(tp,.055,18),cyl((0,0,-.80),(0,.05,-.80),.11,30),cyl((0,.45,-.42),(0,.39,-.42),.066,20)),None,Q['steel'],'gloss','tap'))
    for s in(-1,1):P.append((cat(cyl((s*.34,0,-.80),(s*.34,.12,-.80),.055,20),*[cyl((s*.34-.10*np.cos(a),.14,-.80-.10*np.sin(a)),(s*.34+.10*np.cos(a),.14,-.80+.10*np.sin(a)),.026,10) for a in(.3,.3+np.pi/2)]),None,Q['steel'],'gloss','kn'))
    P.append((loft([ringp(r,r,y,.74,-.74,40) for r,y in((.13,0),(.155,.30),(.135,.30),(.12,.06),(.001,.05))]),None,Q['mgold'],'gloss','cup'))
    P.append((cat(rbox(-1.02,-.66,0,.10,-.90,-.62,.04,4)),None,Q['pink'],'gloss','soap'));return P
def b_basin():
    d=render(basin(),BC,aon=AO,aol=.4);o=dict(bg=lite(d),br=[])
    # the brush: tumbling in, one hop, lies along the slope of the bowl
    K=[(0,1.05,.10,-60,40,30),(.12,.70,.12,-46,10,24),(.02,.36,.12,-30,-14,18),(-.02,.03,.13,-22,-24,12),(-.03,-.10,.14,-18,-18,8),(-.02,.06,.15,-12,4,14),(-.03,.02,.15,-10,-6,10),(-.04,-.13,.16,-8,-12,6),(-.04,-.17,.16,-7,-9,4)]
    for x,y,z,a,b,c in K:
        R=rot(a,0,0)@rot(0,0,b)@rot(0,c,0);q=render(brush(R,(x,y,z)),BC,aon=max(4,AO//2),aol=.15,edge=.03);o['br'].append(crop(dict(im=q['im'],m=q['m'],z=q['z'].astype(np.float32),P=1)))
    save('basin',o);im=d['im'].copy();q=o['br'][-1];ox,oy=q['o'];h,w=q['m'].shape;im[oy:oy+h,ox:ox+w][q['m']]=q['im'][q['m']];return im
# ------------------------------------------------- bathroom wall, straight on : tiles, round mirror, window light, lamp
WC2=camera(0,0,120,(0,0,0))
def lampm(col='coral'):
    sh=loft([ringp(r,r,y,0,0,48) for r,y in((.05,.50),(.08,.49),(.12,.42),(.30,.20),(.42,.02),(.43,0),(.40,.0),(.28,.18),(.10,.38),(.001,.40))]);return [(sh,None,Q[col],'gloss','shade'),(cat(cyl((0,.48,0),(0,2.6,0),.018,8),cyl((0,.46,0),(0,.58,0),.045,16)),None,Q['iron'],'x','cord'),(ball((0,.07,0),(.15,.17,.15)),None,hx('ffe08a ffe89c fff0b0 fff6c8 fffadc fffcea fffef4 ffffff ffffff ffffff ffffff'),'flatc','bulb')]
def b_wall():
    P=[(BX(-1.6,1.6,-2.5,2.5,-.6,-.5),None,Q['tile'],'wall','tile')];th=np.linspace(0,2*np.pi,72)
    P.append((tubep([(.98*np.sin(a),.25+1.32*np.cos(a),-.46) for a in th],.055,14),None,Q['wood'],'wood','frame'))
    P.append((loft([ringp(.001,.001,0),ringp(.98,1.32,0)]) if 0 else tr(loft([ringp(.96,1.30,.0),ringp(.001,.001,.0)]),np.array([[1,0,0],[0,0,1],[0,1,0]]).astype(float),(0,.25,-.48)),None,Q['mint'],'x','glass'))
    P.append((BX(-1.6,1.6,-1.42,-1.36,-.5,-.22),None,Q['wood'],'wood','shelf'));P.append((cat(cyl((-1.02,-1.36,-.34),(-1.02,-1.02,-.34),.10,24),),None,Q['pink'],'gloss','b1'));P.append((cat(cyl((-1.02,-1.02,-.34),(-1.02,-.94,-.34),.05,20)),None,Q['cream'],'x','b2'));P.append((cat(rbox(.86,1.10,-1.36,-1.0,-.44,-.24,.03,3)),None,Q['mgold'],'x','b3'))
    d=render(P,WC2,aon=AO,aol=.4);o=dict(bg=lite(d))
    for n,c in(('lampb','coral'),('lampf','brass')):
        q=render(lampm(c),camera(0,-9,150,(0,.55,0)),w=300,h=300,aon=AO,aol=.3,edge=.03);o[n]=dict(im=q['im'],m=q['m'],b=np.isin(q['pid'],[2]))
    save('wall',o);im=d['im'].copy();l=o['lampf'];im[:300][l['m']]=l['im'][l['m']];l=o['lampb'];im[220:][l['m']]=l['im'][l['m']];return im
# ------------------------------------------------- the marrow, a factory with three lines
FC=camera(-7,36,88,(.0,.14,.02));LX=(-.98,0.,.98)
def bonew(x0,x1,y0,y1,z0,z1,g=.035,f=2.3,th=.30,seed=2,lens=None):
    X=np.stack(np.meshgrid(np.arange(x0,x1,g),np.arange(y0,y1,g),np.arange(z0,z1,g),indexing='ij'),-1);a=vn(X+20,f,seed);b=vn(X+40,f,seed+7);d=np.sqrt(a*a+b*b)-th if 0 else th-np.maximum(np.abs(a),np.abs(b)) ;d=-(np.minimum(np.abs(a),np.abs(b))*-1+th)
    d=np.minimum(np.abs(a),np.abs(b))*0+np.abs(a)-th*.62
    if lens is not None:d=lens(X,d)
    d=np.pad(d,1,constant_values=.5);V,F,_,_=marching_cubes(d,0.,spacing=(g,)*3);return trimesh.Trimesh(V+[x0-g,y0-g,z0-g],F[:,::-1],process=False)
def spong(x0,x1,y0,y1,z0,z1,seed=3,n=60,g=.04,k=.10,r0=.075,hole=None):
    """spongy bone : struts between scattered nodes, melted together"""
    r=np.random.default_rng(seed);N=r.uniform((x0,y0,z0),(x1,y1,z1),(n,3));E=set()
    for i in range(n):
        d=np.linalg.norm((N-N[i])*[1,1,1.3],axis=1);E|={tuple(sorted((i,int(j)))) for j in np.argsort(d)[1:4]}
    lo=np.array([x0,y0,z0])-.2;hi=np.array([x1,y1,z1])+.2;s=np.ceil((hi-lo)/g).astype(int);ax=[lo[i]+g*np.arange(s[i]) for i in range(3)];X=np.stack(np.meshgrid(*ax,indexing='ij'),-1).astype(np.float32);d=np.full(X.shape[:3],9.,np.float32)
    for i,j in E:
        a,b=N[i],N[j];ab=b-a;L=ab@ab;t=np.clip((X-a)@ab/L,0,1);q=np.linalg.norm(X-a-t[...,None]*ab,axis=-1)-(r0*(.8+1.1*(2*t-1)**2));h=np.clip(.5+.5*(q-d)/k,0,1);d=q*(1-h)+d*h-k*h*(1-h)
    if hole is not None:d=np.maximum(d,hole(X))
    d=d+.012*vn(X,9,4);d=np.pad(d,1,constant_values=.5);V,F,_,_=marching_cubes(d,0.,spacing=(g,)*3);return trimesh.Trimesh(V+lo-g,F[:,::-1],process=False)
FLY=-.42;ZT=-1.95;ZE=1.55
def factory():
    P=[(BX(-2.4,2.4,-3.6,3.8,-3.5,-3.3),None,Q['marrow'],'wall','back'),(BX(-2.4,2.4,FLY-.1,FLY,-3.3,ZE+.20),None,Q['marrow'],'wall','floor'),(BX(-2.4,2.4,-1.0,-.9,ZE,5.6),None,Q['marrow'],'x','river'),(BX(-2.4,2.4,-.95,FLY+.03,ZE+.16,ZE+.28),None,Q['bone'],'x','quay')]
    hole=lambda X:.0*X[...,0]-1
    P.append((spong(-2.1,2.1,-.3,3.0,-3.2,-2.75,5,70,.045),None,Q['bone'],'x','sp'))
    P.append((spong(-2.05,-1.68,-.4,2.0,-2.6,2.2,8,46,.045),None,Q['bone'],'x','sp2'));P.append((spong(1.70,2.05,-.4,2.0,-2.6,2.2,9,46,.045),None,Q['bone'],'x','sp3'))
    for i,x in enumerate(LX):
        c=('mred','mgold','mblue')[i]
        P.append((rbox(x-.33,x+.33,-.10,.0,ZT-.1,ZE,.045,4) if 0 else BX(x-.32,x+.32,-.10,0,ZT-.1,ZE),None,Q['belt'],'x','belt%d'%i));P.append((cyl((x-.32,-.05,ZE),(x+.32,-.05,ZE),.05,18),None,Q['belt'],'gloss','roll%d'%i))
        P.append((cat(*[BX(x+s*.36-.045,x+s*.36+.045,-.14,.055,ZT-.1,ZE+.05) for s in(-1,1)]),None,Q[c],'gloss','rail%d'%i));P.append((cat(*[cyl((x+s*.36,.05,z),(x+s*.36,.075,z),.022,8) for s in(-1,1) for z in np.arange(ZT+.3,ZE,.38)]),None,Q['brass'],'gloss','bolt%d'%i))
        P.append((cat(*[cyl((x+s*.30,-.12,z),(x+s*.30,FLY,z),.045,10) for s in(-1,1) for z in(-1.2,-.2,.8,1.45)]),None,Q['iron'],'gloss','leg%d'%i))
        # press at the back : rounded body, mouth, funnel, pipe, dial
        b=rbox(x-.44,x+.44,-.36,.82,ZT-.55,ZT,.10,4);P.append((b,None,Q[c],'gloss','mach%d'%i));P.append((BX(x-.26,x+.26,.0,.44,ZT-.02,ZT+.012),None,Q['rubber'],'x','mouth%d'%i));P.append((cat(*[BX(x-.30,x+.30,y,y+.045,ZT,ZT+.05) for y in(.44,)]+[BX(x+s*.28-.025,x+s*.28+.025,0,.46,ZT,ZT+.05) for s in(-1,1)]),None,Q['brass'],'gloss','lip%d'%i))
        P.append((loft([ringp(r,r,y,x,ZT-.27,40) for r,y in((.12,.80),(.13,.95),(.34,1.25),(.36,1.29),(.32,1.29),(.10,1.0),(.001,.98))]),None,Q['brass'],'gloss','fun%d'%i))
        P.append((cat(cyl((x,.62,ZT-.01),(x,.62,ZT+.03),.13,30)),None,Q['brass'],'gloss','dialr%d'%i));P.append((cyl((x,.62,ZT+.03),(x,.62,ZT+.034),.105,30),None,Q['cream'],'flatc','dial%d'%i))
    P.append((cat(tubep([(-1.4,.30,ZT-.35),(-1.62,.30,ZT-.35),(-1.62,2.4,ZT-.35)],.06),tubep([(.49,.55,ZT-.35),(.49,1.9,ZT-.35),(.49,3.2,ZT-.5)],.05),tubep([(-.49,.2,ZT-.35),(-.49,2.4,ZT-.45)],.05)),None,Q['brass'],'gloss','pipe'));return P
def b_fac():
    d=render(factory(),FC,aon=AO,aol=.55,edge=.05);o=lite(d);save('fac',o);return d['im']
# ------------------------------------------------- props
def soldier():
    P=[];P.append((cat(cyl((0,-1.02,0),(0,-.96,0),.34,30)),None,Q['wood'],'wood','base'));P.append((cat(*[loft([ringp(.085,.10,y,s*.105,0,20) for y in(-.96,-.52)]) for s in(-1,1)]),None,Q['mblue'],'gloss','leg'))
    P.append((cat(*[loft([ringp(r,r*1.15,y,s*.105,.02,20) for r,y in((.105,-.96),(.095,-.82))]+[ringp(.001,.001,-.82,s*.105,.02,20)]) for s in(-1,1)]),None,Q['rubber'],'gloss','boot'))
    P.append((loft([ringp(r,r*.72,y,0,0,36) for r,y in((.001,-.56),(.23,-.56),(.21,-.30),(.25,.02),(.22,.10),(.001,.13))]),None,Q['tile'],'gloss','coat'));P.append((cat(loft([ringp(.222,.160,y,0,0,36) for y in(-.33,-.27)]),*[cyl((s*.24,.02,.03),(s*.29,-.42,.05),.062,14) for s in(-1,1)][:0]),None,Q['cream'],'x','sash'))
    P.append((cat(*[tubep([(s*.25,.03,0),(s*.31,-.18,.03),(s*.29,-.40,.07)],.065,14) for s in(-1,1)]),None,Q['tile'],'gloss','arm'));P.append((cat(*[ball((s*.285,-.46,.08),(.062,.062,.062)) for s in(-1,1)]),None,Q['cream'],'x','hand'))
    P.append((cat(*[ball((0,-.18+.11*i,.165-.0*i),(.022,.022,.016)) for i in range(3)],*[ball((s*.23,.09,0),(.085,.035,.085)) for s in(-1,1)]),None,Q['brass'],'gloss','btn'))
    P.append((ball((0,.27,0),(.165,.175,.165)),None,Q['skinw'],'gloss','head'));P.append((cat(*[ball((s*.06,.285,.150),(.018,.026,.012)) for s in(-1,1)]),None,Q['rubber'],'x','eyes'));P.append((cat(*[ball((s*.095,.225,.128),(.030,.022,.014)) for s in(-1,1)]),None,Q['pink'],'x','blush'));P.append((cat(*[ball((s*.035,.222,.160),(.045,.013,.012)) for s in(-1,1)]),None,Q['rubber'],'x','mous'))
    P.append((loft([ringp(r,r,y,0,0,36) for r,y in((.170,.34),(.165,.38),(.158,.72),(.17,.74),(.001,.75))]),None,Q['purp'],'gloss','hat'));P.append((cat(loft([ringp(.176,.176,y,0,0,36) for y in(.35,.385)]),ball((0,.55,.158),(.035,.045,.016)),ball((0,.80,0),(.045,.075,.045))),None,Q['brass'],'gloss','band'));return P
def wind(brk=0,ka=0.):
    """wind-up toy with the look of the copied cell : tin shell, printed nucleus, key, wheels ; brk = how broken"""
    m=trimesh.creation.icosphere(5);v=np.asarray(m.vertices);r=vn(v+9,3.2,4)*.5+vn(v+9,7.,6)*.35;c=m.triangles_center;f=m.faces
    gone=np.zeros(len(f),bool)
    if brk:
        u=np.array([.55,.62,.56]);u/=np.linalg.norm(u);a=np.degrees(np.arccos(np.clip(c@u,-1,1)));gone=a<(26+9*vn(c+9,6,3) if brk==1 else 38+10*vn(c+9,6,3))
    P=[];nuc=(np.linalg.norm(c-np.array([-.10,.0,.0]),axis=1)*0+(c@np.array([-.35,.10,.93]))>.12+.10*vn(c+9,2.6,8));S=.5
    sub=lambda k:(lambda q:(q.remove_unreferenced_vertices(),q)[1])(trimesh.Trimesh(v*S,f[k&~gone],process=False))
    P.append((sub(~nuc),None,Q['mblue'],'gloss','shell'));P.append((sub(nuc),None,Q['purp'],'gloss','nuc'))
    if brk:P.append((trimesh.Trimesh(v*S*.955,f[:,::-1],process=False),None,Q['rubber'],'x','in'))
    P.append((loft([np.stack([(S+.012)*np.sin(a:=np.linspace(0,2*np.pi,60,endpoint=False)),np.full(60,y),(S+.012)*np.cos(a)],1) for y in(-.03,-.005)]),None,Q['brass'],'gloss','seam'))
    kx=S+.02;R=rot(0,ka,0);key=cat(cyl((kx-.05,0,0),(kx+.20,0,0),.035,12),*[tr(trimesh.creation.torus(.105,.034,24,10),rot(90,0,0),(kx+.22,s*.115,0)) for s in(-1,1)]);P.append((tr(key,R),None,Q['brass'],'gloss','key'))
    wh=[(-.27,.30,1),(.27,.30,1)] if brk==0 else [(-.27,.30,1)]
    P.append((cat(*[cat(cyl((x,-.44,z-.05),(x,-.44,z+.05),.145,26)) for x,z,_ in wh]),None,Q['coral'],'gloss','wheel'));P.append((cat(*[cyl((x,-.44,z+.05),(x,-.44,z+.065),.05,16) for x,z,_ in wh]+([cyl((.27,-.44,.10),(.27,-.44,.36),.02,8)] if brk else [])),None,Q['brass'],'gloss','hub'))
    if brk:
        t=np.linspace(0,1,70);u=np.array([.55,.62,.56])/1.0;u/=np.linalg.norm(u);e1=np.cross(u,[0,0,1]);e1/=np.linalg.norm(e1);e2=np.cross(u,e1);ln=.42 if brk==1 else .62;C=[tuple(u*(.34+ln*q)+(e1*np.cos(q*34)+e2*np.sin(q*34))*(.085)+np.array([.10,-.05,0])*q*q) for q in t];P.append((tubep(C,.017,6),None,Q['steel'],'gloss','spring'))
    return P
def scope():
    P=[(cat(rbox(-.62,.62,-1.10,-.96,-.42,.62,.05,4)),None,Q['mblue'],'gloss','base')]
    arm=tubep([(0,-1.0,-.32),(0,-.55,-.40),(0,.0,-.42),(0,.40,-.34),(0,.62,-.16)],.12,20);P.append((arm,None,Q['mblue'],'gloss','arm'))
    P.append((cat(rbox(-.44,.44,-.44,-.37,-.26,.44,.03,4)),None,Q['rubber'],'gloss','stage'));P.append((cat(BX(-.36,.36,-.37,-.352,.02,.22)),None,Q['mint'],'gloss','slide'));P.append((cat(BX(-.09,.09,-.352,-.348,.05,.19)),None,Q['mred'],'x','smear'))
    P.append((cat(cyl((0,.45,.10),(0,.95,.02),.105,26),cyl((0,.95,.02),(0,1.02,.008),.125,26)),None,Q['cream'],'gloss','tube'));P.append((cat(cyl((0,1.02,.008),(0,1.06,.002),.10,26)),None,Q['rubber'],'gloss','eyep'));P.append((ball((0,.42,.10),(.17,.10,.17)),None,Q['mblue'],'gloss','turret'))
    P.append((cat(cyl((0,.36,.11),(0,-.14,.12),.070,20),cyl((0,-.14,.12),(0,-.24,.12),.045,20),cyl((.12,.36,.14),(.26,.05,.22),.055,18),cyl((-.12,.36,.14),(-.26,.05,.22),.055,18)),None,Q['steel'],'gloss','obj'));P.append((cat(cyl((0,.02,.115),(0,.06,.115),.073,20)),None,Q['coral'],'gloss','ring'))
    P.append((cat(*[cyl((s*.12,-.60,-.38),(s*.26,-.60,-.38),.12,24) for s in(-1,1)],*[cyl((s*.12,-.38+.0,-.40),(s*.22,-.38,-.40),.07,20) for s in(-1,1)]),None,Q['steel'],'gloss','knob'));P.append((cat(cyl((0,-.96,.12),(0,-.80,.12),.16,26)),None,Q['rubber'],'gloss','lampb'));P.append((ball((0,-.80,.12),(.13,.05,.13)),None,hx('ffe08a ffe89c fff0b0 fff6c8 fffadc fffcea fffef4 ffffff ffffff ffffff ffffff'),'flatc','bulb'));return P
def tubeb():
    b=loft([ringp(r,r,y,0,0,40) for r,y in((.001,-1.0),(.10,-.98),(.165,-.92),(.19,-.80),(.19,.72))]);P=[(tr(b,s=1.),None,Q['mred'],'gloss','blood')]
    P=[(loft([ringp(r,r,y,0,0,40) for r,y in((.001,-1.0),(.10,-.98),(.165,-.92),(.19,-.80),(.19,.30),(.001,.301))]),None,Q['mred'],'gloss','blood'),(loft([ringp(.185,.185,y,0,0,40) for y in(.302,.72)]),None,Q['mint'],'gloss','glass'),(loft([ringp(r,r,y,0,0,40) for r,y in((.20,.66),(.235,.68),(.235,.96),(.21,1.0),(.001,1.0))]),None,Q['purp'],'gloss','cap'),(loft([ringp(.196,.196,y,0,0,40) for y in(-.62,.12)]),None,Q['cream'],'x','lab')];return P
def therm():
    P=[(cat(rbox(-.95,.28,-.13,.13,-.07,.07,.065,4)),None,Q['cream'],'gloss','bd'),(loft([np.stack([np.full(20,x),r*np.cos(a:=np.linspace(0,2*np.pi,20,endpoint=False)),r*np.sin(a)],1) for x,r in((.24,.085),(.55,.055),(.86,.042))]),None,Q['tile'],'gloss','tip'),(cat(cyl((.86,0,0),(.98,0,0),.042,16),ball((.98,0,0),(.042,.042,.042))),None,Q['steel'],'gloss','met'),(cat(rbox(-.62,-.02,-.085,.085,.05,.082,.015,3)),None,Q['leaf'],'x','lcd'),(ball((-.80,0,.06),(.06,.06,.03)),None,Q['coral'],'gloss','bt')];return P
def b_props():
    o={};s=lambda P,cam,w,h,e=.03:(lambda q:crop(dict(im=q['im'],m=q['m'],pid=q['pid'],names=q['names'])))(render(P,cam,w=w,h=h,aon=AO,aol=.3,edge=e))
    o['sol']=[s(soldier(),camera(y,10,p,(0,-.12,0)),int(p*1.1),int(p*2.3)) for p,y in((64,-18),(64,14),(150,-16))]
    o['win']=[[s(wind(b,k),camera(y,14,p,(.05,0,0)),int(p*1.7),int(p*1.6)) for k in(0,45,90,135)] for p,b,y in((56,0,-20),(56,1,-24),(56,2,26),(170,1,-22))]
    o['scope']=s(scope(),camera(-34,14,170,(0,-.02,.05)),300,430);o['tube']=s(tubeb(),camera(0,8,150,(0,0,0)),110,330);o['therm']=s(therm(),camera(0,10,150,(0,0,0)),310,80);save('props',o)
    c=np.full((520,1200,3),70,np.uint8);x=4
    for q in(o['sol'][2],o['win'][3][0],o['win'][0][0],o['win'][1][1],o['win'][2][2],o['sol'][0],o['scope'],o['tube']):h,w=q['m'].shape;h=min(h,520);w=min(w,1200-x);c[:h,x:x+w][q['m'][:h,:w]]=q['im'][:h,:w][q['m'][:h,:w]];x+=w+6
    q=o['therm'];h,w=q['m'].shape;c[430:430+h,20:20+w][q['m']]=q['im'][q['m']];return c
if __name__=='__main__':
    import time;t=time.time();r=[]
    for n in sys.argv[1].split(','):r.append(globals()['b_'+n]());print(n,time.time()-t,flush=True)
    cv2.imwrite(D_+'p3.png',cv2.resize(np.concatenate(r,1)[...,::-1],None,fx=1.4,fy=1.4,interpolation=0))
