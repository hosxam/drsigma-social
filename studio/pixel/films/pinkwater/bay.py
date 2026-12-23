"""trauma bay at dusk: indigo wall, big window over the evening city, brick dado; the man flat on the trolley, clean dressing on his thigh, doctor (hijab)"""
import sys
from bk_er import *
import wardx as WX
AA='/home/claude/px/vid/pinkwater/a/';TT='/home/claude/px/vid/pinkwater/t/'
V_['apri']=hx('0c0a22 14123a 1e1c52 2a2a6a 383a80 4a4e96 6066aa 7c82be 9ca2d0 c0c6e4 e6eaf6');V_['dado']=hx('1e0810 34101a 4e1a24 6a2830 863a3c a2504a ba6a5c d08a76 e2aa94 f0ccba fceee4')
V_['cur']=hx('04141c 08262e 0e3a42 165258 226c6e 348684 4ea09a 72b9ae 9cd0c4 c8e6dc eef8f4');V_['navy']=hx('2a0620 460c34 66164a 882462 a63a7c c25896 d67cae e6a2c8 f2c6de fae2ee ffffff')
PL_['sea']=hx('04180e 082a18 0e4024 185a34 267446 3a8e5a 56a874 7cc094 a6d6b6 cfeada f2fbf5')
SHT=hx('343848 4c5264 687084 868ea0 a2aaba bcc4d0 d2d8e0 e4e8ee f2f4f8 fcfdff ffffff');JNS=hx('060a1c 0c1430 142148 1e3264 2a4680 3a5e9c 5078b4 6e94c8 94b2da bcd0ea e8f0fa')
BND=hx('5a5668 767286 9490a2 b0acba c8c5d0 dcd9e0 ebe9ee f6f5f7 fdfdfd ffffff ffffff');BLK=hx('2c0a08 4c140c 6e2210 943614 b84e1a d66a24 ec8838 f8a658 fcc484 fee0b6 fff6e6')
STR=hx('08080c 101018 1a1a26 262636 343448 46465c 5c5c74 78788e 9a9aac c0c0cc ececf2')
MZ=(-.26,.22,1.04,1.40);WNZ=(-1.34,-.44,.56,1.66)
WX.UZ0,WX.UZ1,WX.UY0,WX.UY1=MZ;PX,PZ=.56,-.70
def ward():
    X=XW_;wx=lambda a,b,y0,y1,z0,z1:BX(X+a,X+b,y0,y1,z0,z1);z0,z1,y0,y1=WNZ;u0,u1,w0,w1=MZ
    P=[(BX(-6,X,FL_-.05,FL_,-2.6,2.6),None,V_['floor']*.72,'floor','floor')]
    P.append((wx(0,.06,.30,3.,-2.6,2.6),None,V_['apri'],'wall','wall'));P.append((wx(0,.06,FL_,.30,-2.6,2.6),None,V_['dado'],'brick','dado'))
    P.append((cat(wx(-.03,.0,.27,.33,-2.6,2.6),wx(-.018,0,FL_,FL_+.10,-2.6,2.6)),None,PL_['linen'],'x','trim'))
    P.append((wx(-.008,.0,y0,y1,z0,z1),None,PL_['linen'],'x','tsky'));P.append((cat(wx(-.05,.0,y0-.05,y0,z0-.05,z1+.05),wx(-.03,.0,y1,y1+.05,z0-.05,z1+.05),wx(-.03,0,y0,y1,z0-.05,z0),wx(-.03,0,y0,y1,z1,z1+.05),wx(-.03,0,y0,y1,(z0+z1)/2-.018,(z0+z1)/2+.018)),None,PL_['linen'],'x','win'))
    cur=lambda z0,z1,n:grid(lambda u,v:(X-.13+.045*np.sin(u*n)+.015*np.sin(u*n*.37+v*2),lp(-.62,1.86,v),lp(z0,z1,u)+.010*np.sin(v*5+u*30)),150,20)
    P.append((cat(cur(.44,2.4,62)),None,V_['cur'],'cloth','cur'));P.append((cyl((X-.13,1.90,-2.5),(X-.13,1.90,2.5),.018),None,PL_['linen'],'gloss','rail'))
    P.append((rbox(X-.11,X-.02,w0-.04,w1+.05,u0-.05,u1+.05,.03,3),None,PL_['linen'],'gloss','unit'));P.append((wx(-.124,-.116,w0,w1,u0,u1),None,P2['dark'],'x','lcd'))
    P.append((cat(rbox(X-.05,X,.42,.56,.05,.42,.012,2)),None,PL_['linen'],'x','gas'));P.append((cat(*[cyl((X-.085,.49,z),(X-.04,.49,z),.028,18) for z in(.13,.235,.34)]),None,V_['coral'],'gloss','outl'))
    return P
def pole(n=2,sq=0.):
    P=[(cat(cyl((PX,FL_,PZ),(PX,1.58,PZ),.012),cyl((PX,1.56,PZ-.20),(PX,1.56,PZ+.20),.010),cyl((PX-.2,FL_+.03,PZ),(PX+.2,FL_+.03,PZ),.014),cyl((PX,FL_+.03,PZ-.2),(PX,FL_+.03,PZ+.2),.014)),None,PL_['linen'],'gloss','pole')]
    for i,z in enumerate((PZ+.13,PZ-.13)[:n]):
        q=sq if i==0 else 0
        def f(u,v,z=z,q=q):a=2*math.pi*u;y=lp(1.50,1.13,v);w=(1-abs(2*v-1)**6)**.5;c=1-q*.62*math.exp(-((v-.64)/.24)**2);return (PX+.042*w*math.cos(a)*(1.15-.2*c),y,z+.085*w*math.sin(a)*c)
        P.append((grid(f,40,26),None,PL_['peri'],'gloss','ivb'));P.append((cyl((PX,1.13,z),(PX,1.03,z),.010),None,PL_['linen'],'gloss','ivc'))
        C=[np.array([PX+(.0-PX+.0)*0-.36*s-.03*math.sin(s*9),1.03-.92*s+.0*s-.12*math.sin(s*3.14),z+(.25-z*0-.0)*s*.0+(-.30-z)*s]) for s in np.linspace(0,1,14)];P.append((cat(*[cyl(a,b,.006,8) for a,b in zip(C,C[1:])]),None,PL_['peri'],'gloss','tube'))
    return P
MANP.update(neck=(6,-26,3))
def legsh(P,y0,y1,off,pal,nm,bump=0.,st='cloth'):
    """a band round his near thigh, over the trousers"""
    m=RAW['h_trou'];c=m.triangles_center;ty=np.asarray(m.vertices)[m.faces][:,:,1];k=(c[:,0]<-.004)&(ty.min(1)>y0)&(ty.max(1)<y1);q=trimesh.Trimesh(m.vertices,m.faces[k],process=False);q.remove_unreferenced_vertices();v0=np.asarray(q.vertices,float);cx,cz=v0[:,0].mean(),v0[:,2].mean();n=np.stack([v0[:,0]-cx,0*v0[:,0],v0[:,2]-cz],1);n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9
    ym=(y0+y1)/2;v=v0+n*(off+bump*np.clip(n[:,2],0,1)**2*np.clip(1-((v0[:,1]-ym)/((y1-y0)*.46))**4,0,1)**.5+.0016*np.sin((v0[:,1]*1.+.22*n[:,0]*.1)*260))[:,None];return (trimesh.Trimesh(poser(P)(v,'h_trou'),q.faces,process=False),v0,pal,st,nm)
TH=np.array([-.118,-.285,.10])                               # centre of the dressing, rest coordinates
def thp(P,o=0.,y=None):return poser(P)(np.array([[TH[0],TH[1] if y is None else y,TH[2]+o]],float),'h_trou')[0]
def dressing(P):return [legsh(P,-.365,-.205,.010,BND,'dress',.024)]
def tourn(P,a):
    """strap high on the thigh, and the rod that tightens it; a = degrees"""
    y=-.158;T=.004*min(1,abs(a)/180);R=[legsh(P,y-.024,y+.022,.012-T,STR,'strap')];c=thp(P,.030,y-.004);u=thp(P,.030,y+.2)-c;n=thp(P,.130,y-.004)-c;u/=np.linalg.norm(u);n/=np.linalg.norm(n);w=np.cross(n,u);r=np.radians(a);d=u*math.cos(r)+w*math.sin(r)
    R.append((cat(cyl(c-d*.085+n*.012,c+d*.085+n*.012,.0095,14),ball(c-d*.085+n*.012,(.011,)*3),ball(c+d*.085+n*.012,(.011,)*3)),None,V_['coral'],'gloss','rod'));R.append((rbox(c[0]-.030,c[0]+.030,c[1]-.012,c[1]+.004,c[2]-.022,c[2]+.022,.006,3),None,STR,'gloss','clip'));return R
def patient(P):return [pose('h_skinc',P,OLV,'skin','skin'),pose('h_hair',P,HR,'hair','hair'),pose('h_brow',P,HR*.3,'x','brow'),trs(P)[:2]+(JNS,'cloth','h_trou'),pose('h_boot',P,SOCKS,'cloth','sock'),pose('h_shirt',P,SHT,'cloth','shirt')]+dressing(P)
def blanket(P,k=1.):
    V=np.concatenate([np.asarray(q[0].vertices) for q in patient(P) if q[4] not in('hair','brow')]);xs=np.linspace(-.50,.50,70);zs=np.linspace(-.52,1.02,100);g=np.full((100,70),MT+.012);i=np.round((V[:,2]-zs[0])/(zs[1]-zs[0])).astype(int);j=np.round((V[:,0]-xs[0])/(xs[1]-xs[0])).astype(int);m=(i>=0)&(i<100)&(j>=0)&(j<70);np.maximum.at(g,(i[m],j[m]),V[m,1]);import scipy.ndimage as nd;g=nd.grey_dilation(g,size=(5,5));g=gaussian_filter(g,(2.4,2.4))+.018
    def f(u,v):
        z=lp(-.50,1.02,u);s=(v-.5)*1.36;x=np.clip(s,-.495,.495);a=(u*99);b=(x+.5)*69;y=nd.map_coordinates(g,[[a],[b]],order=1,mode='nearest')[0];ex=max(0,abs(s)-.495);y-=ex*1.2;x+=np.sign(s)*(.02*min(1,ex*20)+.012*math.sin(z*26)*min(1,ex*8));y+=.0045*math.sin(z*60)*math.sin(x*60)*(ex==0)+.012*math.exp(-((z+.47)/.035)**2);return (x,y,z)
    return [(grid(f,130,96),None,BLK,'cloth','blk')]
def docb(tx,tz,**k):return dict(dict(root=(tx,FL_+.90,tz),rroot=(0,-90,0),waist=(6,0,0),neck=(4,0,0),sc=.98,sx=.88,shL=(-20,0,-10),shR=(-20,0,10),elL=(-40,0,0),elR=(-40,0,0)),**k)
def poses():
    P=dict(MANP);o={};b=np.array([PX-.04,1.30,PZ+.13])
    d=docb(.52,-.24,rroot=(0,-112,0),waist=(4,0,0),neck=(-12,10,0));d=hold2(d,b+[-.0,0,.085],'R',(-.35,.8,-.4),(0,0,-1));o['bag']=hold2(d,b+[0,0,-.085],'L',(-.35,.8,.4),(0,0,1),dn=.15)
    t=thp(P,.060);n=-(thp(P,.2)-thp(P,0));d=docb(.44,.12,waist=(56,0,0),neck=(-22,0,0));d=hold2(d,t+[.0,.0,.012],'R',(-.9,-.1,-.25),n,dn=.6,pn=1.2);o['press']=hold2(d,t+[.03,.032,-.012],'L',(-.9,-.1,.25),n,dn=.6,pn=1.2)
    for i,dy in enumerate((.085,.0)):q=o['press'];o['p%d'%i]=dict(q,root=(q['root'][0],q['root'][1]+dy*.35,q['root'][2]))
    o['stand']=docb(.50,.16,waist=(8,0,0),neck=(18,20,0),shL=(-16,0,-8),shR=(-16,0,8),elL=(-55,0,0),elR=(-55,0,0));return o
OLV=(P_['skin'].astype(float)*.86+P_['skindark']*.14).astype(np.uint8)
GLO=hx('0a1c44 10306a 184890 2462b0 387ecc 5698de 7cb2ea a4cef4 c8e4fa e6f4fe ffffff')
def shotb(P,D_,cam,aon,extra=(),npole=2,sq=0.,face=dict(),edge=.02,blk=False):
    pt=patient(P)
    if blk:pt=[q for q in pt if q[4] not in('dress','sock')]
    ds=[(m,v,GLO if n=='dhand' else p,s,n) for m,v,p,s,n in doc(D_)] if D_ else [];d=render(ward()+hbed()[:4]+pole(npole,sq)+pt+list(extra)+ds,cam,aon=aon,aol=.3,edge=edge,pls=PLW);m=c=None
    for who,kw in([('dskin',dict(brow=.4,bd=False))] if D_ else [])+[('skin',dict(dict(bd=False,o=.55,mouth=.12,brow=-.6),**face))]:
        paint(d,**dict(dict(o=1.,mouth=0.,brow=.1,gaze=0.,gy=0.),**kw),who=who)
        if m is None:m,c=d['ovm'].copy(),d['ovc'].copy()
        else:q=d['ovm'];m|=q;c[q]=d['ovc'][q]
    d['ovm'],d['ovc']=m,c;o=lay3(d,cam);nm=np.array(d['names']+['']);p=nm[d['pid']];z0,z1,y0,y1=WNZ;w=proj(cam,np.array([(XW_-.01,y1,z0),(XW_-.01,y1,z1),(XW_-.01,y0,z1),(XW_-.01,y0,z0)]))[:,:2]
    return dict(f=o['f'],s=o['s'],r=o['r'],mlcd=o['mlcd'],lcd=o['lcd'],win=w,msky=(p=='tsky')|~d['m'],mskin=p=='skin',mpat=np.isin(p,['skin','hair','brow','h_trou','sock','shirt','dress']),mbag=p=='ivb',mtube=p=='tube',mblk=p=='blk',v=d['v'].astype(np.float32),A=d['A'].astype(np.float32),e=d['e'],th=proj(cam,thp(P,.05)[None])[0,:2],hd=proj(cam,poser(P)(np.array([[0,.78,.10]]),'h_hair'))[0,:2],pid=d['pid'].astype(np.int16),names=d['names'],bag=proj(cam,np.array([[PX,1.32,PZ+.13]]))[0,:2])
CW=camera(64,13,176,(.25,.56,-.20));CT=camera(58,34,560,(-.02,.10,.10));CF=camera(60,38,800,(.0,.115,-.75));CF['c']=CF['c']+CF['R'].T@np.array([-.055,.125,0])
if __name__=='__main__':
    a=sys.argv[1];q='q' in sys.argv;n=4 if q else 10;P=dict(MANP);o=[]
    if a=='poses':pickle.dump(poses(),open(AA+'poses.pkl','wb'));sys.exit()
    D_=pickle.load(open(AA+'poses.pkl','rb')) if os.path.exists(AA+'poses.pkl') else {}
    J=dict(wide=[(D_.get('bag'),dict(sq=0.)),(D_.get('bag'),dict(sq=1.)),(D_.get('press'),dict()),(D_.get('stand'),dict(npole=0,blk=True,extra=blanket(P))),(None,dict())],
        thigh=[(D_.get('p0'),dict(edge=.008)),(D_.get('p1'),dict(edge=.008))]+[(None,dict(edge=.008,extra=tourn(P,g))) for g in(0,36,72,108,144)]+[(None,dict(edge=.008))],
        face=[(None,dict(edge=.006,face=f)) for f in(dict(o=.95,mouth=.10,brow=.1),dict(o=.0,mouth=.10,brow=-.1),dict(o=.55,mouth=.30,brow=-.7),dict(o=.28,mouth=.40,brow=-.8))])[a]
    idx=[int(x) for x in sys.argv[2:] if x.isdigit()] or range(len(J))
    for i in idx:o.append(shotb(P,J[i][0],dict(wide=CW,thigh=CT,face=CF)[a],n,**J[i][1]));print(a,i,round(time.time()-t0,1),flush=True)
    if not q:pickle.dump(o,open(AA+a+'.pkl','wb'))
    showo(o,'t/'+a+'.png',(1,.6,0))
