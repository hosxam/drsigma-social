"""one CT slice through the pools at the base of the brain: cut the real brain meshes at that height"""
import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
import organ as O
O._C['brain']=[(n,m) for n,m in O._load('brain') if 'atrium' not in n.lower()]
OUT='/home/claude/px/vid/yellowwater/a/'
W_,H_=300,520;S=1330.;cz=-.003                       # px per metre
y,x=np.mgrid[0:H_,0:W_]
def cut(h,rx,tilt=0.):
    m=np.zeros((H_,W_),np.uint8);nrm=np.array([0,np.cos(tilt),np.sin(tilt)])
    for n,g in load('hra/brain.glb'):
        if not re.search(rx,n):continue
        s=g.section(plane_origin=[0,h,.010],plane_normal=nrm)
        if s is None:continue
        k=np.zeros((H_,W_),np.uint8)
        for p in s.discrete:q=np.stack([p[:,0]*S+150,260-(p[:,2]-cz)*S],1);kk=np.zeros_like(k);cv2.fillPoly(kk,[np.round(q*16).astype(np.int32)],1,shift=4);k^=kk
        m|=k
    return m>0

S=1660.;cz=.001
from scipy.ndimage import distance_transform_edt as edt,gaussian_filter as gf
def hull(m):c=np.argwhere(m)[:,::-1].astype(np.int32);k=np.zeros((H_,W_),np.uint8);cv2.fillPoly(k,[cv2.convexHull(c)],1);return k>0
if __name__=='__main__':
    t=-.20;h=.8125;a=cut(h,'.',t);w=cut(h,'white',t);cb=cut(h,'cerebell|hindbrain',t);hl=hull(a);ci=edt(~hl)-0
    e=cv2.getStructuringElement(2,(41,41));hl2=cv2.morphologyEx(np.pad(hl.astype(np.uint8),60),cv2.MORPH_CLOSE,e)[60:-60,60:-60]>0;inn=edt(~hl2)<3.2;ell=(np.abs((x-150)/114.)**2.2+np.abs((y-262)/143.)**2.2)<1;orb=ell&(y<235)&(~inn|((y<176)&(edt(~a)>4)));inn=(inn|ell);d=edt(~inn);bone=(d>0)&(d<10.5);dip=(d>4)&(d<7);sc=(d>=10.5)&(d<16.5);sk=(d>=16.5)&(d<18.6)
    r=np.random.default_rng(3);n1=gf(r.standard_normal((H_,W_)),.8);n1/=n1.std();n2=gf(r.standard_normal((H_,W_)),2.5);n2/=n2.std()
    csf=inn&~a&~orb;yy=y-260.;cx=150.
    # pools round the middle = the star; plus the side furrows and the front midline
    cen=np.hypot((x-cx),(yy+cz*0+ (.012-cz)*S*1.0+0))                                       # centre at the ring of arteries
    print('centre y',260-(.014-cz)*S)
    CYc=260-(.014-cz)*S;q=np.hypot((x-cx)*.9,(y-CYc));syl=(np.abs(np.abs(x-cx)-62)<34)&(y<CYc+8)&(y>CYc-60);mid=(np.abs(x-cx)<7)&(y<CYc);amb=(q<74)
    bl=csf&(amb|syl|mid);thin=csf&~bl
    dd=edt(csf);bw=np.clip(.75+.12*n2+.10*np.clip(dd-1,0,4)-.0035*q,0,1)*bl
    def rend(blood):
        v=np.zeros((H_,W_));v[inn]=.13;v[a]=.40;v[w]=.335;v[cb]=.385;v+=inn*(.030*n1+.012*n2);v=np.where(orb&a,v,v);v[orb]=.66+.09*n1[orb]+.05*n2[orb];v[orb&(edt(orb)<2.2)]=.86;v[bone]=.93+.03*n1[bone];v[bone&dip]=.80+.05*n1[bone&dip];v[sc]=.15+.03*n1[sc];v[sk]=.33
        v=np.where(bl,v*(1-min(1,blood*4))+min(1,blood*4)*np.maximum(v,.13+.02*n1+(.40*min(1,blood*2.2)+.34*max(0,blood-.45)/.55)*(.72+.28*bw/.9)),v)
        b=np.tile(B8,(H_//8+1,W_//8+1))[:H_,:W_];p=hx('05070b 10141a 1c222a 2a323c 3a4450 4c5866 62707e 7c8a98 9aa8b4 bac6d0 dae4ea fbffff');return p[np.clip(np.floor(np.clip(v,0,.999)*12+b*.8),0,11).astype(int)].astype(np.uint8)
    o=dict(lv=[rend(i/15) for i in range(16)],bl=bl,m=d<18.6,c=(150,CYc));pickle.dump(o,open(OUT+'ct.pkl','wb'));cv2.imwrite(OUT+'../v/ct.png',np.concatenate(o['lv'][::3],1)[...,::-1])
