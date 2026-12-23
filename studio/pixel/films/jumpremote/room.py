"""the evening living room: burgundy sofa seen from above his feet, the man lying on it, the remote on his shirt"""
import sys;sys.path.insert(0,'/home/claude/px/vid/jumpremote')
from geo import *
import pickle,cv2
t0=time.time()
RAW['h_shirt']=shell(lambda c:(isarm(c)&(c[:,1]>.33))|(tors(c)&(c[:,1]>-.012)&(c[:,1]<.625-.05*np.clip(c[:,2]/.1,0,1)*(np.abs(c[:,0])<.08))),lambda v:.016+.006*ss_(v[:,1],.10,.0),8)
SOF=hx('1c0410 300818 4a1024 681a32 862a42 a43e54 be586a d47c88 e6a2a8 f4cccc fdeeea');CREM=hx('34322e 565248 7a7464 9c9480 bab19a d2c9b0 e4dcc6 f0ead8 faf6ea ffffff ffffff')
PLUM=hx('0c1420 101e2c 162a3a 1e384a 284a5c 365e70 487688 6492a0 8aafb8 b4ced2 dceaea');FLO=hx('160a08 28140e 3e2016 562e1e 6e3e28 885236 a26a48 ba8660 d0a480 e4c6a8 f6e8d6')
RUG=hx('0a1a22 10282e 183c40 225254 2e6a68 40847e 5a9e94 7cb8aa a4d0c2 cce6da f0f8f2');GOLDP=hx('3a1e04 5e3408 864e0e ae6c16 cf8b20 e6a930 f4c44c fbd972 fdea9e fff6cc ffffee')
DARK=hx('05060c 0a0c14 11141e 1a1e2a 262b38 353b4a 4a5162 666e80 8a92a2 b6bcc6 e6e8ec');OLV=(P_['skin'].astype(float)*.66+P_['skindark']*.34)
GREY=hx('1c1c22 32323a 4c4c56 686872 868690 a2a2aa bababf d0d0d4 e4e4e6 f4f4f4 ffffff');JN=hx('0a0e1a 121a2c 1c2840 283a58 364e70 486488 607e9e 7e9ab4 a2b8ca c8d6e0 ecf2f6');SOCK=hx('2a1408 4a2610 6c3c1a 8e5628 ac7440 c49460 d8b284 e8cca8 f4e4cc fcf6ea ffffff')
SEATY=-.30;LIE=dict(root=(0,SEATY+.135,0),rroot=(-90,0,0),shL=(4,0,-16),shR=(4,0,16),elL=(-26,0,0),elR=(-26,0,0),neck=(16,0,0),hipL=(-3,0,-3),hipR=(-3,0,4),knL=(6,0,0),knR=(5,0,0),anL=(24,0,-6),anR=(24,0,8))
BC=np.array([.012,.245])
def belly(v,k=0.):
    v=v.copy();x,y,z=v.T;f=ss_(z,.0,.07)*(np.abs(x)<armb(y)-.012);v[:,2]+=f*(.032*np.exp(-(x/.12)**2-((y-.17)/.14)**2)+k*.017*np.exp(-((x-BC[0])/.050)**2-((y-BC[1])/.062)**2));return v
SHV=np.asarray(RAW['h_shirt'].vertices,float)
def top(k=0.):v=belly(SHV,k);q=(np.abs(v[:,0]-BC[0])<.03)&(np.abs(v[:,1]-BC[1])<.075)&(v[:,2]>0);return np.percentile(v[q,2],94)
def shirtp(P,k,pal=CREM):
    m=RAW['h_shirt'];return (trimesh.Trimesh(poser(P)(belly(SHV,k),'h_shirt'),m.faces,process=False),SHV,pal,'cloth','h_shirt')
def manp(P,k=0.,pal=CREM):
    L=[pose('h_skinc',P,OLV,'skin','skin'),pose('h_hair',P,GREY,'hair','hair'),pose('h_brow',P,GREY*.72,'x','brow'),pose('h_trou',P,JN,'cloth'),pose('h_boot',P,SOCK,'cloth')];return L+[shirtp(P,k,pal)]
def remote(h=0.,tilt=0.,roll=0.,k=0.,off=(0,0)):
    """lies along his body, a little askew; h = height above the shirt"""
    B=[rbox(-.026,.026,-.092,.092,0,.019,.0075,4)];K=[];C1=[];C2=[];C3=[]
    d=lambda x,y,r,l,z=.0215:l.append(cyl((x,y,.015),(x,y,z),r,14))
    d(-.014,.076,.0052,C1);
    for i in range(4):
        for j in(-1,0,1):K.append(rbox(j*.0145-.0050,j*.0145+.0050,.050-i*.0125,.058-i*.0125,.015,.0215,.002,1))
    th=np.linspace(0,2*np.pi,30);d(0,-.012,.0165,K,.0215);d(0,-.012,.0075,C3,.0230)
    for j,l in((-1,C1),(0,C2),(1,C3)):l.append(rbox(j*.0150-.0055,j*.0150+.0055,-.047,-.040,.015,.0215,.002,1))
    for j in(-1,1):K.append(rbox(j*.0125-.0050,j*.0125+.0050,-.078,-.056,.015,.0215,.002,1))
    R0=rot(tilt,roll,24);z=top(0)+.0005+h
    def f(m):v=np.asarray(m.vertices)@R0.T+np.array([BC[0]+off[0],BC[1]+off[1],z]);v=np.stack([v[:,0],v[:,2],-v[:,1]],1)+np.array(LIE['root']);return trimesh.Trimesh(v,m.faces,process=False)
    return [(f(cat(*B)),None,DARK,'gloss','remote'),(f(cat(*K)),None,GREY*.98,'x','keys'),(f(cat(*C1)),None,Q['coral'],'gloss','kr'),(f(cat(*C2)),None,Q['leaf'],'gloss','kg'),(f(cat(*C3)),None,GOLDP,'gloss','ky')]
def sofa(pil=True):
    P=[];zz=(-1.02,1.02);P.append((cat(rbox(-.44,.42,SEATY-.32,SEATY-.12,-1.06,1.06,.03,4)),None,SOF,'cloth','base'))
    P.append((cat(rbox(-.36,.44,SEATY-.15,SEATY,-1.0,-.005,.05,5),rbox(-.36,.44,SEATY-.15,SEATY,.005,1.0,.05,5)),None,SOF,'cloth','seat'))
    P.append((cat(rbox(-.62,-.36,SEATY-.30,SEATY+.42,-1.10,1.10,.08,5)),None,SOF,'cloth','back'));P.append((cat(rbox(-.42,-.27,SEATY-.02,SEATY+.34,-.98,-.01,.06,5),rbox(-.42,-.27,SEATY-.02,SEATY+.34,.01,.98,.06,5)),None,SOF,'cloth','bc'))
    P.append((cat(*[rbox(-.60,.44,SEATY-.32,SEATY+.20,s*1.12-.10,s*1.12+.10,.07,5) for s in(-1,1)]),None,SOF,'cloth','arm'))
    if pil:P.append((rbox(-.24,.30,SEATY-.01,SEATY+.13,-.985,-.66,.06,5),None,GOLDP,'cloth','pil'))
    P.append((BX(-3,3,-.92,-.915,-3,3),None,FLO,'wood2','floor'));P.append((BX(.30,1.6,-.915,-.905,-1.0,1.0),None,RUG,'rug','rug'))
    return P
def table():
    y=-.50;P=[(rbox(.62,1.25,y-.04,y,-.75,.45,.015,3),None,FLO,'wood3','table'),(cat(*[cyl((x,y,z),(x,-.915,z),.02) for x in(.68,1.19) for z in(-.68,.38)]),None,FLO,'x','legs')]
    P+=[(cat(loft([np.stack([.80+r*np.sin(a_:=np.linspace(0,2*np.pi,30,endpoint=False)),np.full(30,h),.05+r*np.cos(a_)],1) for r,h in((.02,y+.004),(.045,y+.006),(.052,y+.05),(.046,y+.05),(.040,y+.012),(.001,y+.010))])),None,Q['steel'],'gloss','ash'),(cyl((.82,y,-.28),(.82,y+.09,-.28),.032,24),None,hx('3a1004 6a2008 9a3a0c c05a14 dc7c24 f09c3c fcba5c ffd688 ffecb8 fffae4 ffffff'),'gloss','tea')]
    return P
def lit(d,lamp,tv,amb=(.50,.46,.62),warm=(.95,.62,.34),blue=(.26,.56,1.0),g=1.):
    """lamp picture and what the television adds"""
    h,w=d['m'].shape;bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w];q=lambda a,n=9:np.floor(a*n+bb*.9)/n
    L=np.minimum(d['PL'][0]*lamp,1.25) if lamp else 0*d['v'];T=np.minimum(d['PL'][1]*tv,1.2);v=.04+.62*d['v']+.30*np.minimum(L,1);im=np.zeros((h,w,3));v2=.10+.55*d['v']+.35*np.minimum(T,1);im2=im.copy()
    for i,p in enumerate(d['pal']):
        k=d['pid']==i;p=np.asarray(p,float);f=lambda v:p[np.clip(np.floor(np.clip(v,0,.999)*len(p)+bb*.8),0,len(p)-1).astype(int)];im[k]=f(v*g)[k];im2[k]=f(v2*g)[k]
    a=im*(np.array(amb)+q(L)[...,None]*np.array(warm));b=im2*q(T)[...,None]*np.array(blue)*.75;a[d['e']]=a[d['e']]*.10+np.array([8,4,14]);b[d['e']]*=.1;a[~d['m']]=(10,8,18)
    return np.clip(a,0,255).astype(np.uint8),np.clip(b,0,255).astype(np.uint8)
def oldface(d,open_=1.,smile=1.6,pain=0.):
    """eyes, mouth, short grey beard and age lines, from rest coordinates"""
    nm=np.array(d['names']+['']);A=d['A'];im=d['imx'];x,y,z=A[...,0],A[...,1],A[...,2];sk=(nm[d['pid']]=='skin');fr=sk&(z>.02);px=1/d['ppm'];h,w=x.shape;bb=np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]
    fine=px<.0022;hr=nm[d['pid']]=='hair';n=vn(A*np.array([1,.22,.5]),330 if fine else 120,8);im[hr]=np.clip(im[hr]*np.clip(.62+.42*n,.30,1.05)[hr][:,None],0,255)
    bl=.752-.012*np.clip(np.abs(x)/.03,0,1)+.030*ss_(np.abs(x),.034,.062);lip=((x/.024)**2+((y-.7375)/.0095)**2)<1
    bd=sk&(y<bl)&(y>.694+.030*(z<.045))&(z>-.005)&~lip;bd|=sk&(np.abs(x)<.028)&(y>.7455)&(y<.7540)&(z>.05)
    L=np.clip(.32+.55*d['N']@LK,0,.99);n=vn(A*np.array([1,.4,1]),420,6) if fine else 0*x;b=GREY[np.clip((np.clip(L+.10*n,0,.99)*9+bb*.8),0,9).astype(int)];den=np.clip((bl-y)/.010,0,1);k=bd&(den>bb*.9);im[k]=(b*np.array([.80,.76,.80])*(1 if fine else .60))[k]
    if fine:
        for s in(-1,1):
            u=(x*s-.0325)/.0150;top=.8080+.0058*open_*(1-np.abs(u)**2.2);bot=.8080-.0044*open_*(1-np.abs(u)**2);k0=fr&(np.abs(u)<1)
            if open_>.15:
                a=k0&(y<top)&(y>bot);im[a]=(204,192,184);im[a&(y>top-.0016)]=(132,112,116);r=np.hypot(x*s-.0325+.0,(y-.8088));im[a&(r<.0058)]=(62,38,24);im[a&(r<.0027)]=(12,8,10);im[a&(np.hypot(x-s*.0325+.002,y-.8108)<.0013)]=(255,250,240)
            im[k0&(y>=top-.0002)&(y<top+.0021)]=(38,16,18);c=k0&(y>=top+.0050)&(y<top+.0062);im[c]=im[c]*.66;c=fr&(np.abs(u)<.9)&(np.abs(y-(.7985-.004*(1-u*u)))<.0007);im[c]=im[c]*.70
            for j in(-1,0,1):e=x*s-.050;c=fr&(e>0)&(e<.010)&(np.abs(y-(.808+j*.0045+j*e*.35))<.0007);im[c]=im[c]*.70
            e=(y-.735)/.030;c=fr&(e>0)&(e<1)&(np.abs(x*s-(.030-.012*e**1.5))<.0009)&(y>bl);im[c]=im[c]*.66
        for j in range(3):c=fr&(np.abs(x)<.036-.004*j)&(np.abs(y-(.846+.009*j+.0022*np.cos(x*90)))<.0007);im[c]=im[c]*.74
        u=x/.0225;yl=.7378+.0042*smile*np.abs(u)**1.8-.004*pain*np.abs(u)**2;o=.0008+.006*pain*(1-u*u);k=lip&(np.abs(u)<1);im[k]=im[k]*.45+np.array([150,74,72])*.42;k=fr&(np.abs(u)<1)&(np.abs(y-yl)<np.maximum(o,px*.5));im[k]=(56,18,24)
    else:
        for s in(-1,1):k=fr&(np.abs(x-s*.0325)<.010)&(np.abs(y-.8085)<px*.6);im[k]=(40,22,24)
        k=fr&(np.abs(x)<.018)&(np.abs(y-.7378)<px*.55);im[k]=(80,34,36)
    return d
LAMP=((-.55,1.0,-1.35),1.1,.18);TV=((1.9,.35,.55),1.5,.10)
CAMT=camera(-7,58,268,(.03,SEATY+.10,-.03));CAMC=camera(-58,24,1080,(.0,SEATY+.262,-.225));CAMF=camera(-10,56,1150,(.02,SEATY+.22,-.775))
# one beat, 10 pictures: the belly wall jumps, the remote leaves it, lands, settles
KB=[0,.55,1.,.92,.62,.36,.20,.10,.04,0];HB_=[0,.006,.022,.034,.036,.029,.013,.0,.0045,0];TB=[0,2,7,10,9,5,1,-1.2,.6,0];RB_=[0,-3,-7,-9,-7,-4,-1,1,-.5,0]
def rend(P,cam,aon=14,**k):return render(P,cam,aon=aon,aol=.18,edge=k.pop('edge',.015),pls=[LAMP,TV],**k)
def dump(n,o):pickle.dump(o,open(A_+n+'.pkl','wb'));print(n,round(time.time()-t0,1),flush=True)
def shot(cam,i,aon=14,face=None,g=1.,lamp=2.1,tv=1.6,rem=True,**k):
    P=sofa()+manp(LIE,KB[i])+(remote(HB_[i],TB[i],RB_[i]) if rem else [])
    if cam is CAMT:P+=table()
    d=rend(P,cam,aon,**k);a,b=lit(d,lamp,tv,g=g)
    d['imx']=a.astype(float);oldface(d,**(face or {}));a=np.clip(d['imx'],0,255).astype(np.uint8);return a,b,d
if __name__=='__main__':
    w=sys.argv[1]
    if w=='t':
        R=[]
        for cam,e in((CAMT,.02),(CAMC,.006),(CAMF,.006)):
            for i in((0,4) if cam is CAMC else (0,)):a,b,d=shot(cam,i,6,edge=e);R.append((np.clip(a.astype(int)+b*.7,0,255).astype(np.uint8),None));print(time.time()-t0)
        show(R,HERE+'w/room.png',k=2)

    SITE=dict(rroot=(0,90,0),root=(.10,SEATY+.085,.30),hipL=(-86,0,-7),hipR=(-86,0,7),knL=(80,0,0),knR=(74,0,0),anL=(4,0,0),anR=(6,0,0),waist=(30,0,0),neck=(16,0,0),shL=(12,0,-12),shR=(10,0,13),elL=(-88,-66,0),elR=(-92,60,0))
    CAME=camera(-34,14,330,(.22,SEATY+.30,.30))
    def sit(aon,g=1.,dn=0.):
        P=[q for q in sofa(False)];a=[i for i,q in enumerate(P) if q[4]=='arm'][0];P[a]=(rbox(-.60,.44,SEATY-.32,SEATY+.20,-1.22,-1.02,.07,5),None,SOF,'cloth','arm');P.append((BX(-.80,-.70,-1,3,-3,3),None,PLUM,'wall','wall'))
        p=dict(SITE,waist=(30+dn,0,0));d=render(P+manp(p,0),CAME,aon=aon,aol=.25,edge=.015,pls=[((.6,1.5,-1.0),1.3,.2),TV]);a,b=lit(d,1.6,1.5);d['imx']=a.astype(float);oldface(d,1.);a=np.clip(d['imx'],0,255).astype(np.uint8);f=lambda q:proj(CAME,poser(p)(np.array([q],float),'h_shirt'))[0][:2];return a,b,f((0,.23,.11)),f((0,.23,-.10))
    if w=='s':
        a,b,p,q=sit(6);print(p,q);show([(np.clip(a.astype(int)+b*.7,0,255).astype(np.uint8),None)],HERE+'w/sit.png',k=2)
    if w=='bake':
        n=lambda r:[(a,b) for a,b,_ in r]
        dump('close',n([shot(CAMC,i,14,edge=.006) for i in range(10)]));dump('top',n([shot(CAMT,i,14,edge=.02) for i in range(10)]))
        dump('bare',n([shot(CAMC,i,14,edge=.006,rem=False) for i in(0,1,2,4,5,6)]))
        dump('face',n([shot(CAMF,0,16,edge=.006,rem=False,face=f) for f in(dict(),dict(open_=.05),dict(pain=.75),dict(smile=.4))]));dump('sit',[sit(14,dn=x) for x in(0,3,6)])
        P=table();print('ok')
    if w=='sit':dump('sit',[sit(14,dn=x) for x in(0,3,6)])
