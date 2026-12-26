"""the drawer from above, close: the antibiotic inside, the doctor's hand pushes it shut; the doctor beside the bed"""
from bed import *
import bk1
DCAM=camera(-9,40,640,(NX,NY-.02,.10));DW,DH=340,560
ZF=-.04
def bottle(op,lift=0.,yaw=0):
    """medicine bottle lying on its back in the drawer, neck to the left"""
    th=np.linspace(0,2*np.pi,48,endpoint=False);R=.037;prof=[(.001,-.085),(.034,-.085),(R,-.079),(R,.045),(.034,.056),(.018,.066),(.016,.074)];cap_=[(.021,.070),(.022,.072),(.022,.098),(.019,.101),(.001,.101)]
    f=lambda pr:loft([np.stack([np.full(48,-y),r*np.cos(th),r*np.sin(th)],1) for r,y in pr]);c=np.array([NX+.008,NY-.185+R+.050+lift,ZF-.158+op]);mv=lambda m:trimesh.Trimesh(np.asarray(m.vertices)+c,m.faces,process=False)
    lb=loft([np.stack([np.full(48,-y),(R+.0012)*np.cos(th),(R+.0012)*np.sin(th)],1) for y in np.linspace(-.066,.034,12)]);return [(mv(f(prof)),None,Q['pinkb'],'gloss','bott'),(mv(f(cap_)),None,Q['white'],'gloss','bcap'),(mv(lb),np.asarray(lb.vertices),Q['cream'],'x','blab')]
def cloth(op):return [(rbox(NX-.115,NX+.115,NY-.186,NY-.136,ZF-.27+op,ZF-.04+op,.012,5),None,Q['pj'],'cloth','towel')]
def lab(d,a='ANTI-',b='BIOTIC',col=(150,20,60)):
    """print the label: rest coords x along the bottle, angle round it"""
    nm=np.array(d['names']+[''])[d['pid']];k=nm=='blab';A=d['A'];u=(A[...,0]+.034)/.100;an=np.degrees(np.arctan2(A[...,2],A[...,1]));v=(an+4)/104        # 0 top edge .. 1 bottom
    art=np.zeros((64,96,3),np.uint8);art[:]=(1,1,1);kit_txt(art,(48,17),a,(255,255,255));kit_txt(art,(48,45),b,(255,255,255));art[:4]=art[-4:]=(2,2,2);ok=k&(u>=0)&(u<1)&(v>=0)&(v<1);i=np.clip((v*64).astype(int),0,63);j=np.clip((u*96).astype(int),0,95);t=ok&(art[i,j,0]>127);im=d['im'];im[t]=(np.array(col)*.9).astype(np.uint8);z=ok&(art[i,j,0]==2);im[z]=(206,60,110);return d
os.chdir('/home/claude/px');import film3 as F3;os.chdir('/home/claude/px/mesh')
os.chdir('/home/claude/px');F32=F3.VT(32);os.chdir('/home/claude/px/mesh')
def kit_txt(a,xy,s,c):F3.txt(a,xy,s,F32,c,'mm')
DOC=dict(sc=.95,sx=.86,rroot=(0,-52,0),root=(NX+.42,-.17,.22),waist=(10,0,0),neck=(16,0,0),shL=(-16,0,-10),shR=(-16,0,10),elL=(-30,-24,0),elR=(-30,24,0))
def armto(P,s,target,x0,face_,up,wo=.02):
    sd='L' if s>0 else 'R';mr=np.array([s,1,1]);nn=lambda v:np.array(v,float)/np.linalg.norm(v);rest=np.array([PC,PC+PN*.05,FT])*mr
    def mk(a):A=dict(P);A['sh'+sd]=(a[0],0,s*a[1]);A['el'+sd]=(a[2],s*a[3],s*a[4]);A['tw'+sd]=s*a[5];return A
    def f(a):q=poser(mk(a))(rest,'h_skinc');return 900*((q[0]-target)**2).sum()+wo*(1-nn(q[1]-q[0])@nn(face_))+wo*(1-nn(q[2]-q[0])@nn(up))+.00001*((a-np.array(x0))**2).sum()
    B=None
    for tw in(0,60,-60):
        x=np.array(x0,float);x[5]=tw;r=minimize(f,x,method='Nelder-Mead',options=dict(maxiter=1400,maxfev=1400));B=r if B is None or r.fun<B.fun else B
    print(sd,B.x.round(1),round(float(B.fun),4),flush=True);return mk(B.x)
def doctor(P):
    q=poser(dict(dict(sc=.95,sx=.86),**P));o=woman(P,'aqua','coat')
    for s in(1,-1):
        p=q(np.array([[s*.175,.53,-.03],[s*.24,.42,-.03],[s*.292,.31,-.03],[s*.33,.23,-.02],[s*.362,.16,-.01]]),'h_skinc');o.append((cat(*[cyl(a,b,.043) for a,b in zip(p,p[1:])],*[ball(a,(.043+.013*(i==2)+.006*(i in(1,3)),)*3) for i,a in enumerate(p)]),None,Q['coat'],'cloth','m_slv'))
    return o
def front(op):return np.array([NX+.075,NY-.105,ZF+.030+op])
OPS=[0.,.06,.12,.18,.24]
def reach(op):
    P=dict(DOC,root=(NX+.44,-.24,.16+op*.7),rroot=(0,-95,0),waist=(14,0,0));return armto(P,1,front(op)+np.array([.01,.02,.022]),(-50,10,-30,0,0,0),(0,-.25,-1),(-1,.15,-.1))
DWC=camera(-9,20,262,(.36,.26,0))
if __name__=='__main__':
    import geo;o={}
    if 'cl' in sys.argv or (not T_ and 'doc' not in sys.argv):
        for i,op in enumerate(OPS):
            if T_ and i not in(0,4):continue
            for hnd in(0,1):
                if T_ and i==0 and hnd==0:continue
                p=bwalls()+table(op)+[quilt()]+bottle(op)+cloth(op)+(doctor(reach(op)) if hnd else []);d=go(p,DCAM,DW,DH,aol=.16);d=lab(d);o[('H' if hnd else 'N')+str(i)]=d['im'];print(i,hnd,round(time.time()-t0),flush=True)
        for i,l in enumerate((.10,.22,.36)):
            if T_:break
            d=lab(go(bwalls()+table(.24)+[quilt()]+bottle(.24,l)+cloth(.24),DCAM,DW,DH,aol=.16));o['U'+str(i)]=d['im']
        o['q']=proj(DCAM,np.array([[NX,NY-.115,ZF]]),DW,DH)
        if T_:geo.show([(o[k],None) for k in o if k!='q'],HERE+'t/dw.png',2)
        else:W1('draw',o)
    if 'doc' in sys.argv or (not T_ and 'cl' not in sys.argv):
        H,_=bk1.poses();o={};H=dict(H,neck=(0,24,-8));DP=armto(dict(DOC),1,np.array([NX+.02,NY-.02,ZF+.24]),(-50,10,-30,0,0,0),(0,-1,0),(-1,0,.1))
        for i,(lid,dn) in enumerate(((.05,0),(1.,0),(.05,4))):
            if T_ and i:break
            f=dict(cry=.40,jaw=.18,lid=lid);d=render(bk1.base(.16)+bottle(.16)+cloth(.16)+kid5(H,**f)+doctor(dict(DP,neck=(16+dn,0,0))),DWC,300,520,aon=AO,aol=.22,edge=.016,line=(16,8,30));import cls,khead;d['names']=list(d['names']);khead.SKC=SKS[0];khead.HRC=HRS[1];khead.S_=S2*.60/.54;d=paintk(d,red=.55,gaze=(.25,.05),**f);d=mouthsafe(d,.2);d=pjpaint(d);d=coat(d);d=mface(d,o=.8,worry=.25,gaze=(.2,-.15));o[i]=night(quiltpaint(d))['im']
        if T_:geo.show([(o[0],None)],HERE+'t/doc.png',2)
        else:W1('doc',o)
    print(time.time()-t0)
