from foot import *
import foot,time
T0=time.time()
def keep(d,**k):o={n:d[n] for n in('pid','v','ext','cheek')};o.update(k);return o
def sv(n,o):pickle.dump(o,open(OUT+f'a/{n}.pkl','wb'));print(n,round(time.time()-T0,1),flush=True)
def prev(n,L,cold=.0):cv2.imwrite(OUT+f'a/_{n}.png',cv2.resize(np.concatenate([np.where((d['pid']!=255)[...,None],tintT(d,cold),70) for d in L],1)[...,::-1].astype(np.uint8),None,fx=1.5,fy=1.5,interpolation=0))
def cotf(u,lid,head_=(-58,4,0),smile=0.,spine=None,gaze=(0,0),curl=20):
    P=bedpose(u,head_,curl)
    if spine:P['spine']=spine
    S,I=build(P,lid=lid,smile=smile,M=ML,T=TB_);cot(S);d,q=shot(S,34,(-1.2,.6,0),460,520,lid=lid,smile=smile,gaze=gaze);return keep(d,hand=proj(I,'finger3-1.R'),head=proj(I,'head'),foot=proj(I,'toe2-1.R'))
def proj(I,b):p=(I['X'](I['J'](b))-np.array([-1.2,.6,0]))@RV.T*34;return (p[0]+230,260-p[1])
def hand_iv(S,I):
    a,b=I['X'](I['J']('finger3-1.R',BN['finger3-1.R'][0])),I['X'](I['J']('wrist.R'));return a,b
W_=sys.argv[1:]
if 'cot' in W_:
    L=[cotf(u,.32,curl=20-u*2) for u in(0,.5,1,1.5,2,2.5,3,3.4,4)];sv('cot',L);prev('cot',L[::4],.4)
if 'up' in W_:
    L=[cotf(0,l,(-58-6*k,4+8*k,0),smile=.8*k,spine=(30*k,0,0),curl=20) for k,l in((0,.32),(.33,.15),(.66,.0),(1,0),(1,1))];sv('up',L);prev('up',L[::2])
if 'face' in W_:
    L=[]
    for l,sm,hd in((.32,0,(-58,4,0)),(.65,0,(-58,4,0)),(1,0,(-58,4,0)),(.15,.2,(-59,5,0)),(0,.5,(-61,8,0)),(0,.9,(-62,10,0)),(1,.9,(-62,10,0))):
        S,I=build(bedpose(0 if sm else 4,hd),lid=l,smile=sm,M=ML,T=TB_);cot(S,toy=False);h=I['X'](I['J']('head',[0,7.15,.6]));d,q=shot(S,92,h,300,520,R=rot(-8,14),lid=l,smile=sm);L.append(keep(d))
    sv('face',L);prev('face',L[::2],.35)
if 'foot' in W_:
    o=dict(toe=[],press=[],touch=[]);f=lambda q:((np.asarray(q)-FC)@RF.T*165*np.array([1,-1,1])+np.array([150,260,0]))[:2]
    for tw in(4,-8,-20,12,24):o['toe'].append(keep(fshot(None,toe=tw)[0]))
    for k in(1,.55,.2,0):o['press'].append(keep(fshot(press,off=co(1.5*k,-.55*k,.35*min(1,k*2)))[0]))
    for k in(1,.5,.15,0):o['touch'].append(keep(fshot(touch,off=co(1.7*k,-.9*k,.25*k))[0]))
    o['pt']=f(FB_+co(.02,-.18,.10));sv('foot',o);prev('foot',[o['toe'][2],o['press'][1],o['press'][3],o['touch'][3]],.4);print(o['pt'])
if 'iv' in W_:
    P=bedpose(0);P.update(uaR=wd(.9,.1,.3),laR=wd(.98,-.05,.2),haR=(wd(.98,-.10,.10),wd(.05,.98,.15)),curlR=[8,10,14,16,20]);RI=rot(-34,48);SI=205
    def ivs(line):
        S,I=build(P,M=ML,T=(0,0,0),parts='hand',legs='R',hand_n=3);k,w=hand_iv(S,I);ff=(w-k);ff/=np.linalg.norm(ff);n=nrm(I['X'](I['J']('finger3-1.R'))*0+ML@(I['RW']['wrist.R']@DOR['R']));
        lo=min(k[1],w[1])-.30;S2=Scene();nx=60;X,Z=np.meshgrid(np.linspace(k[0]-7,k[0]+5,nx),np.linspace(k[2]-5,k[2]+6,nx),indexing='ij');Q=np.stack([X,0*X,Z],-1);G=np.stack([X,lo+.05*vn(Q+30,1.1,3)+.03*vn(Q+30,2.7,5)-.16*np.exp(-((X-(k[0]+w[0])/2)/1.0)**2-((Z-k[2])/.5)**2),Z],-1);S.grid(G*np.array([1,-1,1]),np.concatenate([G,np.zeros((nx,nx,1))],-1),SHE)
        e=k+ff*.36+n*.165;t0=k+ff*.12+n*.25;t1=k-ff*.12+n*.33   # entry, hub, port
        fl=np.array([1,-1,1]);S.tube(np.array([e,(e+t0)/2,t0])*fl,[.018,.020,.030],80,k=12);S.tube(np.array([t0,t0*.7+t1*.3,t0*.3+t1*.7,t1])*fl,[.045,.058,.058,.052],81,k=16)
        sd=np.cross(ff,n)
        for s in(1,-1):v,f=sbox(t0*.8+t1*.2+sd*s*.10-n*.04,(.07,.022,.08),n=2.6,sub_=3);addw(S,v,f,81)
        from slab import cr
        C=cr([t1,t1-ff*.35+n*.10,t1-ff*.65+n*.02+sd*.35,t1-ff*.45-n*.12+sd*1.0,t1+ff*.6-n*.1+sd*1.45,t1+ff*2.2+n*.2+sd*1.75,t1+ff*4.5+n*1.0+sd*2.2],120);S.tube(C*fl,.034,82,k=12)
        ce=(k+w)/2+n*.2;setdim(300,520);q=S.cast(R=RI,c=((k*.62+w*.38)*fl)+np.array([0,0,0]),aon=14,aol=1.0*SI,scale=SI);d=shadeC(q,SI);d=shadeA(d,q,SI);pt=q['part'];v=d['v'].astype(float)/255;b=light(q['N'],q['ao'],None,.55,.18,.55)
        for m in(80,81,82):kk=pt==m;d['pid'][kk]=m;v[kk]=b[kk]
        ed=edges(q['P'],q['m'],.05*SI)&(pt>=80);d['pid'][ed]=OUTL;d['v']=(np.clip(v,0,1)*255).astype(np.uint8);pj=lambda p:((np.asarray(p)-(k*.62+w*.38))@RI.T*SI*np.array([1,-1,1])+np.array([150,260,0]))[...,:2]
        return keep(d,entry=pj(e),hub=pj(t0),line=pj(C),k=pj(k+n*.2),w=pj(w+n*.2),tip=pj(I['X'](I['J']('finger2-3.R'))),pt=pt.astype(np.int8))
    PAL.update({80:hx('5a6a7a a8bcc8 e8f4f8 ffffff'),81:hx('5a3a04 9c6c0a dca41c fcd44c fff0a0 fffbe0'),82:hx('3a6070 6a9cb0 a0ccd8 d4eef2 f4fdff')})
    o=ivs(1);sv('iv',o);prev('iv',[o,o],0);print(o['entry'],o['hub'],o['tip'])
