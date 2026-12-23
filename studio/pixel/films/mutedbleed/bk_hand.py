"""her hand with a cup: letting go, holding; and holding out one tablet"""
from hands import *
from organ import sprite,trimesh
import organ as O,time
t0=time.time();LAT,U_,NN=lat,u,n
def lathe(prof,k=72):
    Vv=[];Ff=[]
    for r,y in prof:Vv+=[(r*np.cos(a),y,r*np.sin(a)) for a in np.linspace(0,2*np.pi,k,endpoint=False)]
    for j in range(len(prof)-1):
        for i in range(k):a,b=j*k+i,j*k+(i+1)%k;Ff+=[(a,a+k,b),(b,a+k,b+k)]
    m=trimesh.Trimesh(np.array(Vv),np.array(Ff),process=False);m.fix_normals();return m
CR=.40;CH_=.92
def cupmesh():
    """a small handleless coffee cup; y up, origin in the middle"""
    h=CH_/2;return lathe([(0,-h),(CR*.62,-h),(CR*.66,-h+.03),(CR*.64,-h+.07),(CR*.80,-h+.16),(CR*.93,-h+.40),(CR*1.0,h-.06),(CR*1.03,h),(CR*.97,h+.005),(CR*.93,h-.05),(CR*.86,-h+.42),(CR*.72,-h+.18),(0,-h+.12)])
def frame3(y,z):
    y=nrm(y);z=nrm(z-y*(z@y));return np.stack([np.cross(y,z),y,z],1)
CUPP=hx('0a2430 103a48 185464 247286 3690a0 56aeb8 82c8cc b0dedc d6f0ec f2fcfa ffffff')
def band(im,Pl,m):
    """painted ring pattern on the cup"""
    y=Pl[...,1];a=np.arctan2(Pl[...,2],Pl[...,0]);r=np.hypot(Pl[...,0],Pl[...,2]);out=m&(r>CR*.55);q=out&(np.abs(y-.18)<.105);z=q&(np.abs(((a*8/np.pi)%2)-1)*.105>np.abs(y-.18));g=im.mean(-1,keepdims=True)/255.
    im=im.astype(float);im[q]=(g*np.array([250,236,206])*1.25)[q];im[z]=(g*np.array([236,120,74])*1.35)[z];l=out&(np.abs(np.abs(y-.18)-.115)<.014);im[l]=(g*np.array([40,40,70])*1.2)[l];return np.clip(im,0,255).astype(np.uint8)
GR=dict(curl={2:(34,36,24),3:(36,38,26),4:(38,40,26),5:(40,42,26),1:(4,14,22)},spr={2:4,3:0,4:-3,5:-7,1:0},op=(38,-6),flex=-6)
OP=dict(curl={2:(6,14,8),3:(8,16,9),4:(12,20,10),5:(16,22,10),1:(-8,2,6)},spr={2:9,3:2,4:-5,5:-13,1:8},op=(14,-14),flex=-14)
mixd=lambda a,b,k:dict(curl={f:tuple(x*(1-k)+y*k for x,y in zip(a['curl'][f],b['curl'][f])) for f in a['curl']},spr={f:a['spr'][f]*(1-k)+b['spr'][f]*k for f in a['spr']},op=tuple(x*(1-k)+y*k for x,y in zip(a['op'],b['op'])),flex=a['flex']*(1-k)+b['flex']*k)
CC=wr+U_*.86+NN*(CR+.16)+LAT*.02
SLV=hx('1c0618 360c2c 541442 721e58 90306c ac4a82 c46a9a d890b4 eab8d0 f8e0ec')
def sleeve(R,c,ext,w,h,lx=1,cut=-.40,**kw):
    m,r,I=build(sub=1,**kw);cc=(r.triangles_center-wr)@u;q=trimesh.Trimesh(m.vertices+m.vertex_normals*.085,m.faces[cc<cut],process=False);q.remove_unreferenced_vertices();v=q.vertices.copy();al=(v-wr)@u;v+=q.vertex_normals*(.028*np.sin(al*17+((v-wr)@lat)*5)+.016*np.sin(al*33+1)+.045*np.exp(-((al-cut+.05)/.055)**2))[:,None];q.vertices=v;trimesh.smoothing.filter_laplacian(q,lamb=.4,iterations=3);a,b=trimesh.remesh.subdivide_loop(q.vertices,q.faces,2);q=trimesh.Trimesh(a,b,process=False)
    IR,t,N,P=cast(q,R,np.asarray(c,float),ext,w,h);M=t>=0;A=ao(IR,t,N,P,.5,14,1);L=nrm(np.array([-.48*lx,.60,.64]));X=P@R+c;al=(X-wr)@u;v=.08+.62*np.clip(N@L,0,1)*(.3+.7*A)+.14*A+.035*np.sin(al*95)*M;bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w];im=SLV[np.clip(np.floor(v*10+bb*.75),0,9).astype(int)];e=M&~(cv2.erode(M.astype(np.uint8),np.ones((3,3)),borderValue=1)>0)
    im[e]=(20,10,22);return im.astype(np.uint8),M
def cupimg(R,c,ext,w,h,lx,ctr,y,aon=14):
    A=frame3(y,R[2]);m=cupmesh();O._C['CUP']=[('CUP',trimesh.Trimesh(m.vertices@A.T+ctr,m.faces,process=False))]
    # view matrix of sprite(): build with the same R by handing rotated geometry
    v=(np.asarray(O._C['CUP'][0][1].vertices)-c)@R.T;v=v*np.array([lx,1,1]);O._C['CUP']=[('CUP',trimesh.Trimesh(v,m.faces if lx>0 else m.faces[:,::-1],process=False))]
    d=sprite([('CUP','.',CUPP,'cartilage')],w=w,h=h,ext=ext,cen=(0,0,0),yaw=0,pitch=0,aon=aon,aol=.3,edge=.004);P=d['P']*np.array([lx,1,1]);X=P@R+c;Pl=(X-ctr)@A;im=band(d['im'],Pl,d['m']);k=d['m']&(im.sum(-1)<0);e=d['m']&~(cv2.erode(d['m'].astype(np.uint8),np.ones((3,3)))>0);im[e]=(14,8,20);return im,d['m'],P[...,2]
def scene(R,c,ext,w,h,pose,cup=True,lx=1,aon=14):
    """lx=-1: mirror into a right hand (light stays upper left)"""
    o=shotd(None,R,c,ext,w,h,aon,lx=lx,**pose);q=paint(o,'ra');s,sm=sleeve(R,c,ext,w,h,lx,**pose);im=np.zeros((h,w,3),np.uint8);im[o['m']]=q[o['m']];z=np.where(o['m'],((o['X']-c)@R.T)[...,2],-9);sk=sm&~(o['m']&(o['a']>-.40));im[sk]=s[sk];m=o['m']|sm
    if lx<0:im,m,z=im[:,::-1],m[:,::-1],z[:,::-1]
    if cup:
        ci,cm,cz=cupimg(R,c,ext,w,h,lx,CC,LAT);k=cm&((cz>z)|~m);im=im.copy();im[k]=ci[k];m=m|cm
    return dict(im=np.ascontiguousarray(im),m=np.ascontiguousarray(m),jp={f:[(float(p[0]) if lx>0 else w-1-float(p[0]),float(p[1])) for p in q] for f,q in o['jp'].items()})
if __name__=='__main__':
    if 'look' in sys.argv:
        I=[]
        for z in(NN*.8+LAT*.45-U_*.2,-U_*.2+NN*.3+LAT*.9,D_*.7+LAT*.5+U_*.5,NN*.6+U_*.7+LAT*.4):
            for p in(GR,OP):d=scene(Rv(LAT,z),wr+U_*.35+NN*.25,3.2,300,340,p,lx=-1,aon=6);a=d['im'];a[~d['m']]=(60,60,90);I.append(a)
        cv2.imwrite('/home/claude/px/vid/mutedbleed/v/h.png',np.concatenate([np.concatenate(I[:4],1),np.concatenate(I[4:],1)],0)[...,::-1]);print(time.time()-t0)

TILTS=[0]
def cupalone(R,ext,w,h,lx,aon=16):
    I=[];
    for a in np.linspace(0,-52,7):
        im,m,z=cupimg(R,CC,ext,w,h,lx,CC,rot(R[2],np.radians(a))@LAT,aon);I.append(dict(im=im,m=m))
    return I
if __name__=='__main__' and 'bake' in sys.argv:
    z=D_*.7+LAT*.62+U_*.5;R=Rv(LAT,z);c=wr+U_*.30+NN*.25-LAT*.0;ext=3.5;w,h=300,340;o={}
    CCo=CC.copy();CC=CC+NN*.05
    o['grip']=scene(R,c,ext,w,h,GR,lx=1);o['open']=[scene(R,c,ext,w,h,mixd(GR,OP,k),cup=False,lx=1) for k in(0,.35,.7,1.)]
    q=((CC-c)@R.T);o['cc']=(float(q[0]*h/ext+w/2),float(h/2-q[1]*h/ext));o['cup']=cupalone(R,ext,w,h,1)
    # palm up, seen from above
    import handrig as HR
    PO=dict(curl={2:(16,20,12),3:(18,22,13),4:(22,26,15),5:(27,28,16),1:(4,6,12)},spr={2:6,3:1,4:-4,5:-10,1:4},op=(20,-6),flex=4);R2=Rv(U_+LAT*.35,NN-U_*.38);c2=wr+U_*.62;q=HR.shot(R2,c2,2.75,300,520,aon=18,**PO);im=HR.view(q);s,sm=sleeve(R2,c2,2.75,300,520,1,cut=-.34,**PO);k=sm&~(q['m']&(q['a']>-.34));im[k]=s[k];o['palm']=dict(im=im,m=q['m']|sm,wr=q['wr'],jp=q['jp']);print(o['cc'],o['palm']['wr'],q['jp'][3])
    pickle.dump(o,open(OUT+'a/hand.pkl','wb'));F_=lambda d:(lambda a:(a.__setitem__(~d['m'],(60,60,90)),np.pad(a,((0,520-a.shape[0]),(0,0),(0,0))))[1])(d['im'].copy())
    cv2.imwrite(OUT+'v/h.png',np.concatenate([F_(x) for x in(o['grip'],o['open'][0],o['open'][3],o['cup'][0],o['cup'][6],o['palm'])],1)[...,::-1]);print(time.time()-t0)
