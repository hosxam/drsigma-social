"""his dining room at night (terracotta wall, blue door, a round lamp, dinner on the table), and the man: violet jumper, pale grey trousers"""
import time;t0=time.time()
import sys;sys.path.insert(0,'/home/claude/px/vid/sharedexit')
from bk_sets import *
import bk_sets as K
from bk_sets import paint
VIOL=hx('140830 22104a 341a6a 4a2890 623ab2 7c52cc 986ee0 b490f0 ceb4f8 e6d8fd f8f2ff');GRT=hx('20242e 363c4a 4e5666 687284 848e9e 9ea8b6 b8c0ca d0d6dc e4e8ec f4f6f8 ffffff')
TCW=hx('2a0a0c 48140f 6a2216 8c3420 ac4a2c c6623c d87c50 e89a6c f4ba90 fcdaba fff0dc');BLU_=hx('06142a 0c2244 143462 1e4a82 2c64a2 4080be 5c9cd2 82b8e2 aad2ee d2e8f8 f4faff')
TLF=hx('1a1a28 2c2e42 42465e 5a607a 747c96 9098b0 acb4c6 c6ccd8 dce0e8 eef0f4 ffffff');MEAT=hx('1a0604 320e08 50180e 702818 903e24 ae5834 c87848 de9c68 f0c090 fae0bc ffffff');BRS=P2['brass']
RAW['b_tee']=shell(lambda c:(isarm(c)&(c[:,1]>.30))|(tors(c)&(c[:,1]>-.045)&(c[:,1]<.632-.05*np.clip(c[:,2]/.1,0,1)*(np.abs(c[:,0])<.08))),lambda v:.013+.030*np.clip((.36-v[:,1])/.28,0,1)*(np.abs(v[:,0])<.24),6)
def him2(P):return [pose('h_skinc',P,SKO,'skin','skin'),pose('h_hair',P,HR,'hair','hair'),pose('h_brow',P,HR,'x','brow'),pose('b_tee',P,VIOL,'cloth','tee'),pose('m_slv',P,VIOL,'cloth','tee2'),pose('h_trou',P,GRT,'cloth','trou'),pose('h_boot',P,BLU_,'x','sock')]
TX,TY,TZ=.46,FL+.72,.12
def plate3(c,s=1.):
    pl=lathe_([(r*s,y*s) for r,y in((.001,.012),(.085,.012),(.10,.018),(.140,.034),(.144,.030),(.105,.004),(.08,0),(.001,0))],c,40)
    st=[]
    for dx,dz,a,b,q in((-.02,.01,.062,.046,20),(.055,-.045,.024,.022,0),(.066,-.010,.022,.022,0),(.062,.03,.024,.02,0)):
        m=trimesh.creation.icosphere(subdivisions=3);v=np.asarray(m.vertices);v=np.sign(v)*np.abs(v)**.8;st.append(trimesh.Trimesh(v*np.array([a,.020,b])*s@rot(0,q,0).T+np.array(c)+np.array([dx,.030,dz])*s,m.faces,process=False))
    return [(pl,None,WHT,'gloss','plate'),(st[0],None,MEAT,'cloth','steak'),(cat(*st[1:]),None,LEM,'gloss','pot')]
def dining():
    ZB=-1.10;P=[(BX(-2.4,2.4,FL-.09,FL,ZB,6.),None,TLF,'x','floor'),(BX(-2.4,2.4,FL+.0,2.7,ZB-.1,ZB),None,TCW,'wall','wall')]
    P.append((cat(BX(-2.4,2.4,FL,FL+.12,ZB,ZB+.02),BX(-2.4,2.4,-.02,.03,ZB,ZB+.025)),None,WHT,'x','skirt'));P.append((cat(*[BX(-2.4+i*.24,-2.4+i*.24+.228,FL+.13,-.03,ZB,ZB+.012) for i in range(20)]),None,BLU_,'x','dado'))
    # shelf with bowls, a framed picture, hanging lamp
    P.append((cat(BX(-.98,-.20,.92,.96,ZB,ZB+.22),BX(-.90,-.87,.80,.92,ZB,ZB+.18),BX(-.31,-.28,.80,.92,ZB,ZB+.18)),None,WOD,'wood3','shelf'))
    for x,r,p in((-.82,.09,BLU_),(-.58,.07,LEM),(-.36,.085,WHT)):P.append((lathe_([(.001,0),(r*.5,0),(r,.10),(r*.94,.10),(r*.45,.015),(.001,.015)],(x,.96,ZB+.11),28),None,p,'gloss','bowl%d'%int(x*-100)))
    P.append((cat(BX(.40,.98,.42,.46,ZB,ZB+.04),BX(.40,.98,1.10,1.14,ZB,ZB+.04),BX(.40,.44,.42,1.14,ZB,ZB+.04),BX(.94,.98,.42,1.14,ZB,ZB+.04)),None,BRS,'gloss','frame'));P.append((BX(.43,.95,.45,1.11,ZB,ZB+.012),None,MIN,'wall','pic'))
    P.append((lathe_([(.21,0),(.17,.09),(.07,.16),(.02,.18),(.001,.18)],(.50,1.22,.05),36),None,LEM,'gloss','lamp'));P.append((cyl((.50,1.38,.05),(.50,2.6,.05),.008),None,P2['dark'],'x','cord'))
    # table with a white cloth runner, plate, glass, chair
    P.append((cat(rbox(TX-.30,TX+.52,TY-.045,TY,TZ-.62,TZ+.52,.018,3),*[BX(TX+a-.025,TX+a+.025,FL,TY-.04,TZ+b-.025,TZ+b+.025) for a in(-.24,.46) for b in(-.55,.45)]),None,WOD,'wood3','table'))
    P.append((BX(TX-.12,TX+.36,TY,TY+.006,TZ-.622,TZ+.522),None,BLU_,'cloth','runner'));P+=plate3((TX-.02,TY+.006,TZ+.02),1.25);P.append((lathe_([(.030,0),(.040,.13),(.036,.13),(.028,.01),(.001,.01)],(TX+.24,TY+.006,TZ-.22),24),None,STL,'gloss','glass'))
    P.append((cat(cyl((TX-.02,TY+.012,TZ+.24),(TX+.10,TY+.012,TZ+.235),.006),cyl((TX+.02,TY+.012,TZ+.29),(TX+.10,TY+.012,TZ+.285),.006)),None,STL,'gloss','fork'))
    s,l=GG.chair(.10,-.45);P+=[(s,None,MIN,'cloth','chair'),(l,None,WOD,'x','legs')];return P
def tl(d):
    p=np.array(d['names']+[''])[d['pid']]=='floor';u=d['X'][...,0]/.40;w=d['X'][...,2]/.40;a=u-np.floor(u)-.5;b=w-np.floor(w)-.5;ch=((np.floor(u)+np.floor(w))%2>0);im=d['im'].astype(float);g=np.clip(im.mean(-1,keepdims=True)/255.,0,1)
    k=p&ch;im[k]=(g*np.array([196,84,58])*1.15)[k];k=p&(np.abs(a)+np.abs(b)<.16);im[k]=(g*np.array([40,110,170])*1.2)[k];k=p&(np.maximum(np.abs(a),np.abs(b))>.482);im[k]*=.6;d['im']=np.clip(im,0,255).astype(np.uint8)
DC=camera(-24,14,196,(-.10,-.02,.10))
def belly(lean,u=0.,neck=10,both=True):
    """bent forward over his belly, both forearms across it"""
    P=dict(P0(),waist=(lean,0,0),neck=(neck,-8,0),knR=(82,0,0),knL=(88,0,0));f=poser(P);b=f(np.array([[-.03,.39,.150],[.05,.32,.160]],float),'b_tee')
    P=hold(P,b[0]+np.array([.02-.012*u,0,0]),'R',dn=.35,down=(.35,-.1,-.95));return hold(P,b[1]+np.array([.02-.012*u,0,0]),'L',dn=.35,down=(.35,-.1,.95)),f
LAMP=[((.50,1.16,.05),1.5,.45)]
def dshot(ps,cam,aon=10,**k):
    d=render(ps,cam,aon=aon,aol=.3,edge=.02,pls=LAMP);paint(d,**k);d['im'][d['ovm']]=d['ovc'][d['ovm']];tl(d);L=np.minimum(d['PL'][0]*1.9,1.25);im=d['im']*(np.array([.52,.50,.66])+q8(L)*np.array([.72,.60,.36]));p=np.array(d['names']+[''])[d['pid']];im[p=='lamp']*=1.35;return dict(im=np.clip(im,0,255).astype(np.uint8),p=p,d=d)

# ------------------------------------------------ ward
CORL=hx('2c060c 4a0c18 6c1424 921f34 b83244 d64c56 ea6e6c f49488 fab8a8 fed8ca fff0ea');TEA=GG.Q['wall'];SAN=hx('3a2c24 5a4636 7c644e 9e8468 bea286 d6bea2 e8d6be f4e8d6 fcf6ea ffffff ffffff')
def ward():
    rc=dict(floor=SAN,dado=BLU_,wall=TEA,rail=WHT,cur=CORL,bag=hx('123a4e 1c5670 2c7690 4698ae 6cb8c8 96d2dc bee8ec e0f8f8 f6ffff ffffff ffffff'));return [(m,r,rc.get(n,p),s,n) for m,r,p,s,n in hosp()]
def bedpose(br=0.,nk=10,up=0):
    P=bedman(nk,br);f=poser(P);b=f(np.array([[-.03,.38,.150],[.05,.30,.150]],float),'b_tee')
    if up:return P
    P=hold(P,b[0]+np.array([0,.02,0]),'R',dn=.3,down=(.4,0,-.9));return hold(P,b[1]+np.array([0,.02,0]),'L',dn=.3,down=(.4,0,.9))
def doc(tilt=8):return dict(root=(.80,.0,-.74),rroot=(0,-34,0),shL=(-34,0,-10),shR=(-30,0,10),elL=(-66,20,0),elR=(-60,-20,0),neck=(tilt,0,0))
BLKT=lambda:(grid(lambda u,v:(lp(.22,1.36,u),-.30+.02*np.sin(u*22+v*5)+.17*np.exp(-((v-.36)/.13)**2)*(1-.30*u)+.17*np.exp(-((v-.64)/.13)**2)*(1-.30*u)+.02+.25*np.exp(-((u-.90)/.13)**2)*np.clip(1-abs(v-.5)*1.4,0,1)-1.6*max(0,abs(v-.5)-.42),lp(-.50,.46,v)),80,60),None,CORL,'cloth','blk')
def hall():
    ZB=-.85;P=[(BX(-2.4,2.4,FL-.09,FL,ZB,6.),None,SAN,'x','floor'),(cat(BX(-2.4,.16,FL,2.7,ZB-.1,ZB),BX(1.04,2.4,FL,2.7,ZB-.1,ZB),BX(.16,1.04,1.18,2.7,ZB-.1,ZB)),None,TEA,'wall','wall'),(BX(-.6,2.2,FL-.5,1.6,ZB-.5,ZB-.48),None,LEM,'x','sky')]
    P.append((cat(BX(.10,.16,FL,1.24,ZB-.1,ZB+.04),BX(1.04,1.10,FL,1.24,ZB-.1,ZB+.04),BX(.10,1.10,1.18,1.24,ZB-.1,ZB+.04)),None,WHT,'x','frame'));P.append((BX(.26,.94,1.32,1.62,ZB,ZB+.05),None,BLU_,'x','sign'));P.append((cat(BX(-2.4,.10,-.02,.04,ZB,ZB+.03),BX(1.10,2.4,-.02,.04,ZB,ZB+.03)),None,WHT,'x','rail'));P.append((cat(BX(-2.4,.10,FL,-.02,ZB,ZB+.012),BX(1.10,2.4,FL,-.02,ZB,ZB+.012)),None,BLU_,'x','dado'));return P
HALL=camera(-20,10,168,(.40,.40,-.2))
which=sys.argv[1:]
if __name__=='__main__':
    q=5 if 'test' in which else 14;o=[]
    if 'din' in which:
        A=[belly(36,0,6),belly(41,1.,8)] if q>5 else [belly(38,0,6)];R=dining()
        fr=[dshot(R+him2(P),DC,aon=q,o=.75,mouth=.45,brow=-1.) for P,_ in A];o+=fr
        CU2=camera(-24,10,350,(.10,.20,.12));fr2=[dshot(R+him2(P),CU2,aon=q,o=op,mouth=m,brow=-1.) for (P,_),op,m in zip(A if len(A)>1 else A,(.8,.45),(.5,.8))];o+=fr2;print(time.time()-t0)
        if q>5:pickle.dump(dict(fr=[a['im'] for a in fr],cu=[a['im'] for a in fr2],b=proj(DC,A[0][1](np.array([[0,.33,.12]],float),'b_tee'))[0,:2].tolist(),plate=proj(DC,np.array([[TX-.02,TY+.03,TZ+.02]]))[0,:2].tolist()),open(A_+'din.pkl','wb'))
    if 'ward' in which:
        W_R=ward()+[(pillow(-.60,.12,-.02,0,sz=.24,sx=.10,h=.20),None,WHT,'cloth','pil'),BLKT()];WC=camera(-20,16,150,(.16,.10,0));D2=coatw(doc(),CORL,WHT);L=[]
        for br,nk,up,kw in ((0,14,0,dict(o=.35,mouth=.4,brow=-1.)),(-2,14,0,dict(o=.35,mouth=.2,brow=-1.)),(-6,6,1,dict(o=1.,mouth=.10,brow=.5))) if q>5 else ((0,14,0,dict(o=.35,mouth=.4,brow=-1.)),(-6,6,1,dict(o=1.,mouth=.10,brow=.5))):L.append(gshot(W_R+him2(bedpose(br,nk,up))+D2,WC,who=1,aon=q,**kw));print(time.time()-t0,flush=True)
        if q>5:pickle.dump(dict(fr=[a['im'] for a in L],bag=proj(WC,np.array([[-.53,1.23,-.55]]))[0,:2].tolist(),scr=proj(WC,np.array([[-.68,1.28,-1.1],[-.26,1.0,-1.1]]))[:,:2].tolist(),arm=proj(WC,np.array([[-.05,-.02,.10]]))[0,:2].tolist()),open(A_+'ward.pkl','wb'))
        o+=L
    if 'hall' in which:
        L=[]
        for i in range(2 if q==5 else 8):
            u=i/8. if q>5 else i*.3;P=dict(WALKM(u),rroot=(0,118,0),root=(0,0,0));P['root']=(lp(.0,.30,u),.0,lp(-.10,-.38,u));L.append(gshot(hall()+him2(P),HALL,aon=q if q<9 else 10,o=1.,mouth=.1,brow=.4))
        for a in L:k=a['p']=='sky';a['im'][k]=(np.array([255,236,176])*(.84+.16*np.random.default_rng(2).random(k.shape))[...,None]).astype(np.uint8)[k]
        if q>5:pickle.dump(dict(fr=[a['im'] for a in L],sign=proj(HALL,np.array([[.60,1.47,-.80]]))[0,:2].tolist()),open(A_+'hall.pkl','wb'))
        o+=L
    if 'xray' in which:
        O._C['pan']=[('pancreas',trimesh.util.concatenate([m for n,m in O._load('pancreas')]))];O._C['duo']=[('duo',trimesh.util.concatenate([m for n,m in O._load('sbowel') if 'duoden' in n]))]
        for n in('pan','duo'):RAW[n]=O._C[n][0][1]
        GLS=hx('030a1c 07122c 0c1e44 143060 20487e 34669c 5088b6 7aaacc a8cce0 d4ecf4 f6feff');HOTP=hx('3a040c 640a14 921420 bc2426 da4030 f2643e fc8c5c ffb488 ffd6b4 fff0e0 ffffff');DU=hx('2a0a2c 46184a 662c68 864688 a466a4 c08cbe d8b0d4 ecd2e8 f8ecf6 ffffff ffffff')
        XC=camera(4,2,420,(-.26,.14,.10));SHV=hx('0a0620 140c38 201654 2e2274 40329a 5648ba 7064d2 9088e2 b4b0f0 d8d6fa f4f4ff');TRG=hx('08121e 10202e 1a3142 28465a 3a5e74 52788e 7094a8 94b2c0 bccfd8 e0eaee ffffff');L=[]
        P=dict(P0(),waist=(36,0,0),neck=(8,0,0),knR=(82,0,0),knL=(88,0,0));f=poser(P);k_=f(np.array([[-.125,-.36,.10],[.125,-.36,.10]],float),'h_trou');P=hold(P,k_[0]+np.array([.03,.06,0]),'R',dn=.3,down=(1,-.5,0));P=hold(P,k_[1]+np.array([.03,.06,0]),'L',dn=.3,down=(1,-.5,0));HP=[(m,r,SHV if n in('tee','tee2') else TRG if n=='trou' else GLS,'cloth' if n!='skin' else 'skin',n) for m,r,p_,s,n in him2(P)];a=render(HP,XC,aon=q,aol=.3,edge=.03)
        b_=render([pose('duo',P,DU,'x','duo'),pose('pan',P,HOTP,'gloss','pan')],XC,aon=q,aol=.1,edge=.004)
        c_=proj(XC,f(np.array([[0,.345,z] for z in(.145,.05,.0,-.09,-.125)],float),'b_tee'))[:,:2];print(c_)
        if q>5:pickle.dump(dict(body=a['im'],bm=a['m'],e=a['e'],org=b_['im'],om=b_['m'],pan=b_['pid']==1,line=c_.tolist()),open(A_+'xray.pkl','wb'))
        z=a['im'].copy();z[~a['m']]=(10,10,30);z2=z.copy();z2[b_['m']]=b_['im'][b_['m']];o+=[dict(im=z),dict(im=z2)]
    cv2.imwrite(HERE+'t/m_%s.png'%which[0],cv2.resize(np.concatenate([a['im'] for a in o],1)[...,::-1],None,fx=2,fy=2,interpolation=0));print(time.time()-t0)
