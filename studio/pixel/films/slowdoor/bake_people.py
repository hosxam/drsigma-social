import sys;sys.path.insert(0,'/home/claude/px/vid/slowdoor')
from r3 import *
import film3 as F3
from film3 import ramp
W,H=300,520;Y,X=np.mgrid[0:H,0:W].astype(float);PE='/home/claude/px/vid/pe/a/'
P_=dict(gold=hx('2a1408 4c260c 744012 9c5e1c c4822c dca444 ecc06a f6d892 fcecc0 fff8e6'),lilac=hx('241c3a 3e3460 5a5086 7a72a8 9a94c4 b8b4da d2d0ea e6e6f6 f6f6fc ffffff'),
 teal=hx('04201e 08383a 0e5452 18726c 2a9086 4cae9e 7ecab8 b0e2d2 dcf6ec ffffff'),navy=hx('0a0e26 141c42 202e62 304482 465ea0 647cba 8a9ed0 b2c0e4 dae2f4 ffffff'),
 coat=hx('3c4252 5c6476 7e889a 9ea8b8 bcc6d2 d4dce4 e6ecf0 f4f8fa fcfefe ffffff'),emer=hx('06200e 0c3a1c 14562c 207240 388e58 5caa76 8cc49c bcdec4 e2f4e6 ffffff'),
 rose=hx('2a0814 4c1024 781e38 a2324e c6506a dc7a8c eca4ae f6cacc fce6e4 ffffff'),plum=hx('1a0a26 30143e 4a225c 66347c 844e9a a272b4 c09ccc dcc6e2 f2e8f6 ffffff'))
bb=lambda h,w:np.tile(B8,(h//8+1,w//8+1))[:h,:w]
def rec(im,k,pal,ga=1.,off=0.):
    g=(im.astype(float)@np.array([.3,.59,.11]))/255.*ga+off;h,w=g.shape;q=pal[np.clip(np.floor(np.clip(g,0,.999)*len(pal)+bb(h,w)*.7),0,len(pal)-1).astype(int)];out=im.copy();out[k]=q[k];return out.astype(np.uint8)
def dress(im,m,hij,cl,fg=1.25,cg=1.02):
    """swap the pink scarf and the blue clothes for other cloth"""
    a=im.astype(int);r,g,b=a[...,0],a[...,1],a[...,2];dark=a.sum(-1)<70
    pink=m&~dark&(r>b)&(b>g-2);blue=m&~dark&(b>r+4)
    pink=cv2.medianBlur(pink.astype(np.uint8),3)>0;blue=(cv2.medianBlur(blue.astype(np.uint8),3)>0)&~pink
    pink&=m&~dark;blue&=m&~dark;o=rec(im,pink,P_[hij],fg);o=rec(o,blue,P_[cl],cg);return o
if __name__=='__main__':
    b=pickle.load(open(PE+'body.pkl','rb'));O={}
    O['bed']=[(dress(a,m,'gold','lilac',1.1,.92),m) for a,m in b['bed'][6:10]]
    fl=lambda a,m:(a[:,::-1].copy(),m[:,::-1].copy())
    O['mid']=[fl(dress(a,m,'navy','teal'),m) for a,m in b['st']];O['doc']=[fl(dress(a,m,'emer','coat',1.15,1.12),m) for a,m in b['st']]
    f=pickle.load(open(PE+'face.pkl','rb'))
    O['face']=[]
    for q in f[:3]:
        im,m,fc=q['im'],q['m'],q['face'];P=q['P'];o={}
        a=im.astype(int);blue=m&(a[...,2]>a[...,0]+4)&(P[...,1]<.62);bl=cv2.medianBlur(blue.astype(np.uint8),3)>0;sc=m&~fc&~bl
        for n,h,c in(('gold','gold','lilac'),('rose','rose','navy'),('emer','emer','coat')):
            z=rec(im,sc&(a.sum(-1)>70),P_[h],1.0,.0);z=rec(z,bl&(a.sum(-1)>70),P_[c],.82);o[n]=z
        O['face'].append(dict(ims=o,m=m,face=fc,P=P))
    pickle.dump(O,open(AD+'people.pkl','wb'))
    s=lambda a,m:np.dstack([a,m.astype(np.uint8)*255])
    show([s(*O['bed'][1]),s(*O['mid'][5]),s(*O['doc'][5]),s(*O['doc'][2])]+[s(O['face'][0]['ims'][k],O['face'][0]['m']) for k in('gold','rose','emer')],'/tmp/sd/p.png',k=1,cols=4)
