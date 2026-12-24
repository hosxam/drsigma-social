"""real womb mesh, tubes, ovaries; the left ovary carries a cyst from 0 to 5 cm (true scale to the womb)"""
import sys;sys.path.insert(0,'/home/claude/px/vid/stucktraveller')
import anat as A
from anat import *
import time
A_='/home/claude/px/vid/latebubble/a/';W_='/home/claude/px/vid/latebubble/w/'
OC=np.array([.0605,.0705,-.026])
CYP=hx('2a2038 4c3650 78526a a27080 c69496 deb4aa eed0c2 f8e6da fff6ee ffffff')
def cyst(g):
    r=.0035+(.028-.0035)*g;c=OC+np.array([.007+.006*g,-.007-.021*g,.006+.004*g]);return c,r
def lay(g,solo=False,noR=False):
    L=layers(0.);c,r=cyst(g);K=O._C['kitU'];
    if solo:K=[x for x in K if x[0] in('ovL','lgL','tubeL','fimL')]
    K=K+([('cyst',sph(c,(r*1.03,r*.99,r),10,6,.012,4))] if g>0 else []);O._C['kitU']=K;return L+([('kitU','cyst',CYP,'smooth')] if g>0 else [])
_B=lambda h,w:np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]
def skinit(d,g):
    """the cyst wall is thin: light comes through it, fine vessels run over it, ovary stretches over its root"""
    if g<=0:return d
    im=d['im'].astype(float);k=d['pid']==d['names'].index('cyst');P=d['P'];c,r=cyst(g);n=(P-c)/r;h,w=k.shape;s=h/d['view']['s'] if 0 else d['view']['s'];rr=r*s
    lt=np.array([-.48,.60,.64]);lt/=np.linalg.norm(lt);df=np.clip(n@lt,0,1);bk=np.clip(n@np.array([.62,-.62,-.05]),0,1);rim=np.clip(1-n[...,2],0,1)
    v=.34+.30*df+.62*bk**1.8*np.clip(1.15-rim,0,1)-.30*rim**3+.02*vn(P,200,3);pal=hx('1c1434 34265a 584480 8468a0 ae90b8 d0b4c8 e8d2d6 f6e8e2 fffaf2 ffffff')
    q=pal[np.clip(np.floor(np.clip(v,0,.99)*10+(_B(h,w)-.5)*.8),0,9).astype(int)].astype(float)
    if rr>14:
        ax=np.array([-.42,.82,.30]);ax/=np.linalg.norm(ax);u1=np.cross(ax,[0,0,1.]);u1/=np.linalg.norm(u1);u2=np.cross(ax,u1);th=np.arccos(np.clip(n@ax,-1,1));az=np.arctan2(n@u2,n@u1)
        def dist(z):return np.abs((az-z+np.pi)%(2*np.pi)-np.pi)*np.sin(th)*rr
        for j,z0 in enumerate(np.arange(7)*2*np.pi/7+.3):
            main=z0+.16*np.sin(th*4+j*2)+.05*np.sin(th*11+j);end=1.9+.35*np.sin(j*2.3);wd_=np.clip(1.5*(1-th/end)+.45,.45,2)*min(1.6,rr/60);L=(dist(main)<wd_)&(th<end)
            for sg,t0 in((1,.75+.1*(j%3)),(-1,1.05+.12*(j%2))):br=main+sg*np.clip(th-t0,0,9)*.42;L|=(dist(br)<.62*wd_)&(th>t0)&(th<end+.1)
            L&=rim<.95;c_=np.array([190,46,86]) if j%3 else np.array([98,78,186]);q[L]=q[L]*.42+c_*.58
        cap=(n@np.array([-.42,.82,.1]))+.10*vn(P,120,5);kk=cap>.80;pv=OV[np.clip(np.floor(np.clip(.12+.55*df+.05*vn(P,300,4)-.5*np.clip(.90-cap,0,.1),0,.99)*10+(_B(h,w)-.5)*.8),0,9).astype(int)];q[kk]=pv[kk];e=(cap>.76)&(cap<=.80);q[e]=q[e]*.6
    wd=(np.abs(n[...,0]+.40)<.13)&(np.abs(n[...,1]-.44)<.16)&(n[...,2]>0)&(np.abs(n[...,0]+.40)>.018)&(np.abs(n[...,1]-.44)>.018);q[wd]=q[wd]*.25+np.array([255,255,255])*.75
    H_=(np.hypot(n[...,0]-.44,n[...,1]+.50)<.07)&(n[...,2]>0);q[H_]=255
    e=k&~((np.roll(k,1,0))&(np.roll(k,-1,0))&(np.roll(k,1,1))&(np.roll(k,-1,1)));im[k]=q[k];im[e]=(24,8,34);d['im']=np.clip(im,0,255).astype(np.uint8);return d
V=dict(wide=dict(cen=[.005,.066,-.03],ext=.335*520/300),med=dict(cen=[.040,.064,-.03],ext=.165*520/300),close=dict(cen=[.068,.050,-.02],ext=.088*520/300))
if __name__=='__main__':
    t=time.time();a=sys.argv[1:]
    if 'test' in a:
        o=[skinit(sprite(lay(g),300,520,aon=8,**V[n],yaw=0,pitch=0),g) for n,g in(('wide',1.),('med',.5),('close',1.))];show(o,W_+'an.png',k=1.4,bg=(20,52,44));print(time.time()-t)
    if 'bake' in a:
        out={}
        for n in V:
            b=sprite([('pelvis','(?i)compact|sacrum|coccyx',BN,'bone')],300,520,aon=14,**V[n],yaw=0,pitch=0);out[n+'_b']=(b['im'],b['m']);R=[]
            for g in({'wide':[0,1.]}.get(n) or [0]+list(np.linspace(.04,1,13))):
                d=skinit(sprite(lay(g),300,520,aon=14,**V[n],yaw=0,pitch=0),g);c,r=cyst(g);x,y=d['pix'](c);R.append((d['im'],d['m'],(float(x),float(y),float(r*d['view']['s'])),d['pid']==(d['names'].index('cyst') if g>0 else -9)));print(n,round(g,2),R[-1][2],round(time.time()-t,1),flush=True)
            out[n]=R
        # the tube's open end on its own, near
        O._C['kitF']=[('tubeL',tube(tpath(1),rad(0,1),30)),('fimL',fimb(1))];d=sprite([('kitF','tube',TB,'wet'),('kitF','fim',FM,'wet')],300,300,aon=16,cen=[.0775,.0665,-.018],ext=.060,yaw=0,pitch=0);out['fim']=(d['im'],d['m']);pickle.dump(out,open(A_+'anat.pkl','wb'));show([dict(im=d['im'],m=d['m'])],W_+'fim.png',k=2)
