from bgeo import *
import bgeo
CART=hx('1c1a10 3a3420 5e5634 867c50 aca06e ccc090 e4dab0 f4ecce fdf8e8 ffffff ffffff')
P_['cart']=CART
def lay(extra=(),p=THY):return [(a,b,(CART if a in('trachea','larynx') else p if a=='thy' else c),d) for a,b,c,d in LAY(extra)]
def infl():
    """swollen, angry gland with real splits in it"""
    from skimage.measure import marching_cubes
    def f(Q):
        P=Q.reshape(-1,3);g=gland(Q)-.0022;n=np.abs(VN(P*np.array([1,.7,1]),95,21)).reshape(g.shape);cr=np.clip(1-n/.085,0,1);return g+.0040*cr
    m=mesh(f,(TX-.044,Y0-.046,.0),(TX+.044,Y0+.044,.080),.0008);reg('thy',m)
KP=lambda d:dict(KEEP(d),P=d['P'].astype(np.float32))
if __name__=='__main__':
    thyroid();o=[]
    d=sprite(lay(),**dict(CAM(2500.,Y0-.004,yaw=34,aon=18),pitch=6));q=KP(d);q['pt']={k:tuple(float(a) for a in d['pix'](np.array(v))) for k,v in dict(isth=(TX,Y0-.016,Z2),lobe=(TX+.021,Y0-.008,Z1),lobe2=(TX-.021,Y0-.008,Z1),up=(TX+.022,Y0+.024,Z1-.01),lar=(TX,Y0+.03,Z1),tra=(TX,Y0-.05,Z1)).items()};dump('neck34',q);o.append(d);print(q['pt'])
    k=dict(CAM(3300.,Y0-.004,yaw=-14,w=150,h=330,aon=16));k['ext']=330/1850.
    L=[a for a in lay() if a[0] not in('jug','car')];g=sprite(L,**k);o.append(g)
    ANG=hx('30040a 5a0a10 8a141a b8242a dc4034 f06448 fa8e64 ffb68a ffd8b4 fff0de ffffff')
    infl();L=[(a,b,ANG if a=='thy' else c,d_) for a,b,c,d_ in L if a not in('tar','tve')];g2=sprite(L,**k);o.append(g2);dump('two',[KP(g),KP(g2)])
    show(o,A_+'../tmp/g.png',k=2)
