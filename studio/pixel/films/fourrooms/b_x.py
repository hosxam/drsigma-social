"""torch, shrunken brain for the comparison, flow paths"""
from b_win import *
import b_win as W_
from trimesh.creation import cylinder,cone
def tb(rs):                                       # turned shape along x
    V=[];n=28;a=np.linspace(0,2*np.pi,n,endpoint=False)
    for x,r in rs:V.append(np.stack([np.full(n,x),r*np.cos(a),r*np.sin(a)],1))
    F=[]
    for i in range(len(rs)-1):
        for j in range(n):p,q=i*n+j,i*n+(j+1)%n;F+=[[p,p+n,q],[q,p+n,q+n]]
    return trimesh.Trimesh(np.concatenate(V),np.array(F),process=False)
O._C['tb']=[('b',tb([(-.60,0),(-.60,.085),(-.56,.10),(.06,.10),(.10,.115)]))];O._C['tr']=[('r',trimesh.util.concatenate([tb([(x,.10),(x,.112),(x+.03,.112),(x+.03,.10)]) for x in np.arange(-.5,.0,.075)]))]
O._C['th']=[('h',tb([(.10,.115),(.22,.19),(.34,.19),(.35,.175),(.31,.165)]))];O._C['tl']=[('l',tb([(.315,.17),(.335,.0)]))];O._C['tk']=[('k',trimesh.creation.box((.10,.04,.05)).apply_translation((-.10,.115,.06)))]
RD=hx('3a0408 640a10 921418 bc2422 dc3e30 f0644a fa9070 fec0a4 ffe4d4 ffffff ffffff');DK=hx('0a0a12 16161f 24242f 363642 4c4c58 666672 868690 a8a8b0 ccccd0 ececee ffffff');MT=hx('20242e 3a414e 58616f 7a8490 9ca6ae bcc6ca d8e0e0 eef4f2 ffffff ffffff ffffff');GL=hx('a87a20 d8a830 f4cc50 fee47c fff2ac fffad8 ffffff ffffff ffffff ffffff ffffff')
t=sprite([('tb','.',RD,'x'),('tr','.',DK,'x'),('th','.',MT,'wet'),('tl','.',GL,'x'),('tk','.',DK,'x')],170,80,ext=.52,cen=(-.12,0,0),yaw=-24,pitch=10,aon=14,edge=.004)
K=cam(0,3,(0,.815,0),1330);lk=W_.lookup
def shr(lab,ax,a,y,k):
    q=W_.Cen[ax];l,a2,y2,rho=lk(lab,ax,a,y,0);yq=(y-q[1]);f=1.13;l2,_,_,_=lk(lab,ax,q[0]+(a-q[0])*f,q[1]+yq*np.where(yq>0,f,1+(f-1)*.4),0);l2=np.where((l>=3)&(l2<=2),3,np.where(l<=2,l,l2));return l2,a2,y2,rho
shr.c=lk.c;W_.lookup=shr;s=paint_cut(K,2,-.004,0)
lab=paint_cut(K,2,-.004,0)[2];s=(s[0],s[1],lab==3)
W_.lookup=lk;lk(LAB[0],0,*uv(K,2,0,4,4),0) if False else None
a,y=uv(cam(-90,0,(0,.83,0),900),0,-.0045,300,300);lk(LAB[0],0,a,y,0);th,R=lk.c[(0,'R')]
rim=[]
for d in np.linspace(-118,-330,40):                # from under the cerebellum, round the back, up over the top (angle in z,y)
    r=np.interp((np.radians(d)+np.pi)%(2*np.pi)-np.pi,th,R)*.955;rim.append((-.0045,W_.Cen[0][1]+r*np.sin(np.radians(d)),W_.Cen[0][0]+r*np.cos(np.radians(d))))
pickle.dump(dict(torch=(t['im'],t['m']),shr=s,rim=np.array(rim),AQ=AQ),open(A+'x.pkl','wb'))
i=np.full((520,300,3),40,np.uint8);i[s[1]]=s[0][s[1]];i[s[2]]=(80,200,190);j=t['im'].copy();j[~t['m']]=60;i[:80,:170]=j;cv2.imwrite(ME+'t/x.png',i[...,::-1]);print(np.array(rim)[::8].round(3).tolist())
