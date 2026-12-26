"""mother and baby in the night nursery: the L-shape lift from the side, its close-up, the safer scoop, the cradle. usage: b_shot.py lift|near|close|safe|crad [test]"""
import sys;sys.dont_write_bytecode=True;sys.path.insert(0,'/home/claude/px/vid/emptysignal')
from bk_room import *
import bk_room0 as R0
OUT='/home/claude/px/vid/tightsleeve/';HS,BM=[pickle.load(open(OUT+'a/%s.pkl'%k,'rb')) for k in('hands','bmesh')];BU=.064
WHT=hx('2c3458 485480 6a78a2 8c9abe acb8d2 c8d2e2 dee6ee f0f4f8 fafcfe ffffff ffffff');MINT=hx('0a332c 13574a 1a6656 24806c 38a08a 5cbca6 84d2be aee6d6 d2f4ea f0fffa ffffff');SPB=hx('0a1430 122250 1c3672 284e96 3a6ab8 5288d2 74a6e4 9ac4f0 c0dcf8 e2f0fc ffffff')
BSK=hx('2e120c 502414 763c24 96522f b46a42 cc8458 e09e72 eeb890 f8d2b0 feeacf ffffff')
nn=lambda v:np.asarray(v,float)/np.linalg.norm(v)
def fr(y,z):
    y=nn(y);z=np.asarray(z,float);z=nn(z-y*(z@y));return np.stack([np.cross(y,z),y,z],1)
def tri(v,f):return trimesh.Trimesh(np.asarray(v,float),f,process=False)
def hand(k,side,w,f,d,s=.0092,tag=''):
    """w wrist, f forearm direction, d back of the hand"""
    h=HS[k];mir=np.array([-1 if side=='R' else 1,1,1.]);R=fr(f,d);T=lambda v,fc:tri((np.asarray(v)*mir*s)@R.T+w,np.asarray(fc)[:,::-1] if side=='R' else fc)
    o=[(T(h[0],h[1]),np.asarray(h[0])*s,SKB,'skin','hand'+tag)]
    if k=='spl':o.append((T(*h[3]),np.asarray(h[3][0]),SPB,'cloth','splint'))
    return o,(lambda q:(np.asarray(q,float)*mir*s)@R.T+w)
def tube_(P,R_,n=30,sd=0.):
    P=np.array(P,float);R_=np.array(R_);u=np.linspace(0,1,len(P));t=np.linspace(0,1,64);C=np.stack([np.interp(t,u,P[:,i]) for i in range(3)],1);C=gaussian_filter(C,(3.2,0),mode='nearest');C[0]=P[0];C[-1]=P[-1];r=np.interp(t,u,R_);T=np.gradient(C,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);V=[];th=np.linspace(0,2*np.pi,n,endpoint=False);a=nn(np.cross(T[0],[.2,.1,1]))
    for i in range(64):
        a=nn(a-T[i]*(a@T[i]));b=np.cross(T[i],a);q=r[i]*(1+.05*np.sin(t[i]*46+2*np.sin(th*2+sd))*np.sin(np.pi*t[i])+.03*np.sin(th*3+t[i]*17+sd));V.append(C[i]+(q*np.cos(th))[:,None]*a+(q*np.sin(th))[:,None]*b)
    return loft(V)
def arm(P,side,w,f,cut=.026,elb=.245):
    """shoulder to wrist, one loose sleeve; the forearm runs straight into the hand"""
    s=-1 if side=='R' else 1;sh=poser(P)(np.array([[s*.165,.548,-.03]]),'b_tee')[0];f=nn(f);el=np.array(w)-f*elb;e=np.array(w)-f*cut;print(side,'upper arm',round(float(np.linalg.norm(el-sh)),3))
    m=tube_([sh,lp(sh,el,.5),el,lp(el,e,.5),e],[.074,.068,.058,.050,.043],sd=s);c=tube_([e-f*.018,e-f*.012,e-f*.006,e,e+f*.004],[.044,.049,.050,.049,.041]);b=ball(tuple(sh),(.078,.080,.076));return [(cat(m,b),None,PL,'cloth','slv'),(c,None,PL[2:],'cloth','cuff')]
def bub(c,U,Fr,p='0',turn=0.,nod=0.,s=BU):
    """baby: c = middle of the chest, U towards the head, Fr the way the chest faces, turn = head yaw"""
    R=fr(U,Fr);O=np.array([0,5.0,.1]);N_=np.array([0,6.05,.05]);Rh=rot(nod,turn,0);T=lambda v:((np.asarray(v)-O)*s)@R.T+c;Hd=lambda v:T((np.asarray(v)-N_)@Rh.T+N_);b=BM['body'+p];h=BM['head']
    o=[(tri(T(b[0][0]),b[0][1]),b[0][0]*s,WHT,'cloth','suit'),(tri(T(b[1][0]),b[1][1]),b[1][0]*s,BSK,'skin','bhand'),(tri(Hd(h[0]),h[1]),h[2]*s,BSK,'skin','bface')]
    a=np.linspace(0,2*np.pi,57);col=np.stack([.66*np.cos(a),5.92-.12*np.sin(a),.62*np.sin(a)+.02],1);o.append((tri(*(lambda m:(T(m.vertices),m.faces))(cat(*[cyl(tuple(col[i]),tuple(col[i+1]),.13,10) for i in range(56)]))),None,MINT,'cloth','col'))
    o+=[(tri(Hd(BM['hat'][0]),BM['hat'][1]),BM['hat'][0]*s,MINT,'cloth','hat'),(tri(Hd(BM['brim'][0]),BM['brim'][1]),BM['brim'][0]*s,WHT,'cloth','brim')]
    o.append((cat(*[tri(Hd(v),f) for v,f,d in BM['eyes']]),np.concatenate([d for v,f,d in BM['eyes']]),BSK,'skin','beye'));return o,(lambda q:T([q])[0])
def bpaint(im,d):
    """sleeping face, knitted ribs, stripes: from rest coordinates"""
    p=np.array(d['names']+[''])[d['pid']];A=d['A']/BU;x,y,z=A[...,0],A[...,1],A[...,2];ax=np.abs(x);e=d['e'];px=max(.011,.62/(d['ppm']*BU));im=im.astype(float);dk=np.array([.30,.20,.24])
    k=(p=='bface')&~e;b=k&(z>.8)&(np.abs(y-7.535-.10*(ax-.10)+1.1*np.clip(ax-.30,0,1)**1.6)<max(.030,px*.7))&(ax>.12)&(ax<.50);im[b]*=.62
    m=k&(z>1.2)&(ax<.24)&(np.abs(y-6.6075-.05*(ax/.24)**2)<px);im[m]*=dk*1.3;l=k&(z>1.2)&(((ax/.2)**2+((y-6.61)/.085)**2)<1)&~m;im[l]=im[l]*np.array([1.,.72,.70])
    c=k&(z>.6)&(np.hypot((ax-.47)/.2,(y-6.86)/.16)<1)&(np.tile(B8+.5,(d['pid'].shape[0]//8+1,d['pid'].shape[1]//8+1))[:d['pid'].shape[0],:d['pid'].shape[1]]<.4);im[c]=im[c]*np.array([1.05,.84,.80])
    A2=d['A'];k=(p=='beye')&~e;L_=k&(np.abs(A2[...,1]+.16-.28*A2[...,0]**2)<max(.075,px/.205*.9));im[L_]*=dk
    k=(p=='suit')&~e;s_=(y*2.3+.08*np.sin(x*3))%1;q=k&(s_<.26);im[q]*=np.array([.42,.80,.92]);q=k&(s_>.5)&(s_<.60);im[q]*=np.array([1.,.78,.36])
    k=(p=='hat')&~e;at=np.arctan2(x,z-.4);q=k&(np.sin(at*46)>.55);im[q]*=.72;k=(p=='brim')&~e;q=k&(np.sin(at*60)>.45);im[q]*=.80
    k=(p=='splint')&~e;y2=d['A'][...,1];q=k&(((y2>-6.4)&(y2<-5.3))|((y2>-3.5)&(y2<-2.4))|((y2>-.8)&(y2<.3)));g=im.mean(-1);im[q]=np.clip(g[q][:,None]*1.5+40,0,250)*np.array([.96,.98,1.]);return np.clip(im,0,255).astype(np.uint8)
def her(P):
    L,_=woman('M',P,extra=False);o=[]
    for q in L:
        if q[4] in('h_skinc','m_slv'):continue
        if q[4]=='top':m=q[0];c=q[1][np.asarray(m.faces)].mean(1);q=(tri(m.vertices,np.asarray(m.faces)[~((np.abs(c[:,0])>.182)&(c[:,1]<.60)|(c[:,1]<.12))]),)+q[1:]
        if q[4]=='robe':                      # the loose dress bends with her
            v=q[1];w=ss_(v[:,1],.0,.30)[:,None];j=np.array(J['waist']);u=v*(1-w)+((v*np.array([1.06,1,1.1])-j)@rot(*P['waist']).T+j)*w;q=(tri(P['sc']*(u@rot(*P['rroot']).T)+np.array(P['root']),q[0].faces),)+q[1:]
        o.append(q)
    b=cat(ball((0,.525,-.045),(.178,.125,.105)),ball((0,.30,-.02),(.165,.22,.10)));v=np.asarray(b.vertices);j=np.array(J['waist']);u=(v-j)@rot(*P['waist']).T+j;o.append((tri(P['sc']*(u@rot(*P['rroot']).T)+np.array(P['root']),b.faces),None,PL,'cloth','plug'));return o
def cotp(z0,z1,x0=.02,x1=1.2,top=.0):
    """cot: mattress, far rail, near rail kept low"""
    y=top;return [(cat(rbox(x0,x1,y-.16,y-.02,z0,z1,.04,3)),None,BL,'cloth','mat'),(cat(rbox(x0-.03,x1,y+.20,y+.24,z0-.05,z0-.02,.01,2),*[rbox(x,x+.022,y-.3,y+.21,z0-.045,z0-.025,.004,1) for x in np.arange(x0,x1,.085)],rbox(x0-.03,x1,y-.20,y-.15,z1+.01,z1+.05,.012,2),*[rbox(x,x+.022,y-.9,y-.18,z1+.02,z1+.04,.004,1) for x in np.arange(x0,x1,.085)],rbox(x0-.05,x0-.01,y-.9,y+.27,z0-.05,z0-.01,.01,2),rbox(x0-.05,x0-.01,y-.9,y-.14,z1+.01,z1+.05,.01,2)),None,PS,'x','cotr')]
LT=[((.62,1.12,1.25),1.75,.34),((-1.2,1.6,1.4),2.3,.22)]
def go(P,cam,f,aon=11,lampx=.95,pts=()):
    sk=moon(nsky(WP,HP),40,60,17);r=R0.comp(P,cam,LT,'nt',sk,aon,f);im=bpaint(r['im'],r['d']);return dict(im=im,pt=[pr(cam,*p) for p in pts])
Y0=F+.915*.95;T_=.02
def lift(k,cam,f,aon=11,mode='L'):
    """k 0 just over the mattress .. 1 at chest height"""
    b=base('M',root=(-.40,Y0-.02*(1-k),-.36),rroot=(0,76,0),waist=(lp(30,13,k),0,0),neck=(lp(12,17,k),-14,0))
    if mode=='L':
        U=nn((lp(.62,.36,k),lp(.80,.93,k),.03));Fr=nn((-.93,.36,.16));c=np.array([lp(.14,.10,k),lp(.17,.42,k),-.20]);B_,T=bub(c,U,Fr,'0',turn=62,nod=2)
        R=fr(U,Fr);xb,yb,zb=R.T;fw=nn(-zb+.10*yb);wR=T((1.28,4.42,1.95));wL=T((-1.10,5.35,.55));fL=nn(-zb+.34*yb+.12*xb)
        hR,pR=hand('L','R',wR,fw,nn(xb+.10*zb));hL,_=hand('head','L',wL,fL,-xb,tag='2');A=arm(b,'R',wR,fw)+arm(b,'L',wL,fL);J_=HS['L'][2];pts=[pR((2.6,1.6,.5)),pR(J_[1][3]),pR(J_[2][1]),T((0,7,0)),pR(J_[1][1])]
    else:
        U=nn((.955,lp(.24,.30,k),.0));Fr=nn((-.24,.86,.46));c=np.array([lp(.10,.04,k),lp(.13,.36,k),-.17]);B_,T=bub(c,U,Fr,'45',turn=34,nod=4)
        fw=nn((.985,.16,.03));dn=nn((.12,-.95,.22));wR=T((.55,5.35,-1.25))+np.array([0,-.012,.03]);wL=T((-.95,4.4,-1.25))+np.array([0,-.005,-.03]);hR,pR=hand('safe','R',wR,fw,dn);hL,_=hand('safe','L',wL,fw,nn((.12,-.95,-.2)),tag='2');A=arm(b,'R',wR,fw)+arm(b,'L',wL,fw);pts=[pR((2.6,1.6,.5)),pR((4,6,-1)),pR((1,8,1)),T((0,7,0)),pR((0,0,1))]
    return go(nursery(1.15)+cotp(-.62,.12,.02,1.3,T_)+her(b)+A+hR+hL+B_,cam,f,aon,pts=pts)
CW=camera(-4,8,372,(-.06,.40,0));CN_=camera(16,14,430,(-.07,.45,-.1));CC_=camera(-2,6,900,(.05,.40,-.1));CS=camera(6,10,372,(-.02,.34,-.1));CR=camera(-6,7,372,(-.03,.42,0));CR2=camera(-10,9,640,(.02,.29,.1))
CALM=dict(o=.62,brow=1.0,gaze=.003,gy=-.002,smile=.4) if False else dict(o=.45,brow=1.0,gaze=.002,gy=-.004)
def crad(cam,f,spl=True,aon=12):
    b=base('M',root=(-.02,Y0,-.35),rroot=(0,2,0),waist=(3,0,0),neck=(17,16,0));U=nn((.93,.33,-.06));Fr=nn((-.12,.50,.85));c=np.array([.055,.285,-.045]);B_,T=bub(c,U,Fr,'75',turn=-34,nod=-6)
    fR=nn((.95,.16,.22));wR=np.array([-.075,.225,.115]);hR,pR=hand('spl' if spl else 'hold','R',wR,fR,nn((-.12,-.10,1.)));fL=nn((-.93,-.22,.10));wL=np.array([.03,.165,.045]);hL,_=hand('hold','L',wL,fL,nn((0,-.85,.5)),tag='2')
    A=arm(b,'R',wR,fR,cut=.070 if spl else .026)+arm(b,'L',wL,fL);return go(nursery(.62)+her(b)+A+hR+hL+B_,cam,f,aon,pts=[pR((2.6,1.6,.5)),T((0,7,0))])
if __name__=='__main__':
    q=sys.argv[1];te=len(sys.argv)>2;a=4 if te else 12;BLN=dict(CALM,o=.05)
    if q=='lift':L=[lift(k,CW,CALM,a) for k in((0,1) if te else np.linspace(0,1,7))]
    if q=='near':L=[lift(k,CN_,CALM,a) for k in((.8,) if te else (.35,.52,.70,.85,1.))]
    if q=='close':L=[lift(1.,CC_,CALM,a)]
    if q=='safe':L=[lift(k,CS,CALM,a,'S') for k in((0,1) if te else np.linspace(0,1,6))]
    if q=='crad':L=[crad(CR,CALM,aon=a)]+([] if te else [crad(CR,BLN)])+[crad(CR2,CALM,aon=a)]
    if not te:pickle.dump(L,open(OUT+'a/s_%s.pkl'%q,'wb'))
    print([[tuple(round(v) for v in p) for p in o['pt']] for o in L][-1],round(time.time()-t0));cv2.imwrite(OUT+'w/%s.png'%q,cv2.resize(np.concatenate([o['im'] for o in L],1)[...,::-1],None,fx=2,fy=2,interpolation=0))
