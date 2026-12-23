"""live faces: Y = him (brown hair, blue striped pyjamas), F = his father, wife in a mint scarf"""
import sys;sys.path.insert(0,'/home/claude/px/vid/yellowlunch')
src=open('/home/claude/px/vid/yellowlunch/lp_people.py').read().split("if __name__")[0].split("class Man(FA.Man):")
exec(src[0]);tail_=src[1].split("def s_col(X)")[1]
FA.PAL['Y']=dict(SK=hx('2c140c 50260f 763c1a 9c562a be7440 d6904f e8ac70 f4c896 fbdeb8 fff0d6'),LIP=hx('381410 6a2c28 92483e ae6250 c87e6c de9c86 f0c0ac'),IR=hx('0c1206 1e2a10 36461c 54682a 768a3e 9cac5e c4cc92'),BR=hx('0c0607 1a0d0b 2e1812 4a2a1e 6a4230'))
FA.PAL['F']=dict(FA.PAL['P'],SK=hx('2a120c 4c2214 703820 945030 b46c42 cc8656 e0a274 eebc92 f8d6b2 fdeacc'),BR=hx('4a4a54 6a6a74 8a8a92 aaaab0 cacace'))
WHT=FA.SCP.copy();YEL=hx('5c3a0c 8c6414 bc921c dcb62c f0d048 fae682 fff6bc')
def ramp_(v,p,b):return p[np.clip(np.floor(v*len(p)+(b-.5)*.75),0,len(p)-1).astype(int)].astype(np.uint8)
def s_col(X):x=np.abs(X)/1000;return (.655+1.15*x**1.35-.03*np.exp(-(X/1000/.03)**2))*1000
class Man(FA.Man):
    def __init__(s,n,who):
        super().__init__(n,who);s.K={};X,Y=s.X,s.Y;ax=np.abs(X);b=np.tile(B8+.5,(s.h//8+1,s.w//8+1))[:s.h,:s.w];s.b=b;n=noise(s.h,s.w,max(.6,.75/s.e*.7),4);N2=gf(np.random.default_rng(8).standard_normal((s.h,s.w)),(max(1.,2.2/s.e),max(.5,.55/s.e)));N2/=N2.std()
        L=hx('4a5074 767ca0 a4aac6 ccd0e2 e8eaf4 fafafe ffffff')
        if who=='Y':
            k=s.m&(Y<s_col(X)-2)&((np.abs((X+500)%17.-8.5)<2.1));lum=(s.im@np.array([.3,.59,.11]))/255.;s.im[k]=ramp_(np.clip(lum*1.15+.18,0,.99),L,b)[k]
            k=s.m&(Y<s_col(X)-9)&(ax<2.2);s.im[k]=ramp_(np.clip(lum*.9+.02,0,.99),hx('0a1236 1c2c6c 3852a8 6684d0 a8bcea'),b)[k]
            for y0 in(600,560,520):k=((X/3.4)**2+((Y-y0)/3.4)**2<1)&s.m;s.im[k]=(250,250,255);k=((X/3.4)**2+((Y-y0)/3.4)**2<1.6)&((X/3.4)**2+((Y-y0)/3.4)**2>=1)&s.m;s.im[k]=(20,26,70)
        mo=(ax/27.)**2+((Y-729)/8.5)**2<1;jw=(Y<742-.24*np.clip(ax-26,0,40)+.95*np.clip(ax-40,0,40))&(Y>686+18*np.clip(ax/60,0,1.4)**2.6)&(ax<70)&s.m&~mo
        lum=s.im@np.array([.3,.59,.11])
        if who=='Y':   # short brown beard, close cut, soft edge
            q=np.clip(np.minimum((742-.24*np.clip(ax-26,0,40)+.95*np.clip(ax-40,0,40)-Y)/6.,(Y-(686+18*np.clip(ax/60,0,1.4)**2.6))/5.),0,1);k=jw&(q*.80+.22*N2>b);s.im[k]=ramp_(np.clip(.26+.10*N2+.28*lum/255-.003*np.maximum(0,ax-30),0,.99),hx('120908 1e100c 301a13 48291e 643d2d 845640 a87a60'),b)[k]
        else:
            k=jw&(n>-.2);s.im[k]=ramp_(np.clip(.45+.14*N2+.3*lum/255,0,.99),hx('3a3a44 5c5c66 7e7e88 a0a0a8 c2c2c8 e0e0e4 f8f8fa'),b)[k]
        s.sw=[(np.random.default_rng(i).uniform(-46,46),np.random.default_rng(i+50).uniform(836,862)) for i in range(16)]
    def draw(s,yel=0.,sick=0.,**k):
        key=(round(yel*24),round(sick*8),tuple(sorted((a,str(np.round(v,2))) for a,v in k.items())))
        if key in s.K:return s.K[key]
        y=round(yel*24)/24;s.C.clear();FA.SCP=WHT*(1-y)+YEL*y;im=super().face(**k).copy();FA.SCP=WHT;X,Y=s.X,s.Y;b=s.b;a=im.astype(int);sk=s.m&(a[...,0]>a[...,2]+26)&(a[...,0]>=a[...,1])&(Y>s_col(X)-1)
        if sick>0:   # pale, grey round the eyes, a sheen of sweat
            g=(a@np.array([.3,.59,.11]))[sk][:,None];im[sk]=np.clip(a[sk]*(1-.42*sick)+g*np.array([.98,1.0,.96])*.42*sick,0,255).astype(np.uint8);k_=sk&(b<sick*.6*np.exp(-(((np.abs(X)-38)/14)**2+((Y-796)/7)**2)));im[k_]=(im[k_]*np.array([.74,.68,.78])).astype(np.uint8)
            for i,(x,yy) in enumerate(s.sw):
                e=((X-x)/1.7)**2+((Y-yy)/2.2)**2;q=(e<1)&sk;im[q]=(226,240,250);q=(e>=1)&(e<1.9)&sk&(Y<yy);im[q]=(im[q]*.72).astype(np.uint8)
        if y>0:
            g=(a@np.array([.3,.59,.11]))[sk][:,None];w=.46*y;t_=np.clip(g*np.array([1.20,1.0,.26])+np.array([12,8,0]),0,255);im[sk]=np.clip(im[sk]*(1-w)+t_*w,0,255).astype(np.uint8)
        if len(s.K)>50:s.K.clear()
        s.K[key]=im;return im
exec(open('/home/claude/px/vid/yellowlunch/lp_people.py').read().split("if __name__")[0].split("def ramp_(v,p,b)")[1].split('\n',1)[1])
if __name__=='__main__':
    o=[]
    for who,n,kw in(('Y','bust',{}),('Y','bust',dict(yel=1.,smile=1.)),('Y','head',dict(sick=1.,open=(.6,.6),worry=1.)),('Y','head',dict(yel=1.,smile=.8)),('Y','eyes',{}),('Y','eyes',dict(yel=1.)),('F','bust',dict(smile=.5))):
        m=Man(n,who);a=m.draw(**kw).copy();a[~m.m]=(150,70,90);a=np.pad(a[:520],((0,520-min(520,a.shape[0])),(0,0),(0,0)));c=(a.shape[1]-300)//2;o.append(a[:,c:c+300])
    a=wife().copy();a[~WF['m']]=(150,70,90);o.append(a[:520,40:340]);cv2.imwrite(Q+'t/m.png',np.concatenate(o,1)[...,::-1])
