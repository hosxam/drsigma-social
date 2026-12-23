"""real placenta model seen from the baby's side, and the micro cut-away: muscle of the womb on the left, mother's vessels crossing it, pool of her blood, the baby's vessel trees on the right"""
import sys
D='/home/claude/px/vid/latedip/'
if __name__=='__main__' and len(sys.argv)>1 and sys.argv[1]=='mesh':
    sys.path.insert(0,'/home/claude/px/mesh');from organ import *
    P=lambda s:hx(s);L=[('placenta','basal','artery','lobe'),('placenta','chorionic',P('2a1022 4a2038 743850 9a5468 bc7884 d69ca0 eac0bc f6dcd4 fff0ea ffffff'),'wet'),('placenta','placenta_vessels',P('140a30 241850 3a2c7c 5644a4 7464c4 968cdc b8b2ec d8d6f6 f2f2ff ffffff'),'wet'),('placenta','umbilical_cord',P('3a1a2c 603048 8c5068 b47888 d4a0a4 ecc4bc f8e0d4 fff4ea'),'wet'),('placenta','umbilical_art|umbilical_vein','artery','wet')]
    o=[]
    for y,p in((0,0),(180,0),(20,-20),(-20,10)):o.append(sprite(L,300,300,ext=.25,cen=(-.02,.20,.16),yaw=y,pitch=p,aon=20))
    pickle.dump([(d['im'],d['m']) for d in o],open(D+'a/plmesh.pkl','wb'));show(o,D+'tmp/pl.png',k=1);sys.exit()
import womb as Wm
from womb import *
AY=(86,178,270,362,454)                         # heights of the mother's vessels
MU=hx('24060e 48101a 74202a a0343a c44e48 e07058 f29a78 fcc6a4 ffe6cc');VSL=hx('5a0c1c 8c1e2c b83c40 dc6656 f4967c fcc8ac')
def edge_x(q):return 104+8*np.sin(Y/27.)+4*np.sin(Y/9.5+1)+18*q
def rad(q,x):return (12.5-9.8*q*np.clip((x+30)/70,0,1))*(1+.05*np.sin(x/7.))
def apath(i,x):return AY[i]+7*np.sin(x/16.+i*1.7)
def mus(q):
    ex=edge_x(q);m=X<ex;d=ex-X;sq=1+.22*q
    v=.44+.13*np.sin(X/(5.2/sq)+2*np.sin(Y/34.+q)+nz(20,3)*1.1)+.07*np.sin(X/(2.1/sq)+Y/17.)+.05*nz(1.3,5)+.10*q-.0009*Y;w=ramp(np.clip(v,0,.99),MU,.85)
    c=F3.cells(H,W,12,9,hx('4a1626 7a3040 a85460 cc7c80 e6a8a0 f8d2c4 fff0e4'),(70,16,34),5)[0];k=m&(d<16);w[k]=c[k];w[m&(np.abs(d-16)<1)]=(90,22,40);w[m&(d<1.6)]=(50,8,24);lu=np.zeros((H,W),bool)
    for i in range(5):
        y0=apath(i,X);r=rad(q,X)+3.2*np.clip((X-ex+20)/18,0,1)*(1-.8*q);a=np.abs(Y-y0);k=(a<r+5)&(X<ex+1);w[k]=(38,4,16);k=(a<r+3.6)&(X<ex+1);w[k]=ramp(np.clip(.62-.30*(Y-y0)/14+.10*np.sin(X/2.6),0,.99),VSL,.8)[k];k=(a<r)&(X<ex+3);w[k]=ramp(np.clip(.46-.016*(Y-y0)*2+.07*nz(3,8)-.18*q,0,.99),hx('26030c 4a0814 7a101e a81e2a cc3c3c'),.8)[k];lu|=k
    return (w.astype(np.uint8),m|lu)
def tree():
    im=np.zeros((H,W,3),np.uint8);im[:]=(1,2,3);r=np.random.default_rng(8);seg=[]
    def br(x,y,a,l,wd,g):
        if wd<2 or x<136:return
        P=[(x,y)];
        for s in range(6):a+=r.uniform(-.12,.12);x-=l/6*math.cos(a);y+=l/6*math.sin(a);P.append((x,y))
        seg.append((np.array(P),wd,g))
        for q in((-.62,.58) if wd>5 else (-.75,.05,.8)):br(x,y,a*.7+q*r.uniform(.75,1.2),l*r.uniform(.62,.82),wd*.66,g+1)
    for i,y in enumerate((40,132,224,316,408,500)):br(262,y,r.uniform(-.12,.12),50,13,0)
    seg.sort(key=lambda s:s[1])
    PV=hx('5c1c34 8a3a50 b46070 d48c90 ecb8b0 fadcd0 fff2ea')
    for P,wd,g in seg:                         # one tube each: pale skin, a blue line in and a red line out
        q=[P.round().astype(np.int32)];cv2.polylines(im,q,False,(40,8,28),int(wd*1.5)+5)
    for P,wd,g in seg:
        q=[P.round().astype(np.int32)];n=int(wd*1.5)+2
        for j,c in enumerate(PV[2:6]):cv2.polylines(im,[q[0]-[0,j]],False,tuple(int(z) for z in c),max(1,n-j*3))
        if g>2:
            e=P[-1];cv2.circle(im,(int(e[0]),int(e[1])),int(wd*.9)+3,(40,8,28),-1);cv2.circle(im,(int(e[0]),int(e[1])),int(wd*.9)+1,tuple(int(z) for z in PV[3]),-1);cv2.circle(im,(int(e[0])-1,int(e[1])-1),int(wd*.5)+1,tuple(int(z) for z in PV[4]),-1)
    for P,wd,g in seg:
        o=max(1,wd*.28)
        for s,c in((-1,(70,92,200)),(1,(214,48,60))):cv2.polylines(im,[(P+[0,s*o]).round().astype(np.int32)],False,c,max(1,int(wd*.30)))
    m=(im!=np.array([1,2,3])).any(-1)
    pw=258+5*np.sin(Y/31.)+3*np.sin(Y/12.);k=X>pw;im[k]=ramp(np.clip(.52+.10*np.sin(Y/13.+X/9)+.06*nz(2,3)-.006*(X-pw),0,.99),PLT,.8)[k];im[np.abs(X-pw)<1.3]=(60,20,40);m|=k
    for i,y in enumerate((40,132,224,316,408,500)):
        for s,c in((-4,(70,92,200)),(4,(214,48,60))):cv2.line(im,(256,y+s),(300,y+s-6),(40,8,28),7);cv2.line(im,(256,y+s),(300,y+s-6),c,4)
    return im,m
if __name__=='__main__':
    O=dict(mus=[mus(q) for q in np.linspace(0,1,8)],tree=tree(),AY=AY,edge=[edge_x(q)[:,0] for q in np.linspace(0,1,8)])
    pickle.dump(O,open(AD+'micro.pkl','wb'));T=[]
    for q in(0,7):
        a=np.zeros((H,W,3),np.uint8);a[:]=(130,20,34);b,m=O['tree'];a[m]=b[m];b,m=O['mus'][q];a[m]=b[m];T.append(a)
    show(T,D+'tmp/m.png',k=1.5)
