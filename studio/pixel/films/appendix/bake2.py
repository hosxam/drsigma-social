from bake1 import *
import lib3d as LB3
P_['hairb']=hx('0a080c 141014 1e181e 2a2228 362c32 44383e 54464c 68585c 807072 a09090 c8baba')
def close():
    """12 swelling steps of the appendix, seen close, same organs"""
    V=dict(w=300,h=520,ext=.150,cen=(-.052,.122,.08),yaw=6,pitch=2);fr=[]
    base=sprite([('colon','caecum|ascending|valve','colon','haustra',lift),('sbowel','terminal|ileum','gut','tube',lift)],aon=26,aol=.02,edge=.0025,**V);dump('close_bg',base)
    for i in range(12):
        s=i/11;reg('app',appendix(s,140));reg('meso',meso());pal=blendp('gut','inflamed',min(1,s*1.15))
        d=sprite([('app','.',pal,'tube'),('meso','.','fatd','lobe'),('colon','caecum|ascending|valve','colon','haustra',lift),('sbowel','terminal|ileum','gut','tube',lift)],aon=20,aol=.02,edge=.0025,**V);k=d['pid']<=1
        fr.append(dict(im=d['im'],m=d['m'],k=(d['pid']==0),view=d['view']))
    pickle.dump(fr,open(OUT+'close.pkl','wb'));return [fr[0],fr[11]]
def spine():
    """cut through the middle: bodies left of picture front, cord, spines"""
    cut=vertebra(True,1.);dc=disc(True,1.);L=[]
    for i in range(-3,4):
        o=np.array([0,i*.0262,-.0009*i*i]);a=np.radians(i*3.2);R=np.array([[1,0,0],[0,np.cos(a),-np.sin(a)],[0,np.sin(a),np.cos(a)]])
        reg(f'v{i}',trimesh.Trimesh(np.asarray(cut.vertices)@R.T+o,cut.faces,process=False));o2=o+np.array([0,.0131,-.0003]);reg(f'd{i}',trimesh.Trimesh(np.asarray(dc.vertices)@R.T+o2,dc.faces,process=False))
        L+=[(f'v{i}','.','bone','bone'),(f'd{i}','.','cart','cartilage')]
    c=[(0,y,-.0205-.0009*(y/.0262)**2) for y in np.linspace(-.11,.11,9)]
    reg('cordt',tube(c,lambda u:.0046,120,28));L.append(('cordt','.','nerve','smooth'))
    V=dict(w=300,h=520,ext=.150,cen=(0,.002,-.018),yaw=-62,pitch=6)
    # roots leaving toward the viewer under each arch
    for i in range(-3,4):
        y=i*.0262;z0=-.0205-.0009*i*i;reg(f'r{i}',tube([(.001,y+.006,z0-.002),(.012,y-.003,z0+.000),(.024,y-.010,z0+.004),(.044,y-.016,z0+.012)],lambda u:.0015+.0011*np.exp(-((u-.52)/.13)**2),50,16));L.append((f'r{i}','.','nerve','smooth'))
    d=sprite(L,aon=30,aol=.02,edge=.002,**V);d['roots']={i:np.stack(d['pix'](spl([(.001,i*.0262+.006,-.0225-.0009*i*i),(.012,i*.0262-.003,-.0205-.0009*i*i),(.024,i*.0262-.010,-.0165-.0009*i*i),(.044,i*.0262-.016,-.0085-.0009*i*i)],20)),-1) for i in range(-3,4)}
    d['cord']=np.stack(d['pix'](spl(c,60)),-1);dump('spine',d);return d
def xbody():
    """vertebral column + cord in the torso view, and same for the head profile"""
    ver=vertebra();dc=disc();cs=np.array([np.asarray(m.vertices).mean(0) for n,m in O._load('cord')]);cs=cs[np.argsort(cs[:,1])]
    fx=lambda y,k:np.interp(y,cs[:,1],cs[:,k]);L=[];ys=[];y=.155
    while y<.76:
        sc=1.30-.62*S01(np.array(y),.2,.72);ys.append((y,float(sc)));y+=.0268*sc
    for j,(y,sc) in enumerate(ys):
        z=(fx(y,2) if y>.3 else -.062+.10*(.3-y))+.0205*sc;o=np.array([fx(max(y,.3),0),y,z]);reg(f'V{j}',trimesh.Trimesh(np.asarray(ver.vertices)*sc+o,ver.faces,process=False));reg(f'D{j}',trimesh.Trimesh(np.asarray(dc.vertices)*sc+o+np.array([0,.0131*sc,0]),dc.faces,process=False));L+=[(f'V{j}','.','bone','bone'),(f'D{j}','.','cart','cartilage')]
    f=sprite(L,aon=16,aol=.03,**VW3);dump('column',f)
    c=sprite([('cord','.','nerve','smooth')],aon=8,aol=.02,**VW3);dump('cord',c)
    H3=dict(w=300,h=520,ext=.46,cen=(0,.745,-.01),yaw=60,pitch=0)
    s=sprite([('skinm','.','skin','skin'),('hair','.','hairb','smooth'),('brow','.','hairb','smooth')],aon=16,aol=.05,**H3);dump('hskin',s)
    b=sprite([('brain','Allen','brain','brain'),('cord','.','nerve','smooth')],aon=22,aol=.02,**H3);dump('hbrain',b)
    g=sprite(L,aon=12,aol=.03,**H3);dump('hcol',g);return [f,c,s,b,g]
if __name__=='__main__':
    w=sys.argv[1]
    if w=='a':show([torso(),belly()]+close(),'/tmp/ap/t2.png',k=1)
    if w=='b':show([spine()]+xbody(),'/tmp/ap/t3.png',k=1)

    if w=='c':show([spine()]+xbody()[2:3],'/tmp/ap/t3.png',k=1)
