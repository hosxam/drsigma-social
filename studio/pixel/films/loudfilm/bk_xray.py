"""her chest film from the real meshes: path length through skin, lungs, ribs, spine, heart; soft patches and streaks low in both lungs along the real airways"""
import sys;sys.path.insert(0,'/home/claude/px/vid/pe')
from geochest import *
import organ,pickle,cv2
import os;os.chdir('/home/claude/px')
from art import noise
lp=lambda a,b,k:a+(b-a)*k
D='/home/claude/px/vid/loudfilm/a/';gf=gaussian_filter
o=pickle.load(open(D+'xr.pkl','rb'))
L=[(n,m) for n,m in organ._load('lung') if re.search('(?i)segment',n)];mm=trimesh.util.concatenate([m for _,m in L])
def dep(R):I,t,N,P=cast(mm,R,np.array([0,.47,0]),.60,300,520);return np.where(t>=0,P[...,2],np.nan)
zf=dep(np.eye(3));zb=dep(np.diag([-1.,1,-1]))[:,::-1];lu=np.nan_to_num(zf+zb);lu=np.clip(lu,0,.25)
he=np.minimum(o['he'],.09);lu=np.maximum(0,lu-he*1.0)
mu=np.minimum(o['sk'],.24)*1.0-lu*.95-o['tr']*.8+.35*he+o['ao']*.5+2.1*np.minimum(o['rib'],.014)+gf(np.minimum(o['vert'],.03),(1.5,0))*1.0
s=520/.60;ves=np.zeros((520,300))
for n,m in organ._load('lung'):
    if re.search('(?i)bronchus|posterior_basal$',n) and not re.search('(?i)cartil|segment|cartilage',n):
        v=np.asarray(m.vertices);x=np.round(150+v[:,0]*s).astype(int);y=np.round(260-(v[:,1]-.47)*s).astype(int);np.add.at(ves,(np.clip(y,0,519),np.clip(x,0,299)),1)
ves=np.minimum(ves,6)/6;yy,xx=np.mgrid[0:520,0:300].astype(float);inl=np.clip(lu/.05,0,1);ys=np.nonzero(lu.max(1)>.05)[0];y0,y1=ys.min(),ys.max();print('lung rows',y0,y1,'cols',np.nonzero(lu.max(0)>.05)[0][[0,-1]])
low=np.clip((yy-lp(y0,y1,.42))/((y1-y0)*.25),0,1);n1=noise(520,300,9,4);n2=noise(520,300,4,8);n3=noise(520,300,1.8,3)
bl=lambda cx,cy,rx,ry:np.exp(-(((xx-cx)/rx)**2+((yy-cy)/ry)**2))
Y=lambda f:lp(y0,y1,f)
pat=1.15*bl(84,Y(.74),36,46)+1.05*bl(216,Y(.78),30,44)+.6*bl(66,Y(.86),22,24)+.5*bl(240,Y(.90),16,24)+.55*bl(108,Y(.50),20,26)+.5*bl(196,Y(.52),18,24)
pat=np.clip(pat*(.80+.34*n1+.22*n2),0,1.3)*inl
mu0=mu+.030*gf(ves,1.)
st=gf(ves,2.6)*(.35+low);ret=np.exp(-(n2/.30)**2)*np.clip(low+.3,0,1)*inl;mu1=mu+.022*gf(ves,1.3)+.072*gf(pat,2)+.050*st*inl+.020*np.clip(n3+.6*n2,0,2)*pat+.012*ret
def film(mu,lo=None,hi=None):
    v=1-np.exp(-6.*np.clip(mu,0,1));b=o['sk']>.02
    if lo is None:lo,hi=np.percentile(v[b],[1,99])
    v=np.clip((v-lo)/(hi-lo),0,1)*b;return (v**1.45*.93+.05*b).astype(np.float32),lo,hi
a,lo,hi=film(mu0);b,_,_=film(mu1,lo,hi);print(a.shape)
sharp=lambda v:np.clip(v+(v-gf(v,2.))*.7,0,1);a,b=sharp(a),sharp(b)
Y0=max(0,y0-62);pickle.dump(dict(clear=a,v=b,pat=pat.astype(np.float32),rows=(y0,y1)),open(D+'xrayv.pkl','wb'))
P8=lambda h,w:np.tile(B8,(h//8+1,w//8+1))[:h,:w]
XP=hx('020408 060d16 0e1a28 182a3c 263e54 385670 50728c 7090a8 92aec0 b6ccd8 d6e4ea f4fafc')
rp=lambda v:XP[np.clip(np.floor(np.clip(v,0,.999)*12+P8(*v.shape)*.9),0,11).astype(int)].astype(np.uint8)
cv2.imwrite('/home/claude/px/vid/loudfilm/t/xr.png',np.concatenate([rp(a),rp(b)],1)[...,::-1])
