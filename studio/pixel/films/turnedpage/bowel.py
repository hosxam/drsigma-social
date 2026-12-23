"""large bowel in three pieces (left end, the piece taken out, right end), ray traced; folds, muscle bands, fat tags, real open ends"""
import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
import organ as O,time
t0=time.time();A_='/home/claude/px/vid/turnedpage/a/'
R0=.0275;HALF=.034
COL=hx('2e0a14 561826 86303a ac4a48 cc6a5c e08a74 eea890 f8c6ac fee0cc fff2e6 ffffff')
BAND=hx('4a1c1c 7a3a30 a65c4a c47e66 daa084 ecbea2 f6d4be fce6d6 fff4ea ffffff ffffff')
MUC=hx('3a0418 660c28 961e3c c03a50 de5e68 f28682 fcaea0 ffcfc0 ffe6da fff6f0 ffffff')
FAT=hx('4a2404 7c4a08 ae7414 d49a28 ecbc48 f8d674 fee8a2 fff4cc fffbe8 ffffff ffffff')
SICK=hx('1e0c16 3a1a28 5a2c3a 7a4450 966068 b07e80 c89c98 dcbab0 ecd6ca f8ece4 ffffff')
cy=lambda x:-.030*np.clip((np.abs(x)-.075)/.11,0,1.6)**2*1.0
def rr(x,th):
    u=(x+.4)/.030;h=np.abs(np.sin(np.pi*u))**.45;b=np.maximum.reduce([np.exp(-(((th-a+np.pi)%(2*np.pi)-np.pi)/.20)**2) for a in(1.25,1.25+2.09,1.25+4.19)]);e=np.clip((np.abs(np.abs(x)-HALF))/.010,0,1);return R0*(.90+(-.10+.20*h)*(1-.85*b)*(.25+.75*e)+.035*b)
def surf(x0,x1,n=180,m=130,f=None,s=1.):
    X=np.linspace(x0,x1,n);T=np.linspace(0,2*np.pi,m,endpoint=False);V=[]
    for x in X:r=(rr(x,T) if f is None else f(x,T))*s;V.append(np.stack([np.full(m,x),cy(x)+r*np.sin(T),r*np.cos(T)],1))
    F=[]
    for i in range(n-1):
        a=np.arange(m)+i*m;b=(np.arange(m)+1)%m+i*m;F+=[np.stack([a,b,a+m],1),np.stack([b,b+m,a+m],1)]
    return trimesh.Trimesh(np.concatenate(V),np.concatenate(F),process=False)
def band(x0,x1,a,n=160):
    X=np.linspace(x0,x1,n);T=np.linspace(a-.17,a+.17,9);V=[];F=[]
    for x in X:r=rr(x,T)+.0009*np.cos((T-a)/.17*1.5);V.append(np.stack([np.full(9,x),cy(x)+r*np.sin(T),r*np.cos(T)],1))
    for i in range(n-1):
        for j in range(8):p=i*9+j;F+=[[p,p+1,p+9],[p+1,p+10,p+9]]
    return trimesh.Trimesh(np.concatenate(V),np.array(F),process=False)
def end(x,sg):
    """the cut face: a ring of wall and the way in"""
    T=np.linspace(0,2*np.pi,130,endpoint=False);ro=rr(x,T);Rg=[]
    for k,d in((1.,0),(1.03,.0012),(1.0,.0026),(.90,.0030),(.80,.0012),(.74,-.004),(.72,-.02),(.60,-.045)):r=ro*k;Rg.append(np.stack([np.full(130,x+sg*d),cy(x)+r*np.sin(T),r*np.cos(T)],1))
    V=np.concatenate(Rg);F=[]
    for i in range(len(Rg)-1):
        for j in range(130):a,b=i*130+j,i*130+(j+1)%130;F+=[[a,b,a+130],[b,b+130,a+130]]
    return trimesh.Trimesh(V,np.array(F),process=False)
def tags(x0,x1,seed):
    r=np.random.default_rng(seed);o=[]
    for x in np.arange(x0+.012,x1-.010,.0125):
        a=1.25+4.19+r.normal(0,.12) if r.uniform()<.6 else 1.25+r.normal(0,.08);x_=x+r.uniform(-.002,.002);q=float(rr(x_,np.array([a]))[0])
        for j in range(3):s=trimesh.creation.icosphere(3);d=q+.0005+.0024*j;v=s.vertices*np.array([.0050,.0040,.0038])*(1.15-.24*j)*r.uniform(.8,1.25)+[x_+r.normal(0,.0015),cy(x_)+d*np.sin(a)-.0012*j,d*np.cos(a)];o.append(trimesh.Trimesh(v,s.faces,process=False))
    return trimesh.util.concatenate(o)
VW_=dict(w=440,h=520,ext=.300,cen=(0,-.004,0),yaw=24,pitch=10,aon=24,aol=.03,edge=.0035)
def piece(n,x0,x1,ends,pal=COL):
    L=[('b_'+n,surf(x0,x1,260),pal,'haustra')]+[('t%d_%s'%(i,n),band(x0,x1,a),BAND if n!='M' else SICK[1:],'smooth') for i,a in enumerate((1.25,1.25+2.09,1.25+4.19))]+[('f_'+n,tags(x0,x1,3 if n=='L' else 5),FAT,'lobe')]+[('e%d_%s'%(i,n),end(x,s),MUC,'wet') for i,(x,s) in enumerate(ends)]
    for k,m,_,_ in L:m.fix_normals() if k[0]=='f' else None;O._C[k]=[(k,m)]
    return [(k,'.',p,s) for k,_,p,s in L]
if __name__=='__main__':
    o={};o['L']=sprite(piece('L',-.26,-HALF,[(-HALF,1)]),**VW_);o['R']=sprite(piece('R',HALF,.26,[(HALF,-1)]),**VW_);o['M']=sprite(piece('M',-HALF,HALF,[(-HALF,-1),(HALF,1)],SICK),**VW_)
    v=o['L'];px=v['pix'];o['shift']=float((px((0,0,0))[0]-px((-HALF,0,0))[0]));o['dy']=float(px((0,0,0))[1]-px((-HALF,0,0))[1])
    T=np.linspace(-1.25,1.9,15);r=rr(HALF,T);S=np.stack([np.zeros(15),r*np.sin(T),r*np.cos(T)],1)*1.04;o['ring']=np.stack(px(S),1);o['ringL']=np.stack(px(S-[.0052,0,0]),1);o['ringR']=np.stack(px(S+[.0052,0,0]),1)
    gut=sprite([('sbowel','jejunum|ileum','gut','tube')],w=300,h=520,ext=.17,cen=(.0,.175,.05),yaw=-6,pitch=6,aon=16);o['gut']=gut
    q=[];sh=o['shift'];print(sh,o['dy'],time.time()-t0)
    for k in('L','R','M','gut'):o[k]=dict(im=o[k]['im'],m=o[k]['m'])
    pickle.dump(o,open(A_+'bowel.pkl','wb'))
    a=np.zeros((520,440,3),np.uint8)+30;b=a.copy()
    for k in 'LMR':a[o[k]['m']]=o[k]['im'][o[k]['m']]
    for k,s in(('R',-1),('L',1)):im,m=[np.roll(np.roll(z,int(round(s*sh)),1),int(round(s*o['dy'])),0) for z in(o[k]['im'],o[k]['m'])];b[m]=im[m]
    for p in o['ring']:cv2.circle(b,(int(p[0]),int(p[1])),2,(0,255,0),-1)
    c=a*0+30;[c.__setitem__(o[k]['m'],o[k]['im'][o[k]['m']]) for k in 'LR'];g=o['gut']['im'];cv2.imwrite(A_+'../t/b.png',cv2.resize(np.concatenate([a,c,b,g],1)[...,::-1],None,fx=1.6,fy=1.6,interpolation=0))
