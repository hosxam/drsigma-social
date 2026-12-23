"""the same man twice: blue shirt bib 1, orange shirt bib 2"""
from body import *
import time
from PIL import Image,ImageDraw,ImageFont
HERE='/home/claude/px/vid/movedstart/'
BLUE=hx('06102e 0a1c4c 10306e 184a94 2468ba 388ad6 58a6e8 84c2f4 b0dafa d8eefe ffffff')
ORAN=hx('3a0c04 5e1a04 8a2e04 b84808 de660e f6861c ffa53e ffc168 ffd998 ffeecc ffffff')
SAND=hx('241a10 40301c 5e4a2e 7e6642 9c8258 b89e70 d0b88a e2cea6 f0e2c4 faf2e0 ffffff')
WHT=hx('2c3244 4c5468 70788c 949cae b4bac8 ced2dc e2e4ea f0f1f4 fafafc ffffff ffffff')
GREY=hx('16161c 26262e 3a3a42 52525a 6a6a72 84848c 9e9ea4 b8b8be d0d0d4 e6e6e8 ffffff')
bibsel=lambda c:(~isarm(c))&(c[:,2]>.02)&(np.abs(c[:,0])<.098)&(c[:,1]>.33)&(c[:,1]<.50)
O._C['h_bib']=[('h_bib',shell(bibsel,.0155,4))]
O._C['h_shoe']=[('h_shoe',shell(lambda c:(c[:,1]<-.80),.013,10))]
def _sh(v):return .010+.027*(1-ss_(v[:,1],.02,.20))*(~isarm(v))
O._C['h_shirt']=[('h_shirt',shell(lambda c:(isarm(c)&(c[:,1]>.36))|((~isarm(c))&(c[:,1]>.02)&(c[:,1]<.625-.05*np.clip(c[:,2]/.1,0,1)*(np.abs(c[:,0])<.08))),_sh,6))]
def layers(k):
    return [('h_skinc','.',SK,'skin'),('h_hair','.',GREY,'skin'),('h_brow','.',GREY,'x'),('h_trou','.',NAVY if k==1 else SAND,'bone'),('h_shoe','.',WHT,'bone'),('h_shirt','.',BLUE if k==1 else ORAN,'bone'),('h_bib','.',WHT,'x')]
_f=ImageFont.truetype('/home/claude/px/vt.ttf',160)
def _digit(n):
    I=Image.new('L',(200,200));ImageDraw.Draw(I).text((100,100),str(n),font=_f,fill=255,anchor='mm');a=np.array(I)>127;y,x=np.nonzero(a);return a[y.min():y.max()+1,x.min():x.max()+1]
DG={1:_digit(1),2:_digit(2)}
def rest(d,P):
    g=lambda k:np.array(P.get(k,(0,0,0)),float);X=d['P'].astype(float);X=(X-g('root'))@rot(*g('rroot'));j=np.array(J['waist']);W=(X-j)@rot(*g('waist'))+j;j=np.array(J['neck']);return W,(W-j)@rot(*g('neck'))+j
def dress(d,P,k):
    """number on the bib, short grey beard"""
    X,Hd=rest(d,P);nm=np.array(d['names']+['']);pid=nm[d['pid']];im=d['im'];b=pid=='h_bib';D=DG[k];h,w=D.shape;u=(X[...,0]+.052)/.104;v=(.488-X[...,1])/.146
    if k==1:u=(X[...,0]+.034)/.068
    q=b&(u>=0)&(u<1)&(v>=0)&(v<1);n=np.zeros(b.shape,bool);n[q]=D[(v[q]*h).astype(int),(u[q]*w).astype(int)];im[n]=(20,24,40)
    e=b&((X[...,1]>.4965)|(X[...,1]<.334));im[e]=(150,156,172)
    x,y,z=np.abs(Hd[...,0]),Hd[...,1],Hd[...,2];r=np.random.default_rng(3);nn=gaussian_filter(r.standard_normal(b.shape),(.9,.5));nn/=nn.std()
    be=(pid=='h_skinc')&(z>-.02)&(z<.088)&(y<np.interp(x,[0,.028,.046,.058,.066],[.754,.755,.762,.790,.812]))&(y>.688+.0*x)&(Hd[...,1]>np.interp(x,[0,.03,.055,.07],[.682,.688,.712,.75]))&~(((x/.024)**2+((y-.7375)/.0085)**2)<1)
    kk=be&(nn>-.9);l=im.mean(-1)/255;im[kk]=GREY[np.clip((2.4+l*8.0+nn*.7),0,9).astype(int)][kk];return d
_sp=sprite
def lo(P):
    f=poser(P);return min(f(np.asarray(O._C[n][0][1].vertices,float),n)[:,1].min() for n in('h_shoe','h_trou'))
def shot(k,P,ground=1,**kw):
    P=dict(P)
    if ground:r=np.array(P.get('root',(0,0,0)),float);r[1]-=lo(P)+.915;P['root']=r
    d=dress(face(_sp(layers(k),deform=poser(P),**kw),P),P,k);return {a:d[a] for a in('im','m','view')}
def L(a,b,k):
    ks=set(a)|set(b);z=np.zeros(3);return {i:np.array(a.get(i,z),float)*(1-k)+np.array(b.get(i,z),float)*k for i in ks}
def seq(kf,ts):
    o=[]
    for t in ts:
        for (a,p),(b,q) in zip(kf,kf[1:]):
            if t<=b:k=(t-a)/(b-a);o.append(L(p,q,k*k*(3-2*k)));break
        else:o.append(kf[-1][1])
    return o
ST=dict(shL=(2,0,-13),shR=(2,0,13),elL=(-12,0,0),elR=(-12,0,0),neck=(3,0,0))
ST2=dict(ST,waist=(1.5,0,1),neck=(5,0,-2),shL=(4,0,-14),shR=(0,0,14))
CO1=dict(ST,waist=(14,0,2),neck=(12,0,0),shR=(-56,42,6),elR=(-122,0,0),shL=(-8,0,-10),elL=(-22,0,0),hipL=(-6,0,0),hipR=(4,0,0))
CO2=dict(CO1,waist=(30,0,3),neck=(24,0,2),hipL=(-14,0,0),hipR=(-8,0,0),knL=(16,0,0),knR=(16,0,0))
SI=dict(root=(0,-.47,0),waist=(6,0,0),neck=(10,0,0),hipL=(-88,0,-5),hipR=(-88,0,5),knL=(86,0,0),knR=(84,0,0),shL=(-16,-14,-12),shR=(-16,14,12),elL=(-30,0,0),elR=(-30,0,0))
SI2=dict(SI,waist=(13,0,0),neck=(24,0,0))
def wk(i,n=12):
    f=2*np.pi*i/n;h=lambda q:-23*np.sin(q)-3;kn=lambda q:7+46*max(0,np.cos(q+.25))**2;a=lambda q:22*np.sin(q)
    return dict(hipL=(h(f),0,0),hipR=(h(f+np.pi),0,0),knL=(kn(f),0,0),knR=(kn(f+np.pi),0,0),anL=(-6,0,0),anR=(-6,0,0),shL=(a(f),0,-13),shR=(a(f+np.pi),0,13),elL=(-26-8*np.sin(-f),0,0),elR=(-26+8*np.sin(-f),0,0),waist=(4,0,1.5*np.sin(f)),neck=(2,0,0))
full=dict(cen=(0,.018,.02),ext=1.95,w=300,h=420,pitch=4,aol=.1,aon=16)
sit=dict(cen=(0,-.21,.10),ext=1.5,w=300,h=330,pitch=4,aol=.1,aon=16)
B={}
for k in(1,2):
    B[f'walk{k}']=lambda k=k:[shot(k,wk(i),yaw=64,**full) for i in range(12)]
    B[f'stand{k}']=lambda k=k:[shot(k,L(ST,ST2,.5-.5*np.cos(2*np.pi*i/8)),yaw=16,**full) for i in range(8)]
    B[f'sit{k}']=lambda k=k:[shot(k,p,yaw=60,ground=1,**sit) for p in seq([(0,ST),(.7,SI),(1,SI2)],np.linspace(0,1,9))]
B['cough']=lambda:[shot(1,p,yaw=56,**full) for p in seq([(0,ST),(.4,CO1),(.7,CO2),(1.,CO1)],np.linspace(0,1,10))]
LY=dict(rroot=(-90,0,0),root=(0,0,0),shL=(0,0,-4),shR=(0,0,4),elL=(-6,0,0),elR=(-6,0,0),neck=(4,0,0))
if __name__=='__main__':
    if sys.argv[1]=='test':
        d=[shot(1,ST,yaw=16,**full),shot(2,wk(0),yaw=64,**full),shot(1,wk(3),yaw=64,**full),shot(1,CO1,yaw=56,**full),shot(1,CO2,yaw=56,**full),shot(2,SI,yaw=60,**sit),shot(2,SI2,yaw=60,**sit)]
        show(d,HERE+'t.png');sys.exit()
    for k in(sys.argv[1:] or B):
        t=time.time();d=B[k]();pickle.dump(d,open(HERE+f'a/{k}.pkl','wb'));print(k,len(d),round(time.time()-t,1),flush=True)
