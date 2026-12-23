"""an hour ago: a low cupboard left ajar, an open bottle with a blank label on its side, cap beside it, her toy rabbit. nothing spilled, nothing counted"""
from car import *
Q.update(amber=hx('2a0e04 4e1c06 78300a a4480e cc6616 ea8828 faac48 fccc78 fee6ac fff6da ffffff'),tilef=hx('2a2034 40304c 584466 725a80 8c729a a68cb2 bea8c8 d4c2da e6d8ea f4ecf6 ffffff'),cup=hx('082c2c 0e4442 165e5a 207a74 309890 4cb2a8 72c8bc 9cdcd0 c4ece2 e4f8f2 ffffff'))
def lathe(L,n=48):th=np.linspace(0,2*np.pi,n,endpoint=False);return loft([np.stack([r*np.sin(th),np.full(n,y),r*np.cos(th)],1) for r,y in L])
def bottle(a,x):
    """on its side, rolled by angle a, mouth to the right"""
    b=lathe([(0,0),(.052,0),(.056,.006),(.056,.105),(.050,.122),(.033,.134),(.033,.158),(.036,.159),(.036,.166),(.029,.166),(.029,.120),(0,.118)]);l=lathe([(.0568,.024),(.0568,.096)]);R=rot(0,0,-90)@rot(0,a,0);Y=rot(0,-24,0)
    f=lambda m:(trimesh.Trimesh((np.asarray(m.vertices)-[0,.08,0])@R.T@Y.T+np.array([x,.057,.10]),m.faces,process=False),np.asarray(m.vertices))
    m,r=f(b);l,rl=f(l);dark=lathe([(0,.150),(.0285,.150)]);dk,_=f(dark);return [(m,r,Q['amber'],'gloss','bot'),(l,rl,Q['cream'],'x','lab'),(dk,None,hx('0c0404 1a0806 2a0e08 381408'),'x','in')]
def capm():return [(lathe([(0,.030),(.036,.030),(.039,.026),(.039,0),(.034,0),(.034,.022),(0,.022)]),None,Q['white'],'gloss','cap')]
def rabbit():
    c=np.array([-.17,0,.03]);p=[ball(c+[0,.075,0],(.070,.080,.060)),ball(c+[0,.185,.012],(.055,.052,.050)),ball(c+[-.028,.275,0],(.017,.060,.013)),ball(c+[.040,.268,0],(.017,.056,.013)),ball(c+[-.045,.018,.058],(.028,.022,.045)),ball(c+[.045,.018,.058],(.028,.022,.045)),ball(c+[-.066,.10,.030],(.020,.040,.020)),ball(c+[.066,.10,.030],(.020,.040,.020))]
    e=[ball(c+[s*.021,.192,.056],(.0062,.0075,.006)) for s in(-1,1)]+[ball(c+[0,.174,.062],(.008,.006,.005))];return [(cat(*p),None,Q['blankk'],'cloth','rab'),(cat(*e),None,Q['strap'],'gloss','eyes')]
Q['blankk']=hx('4a2438 6e3850 94506a b46c82 cc8a9a dea8b2 ecc4c8 f6dcdc fcecea fff8f6 ffffff')
def place_(a=-32):
    z=-.22;P=[(BX(-.9,.9,-.03,0,z-.3,.9),None,Q['tilef'],'x','floor'),(cat(BX(-.9,-.02,.07,.9,z-.02,z),BX(.40,.9,.07,.9,z-.02,z),BX(-.02,.40,.62,.9,z-.02,z)),None,Q['cup'],'wall','cab'),(BX(-.9,.9,0,.07,z-.05,z-.03),None,Q['strap'],'x','plinth')]
    P.append((cat(BX(-.02,.40,.05,.07,z-.32,z),BX(-.02,.40,.07,.64,z-.34,z-.32),BX(-.04,-.02,.05,.64,z-.34,z),BX(.40,.42,.05,.64,z-.34,z),BX(-.02,.40,.34,.355,z-.32,z-.04)),None,Q['dash'],'wood','inside'))
    d=cat(BX(-.02,.40,.075,.615,0,.022),BX(.02,.36,.115,.575,.022,.028));k=cat(cyl((.025,.36,.022),(.025,.36,.055),.008),ball((.025,.36,.06),(.016,.016,.012)));R=rot(0,-a,0);j=np.array([.40,0,0]);f=lambda m:trimesh.Trimesh((np.asarray(m.vertices)-j)@R.T+j+[0,0,z],m.faces,process=False);P+=[(f(d),None,Q['cup'],'wall','door'),(f(k),None,Q['must'],'gloss','knob')]
    P.append((cat(*[BX(x0,x0+.012,.10,.60,z,z+.002) for x0 in(-.24,-.5,-.76,.62)]),None,Q['cup'][:4],'x','gap'));return P
OC=camera(-16,24,540,(.01,.16,0))
def shot(a,x,door=-38):
    ps=place_(door)+rabbit()+[(trimesh.Trimesh(np.asarray(m.vertices)+np.array([.21,0,.23]),m.faces,process=False),)+tuple(r) for m,*r in capm()]+bottle(a,x);d=render(ps,OC,edge=.010,aon=16,aol=.18);A=d['A'];nm=np.array(d['names']+['']);im=d['im'];k=nm[d['pid']]=='floor';g=(np.minimum(np.abs(A[...,0]/.17-np.round(A[...,0]/.17)),np.abs(A[...,2]/.17-np.round(A[...,2]/.17)))<.018)&k;im[g]=(im[g]*.6).astype(np.uint8);d['im']=im
    # blank label: a plain stripe and a plain cross-free band, no brand
    k=nm[d['pid']]=='lab';y=A[...,1];s=k&((np.abs(y-.034)<.004)|(np.abs(y-.086)<.004));im[s]=Q['coral'][5]
    return light(d,amb=(.98,.88,.86),lit=np.zeros_like(d['m']))
if __name__=='__main__':
    if sys.argv[1]=='t':show([(shot(20,.06),None)],'/home/claude/px/vid/silentshield/ref/ob.png',2)
    else:
        n=9;o=[]
        for i in range(n):q=i/(n-1);e=1-(1-q)**2;x=lp(-.10,.06,e);o.append(shot(-(x-.06)/.057*57.3*-1+20,x,-38+4*math.sin(i)));print(i,flush=True)
        dump('obj',o)
