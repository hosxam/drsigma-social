"""props: calcium ampoule, insulin vial, glucose bag, binder sachet, dialyser, blood tube, calendar; kidneys"""
from dset import *
C1=camera(-10,8,300,(0,0,0));PL1=[((-1.2,1.5,1.6),2.2,.3),((1.4,.4,1.),1.6,.2),((0,1.5,.6),1.6,.3)]
GL=hx('1c4a5c 2c6a7c 40889a 5ca6b4 7ec0ca a2d6dc c4e8ea def4f4 f0fbfb ffffff ffffff');AMB=hx('3a1404 642806 963f08 c45c0c e67e1a f89e36 ffbc5c ffd68a ffeab8 fff8e0 ffffff');BLD=hx('24020a 480612 740c1c a01626 c82832 e4483e f47058 fc9c80 fec6b0 fee4d8 ffffff')
MAGN=hx('2a0a3a 45145c 641f82 8430a8 a24ac8 ba6adc cf8eec e0b0f6 eeD0fc f8e8ff ffffff')
def rn(parts,cam=C1,w=300,h=520,aon=None):q=shot(parts,cam,w=w,h=h,aon=aon,pls=PL1,amb=(.66,.67,.74));q['im'][~q['m']]=0;return q
def lab(q,nm,col=None):
    ys,xs=np.nonzero(q['name']==nm);return xs.min(),ys.min(),xs.max(),ys.max()
def amp():
    R=rot(0,0,0);g=lathe([(.001,-.42),(.10,-.42),(.13,-.39),(.13,.16),(.10,.24),(.055,.29),(.050,.33),(.070,.37),(.070,.52),(.045,.60),(.001,.62)],48);ring=lathe([(.0525,.30),(.057,.31),(.0525,.32)],40);lb_=lathe([(.1315,-.33),(.1315,.10)],48);liq=0
    q=rn([(g,None,GL,'gloss','g'),(ring,None,C_['cob'],'gloss','r'),(lb_,None,C_['lem'],'x','lb')]);q['lb']=lab(q,'lb');return q
def vial():
    q=rn([(lathe([(.001,-.30),(.15,-.30),(.17,-.27),(.17,.10),(.13,.17),(.09,.19),(.09,.22),(.001,.22)],48),None,GL,'gloss','g'),(lathe([(.105,.20),(.11,.21),(.11,.30),(.10,.31),(.001,.31)],40),None,C_['chr'],'gloss','c'),(lathe([(.07,.31),(.07,.325),(.001,.33)],30),None,C_['cher'],'gloss','c2'),(lathe([(.172,-.23),(.172,.06)],48),None,C_['peach'],'x','lb')]);q['lb']=lab(q,'lb');return q
def bag():
    b=rbox(-.25,.25,-.36,.34,-.07,.07,.06,6);v=np.asarray(b.vertices).copy();v[:,2]*=1.2-.7*np.abs(v[:,1]/.36)**4;v[:,0]*=1-.10*np.clip((v[:,1]-.2)/.14,0,1);b=trimesh.Trimesh(v,b.faces,process=False)
    q=rn([(b,None,GL,'gloss','g'),(rbox(-.18,.18,-.20,.16,.085,.092,.003,3),None,C_['wh'],'x','lb'),(cat(cyl((-.08,-.35,0),(-.08,-.48,0),.028),cyl((.08,-.35,0),(.08,-.45,0),.028)),None,C_['cob'],'gloss','pt'),(tube(bz([(-.08,.33,0),(-.08,.47,0),(.08,.47,0),(.08,.33,0)]),.014,8),None,C_['chr'],'gloss','hk')]);q['lb']=lab(q,'lb');return q
def sach():
    b=rbox(-.24,.24,-.32,.32,-.04,.04,.036,5);v=np.asarray(b.vertices).copy();v[:,2]*=1.7*(1-np.abs(v[:,1]/.33)**3)+.12;b=trimesh.Trimesh(v,b.faces,process=False)
    q=rn([(b,None,C_['mint'],'gloss','g'),(cat(rbox(-.245,.245,.27,.33,-.012,.012,.004,2),rbox(-.245,.245,-.33,-.27,-.012,.012,.004,2)),None,C_['wh'],'x','e'),(rbox(-.18,.18,-.13,.15,.062,.070,.003,3),None,C_['wh'],'x','lb')]);q['lb']=lab(q,'lb');return q
def tub():
    q=rn([(lathe([(.001,-.46),(.05,-.45),(.09,-.40),(.10,-.33),(.10,.0)],40),None,BLD,'gloss','bl'),(lathe([(.10,.0),(.10,.34)],40),None,GL,'gloss','g'),(lathe([(.115,.30),(.12,.31),(.12,.46),(.11,.48),(.001,.48)],40),None,C_['lem'],'gloss','cap')]);return q
def dial():
    """hollow-fibre dialyser, open window on the fibres, on its clamp"""
    F=[]
    for i in range(-7,8):F.append(cyl((i*.0215,-.46,.10+.03*math.sin(i*2.1)),(i*.0215,.46,.10+.03*math.sin(i*2.1+1)),.0095,8))
    caps=cat(*[mv(lathe([(.001,0),(.20,0),(.215,.02),(.215,.10),(.19,.12),(.06,.19),(.035,.20),(.035,.27),(.001,.27)],48),rot(0 if s>0 else 180,0,0),(0,s*.46,0)) for s in(1,-1)])
    pt=cat(cyl((.18,.34,0),(.36,.34,0),.035),cyl((.18,-.34,0),(.36,-.34,0),.035));back_=lathe([(.195,-.46),(.195,.46)],48);v=np.asarray(back_.vertices);f=np.asarray(back_.faces);back_=trimesh.Trimesh(v,f[v[f][...,2].mean(1)<.02],process=False)
    q=rn([(cat(*F),None,BLD,'gloss','fb'),(back_,None,GL,'x','bk'),(caps,None,C_['cob'],'gloss','cp'),(pt,None,GL,'gloss','pt')],aon=None);q['fb']=lab(q,'fb');return q
o={}
for n,f in dict(amp=amp,vial=vial,bag=bag,sach=sach,tub=tub,dial=dial).items():
    q=f();o[n]={k:v for k,v in q.items() if k in('im','m','lb','fb')};print(n,time.time()-t0,flush=True)
save('prop',o);L=[]
for q in o.values():z=q['im'].copy();z[~q['m']]=(120,90,140);L.append(z)
pic('prop',L,1)
