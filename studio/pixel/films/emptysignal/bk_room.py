"""night nursery: her in the chair behind the side table with the pump; her with the wrapped baby; the clinic; props"""
import sys;sys.path.insert(0,'/home/claude/px/vid/emptysignal')
from bk_room0 import *
import bk_room0 as R0
NW=hx('0a0c26 121638 1c224e 283066 36407e 485496 5e6cae 7a88c4 9caad8 c2cce8 ecf0fa')
NV=hx('0a0a20 141432 1e1e46 2a2a5a 383a70 4a4c86 6062a0 7e80b8 a2a4d0 c8cae6 f0f0fa')
EM=hx('04201c 08322a 0e4a3c 166450 208066 34987c 54b096 7cc8b0 a8dcca d2eee2 f4fcf8')
PL=hx('1e0a2c 321442 4a205c 622e76 7a4090 9256a6 aa72ba c092cc d6b4de ead6f0 faf2fc')
LM=hx('4a2404 7a4008 a8620e d08a1e eeb03c fccc64 fee094 fff0c0 fffae4 ffffff ffffff')
BL=hx('102a4a 1a4068 285a8a 3a78a8 5496c2 76b2d6 9ccae4 c0deee dcEef6 f2fafc ffffff'.lower())
PS=hx('3a4460 566486 7486a6 94a6c0 b2c2d4 ccd8e4 e0e8ee eff4f6 fafcfc ffffff ffffff')
RB_=hx('2a0a1e 481432 6a2048 8c3060 ae4878 cc6890 e08cac eeb0c6 f8d0de fee8f0 ffffff')
R0.WHO['M']=dict(sk=SKB,hj=EM,dr=PL,sc=.95,sx=.78);R0.WHO['N']=dict(sk=SKA,hj=RB_,dr=PK['white'],sc=.95,sx=.78)
import pset;pset.WHO.update(R0.WHO)
def nsky(w,h):
    yy,xx=np.mgrid[0:h,0:w].astype(float);im=K_.ramp(np.clip(.16+.45*yy/h+.06*noise(520,300,20,3)[:h,:w],0,.99),hx('060a24 0c1438 14224e 203466 304a80 486496'),.9);r=np.random.default_rng(3)
    for i in range(90):x,y=int(r.integers(w)),int(r.integers(h));im[y,x]=(220,230,255) if i%3 else (150,170,220)
    return im
def moon(im,x,y,r):
    yy,xx=np.mgrid[0:im.shape[0],0:im.shape[1]].astype(float);d=np.hypot(xx-x,yy-y);d2=np.hypot(xx-x-r*.5,yy-y+r*.2);bb=np.tile(B8+.5,(66,38))[:im.shape[0],:im.shape[1]];k=(d<r*2.2)&(bb<.35*(1-d/(r*2.2)));im[k]=np.clip(im[k]*.6+np.array([150,160,190])*.4,0,255);im[(d<r)&(d2>r*.86)]=(255,246,214);return im
nWX0,nWX1,nWY0,nWY1=-1.05,-.30,.42,1.30
def star(c,s):
    P=[(c[0]+s*(1 if i%2==0 else .45)*math.sin(i*math.pi/5),c[1]+s*(1 if i%2==0 else .45)*math.cos(i*math.pi/5)) for i in range(10)];V=[(x,y,c[2]+.012) for x,y in P]+[(c[0],c[1],c[2]+.02)];return trimesh.Trimesh(np.array(V),np.array([[10,(i+1)%10,i] for i in range(10)]),process=False)
def nursery(lampx=.62):
    Z=-1.25;a,b,c,d=nWX0,nWX1,nWY0,nWY1;P=[(BX(-4,4,F-.05,F,Z,6),None,PK['oak'][:8],'wood3','floor')]
    P.append((cat(BX(-4,a,-.02,2.6,Z-.06,Z),BX(b,4,-.02,2.6,Z-.06,Z),BX(a,b,-.02,c,Z-.06,Z),BX(a,b,d,2.6,Z-.06,Z)),None,NW,'wall','wall'))
    P.append((cat(*[BX(x,x+.148,F,-.02,Z-.05,Z+.012) for x in np.arange(-3,3,.155)]),None,NV[2:],'x','dado'));P.append((BX(-4,4,-.03,.02,Z,Z+.035),None,PS[1:],'x','rail'))
    P.append((cat(BX(a-.05,a,c-.05,d+.05,Z-.05,Z+.03),BX(b,b+.05,c-.05,d+.05,Z-.05,Z+.03),BX(a-.05,b+.05,d,d+.05,Z-.05,Z+.03),BX(a-.09,b+.09,c-.06,c,Z-.05,Z+.12),BX((a+b)/2-.014,(a+b)/2+.014,c,d,Z-.05,Z-.01),BX(a,b,.85,.875,Z-.05,Z-.01)),None,PS,'x','win'))
    cur=lambda x0,x1:grid(lambda u,v:(lp(x0,x1,u)+.02*math.sin(v*4),lp(.20,1.42,v),Z+.08+.024*np.sin(u*22)),70,12);P.append((cat(cur(b-.05,b+.17),cur(a-.2,a+.06)),None,RB_,'cloth','cur'))
    st=[(-.10,1.12,.05),(.10,.92,.035),(.32,1.20,.045),(.50,.98,.03),(.05,.62,.03),(.80,1.28,.04)];P.append((cat(*[star((x,y,Z),s) for x,y,s in st]),None,LM[3:],'flatc','star'))
    # standing lamp behind the chair, right
    lx,lz=lampx,-.80;P.append((cat(cyl((lx,F,lz),(lx,.62,lz),.014),cyl((lx,F,lz),(lx,F+.03,lz),.13,30)),None,PK['oak'],'gloss','pole'));P.append((lathe([(.19,0),(.12,.24),(.115,.24),(.18,0)],40,None,(lx,.56,lz)),None,LM,'flatc','shade'));P.append((ball((lx,.60,lz),(.05,.06,.05)),None,LM[5:],'flatc','bulb'))
    # cot rails, far right
    P.append((cat(rbox(.86,1.9,.16,.20,-1.0,-.95,.01,2),rbox(.86,1.9,-.62,-.58,-1.0,-.95,.01,2),*[rbox(x,x+.022,-.60,.17,-.985,-.965,.004,1) for x in np.arange(.88,1.9,.09)]),None,PS,'x','cot'));return P
def armchair(x=-.10,z=-.46,pal=None):
    p=RB_ if pal is None else pal;return [(cat(rbox(x-.36,x+.36,-.46,-.32,z-.26,z+.30,.06,4),rbox(x-.38,x+.38,-.44,.42,z-.36,z-.22,.07,4),rbox(x-.46,x-.32,-.50,-.12,z-.30,z+.30,.06,4),rbox(x+.32,x+.46,-.50,-.12,z-.30,z+.30,.06,4)),None,p,'cloth','arm')]
NPL=[((.50,1.02,.45),1.55,.30),((-1.2,1.6,1.2),2.2,.20)]
def nlit(d,k=1.):
    """warm lamp from the right, blue moonlight from the left"""
    e=d['e'];L0=np.minimum(d['PL'][0]*1.15,1.0);L1=np.minimum(d['PL'][1]*1.5,1.2);a=pal_(d,.06+.60*d['v']+.20*np.minimum(L0,1)+.05*L1);a=a*(np.array([.44,.47,.74])+q8(L0)*np.array([.70,.48,.18])*k+q8(L1)*np.array([.10,.18,.34]));nm=np.array(d['names']+['']);p=nm[d['pid']];s=np.isin(p,('shade','bulb'));a[s]=pal_(d,.62+.36*d['v'])[s]*np.array([1.1,1.,.86]);a[e]=a[e]*.12+np.array([8,5,20]);return np.clip(a,0,255).astype(np.uint8)
R0.mlit=lambda d,mood='am':nlit(d) if mood=='nt' else _ml(d,mood)
_ml=mlit
def comp_(*a,**k):return R0.comp(*a,**k)
# ---------------------------------------------------------------- the pump on the table
T_=-.19;PX_,PZ_=.17,.33;BXX=-.205;PH=.275;BTN=(PX_+.075,T_+PH,PZ_-.005)
def pump(on=0):
    x,z=PX_,PZ_;y=T_
    body=rbox(x-.150,x+.150,y+.012,y+PH,z-.085,z+.085,.050,5);foot=cat(*[ball((x+a,y+.010,z+b),(.02,.012,.02)) for a in(-.10,.10) for b in(-.05,.05)])
    P=[(cat(body),None,PS,'gloss','pump'),(cat(foot),None,PC['tyre'],'x','pfoot'),(cat(rbox(x-.140,x+.140,y+.018,y+.050,z-.086,z+.090,.010,2)),None,EM[3:],'gloss','pband')]
    P.append((cyl((x-.035,y+.158,z+.078),(x-.035,y+.158,z+.096),.090,50),None,NV[1:],'gloss','dialr'));P.append((cyl((x-.035,y+.158,z+.096),(x-.035,y+.158,z+.098),.080,50),None,PS,'flatc','dial'))
    P.append((ball((x+.100,y+.158,z+.082),(.020,.020,.012)),None,PC['red'] if not on else EM[3:],'gloss','lamp'))
    bx,by,bz=BTN;h=.012 if on else .034;P.append((cyl((bx,by-.01,bz),(bx,by+.008,bz),.050,36),None,NV[1:],'gloss','btr'));P.append((cat(cyl((bx,by,bz),(bx,by+h,bz),.038,36),ball((bx,by+h,bz),(.038,.012,.038))),None,PC['red'],'gloss','btn'))
    # tube, bottle cap; bottle itself is glass, drawn in the film
    tp=bez([(x-.10,y+.225,z),(x-.13,y+.40,z),(BXX+.06,y+.42,z),(BXX,y+.285,z)],26) if 0 else None
    p=np.array([(x-.105,y+PH-.01,z),(x-.115,y+PH+.05,z),(x-.15,y+PH+.08,z),(BXX+.08,y+.375,z),(BXX+.02,y+.355,z),(BXX,y+.285,z)]);t=np.linspace(0,5,40);q=np.stack([gaussian_filter(np.pad(np.interp(t,range(6),p[:,j]),6,mode='reflect',reflect_type='odd'),3)[6:-6] for j in range(3)],1)
    P.append((cat(*[cyl(q[i],q[i+1],.0115,10) for i in range(39)],*[ball(a,(.0115,)*3) for a in q[1:-1]]),None,BL,'gloss','tube'))
    P.append((lathe([(.001,.052),(.030,.050),(.034,.044),(.060,.040),(.064,.034),(.064,.0),(.055,.0)],40,None,(BXX,y+.232,z)),None,EM[3:],'gloss','cap'))
    return P
def bottle():return [(lathe([(.001,.002),(.066,.002),(.075,.012),(.075,.165),(.070,.190),(.052,.212),(.050,.236)],44,None,(BXX,T_,PZ_)),None,BL,'gloss','bot')]
def ntable():return [(cat(*[rbox(-1.2,1.2,-.235,-.19,z,z+.118,.008,2) for z in np.arange(.10,.75,.12)]),None,PK['oak'],'wood3','table'),(BX(-1.1,1.1,F,-.235,.16,.70),None,NV[1:],'x','tleg')]
CN=camera(-4,12,330,(0.,.115,.1))
NS=dict(hipL=(-86,0,-4),hipR=(-86,0,4),knL=(82,0,0),knR=(80,0,0))
def seat(neck=(10,8,0)):return base('M',root=(-.08,-.30,-.40),rroot=(0,6,0),waist=(8,0,0),neck=neck,shL=(-22,0,-6),shR=(-22,0,6),elL=(-60,0,0),elR=(-60,0,0),**NS)
def pr(cam,*p):return tuple(float(q) for q in proj(cam,np.array([p],float),WP,HP)[0,:2])
def bhook():
    """her behind the table: hands in her lap, then one hand coming for the switch (4 steps), eyes open / shut"""
    bg=nursery()+armchair();sk=moon(nsky(WP,HP),32,66,15);b0=seat();lap=dict(L=((.10,.10,.30),(-.7,-.35,.6)),R=((-.10,.10,.30),(.7,-.35,.6)));b=hands_(b0,**lap);n=dict(seat((2,14,0)),root=(-.06,-.30,-.30),waist=(30,6,0))
    inv=lambda p,q:tuple(((np.array(p)-np.array(q['root'],float))@rot(*q['rroot'])))
    c1=hands_(n,L=(inv((BTN[0]+.01,BTN[1]+.070,BTN[2]-.030),n),(-.25,-.45,.85),(0,-1,-.3)),R=lap['R']);c0=hands_(n,**lap);o=dict(her=[],on=[])
    # table and pump come as one cut-out (two switch states), so the bottle can be filled in front of her
    for q,f in((0.,dict(o=1.,brow=1.2,mouth=0.)),(0.,dict(o=.05,brow=1.2)),(.35,dict(o=.75,brow=1.2)),(.70,dict(o=.75,brow=1.2)),(1.,dict(o=.75,brow=1.2))):
        w=b if q==0 else mix(b,c1,q);L,_=woman('M',w,sit=True,extra=False);arm=[x for x in L if x[4] in('h_skinc','m_slv')]
        r=R0.comp(bg+L+ntable()+pump(0),CN,NPL,'nt',sk,11,f);d=r['d'];nm=np.array(d['names']+['']);p=nm[d['pid']];o['her'].append(dict(im=r['im']));print('her',q,round(time.time()-t0,1),flush=True)
    r=R0.comp(bg+woman('M',b,sit=True,extra=False)[0]+ntable()+pump(1),CN,NPL,'nt',sk,11,dict(o=1.,brow=1.2));p=np.array(r['d']['names']+[''])[r['d']['pid']];o['on']=dict(im=r['im'],m=np.isin(p,('pump','pband','lamp','btn','btr','dialr','dial')),fg=np.isin(p,('pump','pband','lamp','btn','btr','dialr','dial','tube','cap','table','tleg','pfoot')))
    r=R0.comp(bottle()+ntable(),CN,NPL,'nt',sk,11);p=np.array(r['d']['names']+[''])[r['d']['pid']];o['bot']=dict(im=r['im'],m=p=='bot')
    o['pt']=dict(dial=pr(CN,PX_-.035,T_+.158,PZ_+.098),dr=.080*330,sw=pr(CN,*BTN),lamp=pr(CN,PX_+.100,T_+.158,PZ_+.09),b0=pr(CN,BXX,T_+.008,PZ_),b1=pr(CN,BXX,T_+.19,PZ_),face=pr(CN,-.08,.38,-.3),pump=pr(CN,PX_,T_+.12,PZ_+.08));dump('hook',o);return [o['her'][0]['im'],o['her'][4]['im'],o['on']['im'],o['bot']['im']]
R0.PK['butter']=BL;R0.PK['ivory2']=PS
def bbaby():
    CB=camera(-6,7,372,(-.03,.42,0));bg=nursery(.52);sk=moon(nsky(WP,HP),40,60,17);b=base('M',root=(-.02,F+.915*.95,-.35),rroot=(0,6,0),waist=(3,0,0),neck=(16,-16,0),shL=(-22,0,-8),shR=(-22,0,8),elL=(-70,0,0),elR=(-70,0,0))
    b=hands_(b,L=((-.02,.315,.33),(-.97,-.12,.05)),R=((.03,.245,.22),(.97,.05,.05)));L,PB=woman('M',b,extra=False);c=np.array(PB['root'])+np.array([-.105,.345,.20]);R1=rot(-24,0,0)@rot(0,-6,0)@rot(0,0,-13);o=[];SB=.98;R0.SKA=SKB
    for f in(dict(o=.62,brow=1.1),dict(o=.05,brow=1.1)):
        q=R0.comp(bg+L+swad(c,R1,SB),CB,[((.42,1.05,.55),1.55,.30),((-1.2,1.6,1.2),2.2,.20)],'nt',sk,11,f);d=q['d'];im=q['im'];A=d['A'];k=np.array(d['names']+[''])[d['pid']]=='bskin';x,y=A[...,0]+.055,A[...,1]-.004
        for s_ in(-1,1):e=(x-s_*.022);im[k&(np.abs(e)<.0125)&(np.abs(y-.006+.35*np.maximum(0,.010-np.abs(e)))<.0020)]=(60,26,30);im[k&(np.abs(e)<.011)&(np.abs(y-.021)<.0014)]=(110,66,56)
        im[k&(np.hypot(x/.0062,(y+.008)/.0045)<1)]=(176,104,80);im[k&(np.abs(x)<.0095)&(np.abs(y+.0235-.5*np.abs(x)*.3)<.0026)]=(150,56,60);o.append(im)
    dump('baby',dict(im=o));return o[:1]
def bclin():
    """clinic: daylight, doctor on the right in a white coat"""
    CC=camera(-6,12,238,(.02,.08,0));Z=-1.2;P=[(BX(-4,4,F-.05,F,Z,6),None,PC['floor'][2:],'floor','floor'),(BX(-4,4,.0,2.6,Z-.06,Z),None,LM[2:],'wall','wall'),(BX(-4,4,F,.0,Z-.05,Z+.01),None,PS,'wall','dado'),(BX(-4,4,-.01,.03,Z,Z+.03),None,PK['oak'],'wood3','rail')]
    P.append((cat(rbox(-.30,.24,.34,.72,Z,Z+.03,.01,2)),None,PS,'x','cfr'))
    P+=[(cat(rbox(-1.05,1.05,-.235,-.19,.0,.66,.012,2)),None,PS,'gloss','table'),(cat(rbox(-1.0,1.0,F+.05,-.235,.05,.60,.01,2)),None,EM[1:],'x','tleg')]+chair(-.38,-.40)+chair(.40,-.40)
    a=base('M',root=(-.36,-.34,-.38),rroot=(0,30,0),waist=(6,0,0),neck=(4,14,0),shL=(-22,0,-6),shR=(-22,0,6),elL=(-46,0,0),elR=(-46,0,0),**S_);a=hands_(a,L=((.10,.19,.45),(-.8,-.05,.6)),R=((-.13,.19,.45),(.8,-.05,.6)))
    n=base('N',root=(.38,-.34,-.38),rroot=(0,-30,0),waist=(6,0,0),neck=(4,-14,0),shL=(-22,0,-6),shR=(-22,0,6),elL=(-46,0,0),elR=(-46,0,0),**S_);n0=hands_(n,L=((.13,.19,.45),(-.8,-.05,.6)),R=((-.13,.19,.45),(.8,-.05,.6)));n1=hands_(n0,R=((-.30,.36,.42),(-.35,.75,.5)));o=[]
    for q,m in((0.,0.),(1.,.0),(1.,.6)):
        L1,_=woman('M',a,sit=True,extra=False);L2,PN=woman('N',mix(n0,n1,q),sit=True,extra=False);L2=[(x[0],x[1],PK['white'] if x[4] in('m_slv','top','robe') else x[2],x[3],'n'+x[4]) for x in L2]
        r=R0.comp(P+L1+L2,CC,[((-1.4,1.9,1.9),2.4,.25),((.0,1.5,.2),1.0,.2)],'cl',None,11,dict(fskin=dict(brow=1.1,gaze=.002),nfskin=dict(brow=1.1,mouth=m,gaze=-.002)),names=('fskin','nfskin'));o.append(r['im'])
    dump('clin',dict(im=o,cal=[pr(CC,-.27,.69,Z+.03),pr(CC,.21,.69,Z+.03),pr(CC,.21,.37,Z+.03),pr(CC,-.27,.37,Z+.03)]));return o[:3]
if __name__=='__main__':
    for k in sys.argv[1:]:
        L=dict(hook=bhook,baby=bbaby,clin=bclin)[k]();h=max(a.shape[0] for a in L);cv2.imwrite(HERE+'t/r_%s.png'%k,cv2.resize(np.concatenate(L,1)[...,::-1],None,fx=1.4,fy=1.4,interpolation=0))
