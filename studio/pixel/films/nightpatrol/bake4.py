import sys;sys.path[:0]=['/home/claude/px/mesh']
from organ import *
import organ
D='/home/claude/px/vid/nightpatrol/a/';gf=gaussian_filter
src=open('/home/claude/px/vid/pe/bake_chest.py').read();i=src.index('def rast(');exec(src[i:src.index("if 'xray' in",i)])
P8=lambda h,w:np.tile(B8,(h//8+1,w//8+1))[:h,:w]
def rp(v,p,d=.8):h,w=v.shape;return p[np.clip(np.floor(np.clip(v,0,.999)*len(p)+P8(h,w)*d),0,len(p)-1).astype(int)].astype(np.uint8)
o=pickle.load(open(D+'xr.pkl','rb'));V=np.concatenate([np.asarray(m.vertices) for n,m in organ._load('lung') if re.search('(?i)segment',n)])
def mesh(rx):return trimesh.util.concatenate([m for n,m in organ._load('lung') if re.search(rx,n)])
def dep(mm,R):I,t,N,P=cast(mm,R,np.array([0,.47,0]),.60,300,520);return np.where(t>=0,P[...,2],np.nan)
def thick(rx):m=mesh(rx);a=dep(m,np.eye(3));b=dep(m,np.diag([-1.,1,-1]))[:,::-1];return np.clip(np.nan_to_num(a+b),0,.25)
lu=thick('(?i)segment');rl=thick('(?i)right_(superior|posterior_basal|medial_basal|lateral_basal|anterior_basal)_broncho')
he=np.minimum(o['he'],.09);lu=np.maximum(0,lu-he);s=520/.60;ves=np.zeros((520,300));brn=np.zeros((520,300))
for n,m in organ._load('lung'):
    if re.search('(?i)bronchus|posterior_basal$',n) and not re.search('(?i)cartil|segment|cartilage',n):
        v=np.asarray(m.vertices);x=np.round(150+v[:,0]*s).astype(int);y=np.round(260-(v[:,1]-.47)*s).astype(int);k=(np.clip(y,0,519),np.clip(x,0,299));np.add.at(ves,k,1)
        if re.search('(?i)right_(lower|superior_b|.*basal)',n):np.add.at(brn,k,1)
ves=gf(np.minimum(ves,6)/6,1.);brn=gf(np.minimum(brn,4)/4,.8);n1=gf(np.random.default_rng(3).standard_normal((520,300)),5);n1/=n1.std()
PX=hx('020408 060d16 0e1a28 182a3c 263e54 385670 50728c 7090a8 92aec0 b6ccd8 d6e4ea f4fafc')
def img(k):
    sick=gf(np.clip(rl/.10,0,1),1.2)*k
    mu=np.minimum(o['sk'],.24)-lu*.95-o['tr']*.8+.35*he+o['ao']*.5+1.7*np.minimum(o['rib'],.014)+gf(np.minimum(o['vert'],.03),(1.5,0))+.030*ves
    v=1-np.exp(-6.*np.clip(mu,0,1));b=o['sk']>.02
    if k==0:img.q=np.percentile(v[b],[1,99])
    lo,hi=img.q;v=np.clip((v-lo)/(hi-lo),0,1)*b;v=v**1.45*.93+.05*b;q=.88*k*gf(np.clip(rl/.05,0,1),1.6);v=v*(1-q)+q*(.80+.035*n1-.42*np.clip((brn-.25)*1.5,0,1));return rp(v,PX,.9)
r=dict(ok=img(0),sick=img(1),rl=rl>.02);pickle.dump(r,open(D+'xray.pkl','wb'));cv2.imwrite(D+'../t/xr.png',np.concatenate([r['ok'],r['sick']],1)[...,::-1])
