"""her: emerald scarf, white-blue gown. Head nods on a neck joint; clear oxygen mask, tight mask, thin prongs are real meshes that follow the head."""
import sys;ME='/home/claude/px/vid/fullmask/';sys.path.insert(0,ME)
import geope
from geope import *
from facepe import paint
from oldage import age
import time,trimesh;t0=time.time();A_=ME+'a/';T_=ME+'t/'
EM=hx('03140e 08281c 0f402e 185a42 247658 389470 58b08c 84caaa b2e2ca dcf4e8 ffffff');UN=hx('1c0a26 32163e 4c2658 683a74 845290 a06eaa ba90c2 d2b2d6 e6d0e8 f4e8f4 ffffff')
GW=hx('38446a 526088 6e7ea6 8c9cc0 a8b6d4 c2cde4 d6def0 e6ecf6 f4f7fc ffffff ffffff');S1=hx('341a14 5a3024 82483a a66650 c28268 d69e82 e6b89c f2d0b8 fae4d2 fff4e8 ffffff')
CLR=hx('0a3a4a 1a6478 3490a4 66b8c6 a0dce4 d6f6f8 ffffff');GRN_=hx('0a4a3a 148060 30b088 78dcb8 c0f8e0 f0fffa');BLU_=hx('0a1240 182668 2a4298 4264c4 6a8ee0 a0baf2 d8e4fc ffffff');WHT=hx('2a3240 4a5668 6c7c90 90a2b4 b2c2d0 ccd8e2 e0e8ee eef3f6 f8fafb ffffff')
IVD=hx('6a5210 9a7a1c c8a234 e8c45c f8e092 fff4c8')
PV=np.array([0,.655,-.055])
def nodR(a,rl=0.):return nview(0,a,0)@nview(0,0,rl)
def nodf(a,rl=0.):
    R=nodR(a,rl)
    def f(v,w=None):
        v=np.asarray(v,float);w=np.clip((v[:,1]-.600)/.065,0,1)[:,None] if w is None else w;w=w*w*(3-2*w);q=(v-PV)@R.T+PV;q=q+np.array([0,-.0008*a,.0004*a]);return v*(1-w)+q*w
    return f
def unnod(P,a,rl=0.):
    R=nodR(a,rl);P=P.astype(float);Q=(P-np.array([0,-.0008*a,.0004*a])-PV)@R+PV;w=np.clip((Q[...,1]-.655)/.012,0,1)[...,None];return Q*w+P*(1-w)
def old(v,n):
    if n=='tunic':return v
    y=v[:,1];X0=np.abs(v[:,0]+.006);fr=v[:,2]>-.05
    q=np.exp(-((y-.690)/.018)**2)*np.exp(-((X0-.044)/.016)**2)*fr;v[:,1]-=.004*q;v[:,2]+=.003*q;ck=np.exp(-((y-.722)/.016)**2)*np.exp(-((X0-.040)/.014)**2)*fr;v[:,2]-=.005*ck;return v
def loft(L):
    n=len(L[0]);V=np.concatenate(L);F=[]
    for j in range(len(L)-1):
        for i in range(n):a,b=j*n+i,j*n+(i+1)%n;F+=[[a,a+n,b],[b,a+n,b+n]]
    return trimesh.Trimesh(V,np.array(F),process=False)
def tube(P,r,n=36,k=12):
    P=np.array(P,float);from scipy.interpolate import CubicSpline as CS;s=np.linspace(0,1,len(P));C=CS(s,P)(np.linspace(0,1,n));T=np.gradient(C,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);u=np.array([.13,.21,1.]);A=np.cross(T,u);A/=np.linalg.norm(A,axis=1,keepdims=True);B=np.cross(T,A);th=np.linspace(0,2*np.pi,k,endpoint=False);rr=np.broadcast_to(r,(n,));return loft([C[i]+rr[i]*(np.cos(th)[:,None]*A[i]+np.sin(th)[:,None]*B[i]) for i in range(n)])
def face_z():
    """front surface of her face, so cushions sit on skin"""
    m=load('hra/skinf.glb')[0][1];v=old(np.array(m.vertices,float).copy(),'VH_F_skin');m=trimesh.Trimesh(v,m.faces,process=False)
    def f(x,y):o=np.stack([x,y,np.full(len(x),.4)],1);l,i,_=m.ray.intersects_location(o,np.tile([0,0,-1.],(len(o),1)),multiple_hits=False);z=np.full(len(x),-.02);z[i]=l[:,2];return z
    return f
FZ=face_z();CX=-.0065
def shell(rx,ryu,ryd,cy,prof,n=64,lift=.0015):
    """rings: first follows the skin, the rest rise to the front"""
    th=np.linspace(0,2*np.pi,n,endpoint=False);s,c=np.sin(th),np.cos(th);L=[];wd=rx*s*(1-.34*np.clip(c,0,1)**1.5);hy=np.where(c>0,ryu*c,ryd*c);z0=FZ(CX+wd,cy+hy)+lift
    from scipy.ndimage import gaussian_filter1d as g1;z0=np.maximum(g1(z0,1.5,mode='wrap'),z0-.002)
    for k,dz in prof:L.append(np.stack([CX+wd*k,cy+hy*k,np.where(True,z0*max(0,1-dz[0])+dz[0]*dz[1],0)],1))
    return loft(L)
def SK_(s,Q,up):x=np.array([CX+s*a for a,_ in Q]);y=np.array([b for _,b in Q]);return [(a,b,c+up) for a,b,c in zip(x,y,FZ(x,y))]
def simple():
    m=shell(.0385,.046,.039,.707,[(1.05,(0,0)),(1.0,(0,0)),(.97,(.35,.072)),(.88,(.72,.078)),(.72,(1,.083)),(.45,(1,.092)),(.2,(1,.0955)),(.02,(1,.096))])
    port=trimesh.creation.cylinder(.0085,segment=[(CX,.700,.090),(CX,.676,.098)],sections=24);v=trimesh.util.concatenate([trimesh.creation.cylinder(.0062,segment=[(CX+s*.0165,.712,.078),(CX+s*.0195,.712,.0855)],sections=20) for s in(1,-1)])
    st=trimesh.util.concatenate([tube(SK_(s,[(.036,.708),(.045,.714),(.054,.722),(.062,.732)],.0016)+[(CX+s*.078,.742,-.04)],.0014) for s in(1,-1)]);return [('mask',m,CLR),('port',port,WHT),('valve',v,WHT),('strap',st,GRN_)]
def tight():
    cu=shell(.039,.043,.038,.708,[(1.07,(0,0)),(1.08,(.12,.075)),(1.02,(.25,.075)),(.95,(.28,.075))],lift=.002);sh=shell(.036,.040,.035,.708,[(1.02,(.22,.075)),(.98,(.6,.078)),(.82,(1,.086)),(.55,(1,.094)),(.25,(1,.098)),(.02,(1,.099))])
    el=trimesh.util.concatenate([trimesh.creation.cylinder(.0125,segment=[(CX,.704,.092),(CX,.700,.112)],sections=28),tube([(CX,.700,.110),(CX,.690,.118),(CX,.672,.116)],.0115,14,20)])
    fr=trimesh.util.concatenate([tube([(CX,.752,.071),(CX,.775,.062),(CX,.795,.052),(CX,.808,.044)],.0042),tube([(CX-.017,.809,.041),(CX,.811,.045),(CX+.017,.809,.041)],.0056)])
    st=[]
    for s in(1,-1):
        for y0,y1 in((.722,.745),(.692,.700)):st.append(tube(SK_(s,[(.037,y0),(.046,y0*.7+y1*.3),(.055,y0*.3+y1*.7),(.062,y1)],.003)+[(CX+s*.082,y1+.004,-.045)],.0034))
        st.append(tube([(CX+s*.018,.810,.041),(CX+s*.045,.815,.025),(CX+s*.066,.818,-.010),(CX+s*.078,.820,-.055)],.0034))
    return [('cush',cu,BLU_),('mask',sh,CLR),('elb',el,BLU_),('frame',fr,WHT),('strap',trimesh.util.concatenate(st),BLU_)]
def prongs():
    q=[tube(SK_(s,[(.0065,.7165),(.016,.715),(.028,.718),(.040,.725),(.052,.735),(.060,.743)],.0014)+[(CX+s*.076,.752,-.03)],.0015) for s in(1,-1)]+[tube([(CX-.0085,.7172,.0660),(CX,.7168,.0685),(CX+.0085,.7172,.0660)],.0021)]
    return [('strap',trimesh.util.concatenate(q),GRN_)]
def bust(a,gear=None,yaw=10,pitch=3,ext=.545,cen=(-.004,.640,0),rl=0.,aon=14,w=300,h=520):
    geope.TUc=UN;N_=nodf(a,rl);dfm=lambda v,n:N_(old(hijab(v,n),n)) if n!='tunic' else v
    base=[('skinf','.',S1,'skin'),('hijab','.',EM,'x'),(D+'tunic.glb','.',GW,'skin',drape)];kw=dict(ext=ext,cen=cen,yaw=yaw,pitch=pitch,aon=aon)
    def fx(d):
        Pr=unnod(d['P'],a,rl);k=d['pid']==0;hd=k|(d['pid']==1);P0=d['P'];d['P']=np.where(hd[...,None],Pr,P0);fix(d);P=d['P'];g=(d['im']@np.array([.3,.59,.11]))/255.;hh,ww=g.shape;b=np.tile(B8,(hh//8+1,ww//8+1))[:hh,:ww]
        # gold thread along the scarf edge folds, blue sprigs on the gown
        k=d['pid']==1;f=np.sqrt(((P[...,0]+.004)/.064)**2+((P[...,1]-.752)/.088)**2);q=k&(P[...,2]>-.04)&(((np.abs(f-1.42)<.022)|(np.abs(f-1.52)<.010))&(P[...,1]>.66)|(np.abs(P[...,1]-.575+.02*np.sin(P[...,0]*30))<.0016));d['im'][q]=IVD[np.clip(np.floor((g*1.3+.25+.5*b/8).clip(0,.99)*6),0,5).astype(int)][q]
        k=(d['pid']==2)&(P[...,1]>.603);d['im'][k]=UN[np.clip(np.floor((g*.45+.5*b/8).clip(0,.99)*11),0,10).astype(int)][k];k=(d['pid']==2)&(P[...,1]<.603);u,v=P[...,0]*34,P[...,1]*34;i,j=np.round(u),np.round(v);r=np.hypot(u-i-.2*np.sin(i*7+j*3),v-j-.2*np.cos(i*5+j*9));q=k&(r<.17);d['im'][q]=(d['im'][q]*np.array([.42,.52,.86])).astype(np.uint8);return d
    d=fx(O.sprite(base,w,h,deform=dfm,**kw));o=dict(im=d['im'],m=d['m'],face=d['face'],P=d['P'].astype(np.float32),view=d['view'],pid=d['pid'].astype(np.int8),a=a)
    if gear:
        G=gear();L=[]
        for i,(n,m,p) in enumerate(G):q=trimesh.Trimesh(N_(m.vertices,np.ones((len(m.vertices),1))),m.faces,process=False);O._C['g%d'%i]=[('g%d'%i,q)];L.append(('g%d'%i,'.',p,'cartilage'))
        e=O.sprite(base+L,w,h,deform=lambda v,n:v if n[0]=='g' and n[1:].isdigit() else dfm(v,n),**kw);p=e['pid']-3;nm=[g[0] for g in G];o['g']=e['im'];o['gp']=p.astype(np.int8);o['gn']=nm;o['m']=o['m']|e['m']
    pt=lambda q:tuple(float(x[0]) for x in d['pix'](N_(np.array([q]),np.ones((1,1)))));o['port']=pt((CX,.674,.099));o['elb']=pt((CX,.668,.116));o['mouth']=pt((CX,.70,.09));o['sideL']=pt((.06,.74,-.02));print(a,gear and gear.__name__,round(time.time()-t0,1),flush=True);return o
def dress(d,o=1.,worry=0.,gaze=(0,0),smile=0.,fog=0.,**k):
    """paint the face, then the gear over it. fog 0..1 clouds the clear shell"""
    a=age(paint(d['im'],d['P'],d['face'],o,worry,gaze,1.,0.,smile,**k),d['P'],d['face'])
    if 'g' in d:
        p=d['gp'];nm=d['gn'];h,w=p.shape;b=np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]
        for i,n in enumerate(nm):
            q=p==i
            if n=='mask':
                e=q&(cv2.erode(q.astype(np.uint8),np.ones((3,3)))==0);z=(a*.66+d['g']*.36);yy,xx=np.nonzero(q);cy=yy.mean()+4;cx=xx.mean();sy=max(8,(yy.max()-yy.min())*.5);Y,X=np.mgrid[0:h,0:w];ff=fog*np.clip(1.25-np.hypot((X-cx)/sy,(Y-cy)/sy),0,1);z=np.where((b<ff*1.15)[...,None],z*.35+np.array([232,246,250])*.65,z);a[q]=np.clip(z,0,255).astype(np.uint8)[q];a[q&(d['g'].min(-1)>214)]=(255,255,255);a[e]=(196,240,246)
            else:a[q]=d['g'][q]
    return a
if __name__=='__main__':
    w=sys.argv[1:];sv=lambda n,o:pickle.dump(o,open(A_+n+'.pkl','wb'));BG=(176,160,214)
    def pic(n,L):
        r=[]
        for d,k in L:x=dress(d,**k);x[~d['m']]=BG;r.append(x)
        cv2.imwrite(T_+n+'.png',np.concatenate(r,1)[...,::-1])
    if 'test' in w:
        L=[bust(0,simple,aon=6),bust(20,simple,aon=6),bust(0,tight,yaw=-32,ext=.42,cen=(-.004,.69,0),aon=6),bust(0,prongs,aon=6)];pic('test',[(L[0],dict(o=.6,fog=.5)),(L[1],dict(o=.05)),(L[2],dict(o=.4)),(L[3],dict(o=.9,smile=.5))])
    if 'mid' in w:sv('mid',[bust(a,simple,rl=r) for a,r in((0,0),(5,1),(10,2),(15,3),(20,4),(25,5))])
    if 'near' in w:sv('near',[bust(a,simple,yaw=-14,pitch=2,ext=.33,cen=(-.004,.712,0),rl=r) for a,r in((0,0),(5,-1),(10,-2),(15,-3),(20,-4))])
    if 'tight' in w:sv('tight',bust(3,tight,yaw=-34,pitch=3,ext=.40,cen=(.012,.690,0)))
    if 'end' in w:sv('end',[bust(a,prongs,yaw=6,pitch=3,ext=.46,cen=(-.004,.655,0)) for a in(0,3)])
