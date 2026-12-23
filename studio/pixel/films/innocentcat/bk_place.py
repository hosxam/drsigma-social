"""the hallway: rose wall, cobalt front door, tiled floor, settee; also leaves, soil bed, kitchen, eye, see-through body"""
import sys;sys.path.insert(0,'/home/claude/px/vid/innocentcat')
from geo import *
import time;t0=time.time();A=sys.argv[1:]
def done(n,o):pickle.dump(o,open(A_+n+'.pkl','wb'));print(n,round(time.time()-t0,1),flush=True)
ROSE=hx('2c0c20 4c1830 702a42 943e54 b05666 c86e78 dc8a8c eaa6a2 f4c2b8 fadcd0 fff2ea');WHT=hx('2e2c48 4a4868 6c6a88 8e8ca6 aeacc0 c8c6d4 dcdae2 ecebf0 f8f7fa ffffff ffffff')
COB=hx('060c2a 0a1644 102464 183688 244cac 3a68cc 5a88e2 84a8f0 b0c8f8 d8e4fd ffffff');PLM=hx('140c22 22143a 341f52 482c6a 5e3c80 765094 9068a8 aa84bc c4a4d0 dcc6e4 f4e8f8')
TEAL=hx('041a1e 08292e 0e3e42 165658 20706e 308a84 4aa49a 6cbcb0 98d4c6 c6eade f2fcf6');GLD=hx('2a1604 4c2a08 744410 9c621a c08428 dca440 eec264 f8da92 fcecc0 fff8e4 ffffff')
LEAF=hx('04160c 08281a 0e4022 185a2a 287636 3e9244 5cae54 84c86a b0de8c d8f0b8 f6fce6');LTC=hx('0c2a10 164414 24621c 388028 549e36 74b848 98ce62 bae084 d6eeaa ecf8d0 fcfff0')
CAM=camera(0,13,184,(0,.30,0))
def room(cx=0,name='room'):
    CAM=camera(0,13,184,(cx,.30,0))
    ZB=-.80;P=[]
    P.append((BX(-1.6,1.9,FL-.05,FL,ZB,1.2),None,WHT,'x','floor'));P.append((BX(-1.6,1.9,-.10,2.4,ZB-.05,ZB),None,ROSE,'x','wall'))
    P.append((BX(-1.6,1.9,FL,-.12,ZB-.05,ZB+.012),None,WHT,'x','dado'));P.append((cat(BX(-1.6,1.9,-.13,-.07,ZB,ZB+.035),BX(-1.6,1.9,FL,FL+.10,ZB,ZB+.03)),None,WHT,'gloss','rail'))
    x0,x1,y1=-.60,.06,1.22
    P.append((cat(BX(x0-.07,x0,FL,y1+.07,ZB,ZB+.05),BX(x1,x1+.07,FL,y1+.07,ZB,ZB+.05),BX(x0-.07,x1+.07,y1,y1+.07,ZB,ZB+.055)),None,WHT,'gloss','dframe'))
    P.append((BX(x0,x1,FL,y1,ZB,ZB+.02),None,COB,'wood3','door'));mx=(x0+x1)/2;pn=[]
    for a,b in((x0+.07,mx-.03),(mx+.03,x1-.07)):
        for c,d in((FL+.12,-.20),(-.08,.62)):pn.append(rbox(a,b,c,d,ZB+.0,ZB+.045,.018,4))
    P.append((cat(*pn),None,COB,'gloss','panel'));P.append((cat(BX(x0+.09,x1-.09,.76,1.10,ZB+.02,ZB+.026)),None,GLD,'x','glass'))
    P.append((cat(*[BX(x0+.09+i*(x1-x0-.18)/4-.008,x0+.09+i*(x1-x0-.18)/4+.008,.76,1.10,ZB+.02,ZB+.036) for i in range(5)],BX(x0+.09,x1-.09,.752,.768,ZB+.02,ZB+.036),BX(x0+.09,x1-.09,1.092,1.108,ZB+.02,ZB+.036)),None,COB,'x','bars'))
    P.append((cat(ball((x1-.055,.10,ZB+.07),(.028,.028,.028)),cyl((x1-.055,.10,ZB+.02),(x1-.055,.10,ZB+.06),.013)),None,GLD,'gloss','knob'))
    # settee at the right
    sx0,sx1,sz0,sz1=.02,.98,-.72,-.18;P.append((cat(rbox(sx0,sx1,FL+.28,FL+.45,sz0,sz1,.05,5),rbox(sx0-.01,sx1+.01,FL+.36,FL+.86,sz0-.06,sz0+.08,.05,5)),None,TEAL,'cloth','sofa'));P.append((cat(rbox(sx0-.08,sx0+.03,FL+.24,FL+.62,sz0-.04,sz1+.01,.05,4),rbox(sx1-.03,sx1+.08,FL+.24,FL+.62,sz0-.04,sz1+.01,.05,4)),None,TEAL,'cloth','arms'))
    P.append((cat(*[cyl((x,FL,z),(x,FL+.28,z),.022,10) for x in(sx0,sx1) for z in(sz0+.03,sz1-.05)]),None,GLD,'gloss','legs'))
    # round mirror, key hooks
    a=np.linspace(0,2*np.pi,41);P.append((cat(*[cyl((.52+.17*np.cos(p),.80+.17*np.sin(p),ZB+.02),(.52+.17*np.cos(q),.80+.17*np.sin(q),ZB+.02),.018,8) for p,q in zip(a,a[1:])]),None,GLD,'gloss','mir'));P.append((cyl((.52,.80,ZB),(.52,.80,ZB+.012),.165,40),None,TEAL,'x','mirg'))
    P.append((rbox(-.66,.16,FL,FL+.012,-.62,-.12,.005,3),None,PLM,'rug','mat'))
    d=render(P,CAM,aon=16,aol=.35,edge=.02,shadow=(.55,-.9,-.75),pls=());nm=np.array(d['names']+['']);p=nm[d['pid']];im=d['im'].astype(float);X=d['X'];bb=np.tile(B8+.5,(66,38))[:520,:300]
    pal=np.stack([q for q in d['pal']]);v=d['v'].copy()
    # wallpaper sprigs, dado boards, chequered floor
    x,y,z=X[...,0],X[...,1],X[...,2];w=p=='wall';gx=x/.20;gy=y/.20+.5*(np.floor(gx)%2);u,vv=(gx%1-.5),(gy%1-.5);sp=(np.hypot(u/.16,vv/.10)<1)|(np.abs(u)<.035)&(vv<0)&(vv>-.32)|(np.hypot((u-.14)/.12,(vv+.18)/.06)<1)|(np.hypot((u+.14)/.12,(vv+.10)/.06)<1);v[w]=(v-.12)[w];v[w&sp]+=.10;v[w&(np.abs(gx%1)<.04)]-=.05
    k=p=='dado';v[k]-=.10;v[k&((x/.10)%1<.10)]-=.22;v[k&((x/.10)%1>.10)&((x/.10)%1<.2)]+=.10
    f=p=='floor';ck=(np.floor(x/.17)+np.floor(z/.30))%2;gr=((x/.17)%1<.05)|((z/.30)%1<.10)
    wn=np.exp(-(((x+.27)/.50)**2+((y-.6)/.9)**2));v+=np.where(w|k,.10*wn,0)
    out=np.zeros((520,300,3))
    for i in range(len(d['pal'])):
        q=d['pid']==i;pl=d['pal'][i];vv_=v;
        if d['names'][i]=='floor':
            a_=pl[np.clip(np.floor(np.clip(v,0,.999)*len(pl)+(bb-.5)*.8),0,10).astype(int)];b_=PLM[np.clip(np.floor(np.clip(v*.92+.02,0,.999)*11+(bb-.5)*.8),0,10).astype(int)];a_=np.where((ck>0)[...,None],a_,b_);a_[gr]=a_[gr]*.7;out[q]=a_[q];continue
        out[q]=pl[np.clip(np.floor(np.clip(vv_,0,.999)*len(pl)+(bb-.5)*.8),0,len(pl)-1).astype(int)][q]
    out[d['e']]=np.array([26,10,28]);sh=d['sh']<.5;out[sh]*=np.array([.72,.66,.82]);out*=np.array([1.04,.99,.95])
    # warm light from the door glass on the floor
    g=(p=='glass');out[g]=np.where((bb[g]<.6)[:,None],np.array([255,226,150]),np.array([252,200,110]))
    s=f&(np.abs(x+.27+.25*(z+.8))<.24)&(z>-.62)&(z<.05)&(bb<.55);out[s]=np.clip(out[s]*1.12+np.array([46,30,4]),0,255)
    done(name,dict(im=np.clip(out,0,255).astype(np.uint8),seat=proj(CAM,np.array([[.5,FL+.45,-.42]]))[0,:2],floor=proj(CAM,np.array([[0,FL,.0],[0,FL,-.4],[0,FL,.4]]))[:,1]));cv2.imwrite(HERE+'t/%s.png'%name+'',cv2.resize(np.clip(out,0,255).astype(np.uint8)[...,::-1],None,fx=2,fy=2,interpolation=0))
def room2():room(.46,'room2')
def leafm(c,ang,L,wd,lift,ruf=.0,seed=0):
    r=np.random.default_rng(seed);ph=r.uniform(0,6,3)
    def f(u,v):
        s=(v-.5)*2;w=wd*np.sin(np.pi*min(1,.10+u*.86))**.62;q=u*L;rr=q*np.cos(lift*(1-.55*u));yy=q*np.sin(lift*(1-.55*u))-.0*u;e=ruf*abs(s)**2*(np.sin(u*17+ph[0]+s)+.6*np.sin(u*31+ph[1]));a=ang
        return (c[0]+rr*np.cos(a)-s*w*np.sin(a),c[1]+yy+e+.18*wd*s*s,c[2]+rr*np.sin(a)+s*w*np.cos(a))
    return grid(f,30,15)
def small(P,cam,w,h,tn=None):d=render(P,cam,w=w,h=h,aon=14,aol=.25,edge=.03);im=d['im'].copy();return rgba_(im,d['m'])
rgba_=lambda im,m:np.dstack([im,m*255]).astype(np.uint8)
def leaves():
    o={};L=[]
    n=0
    for ring,(k,l,w,li) in enumerate(((9,.62,.24,.25),(8,.56,.22,.65),(7,.48,.19,1.0),(5,.40,.15,1.3))):
        for i in range(k):n+=1;L.append(leafm((0,.02*ring,0),6.283*i/k+.4*ring,l,w,li,.055,n))
    ps=[(cat(*L[i::3]),None,[LTC,(LTC*.93).astype(np.uint8),np.clip(LTC*1.05,0,255).astype(np.uint8)][i],'gloss','l%d'%i) for i in range(3)]
    cam=camera(10,34,150,(0,.18,0));o['let']=small(ps,cam,210,190);o['lets']=small(ps,camera(10,34,70,(0,.18,0)),100,92)
    def seed(k,s):
        P=[(cyl((0,-.02,0),(.01,.22,0),.010,8),None,LEAF,'x','st'),(cat(*[leafm((.01,.20,0),6.283*i/k+s,.26,.075,.55,.008,i) for i in range(k)],*[leafm((.0,.10,0),6.283*i/2+s+.8,.17,.05,.35,.005,i) for i in range(2)]),None,LEAF,'gloss','lf')];return small(P,camera(0,22,150,(0,.14,0)),100,90)
    o['seed']=[seed(4,.3),seed(5,1.1),seed(3,2.0)];o['loose']=[small([(leafm((-.25,0,0),0,.55,.18,.25,.05,i),None,LTC,'gloss','l')],camera(20*i,40,110,(0,.05,0)),80,60) for i in range(4)]
    done('leaf',o);show([(q[...,:3],q[...,3]>0) for q in[o['let'],o['lets']]+o['seed']+o['loose']],HERE+'t/leaf.png',k=1.6)
def anat():
    import organ as O2
    o={}
    d=O2.sprite([('eye','sclera','sclera','x'),('eye','corneo','sclera','x'),('eye','iris','iris','x')],w=150,h=150,ext=.037,cen=np.concatenate([np.asarray(m.vertices) for n,m in O2._load('eye')]).mean(0),yaw=52,pitch=-4,aon=16,aol=.004,edge=.004);o['eye']=(d['im'],d['m'],d['pid'])
    print(d['names'],flush=True);b=pickle.load(open('/home/claude/px/assets/brain_side.pkl','rb'));o['brain']=(b['im'],b['m']);done('anat',o);O2.show([d,b],HERE+'t/anat.png',k=2,bg=(40,30,70))
def ghost():
    """clothed see-through figure (dress and scarf) with the real gut, liver and windpipe where they belong"""
    from pset import woman,PC,WHO
    import pset
    G=hx('0a1a3e 10285a 183a78 225096 3268b0 4a84c6 6ca2da 94c0ea bcdaf6 e0f0fd ffffff');WHO['H']=dict(sk=G,hj=G,dr=G,sc=1.,sx=.86);cam=camera(0,0,430,(0,.42,0));R,Q_=woman('H',dict(shL=(0,0,-12),shR=(0,0,12),sc=1.,sx=.86),extra=False);d=render(R,cam,aon=10,aol=.2,edge=.02);o=dict(body=(d['im'],d['m'],d['e']))
    import organ as O2
    low=lambda v:np.stack([v[:,0]*.86,v[:,1],v[:,2]],1);kw=dict(w=300,h=520,ext=520/430.,cen=(0,.42,0),yaw=0,pitch=0,aon=12)
    for k,L in dict(gut=[('liver','.','liver','lobe',low),('colon','.','colon','haustra',low),('sbowel','.','gut','tube',low)]).items():q=O2.sprite(L,**kw);o[k]=(q['im'],q['m'])
    done('ghost',o);a=o['body'][0].copy();a[o['gut'][1]]=o['gut'][0][o['gut'][1]];show([(a,d['m'])],HERE+'t/ghost.png',k=1.5)
if __name__=='__main__':
    for k in A:globals()[k]()
