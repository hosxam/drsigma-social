"""child head (MakeHuman, reshaped) set on the posable body, painted from its rest coordinates"""
import importlib.util,sys
from b_room import *
import kidm as K
S_=.138;KC=np.array([0,.690,-.012])      # units -> rest metres, place of pivot (0,6.6,.1)
K.WHO='girl'
SKC=hx('4a1c18 7a3426 a85440 cc7656 e4966e f2b48c fccfa8 ffe4c6 fff4e2');HRC=hx('100608 200c0c 361612 50241a 703626 965036 c07a56');TIE=hx('6a0c24 a01c3c d43c58 f06c7c fca4a8 ffdcd8')
LIPC=hx('5a1a20 8a3834 b85c50 d88070 eea490 fcc8b4');MOUC=hx('1a0208 34060e 560e18 7c1a24 a03038');TON=hx('6a1a28 9a3442 c45a62 e08084 f4aaa6');EYC=hx('5a2c34 946066 c8a09c ecd4cc faf0ea ffffff')
RAW['h_skinc0']=RAW['h_skinc'];RAW['h_skinc']=RAW['h_skinc'];_cut_=lambda m,sel:(lambda q:(q.remove_unreferenced_vertices(),q)[1])(trimesh.Trimesh(m.vertices,m.faces[sel(m.triangles_center)],process=False))
RAW['k_body']=_cut_(RAW['h_skinc'],lambda c:(c[:,1]<.660)|(np.abs(c[:,0])>.10))
def ks(P):P=dict(dict(sc=.54,sx=.84),**P);P.pop('hs',0);return P
def toworld(P,V):
    P=ks(P);v=(np.asarray(V)-np.array([0,6.6,.1]))*S_+KC;v=v/np.array([P['sx'],1,1]);return poser(P)(v,'g_hair')
_HC={}
def khead(P,cry=0.,lid=0.,jaw=0.,smile=0.,hair=HRC,tie=TIE,skin=SKC):
    K.JAW=jaw;K.SMILE=smile;K.WHO='girl';V=K.head(cry,lid,0,0,0);k=(K.V0[:,1]>5.45)&((np.abs(K.V0[:,0])<.55)|(K.V0[:,1]>6.15));f=K.FB[k[K.FB].all(1)];tg=K.TG[f].all(1);o=[]
    W_=toworld(P,V);o.append((trimesh.Trimesh(W_,f[~tg],process=False),K.V0,skin,'x','k_face'));o.append((trimesh.Trimesh(W_,f[tg],process=False),K.V0,TON,'x','k_tong'))
    for i,(v,ff,dr) in enumerate(K.eyes(0,0,0)):o.append((trimesh.Trimesh(toworld(P,v),ff,process=False),dr,EYC,'x','k_eye'))
    key=(round(cry,2),round(jaw,2),round(smile,2))
    if key not in _HC:_HC[key]=K.hairmesh(V)
    m=_HC[key];h=np.asarray(m.vertices);o.append((trimesh.Trimesh(toworld(P,h),m.faces,process=False),h,hair,'x','k_hair'))
    for s in(1,-1):
        for i,(c,r) in enumerate((((.70,8.36,-.10),(.17,.13,.17)),((.80,8.60,-.14),(.33,.31,.31)))):
            e=trimesh.creation.icosphere(3);v=e.vertices*np.array(r)+np.array(c)*[s,1,1];o.append((trimesh.Trimesh(toworld(P,v),e.faces,process=False),v,tie if i==0 else hair,'x','k_tie' if i==0 else 'k_hair'))
    return o
def kid4(P,shirt='teal',tr='navy',**f):
    P1=ks(P);return [pose('k_body',P1,SKC,'skin','skin'),pose('h_boot',P1,Q['white'],'x'),pose('h_shirt',P1,Q[shirt],'cloth'),pose('h_trou',P1,Q[tr],'cloth')]+khead(P,**f)
g_=lambda d,w:np.exp(-(d/w)**2)
def paintk(d,cry=0.,lid=0.,jaw=0.,gaze=(0,0),red=.5,wet=0.):
    nm=np.array(d['names']+['']);pn=nm[d['pid']];A=d['A'];x,y,z=A[...,0],A[...,1],A[...,2];ax=np.abs(x);ppm=d['ppm']*S_*.54;im=d['im'].astype(float);h=pn=='k_face';N=d['N']
    v=.07+.44*np.clip(N@LK,0,1)*(.3+.7*d['ac'])+.26*d['ac'];b=np.tile(B8,(im.shape[0]//8+1,im.shape[1]//8+1))[:im.shape[0],:im.shape[1]];q=lambda k,p,w:im.__setitem__(k,p[np.clip(np.floor(np.clip(w,0,.999)*len(p)+b*.75),0,len(p)-1).astype(int)][k]);px=1/ppm
    hk=pn=='k_hair';n=vn(np.stack([x*30,y*4,z*30],-1),1.,4);q(hk,HRC if 'hairp' not in d else d['hairp'],v+.12*n+.06*np.clip(N@HH,0,1)**20+.04)
    # blush
    bl=g_(ax-.45,.19)*g_(y-6.88,.17)*(z>.7)*h*red;c=bl[...,None]*.7;im=im*(1-c)+np.array([226,66,64])*c
    my=6.6075;u=np.clip(ax/.258,0,2);up=.125*np.clip(1-u**2.,0,1)**.8*(1-.20*g_(x,.035));lo=-.105*np.clip(1-u**2.2,0,1)**.7;thr=np.where(y<6.53,1.455,1.50)-1.6*x*x;ins=h&(z<thr)&(ax<.255)&(y>6.40)&(y<6.97)&(z>.0);lp=h&~ins&(z>1.3)&(u<1)&(y-my<up)&(y-my>lo)
    q(lp,LIPC,v+.06);k=lp&(np.clip(N@HH,0,1)**30>.5)&(ppm>40);im[k]=(255,226,214);q(ins,MOUC,v*.7)
    k=pn=='k_tong';q(k,TON,v+.05)
    if jaw<.02 and cry<.05:sm=h&(np.abs(y-my)<max(.011,px*.45))&(u<1.02)&(z>1.3);im[sm]=(40,8,16)
    if ppm<25:
        k=h&(z>1.1)&(np.hypot(x/.17,(y-6.60)/.085)<1);kk=(h&(z>1.1)&(np.hypot(x/.34,(y-6.62)/.24)<1))|(pn=='k_tong')|ins;q(kk,SKC,v);im[k]=(96,22,34)
    w_=max(.030,px*.7);by=(7.535+.10*(ax-.10)-1.1*np.clip(ax-.30,0,1)**1.6)*(1-cry)+cry*(7.60-.34*(ax-.10)-.5*np.clip(ax-.36,0,1)**1.5);br=h&(z>.9)&(np.abs(y-by)<w_)&(ax>.12)&(ax<.50);im[br]=im[br]*.45+np.array([60,26,20])*.55
    if cry>.05:fw=h&(z>1.1)&(np.abs(ax-.045-.03*np.sin((y-7.4)*9))<max(.013,px*.4))&(np.abs(y-7.47)<.10);im[fw]*=1-.5*min(1,cry*3)
    if ppm>60:ns=h&(z>1.2)&(((ax-.075)/.035)**2+((y-6.865)/.020)**2<1);im[ns]*=.45
    k=pn=='k_eye'
    if lid<.8:
        gx,gy=gaze;r=np.hypot(x-gx,y-gy);q(k,EYC,.62+.30*d['ac']);ir=k&(r<.60)&(z>0);q(ir,HRC,.22+.42*np.clip(-(y-gy)*1.6,-.4,1)+.1);im[k&(r<.30)&(z>0)]=(10,4,8);hi=k&(np.hypot(x-gx+.20,y-gy-.22)<max(.14,px/.205*.5))&(z>0);im[hi]=(255,255,255)
        up_=k&(y>.42);im[up_]*=.72;lash=h&(z>1.)&(np.abs(ax-.308)<.215)&(y>7.24)&(y<7.45);e=lash&(cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0);im[e]=(36,12,14)
    else:
        q(k,SKC,v-.02);ln=(h|k)&(cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0)&(np.abs(np.where(k,y+.12,9))<max(.09,px/.205*.4));im[ln]=(44,14,16);cl=h&(np.abs(ax-.308)<.185)&(z>1.)&(np.abs(y-(7.275+.55*(ax-.308)**2))<max(.011,px*.4));im[cl]=(44,14,16)
    ee=d['e'].copy()
    if ppm<25:ee&=~(h&(z>1.1)&(np.hypot(x/.40,(y-6.62)/.28)<1))
    ck=ee&(h|(pn=='k_body'))&(cv2.dilate(h.astype(np.uint8),np.ones((3,3)))>0) if ppm<25 else ee&False;im[ee]=np.array([26,6,14]);im[ck]=(178,92,66)
    if ppm<25:k=(h|(pn=='k_tong'))&(z>1.0)&(np.hypot(x/.40,(y-6.62)/.28)<1);q(k,SKC,np.full_like(v,.55)+.25*(v-.4));k&=(np.hypot(x/.13,(y-6.60)/.10)<1) if jaw>.12 else (ax<.25)&(np.abs(y-6.6075-(.9*x*x if K.SMILE>0 else -.6*x*x))<px*.55);im[k]=(104,24,36) if jaw>.12 else (120,44,44)
    d['im']=im.clip(0,255).astype(np.uint8);d['ins']=ins|(pn=='k_tong');return d
sys.path.insert(0,'/home/claude/px/vid/anaphylaxis');import facep
def mface(d,o=.9,worry=.8,gaze=(.1,-.12)):
    if d['ppm']<200:
        nm=np.array(d['names']+['']);A=d['A'];sk=nm[d['pid']]=='fskin';x=A[...,0]+.006;y=A[...,1];im=d['im'];fr=sk&(A[...,2]>.0)
        for s in(-1,1):e=np.abs(x-s*.0365);im[fr&(e<.0085)&(np.abs(y-.764)<.0060)]=(44,20,20);im[fr&(e<.0170)&(np.abs(y-.782-.10*(.0365-np.abs(x)))<.0036)]=(92,48,40)
        im[fr&(np.abs(x)<.016)&(np.abs(y-.699)<.0036)]=(140,56,56);return d
    nm=np.array(d['names']+['']);sk=nm[d['pid']]=='fskin';im=facep.paint(d['im'],d['A'],sk,o,worry,gaze);im[d['e']]=(26,6,14);d['im']=im;return d

def mouthin(d,jaw):
    """tongue, milk teeth, dark throat in the open mouth (screen space)"""
    nm=np.array(d['names']+['']);I=d['ins'].copy()
    if I.sum()<60:return d
    q=dict(ins=I,blk=np.zeros_like(I),im=d['im']);K.mouth(q,jaw);d['im']=q['im'];return d
