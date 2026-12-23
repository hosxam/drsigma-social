from bake import *
def noise(h,w,s,seed=0):
    g=gaussian_filter(np.random.default_rng(seed).standard_normal((h,w)),s,mode='wrap');return g/g.std()
HAIR=hx('17161c 26252c 38373e 4c4a52 626068 7a7880 92909a aaa8b0 c2c0c8 dad8de f4f2f6')
SH=hx('0e120c 1c2416 2e3a22 445430 5c6e40 788a56 96a672 b4c094 d0d8b8 e8ecd8 fafcf2')
STW=hx('2c1604 542e0a 7e4c14 a66e22 c89038 e0b054 f0cc7a f8e0a2 fdf0c8 fffae6 ffffff')
src=open('/home/claude/px/vid/emptystore/b_man.py').read();i=src.index('N1=noise');j=src.index("def sv(n,d)");exec(src[i:j])
def hat():
    # crown + brim, tilted back a little ; head: x +-.078, z -.12..+.09, top .912
    pr=[(0,.098),(.030,.098),(.055,.092),(.074,.076),(.082,.050),(.086,.020),(.089,.002)];br=[(.089,.002),(.110,-.004),(.140,-.004),(.165,.002),(.186,.012),(.192,.013),(.186,.008),(.165,-.003),(.140,-.009),(.110,-.009),(.089,-.004)]
    f=lambda p:mv(T_(np.asarray(lathe(p,72).vertices)*[1,1,1.18],lathe(p,72).faces,process=False),rot('x',-9),(0,.836,-.012))
    c=f(pr);b=f(br);bd=f([(.0885,.004),(.0905,.004),(.0895,.026),(.0865,.026)])
    for q in(c,b,bd):q.fix_normals()
    return c,b,bd
def farmer():
    O_={}
    c,b,bd=hat();reg('hc',c);reg('hb',b);reg('hd',bd)
    for n,kw in(('bust',dict(w=420,h=600,ext=600/1050,cen=(0,.70,0.),yaw=0,pitch=0)),):
        LY=[('skinm','.',SKN,'skin'),('hair','.','bone','smooth')];D_=sprite(LY,**kw);D_['bald']=sprite(LY[:1],**kw);D_=finish(D_,True,HAIR,SH)
        H_=sprite([('skinm','.',SKN,'skin'),('hc','.',STW,'smooth'),('hb','.',STW,'smooth'),('hd','.',hx('1a0806 38120c 5a1c12 7c2a1a 9c3c26 b8543a d07456 e49a7c f2c0a8 fce4d6 ffffff'),'smooth')],**kw);k=H_['pid']>=1
        P=H_['P'];x,y,z=P[...,0],P[...,1]-.836,P[...,2]+.016;r=np.hypot(x,z/1.18);th=np.arctan2(x,z);w=np.sin(r*900)*np.sign(np.sin(th*90+np.floor(r*900/np.pi)*np.pi/2));w=np.where(H_['pid']==1,np.sin(y*900)*np.sign(np.sin(th*60+np.floor(y*900/np.pi)*np.pi/2)),w);im=H_['im'].astype(float);q=(H_['pid']==1)|(H_['pid']==2);im[q]*=(1+.16*w[q])[:,None]
        a=D_['im'].astype(float);sh=np.zeros_like(k);sh[14:]=k[:-14];sh&=D_['m']&~k&(P[...,1]>.80);a[sh]*=.62
        a[k]=im[k];O_[n]=dict(im=np.clip(a,0,255).astype(np.uint8),m=D_['m']|k,view=D_['view'],hat=k)
    dump('farmer',O_);show([O_['bust']],ME+'t.png',k=1)
def hattop():
    c,b,bd=hat();reg('hc',c);reg('hb',b);reg('hd',bd);H_=sprite([('hc','.',STW,'smooth'),('hb','.',STW,'smooth'),('hd','.',hx('1a0806 38120c 5a1c12 7c2a1a 9c3c26 b8543a d07456 e49a7c f2c0a8 fce4d6 ffffff'),'smooth')],w=260,h=280,ext=.50,cen=(0,.88,-.016),yaw=25,pitch=62,aon=24,aol=.05)
    P=H_['P'];x,y,z=P[...,0],P[...,1]-.836,P[...,2]+.016;r=np.hypot(x,z/1.18);th=np.arctan2(x,z);w=np.sin(r*900)*np.sign(np.sin(th*90+np.floor(r*900/np.pi)*np.pi/2));im=H_['im'].astype(float);q=H_['pid']<2;im[q]*=(1+.16*w[q])[:,None];dump('hat',dict(im=np.clip(im,0,255).astype(np.uint8),m=H_['m']))
if __name__=='__main__':
    for k in sys.argv[1:]:globals()[k]()
