"""the neck without skin, turned from front to back: windpipe, vessels, thyroid as its own layer, four parathyroids behind it"""
from ngeo import *
SC=3300.
def build():
    thyroid();o=lambda s,x,y,z:np.array((TX+s*x,Y0+y,z))
    th_=O._C['thy'][0][1];tv=bounds('trachea','.');
    def back(x,y):
        l=th_.ray.intersects_location([[x,y,-1.]],[[0,0,1.]]) [0];return l[:,2].min()
    def tb(y):
        k=(np.abs(tv[:,1]-(Y0+y))<.005)&(np.abs(tv[:,0]-TX)<.012);return tv[k][:,2].min() if k.any() else np.nan
    G=[]
    for i,(s,x,y,rz) in enumerate(((-1,.0170,.0085,14),(1,.0178,.0100,-10),(-1,.0165,-.0215,-16),(1,.0180,-.0235,12))):
        c=o(s,x,y,back(TX+s*x,Y0+y)-.0006);a=np.radians(rz);R=np.array([[np.cos(a),-np.sin(a),0],[np.sin(a),np.cos(a),0],[0,0,1]])
        f=lambda Q:ell((Q-c)@R,(0,0,0),(.0024,.0037,.0019))+(VN(Q.reshape(-1,3),500,12+i)*.00022).reshape(Q.shape[:-1])
        reg(f'pt{i}',mesh(f,c-.006,c+.006,.0003));G.append(c)
        # a little feeding artery from the side
        reg(f'pa{i}',tube(spl([c+[s*.0145,-.004 if y>0 else .006,.004],c+[s*.009,-.0035 if y>0 else .0035,-.0006],c+[s*.0045,-.001,-.0012],c+[s*.0012,0,-.0010]],24),np.linspace(.0008,.0005,24),8))
    yy=np.linspace(-.095,.018,44);R=[];zz=np.array([tb(y) for y in yy]);ok=~np.isnan(zz)&(yy<-.004);zz=np.interp(yy,yy[ok],zz[ok]);zz=gaussian_filter(zz,2.5)
    for y,zq in zip(yy,zz):
        w=.0088+.0006*np.sin(y*260);th=np.linspace(0,2*np.pi,24,endpoint=False);R.append(np.stack([TX-.0025+w*np.cos(th)*1.05,np.full(24,Y0+y),zq-.0030+.0040*np.sin(th)],1))
    reg('oes',loft(R));return G
OES=hx('24060c 460c18 6e1c26 90343a ae5050 c87068 de9282 eeb4a0 f8d2c0 fdeade ffffff');PT=hx('4a2408 7a420c a8641a cc8a2c e6ae48 f6cc6c fee298 fff2c4 fffbe6 ffffff')
BASE=[('jug','.','vein','smooth'),('car','.','artery','smooth'),('trachea','.','cart','cartilage'),('larynx','.','cart','cartilage'),('oes','.',OES,'skin')]
if __name__=='__main__':
    G=build();o=dict(b=[],t=[],p=[],yaw=[],g=[]);cam=lambda y,a:dict(ext=520/SC,cen=(TX,Y0-.004,Z1-.016),w=300,h=520,yaw=y,pitch=0,aol=.02,aon=a,edge=.004)
    Yw=[0,180] if 'test' in sys.argv else [0,15,30,46,62,78,94,110,126,142,156,168,176,180]
    for y in Yw:
        a=6 if 'test' in sys.argv else 16
        d=sprite(BASE,**cam(y,a));P=d['P'];zc=lambda q:(q['P']-np.array([TX,Y0-.004,Z1-.016]))@q['view']['R'].T
        t=sprite([('thy','.',THY,'lobe'),('tve','.','vein','x'),('tar','.','artery','x')],**cam(y,a));p=sprite([(f'pt{i}','.',PT,'x') for i in range(4)]+[(f'pa{i}','.','artery','x') for i in range(4)],**cam(y,a))
        z=lambda q:np.where(q['m'],zc(q)[...,2],-9).astype(np.float16)
        o['b'].append((d['im'],d['m'],z(d)));o['t'].append((t['im'],t['m'],z(t)));o['p'].append((p['im'],p['m'],z(p),p['pid'].astype(np.int8)));o['g'].append([tuple(map(float,d['pix'](g))) for g in G]);o['yaw'].append(y);print(y,time.time()-t0,flush=True)
    dump('neck' if len(Yw)>2 else 'neck_t',o);I=[]
    for i in ([0,1] if len(Yw)==2 else range(0,14,2)):
        for wt in(1,0):
            im=np.full((520,300,3),(20,26,50),np.uint8);zz=np.full((520,300),-8.)
            for q in([o['b'][i],o['t'][i],o['p'][i]] if wt else [o['b'][i],o['p'][i]]):k=q[1]&(q[2]>zz);im[k]=q[0][k];zz[k]=q[2][k]
            I.append(im)
    cv2.imwrite('/home/claude/px/vid/curledhand/t/neck.png',np.concatenate(I,1)[...,::-1])
