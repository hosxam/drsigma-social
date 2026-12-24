"""her hand with a cup: letting go, holding; and holding out one tablet"""
from dhands import *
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
CUPP=hx('2c3250 48507a 6a749c 8e98b8 aeb8d0 cad2e2 e0e6f0 f0f4f8 fafcfe ffffff ffffff')
def band(im,Pl,m):
    """painted ring pattern on the cup"""
    y=Pl[...,1];a=np.arctan2(Pl[...,2],Pl[...,0]);r=np.hypot(Pl[...,0],Pl[...,2]);out=m&(r>CR*.55);q=out&(np.abs(y-.18)<.105);z=q&(np.abs(((a*8/np.pi)%2)-1)*.105>np.abs(y-.18));g=im.mean(-1,keepdims=True)/255.
    im=im.astype(float);u=((a*7/np.pi)%2)-1;B=np.array([44,84,196]);w=y-.10
    f=out&(np.hypot(u*.17,w)<.115);g_=out&(np.hypot(u*.17,w)<.040);pt=out&(np.abs(np.sin(np.arctan2(w,u*.17)*2))>.55)&(np.hypot(u*.17,w)<.115)&~g_
    dg=out&(np.hypot((np.abs(u)-1)*.17,w)<.045)
    for k_ in(pt,dg):im[k_]=(g*B*1.5)[k_]
    im[g_]=(g*np.array([250,190,60])*1.2)[g_]
    for y0,t_ in((.27,.018),(.315,.010),(-.075,.018),(-.115,.010)):l=out&(np.abs(y-y0)<t_);im[l]=(g*B*1.35)[l]
    return np.clip(im,0,255).astype(np.uint8)
GR=dict(curl={2:(34,36,24),3:(36,38,26),4:(38,40,26),5:(40,42,26),1:(4,14,22)},spr={2:4,3:0,4:-3,5:-7,1:0},op=(38,-6),flex=-6)
OP=dict(curl={2:(6,14,8),3:(8,16,9),4:(12,20,10),5:(16,22,10),1:(-8,2,6)},spr={2:9,3:2,4:-5,5:-13,1:8},op=(14,-14),flex=-14)
mixd=lambda a,b,k:dict(curl={f:tuple(x*(1-k)+y*k for x,y in zip(a['curl'][f],b['curl'][f])) for f in a['curl']},spr={f:a['spr'][f]*(1-k)+b['spr'][f]*k for f in a['spr']},op=tuple(x*(1-k)+y*k for x,y in zip(a['op'],b['op'])),flex=a['flex']*(1-k)+b['flex']*k)
CC=wr+U_*.86+NN*(CR+.16)+LAT*.02
SLV=hx('1e040e 380a1a 561226 741c34 922c44 ae4458 c66470 da8a90 ecb6b4 f8deda')
def sleeve(R,c,ext,w,h,lx=1,cut=-.40,**kw):
    m,r,I=build(sub=1,**kw);cc=(r.triangles_center-wr)@u;q=trimesh.Trimesh(m.vertices+m.vertex_normals*.085,m.faces[cc<cut],process=False);q.remove_unreferenced_vertices();v=q.vertices.copy();al=(v-wr)@u;v+=q.vertex_normals*(.028*np.sin(al*17+((v-wr)@lat)*5)+.016*np.sin(al*33+1)+.045*np.exp(-((al-cut+.05)/.055)**2))[:,None];q.vertices=v;trimesh.smoothing.filter_laplacian(q,lamb=.4,iterations=3);a,b=trimesh.remesh.subdivide_loop(q.vertices,q.faces,2);q=trimesh.Trimesh(a,b,process=False)
    IR,t,N,P=cast(q,R,np.asarray(c,float),ext,w,h);M=t>=0;A=ao(IR,t,N,P,.5,14,1);L=nrm(np.array([-.48*lx,.60,.64]));X=P@R+c;al=(X-wr)@u;v=.08+.62*np.clip(N@L,0,1)*(.3+.7*A)+.14*A+.035*np.sin(al*95)*M;bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w];im=SLV[np.clip(np.floor(v*10+bb*.75),0,9).astype(int)];e=M&~(cv2.erode(M.astype(np.uint8),np.ones((3,3)),borderValue=1)>0)
    im[e]=(20,10,22);return im.astype(np.uint8),M
TEA=hx('2a0a04 4a1606 74280a 9c4210 c0641c dc8a30 f2b458 fcdc98')
TY=.33
def cupimg(R,c,ext,w,h,lx,ctr,y,aon=14,tea=True,zz=None):
    A=frame3(y,R[2] if zz is None else zz);m=cupmesh()
    if tea:m=trimesh.util.concatenate([m,lathe([(0,TY),(CR*.925,TY),(CR*.90,TY-.01)])])
    O._C['CUP']=[('CUP',trimesh.Trimesh(m.vertices@A.T+ctr,m.faces,process=False))]
    # view matrix of sprite(): build with the same R by handing rotated geometry
    v=(np.asarray(O._C['CUP'][0][1].vertices)-c)@R.T;v=v*np.array([lx,1,1]);O._C['CUP']=[('CUP',trimesh.Trimesh(v,m.faces if lx>0 else m.faces[:,::-1],process=False))]
    d=sprite([('CUP','.',CUPP,'cartilage')],w=w,h=h,ext=ext,cen=(0,0,0),yaw=0,pitch=0,aon=aon,aol=.3,edge=.02);P=d['P']*np.array([lx,1,1]);X=P@R+c;Pl=(X-ctr)@A;rr=np.hypot(Pl[...,0],Pl[...,2]);yy=Pl[...,1];im=band(d['im'],Pl,d['m']);iy=np.interp(yy,[-.34,-.04,.41,.46],[.72,.86,.93,.97])*CR;ins=d['m']&(rr<iy+.004)&(yy>-.36);im[ins]=d['im'][ins];T_=d['m']&(np.abs(yy-TY)<.006)&(rr<CR*.93) if tea else np.zeros(d['m'].shape,bool);bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w];v=.40+.25*(Pl[...,0]/CR)*-.6+.22*np.exp(-((rr/CR-.80)/.06)**2);im[T_]=TEA[np.clip(np.floor(v*8+bb*.8),0,7).astype(int)][T_];global LAST;LAST=T_;k=d['m']&(im.sum(-1)<0);e=d['m']&~(cv2.erode(d['m'].astype(np.uint8),np.ones((3,3)))>0);im[e]=(14,8,20);return im,d['m'],P[...,2]
def scene(R,c,ext,w,h,pose,cup=True,lx=1,aon=14):
    """lx=-1: mirror into a right hand (light stays upper left)"""
    o=shotd(None,R,c,ext,w,h,aon,lx=lx,**pose);q=paint(o,'ra');s,sm=sleeve(R,c,ext,w,h,lx,**pose);im=np.zeros((h,w,3),np.uint8);im[o['m']]=q[o['m']];z=np.where(o['m'],((o['X']-c)@R.T)[...,2],-9);sk=sm&~(o['m']&(o['a']>-.40));im[sk]=s[sk];m=o['m']|sm
    if lx<0:im,m,z=im[:,::-1],m[:,::-1],z[:,::-1]
    if cup:
        ci,cm,cz=cupimg(R,c,ext,w,h,lx,CC,LAT);k=cm&((cz>z)|~m);im=im.copy();im[k]=ci[k];m=m|cm
    return dict(im=np.ascontiguousarray(im),m=np.ascontiguousarray(m),jp={f:[(float(p[0]) if lx>0 else w-1-float(p[0]),float(p[1])) for p in q] for f,q in o['jp'].items()})
