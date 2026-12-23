"""the whole house cut open, floor by floor, with the lift shaft in the middle; and his city seen from above"""
from world import *
import time
P2.update(slab=hx('1a1a26 282838 38384c 4a4a62 5e5e78 767690 9090a8 acacc0 c8c8d6 e2e2ea f8f8fc'),
 rA=hx('2a0e18 441a26 602a36 7e3e48 9c565a b87270 d0928a e2b2a6 f0d0c4 faeae2 ffffff'),rB=hx('0c1c34 142c4c 1e4066 2a5682 3c6e9c 5488b2 74a4c6 98bed8 bed8e8 e0eef6 ffffff'),rC=hx('2c2008 463610 64501a 846c28 a48a3a bea656 d4c07a e6d8a2 f2eac8 fcf8ec ffffff'),
 fac=hx('2a1c14 442e20 60442e 7e5c40 9c7654 b6906c ccaa86 e0c4a4 f0dcc4 faf0e2 ffffff'),grass=hx('0a2014 12341e 1c4a2a 2a6438 3c7e48 54985c 74b076 98c898 c0deb8 e2f0dc ffffff'),
 road=hx('0e1220 161c2c 20283a 2c3648 3a4658 4c586a 64707e 808a96 a2aab2 c8ced2 eef0f2'),bl1=hx('2e1410 4c241c 6e382a 92503a b06a4e c88868 dca688 ecc4aa f6decc fef4ea ffffff'),bl2=hx('142a34 1e404e 2c5a6a 407686 5a92a0 7aacb6 9ec6cc c2dee0 e0f0f0 f6fcfc ffffff'),bl3=hx('34280e 544218 765e26 987c38 b69a50 ceb46e e2cc92 f0e0b8 f8f0da fffcf2 ffffff'))
FH=2.6;NF=5;BW=3.05
Yf=lambda i:i*FH
def build(cab=0.):
    fl=[];w={k:[] for k in 'ABC'};bk=[];fur=[];fw=[];lamp=[];gl=[];dr=[];brs=[];lf=[]
    for i in range(NF+1):fl.append(BX(-BW,-.80,Yf(i)-.16,Yf(i),-2.2,.25));fl.append(BX(.80,BW,Yf(i)-.16,Yf(i),-2.2,.25))
    fl+= [BX(-BW-.2,-BW,-.16,Yf(NF)+.5,-2.3,.35),BX(BW,BW+.2,-.16,Yf(NF)+.5,-2.3,.35),BX(-.92,-.80,-.6,Yf(NF)+.9,-2.2,.25),BX(.80,.92,-.6,Yf(NF)+.9,-2.2,.25),BX(-1.2,1.2,Yf(NF)+.9,Yf(NF)+1.05,-2.3,.35),BX(-.9,.9,-.7,-.5,-2.2,.25),BX(-BW-.2,-.8,Yf(NF),Yf(NF)+.35,.20,.36),BX(.8,BW+.2,Yf(NF),Yf(NF)+.35,.20,.36)]
    r=np.random.default_rng(4)
    for i in range(NF):
        for s in(-1,1):
            x0,x1=(-BW,-.92) if s<0 else (.92,BW);k='ABC'[(i*2+(s>0))%3] if i else 'B'
            w[k].append(BX(x0,x1,Yf(i),Yf(i+1)-.16,-2.25,-2.2));xm=(x0+x1)/2;y=Yf(i)
            if i:
                a=xm+s*.45;fw.append(BX(a-.40,a+.40,y+.85,y+1.95,-2.2,-2.14));gl.append(BX(a-.33,a+.33,y+.92,y+1.88,-2.15,-2.12));dr.append(BX(s*.92 if s>0 else -.96,s*.96 if s>0 else -.92,y,y+1.9,-1.2,-.4))
                f=(i+(s>0)*2)%4
                if f==0:fur+=[rbox(xm-.55,xm+.55,y+.12,y+.42,-1.2,-.5,.05,2),rbox(xm-.55,xm+.55,y+.4,y+.85,-1.25,-1.02,.06,2),rbox(xm-.70,xm-.55,y+.12,y+.62,-1.2,-.5,.04,2),rbox(xm+.55,xm+.70,y+.12,y+.62,-1.2,-.5,.04,2)]
                elif f==1:fur+=[rbox(xm-.6,xm+.6,y+.68,y+.74,-1.2,-.5,.015,2),*[cyl((xm+a_,y,z_),(xm+a_,y+.7,z_),.03) for a_ in(-.5,.5) for z_ in(-1.1,-.6)],rbox(xm-.95,xm-.75,y,y+.9,-1.1,-.7,.02,2)]
                elif f==2:fur+=[rbox(xm-.7,xm+.7,y+.15,y+.5,-1.7,-.5,.06,2),rbox(xm-.76,xm-.68,y+.0,y+.95,-1.7,-.5,.02,2)]
                else:fur+=[rbox(xm-.75,xm-.05,y,y+1.8,-2.15,-1.8,.01,2),rbox(xm+.25,xm+.75,y+.1,y+.5,-1.1,-.6,.05,2)]
                lamp.append(lathe([(.001,.22),(.05,.22),(.17,0),(.14,0),(.001,.12)],(xm-.1*s,Yf(i+1)-.62,-1.0),16));brs.append(cyl((xm-.1*s,Yf(i+1)-.42,-1.0),(xm-.1*s,Yf(i+1)-.16,-1.0),.012))
            else:
                lamp.append(lathe([(.001,.22),(.05,.22),(.22,0),(.18,0),(.001,.12)],(xm,Yf(1)-.62,-1.0),16));brs.append(cyl((xm,Yf(1)-.42,-1.0),(xm,Yf(1)-.16,-1.0),.012))
                if s>0:
                    for q in range(6):fur.append(BX(1.15+q*.27,1.15+(q+1)*.27+.01,y,y+(q+1)*.19,-2.1,-1.2))
                else:lf.append(np.asarray([xm-.5,y,-.8]))
    for i in range(1,NF):fw.append(BX(-.80,.80,Yf(i)-.16,Yf(i)-.02,-2.2,-2.1))
    add_('k_slab',cat(*fl),'fac','x')
    for k in 'ABC':
        if w[k]:add_('k_r'+k,cat(*w[k]),'r'+k)
    add_('k_shaft',BX(-.80,.80,-.6,Yf(NF)+.9,-2.25,-2.2),'pit');add_('k_fur',cat(*fur),'wal','bone');add_('k_fw',cat(*fw),'cream');add_('k_gl',cat(*gl),'glass');add_('k_dr',cat(*dr),'brass','cartilage');add_('k_lamp',cat(*lamp),'glass');add_('k_brs',cat(*brs),'brass','cartilage')
    add_('k_rails',cat(*[cyl((x,-.5,-1.9),(x,Yf(NF)+.8,-1.9),.025) for x in(-.62,.62)],cyl((-.35,Yf(NF)+.55,-1.4),(.35,Yf(NF)+.55,-1.4),.10)),'brass','cartilage')
    add_('k_st',BX(-9,9,-1.6,-.16,-3,3),'road')
def cab(y):
    add_('q_box',cat(BX(-.66,.66,y,y+.07,-1.75,-.15),BX(-.66,.66,y+2.12,y+2.22,-1.75,-.15),BX(-.66,-.60,y,y+2.2,-1.75,-.15),BX(.60,.66,y,y+2.2,-1.75,-.15)),'brass','cartilage');add_('q_bk',BX(-.60,.60,y+.07,y+2.12,-1.75,-1.70),'wal');add_('q_lt',BX(-.3,.3,y+2.08,y+2.12,-1.2,-.6),'glass')
KB=['k_slab','k_rA','k_rB','k_rC','k_shaft','k_fur','k_fw','k_gl','k_dr','k_lamp','k_brs','k_rails','k_st'];KC=['q_box','q_bk','q_lt']
C5=dict(yaw=-13,pitch=11,ppm=33.,cen=(0,6.7,-.9),w=300,h=520);C1=dict(yaw=-13,pitch=7,ppm=88.,cen=(0,2.25,-.9),w=300,h=520)
def paintk(d):
    nm=np.array(d['names']+['']);X=d['P'].astype(float);x,y,z=X[...,0],X[...,1],X[...,2];im=d['im'];N_=nm[d['pid']];F=im.astype(float);h,w=x.shape;bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w]
    for k,c in(('k_rA',1),('k_rB',1),('k_rC',1)):q=(N_==k)&((np.abs(((x*7)%1)-.5)>.40));F[q]*=.86
    q=(N_=='k_slab')&(z>.24)&((np.abs(((y/.30)%1)-.5)>.44)|(np.abs((((x+.3*(np.floor(y/.30)%2))/.6)%1)-.5)>.47));F[q]*=.72
    q=N_=='k_shaft';e=(np.abs(((y/.4)%1)-.5)>.45);F[q&e]*=.7
    rm=(np.abs(x)>.92)&(np.abs(x)<BW)&(y>0)&(y<Yf(NF));fi=np.floor(y/FH);xm=np.sign(x)*(.92+BW)/2;ly=(fi+1)*FH-.6;r=np.sqrt((x-xm)**2+(y-ly)**2+.6*(z+1.)**2);F=np.where(rm[...,None],F*(np.array([.52,.52,.70])+(1/(1+(r/.85)**2))[...,None]*np.array([.95,.72,.34])),F*np.array([.74,.68,.84]))
    for n in('k_lamp','q_lt'):q=N_==n;F[q]=(255,236,176)
    q=N_=='k_gl';F[q]=np.where((bb>.5)[...,None],(52,74,140),(40,58,118))[q]
    q=np.isin(N_,KC[:2]);F[q]=im[q]*np.array([.86,.74,.66])
    d['im']=np.clip(F,0,255).astype(np.uint8);return d
def night(w,h):
    Y,X=np.mgrid[0:h,0:w].astype(float);bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w];s=hx('0a0a24 10143a 1a2252 28346c 3a4a86 5264a0');im=s[np.clip((Y/h*4.6+.5*noise_(h,w)+bb*.9).astype(int),0,5)];r=np.random.default_rng(3)
    for i in range(70):im[int(r.integers(int(h*.7))),int(r.integers(w))]=(236,242,255) if i%3 else (150,170,220)
    return im.astype(np.uint8)
def noise_(h,w):y,x=np.mgrid[0:h,0:w].astype(float);return vn(np.stack([x/70,y/26,0*x],-1),1.,3)
# ------------------------------------------------ city: home in the middle
CT=dict(yaw=35,pitch=48,ppm=15.5,cen=(0,0,0),w=300,h=520)
def city():
    r=np.random.default_rng(11);G={k:[] for k in('bl1','bl2','bl3','roof')};trees=[];S=3.0;gr=[];home=[]
    for i in range(-8,9):
        for j in range(-8,9):
            cx,cz=i*S,j*S
            if (i*7+j*3)%11==0 and (i,j)!=(0,0):gr.append(BX(cx-1.1,cx+1.1,-.02,.06,cz-1.1,cz+1.1));trees+= [ball((cx+a,.55,cz+b),.42) for a,b in((-.6,-.5),(.5,.4),(-.4,.6),(.6,-.6))];continue
            if (i,j)==(0,0):home=[rbox(-.95,.95,0,3.1,-.95,.95,.03,2),BX(-1.02,1.02,3.05,3.25,-1.02,1.02)];continue
            for a in(-.56,.56):
                for b in(-.56,.56):
                    if r.random()<.10:continue
                    k=('bl1','bl2','bl3')[int(r.integers(3))];h=r.uniform(.7,2.3) if max(abs(i),abs(j))>0 else r.uniform(.5,1.);w_=.47;G[k].append(BX(cx+a-w_,cx+a+w_,0,h,cz+b-w_,cz+b+w_));G['roof'].append(BX(cx+a-w_*.55,cx+a+w_*.1,h,h+.22,cz+b-w_*.5,cz+b+w_*.2))
    for k in('bl1','bl2','bl3'):add_('y_'+k,cat(*G[k]),k)
    add_('y_roof',cat(*G['roof']),'slab');add_('y_gr',cat(*gr),'grass');add_('y_tr',cat(*trees),'leaf','bone');add_('y_home',cat(*home),'coral');add_('y_road',BX(-30,30,-.05,0,-30,30),'road')
def ball(c,r):m=trimesh.creation.icosphere(2);return trimesh.Trimesh(m.vertices*r+np.array(c),m.faces,process=False)
YL=['y_bl1','y_bl2','y_bl3','y_roof','y_gr','y_tr','y_home','y_road']
def paintc(d):
    nm=np.array(d['names']+['']);X=d['P'].astype(float);x,y,z=X[...,0],X[...,1],X[...,2];N_=nm[d['pid']];F=d['im'].astype(float);S=3.0
    q=N_=='y_road';u=np.abs(((x/S+.5)%1)-.0);u=np.minimum(u,1-u)*S;v=np.minimum(((z/S+.5)%1),1-((z/S+.5)%1))*S;ln=(u<.05)&((z/.5)%1<.5)|(v<.05)&((x/.5)%1<.5);F[q&ln]=(226,206,140);sw=(u>.38)&(v>.38);F[q&sw]=F[q&sw]*1.5+14
    q=np.isin(N_,['y_bl1','y_bl2','y_bl3','y_home'])&(np.abs(d['N'][...,1] if 'N' in d else 0*y)<2);wn=((((x+z)*2.6)%1)>.35)&((((x+z)*2.6)%1)<.70)&((y/.42)%1>.30)&((y/.42)%1<.72)
    # only walls: flat tops have constant y -> detect by local change
    gy=np.abs(np.roll(y,-1,0)-y)+np.abs(np.roll(y,1,0)-y);wall=gy>.02;k=q&wn&wall;lit=vn(np.stack([np.floor((x+z)*2.6),np.floor(y/.42),0*x],-1),1.9,5)>-.05;F[k&lit]=(255,220,140);F[k&~lit]=F[k&~lit]*.45
    d['im']=np.clip(F*np.array([.92,.92,1.0]),0,255).astype(np.uint8);return d
if __name__=='__main__':
    t0=time.time();o={};build()
    for n,c in(('C5',C5),('C1',C1)):
        d=paintk(sprw(KB,c,14,edge=.02));bg=night(300,520);im=d['im'].copy();im[~d['m']]=bg[~d['m']];X=d['P'].astype(np.float32);nm=np.array(d['names']+['']);p=nm[d['pid']];o[n]=dict(im=im,m=d['m'],P=X,shaft=np.isin(p,['k_shaft','k_rails']),street=p=='k_st')
        cab(0.);e=paintk(sprw(KC,c,10,edge=.02));o[n+'cab']=dict(im=e['im'],m=e['m']);o[n+'up']=(np.array(pj(c,(0,FH,0)))-np.array(pj(c,(0,0,0)))).tolist();o[n+'org']=[float(a) for a in pj(c,(0,.07,-.7))];print(n,time.time()-t0,flush=True)
    city();d=paintc(sprw(YL,CT,14,edge=.02));p=np.array(d['names']+[''])[d['pid']];o['city']=dict(im=d['im'],P=d['P'].astype(np.float32),home=p=='y_home',at=[float(a) for a in pj(CT,(0,1.5,0))]);print('city',time.time()-t0)
    # him, small, in the cab of the section
    o['man']=[person(dict(stand(6,x=0,z=-.70,neck=(4,3*i,0)),**{}),dict(C1),w=130,h=230) for i in(0,1)];pickle.dump(o,open(HERE+'a/town.pkl','wb'))
    a=o['C1']['im'].copy();e=o['C1cab'];a[e['m']]=e['im'][e['m']];b=o['C5']['im'].copy();e=o['C5cab'];b[e['m']]=e['im'][e['m']];show_([b,a,o['city']['im']],'town.png')
