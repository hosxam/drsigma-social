import sys;sys.path.insert(0,'/home/claude/px/vid/fourdayskin')
from geo import *
import geo
D_='/home/claude/px/vid/fourdayskin/';ao_=4 if 'test' in sys.argv else 16;t0=time.time()
HIM=hx('3a1618 5e261f 86402e aa5c40 c67a56 da976e e8b088 f2c8a4 f9dcc0 ffeeda ffffff');VIO=hx('120a34 1e1450 2c206c 3e3090 5244b0 6a5cc8 887cda aaa0e8 c8c2f2 e4e0fa ffffff');DK=hx('08060a 100c12 1a141c 261e28 342a34 443842 584a52 706068 90808a b4a6ac d8ced2')
RAW['z_skin']=shell(lambda c:(c[:,1]>.50)|isarm(c)|(c[:,1]<-.20),0.);RAW['z_sh']=trousers(-.335,.020,.024)
RAW['z_tee']=shell(lambda c:(isarm(c)&(c[:,1]>.385))|(tors(c)&(c[:,1]>.02)&(c[:,1]<.625-.05*np.clip(c[:,2]/.1,0,1)*(np.abs(c[:,0])<.08))),lambda v:.017+.020*ss_(v[:,1],.22,.08)*(np.abs(v[:,0])<.24),6)
def body(P):return [pose('z_skin',P,HIM,'skin','skin'),pose('h_hair',P,DK,'hair','hair'),pose('h_brow',P,DK,'x','brow'),pose('z_sh',P,Q['mint'],'cloth'),pose('h_boot',P,Q['shoe'],'x'),pose('z_tee',P,VIO,'cloth')]
P=dict(shL=(-8,-58,-34),elL=(-84,0,0),shR=(-8,58,34),elR=(-84,0,0),hipL=(0,0,-4),hipR=(0,0,4),rroot=(0,-24,0),neck=(2,14,0))
o={}
def bodyshot(ppm,cen,w,h,yaw=0,al=True):
    d=render(body(P),camera(yaw,4,ppm,cen),w,h,aon=ao_,aol=.2,edge=.012);faceit(d,1.);return d
if 'scan' in sys.argv:
    L=[]
    for sL,e in(((0,0,6),(-25,0,-78)),((0,0,14),(-30,0,-88)),((0,0,20),(-20,0,-95)),((10,0,12),(-40,10,-80)),((14,0,18),(-45,0,-90)),((14,0,10),(-30,0,-84))):
        P.update(shL=sL,shR=(sL[0],-sL[1],-sL[2]),elL=e,elR=(e[0],-e[1],-e[2]))
        d=bodyshot(200,(0,-.02,0),200,400);a=d['im'];a[~d['m']]=(200,220,214);L.append(a)
    cv2.imwrite(D_+'t/b.png',np.concatenate(L,1)[...,::-1]);sys.exit()
import patch as PT
from scipy.ndimage import gaussian_filter
P.update(shL=(14,0,10),shR=(14,0,-10),elL=(-30,0,-84),elR=(-30,0,84))
E3=np.eye(3)
W,H_=480,820
d=bodyshot(400,(0,-.02,0),W,H_)
plain=d['im'].copy();pts={};EL=[d['A'][262,372]*10,d['A'][266,126]*10];print(EL)
for nm,c,R0 in(('eL',EL[0]+[.05,.0,-.10],.34),('eR',EL[1]+[-.05,.0,-.10],.34),('kL',(1.36,-4.05,.78),.44),('kR',(-1.36,-4.05,.78),.44)):
    G=PT.geom(d,np.array(c),E3[1],E3[0],E3[2],R0,1.25);d['im']=PT.paint(d,G,1.,.75);k=d['m']&(d['pid']==0)&(G[1]<0);ys,xs=np.nonzero(k);print(nm,len(xs));pts[nm]=(float(xs.mean()),float(ys.mean())) if len(xs) else None
hr=d['pid']==1;ys,xs=np.nonzero(hr);pts['s']=(float(xs.mean()),float(ys.mean()))
o['body']=dict(im=d['im'],plain=plain,m=d['m'],hair=hr,pts=pts);a=d['im'].copy();a[~d['m']]=(200,220,214);cv2.imwrite(D_+'t/b.png',a[...,::-1]);print(pts,time.time()-t0,flush=True)
# ---- tubes: cap down
sys.path.insert(0,'/home/claude/px')
from PIL import Image,ImageDraw,ImageFont
VT=lambda s:ImageFont.truetype('/home/claude/px/vt.ttf',s)
WH=hx('3c4060 5a6080 7c84a0 9ea6bc bcc4d2 d2d8e2 e4e8ee f2f4f6 fafbfa ffffff ffffff')
def tube_(cap,band,tx,wd,ht,ppm=1000,sq=0.):
    th=np.linspace(0,2*np.pi,48,endpoint=False);R=[];ys=np.linspace(0,1,40);sg=lambda q,p:np.sign(q)*np.abs(q)**p
    for u in ys:
        k=ss_(np.array(u),.05,.97);rx=wd*(.80+.20*k)*(1-.9*np.exp(-(u/.03)**2)*.5);rz=wd*.72*(1-.93*k**1.4)*(1-sq*.35*np.exp(-((u-.55)/.25)**2));R.append(np.stack([rx*sg(np.cos(th),.9),np.full(48,ht*u),rz*np.sin(th)],1))
    body=loft(R);cr=BX(-wd*1.02,wd*1.02,ht*.985,ht*1.07,-.004,.004)
    th=np.linspace(0,2*np.pi,60,endpoint=False);C=[]
    for y,r in((-.001,.50),(-.004,.62),(-.032,.58),(-.036,.50),(-.036,.0)):rr=wd*r*(1+.045*np.sign(np.sin(th*15))*(y<-.003)*(r>.1));C.append(np.stack([rr*np.cos(th),np.full(60,y),rr*np.sin(th)],1))
    nz=cyl((0,-.036,0),(0,-.048,0),wd*.16)
    w,h=int(wd*2.4*ppm),int((ht+.075)*ppm)
    d=render([(body,None,WH,'gloss','tube'),(cr,None,WH,'x','crimp'),(cat(loft(C),nz),None,cap,'gloss','cap')],dict(R=nview(0,0),c=np.array([0,ht/2-.012,0]),ppm=ppm),w,h,aon=ao_,aol=.05,edge=.004,line=(24,16,40));im=d['im'];b=np.tile(B8,(h//8+1,w//8+1))[:h,:w];A=d['A'];k=(d['pid']==0)
    z=k&(A[...,1]>ht*.30)&(A[...,1]<ht*.80);im[z]=band[np.clip(np.floor(np.clip(d['v']*.66,0,.99)*len(band)+b*.7),0,len(band)-1).astype(int)][z]
    z=k&((np.abs(A[...,1]-ht*.25)<.0016)|(np.abs(A[...,1]-ht*.85)<.0016));im[z]=band[4];z=(d['pid']==1)&(np.sin(A[...,0]*900)>.2);im[z]=(im[z]*.72).astype(np.uint8)
    I=Image.fromarray(im);D=ImageDraw.Draw(I);D.fontmode='1';cy=h/2-(ht*.55-(ht/2-.012))*ppm
    for i,s in enumerate(tx):y=cy+(i-(len(tx)-1)/2)*24;D.text((w/2+1,y+1),s,font=VT(32),fill=(30,14,40),anchor='mm');D.text((w/2,y),s,font=VT(32),fill=(255,252,240),anchor='mm')
    im=np.array(I);im[~d['m']]=0;return dict(im=im,m=d['m'])
CR=hx('30060e 560c1a 801826 a82832 c83e42 de5c58 ee8074 f8a898 fcccbe ffe8e0 ffffff');TL=hx('062420 0a3c36 10584e 187468 229084 38aa9c 5cc2b2 8ad8c8 b8eade def8f0 ffffff');AM=hx('3c1c02 683404 965008 c2720e e2941c f2b236 fac95c fddc8c feebbc fff6dc ffffff')
o['strong']=tube_(CR,CR,('STRONG','STEROID'),.049,.150);o['vitd']=tube_(AM,AM,('VITAMIN','D'),.049,.150);o['weak']=tube_(TL,TL,('WEAKER',),.043,.105)
# ---- tablet bottle, lying tablets
def lathe(pr,n=60):th=np.linspace(0,2*np.pi,n,endpoint=False);return loft([np.stack([r*np.cos(th),np.full(n,y),r*np.sin(th)],1) for y,r in pr])
th=np.linspace(0,2*np.pi,72,endpoint=False);bt=lathe([(0,0),(0,.040),(.003,.045),(.095,.045),(.104,.042),(.112,.034),(.120,.034)]);C=[]
for y,r in((.116,.036),(.117,.041),(.142,.041),(.145,.038),(.145,0)):C.append(np.stack([r*(1+.03*np.sign(np.sin(th*18))*(.117<=y<=.142))*np.cos(th),np.full(72,y),r*np.sin(th)],1))
w,h=130,190;d=render([(bt,None,hx('3a1002 6a2204 9c3a08 c85612 e67824 f69a44 fcb870 fed29c ffe6c4 fff4e4 ffffff'),'gloss','b'),(loft(C),None,WH,'x','cap')],dict(R=nview(0,8),c=np.array([0,.0725,0]),ppm=1180),w,h,aon=ao_,aol=.05,edge=.004,line=(24,16,40));im=d['im'];b=np.tile(B8,(h//8+1,w//8+1))[:h,:w];A=d['A'];z=(d['pid']==0)&(A[...,1]>.020)&(A[...,1]<.088);im[z]=WH[np.clip(np.floor(np.clip(d['v']*1.05,0,.99)*11+b*.7),0,10).astype(int)][z]
I=Image.fromarray(im);D=ImageDraw.Draw(I);D.fontmode='1'
for i,s in enumerate(('STEROID','TABLETS')):D.text((w/2,h/2+16+(i-.5)*24),s,font=VT(32),fill=(150,24,40),anchor='mm')
o['bottle']=dict(im=np.array(I),m=d['m']);T=[]
for i in range(8):
    a=i*22.5;tb=trimesh.creation.capsule(height=.0001,radius=.02,count=[24,24]);tb=lathe([(-.0035,0),(-.0035,.0085),(-.002,.0100),(.002,.0100),(.0035,.0085),(.0035,0)],36);tb.apply_transform(trimesh.transformations.euler_matrix(np.radians(60),0,np.radians(a)));d=render([(tb,None,WH,'gloss','t')],dict(R=np.eye(3),c=np.zeros(3),ppm=1500),40,40,aon=6,aol=.02,edge=.003,line=(24,16,40));T.append(dict(im=d['im'],m=d['m']))
o['tab']=T;pickle.dump(o,open(D_+'a/props.pkl','wb'));L=[]
for x in(o['strong'],o['vitd'],o['weak'],o['bottle'],*T[:4]):a=x['im'].copy();a[~x['m']]=(200,220,214);L.append(np.pad(a,((0,240-a.shape[0]),(0,3),(0,0))))
cv2.imwrite(D_+'t/p.png',np.concatenate(L,1)[...,::-1]);print(time.time()-t0)
