"""the smokers of the square: he holds a cup in one hand and a cigarette, low, in the other. everybody dressed for a cool morning"""
from room import *
import room as _rm
_rm.P2['hair']=hx('0a0608 100a0c 181014 20161a 2a1e22 36282c 443438 544246 665458 7c6a6c 948284')
AX=np.array([-.11,-.24,0]);AX/=np.linalg.norm(AX);EJ=np.array([-.295,.31,-.03]);PN=np.array([0,0,1.])
armu=lambda c:(np.stack([-np.abs(c[:,0]),c[:,1],c[:,2]],1)-EJ)@AX
RAW['j_top']=shell(lambda c:(isarm(c)&(armu(c)<.212)&(c[:,1]>.02))|(tors(c)&(c[:,1]>-.05)&(c[:,1]<.640)),lambda v:.0165+.024*np.clip((.36-v[:,1])/.3,0,1)*(np.abs(v[:,0])<.2),7)
_t=RAW['h_trou'];_v=_t.vertices.copy();_k=ss_(_v[:,1],-.03,.05);_v[:,0]*=1-.14*_k;_v[:,2]=(_v[:,2]+.02)*(1-.25*_k)-.02;_t.vertices=_v
RAW['j_cuf']=shell(lambda c:isarm(c)&(armu(c)<.216)&(armu(c)>.17),.0125,2);RAW['j_hem']=shell(lambda c:tors(c)&(c[:,1]>-.052)&(c[:,1]<-.02),lambda v:.043+0*v[:,1],7)
C_=dict(
 pet=hx('04161a 08262c 0c3a40 125056 1a686c 2a8482 48a09a 74bcb2 a4d6cc d0ece4 f4fcfa'),ber=hx('200614 380a20 561230 761c40 962c50 b24464 ca6480 de8a9e eeb2be f8d6da fff2f2'),
 vio=hx('10142e 1a2248 283468 384a8a 4e64a8 6880c0 86a0d2 a6bce2 c6d6ee e2ecf8 fafcff'),
 ind=hx('0c0c2c 161844 24285e 363c7a 4c5496 6670b0 848ec6 a6aeda c6ccea e2e6f6 fafaff'),slate=hx('0e121e 1a2030 283044 38425a 4a5670 5e6a86 74829c 90a0b4 b0bccc d0d8e0 f0f4f8'),
 char=hx('08080e 101018 1a1a26 262636 343448 44445a 58586e 707086 8c8ca0 b0b0c0 dcdce4'),
 cream=hx('4a4252 6c6472 8e8690 aea6ac c8c2c4 dcd8d6 ece8e4 f6f4f0 ffffff ffffff ffffff'),saf=hx('4a1c04 743004 a24c06 cc7008 e8940e f8b424 ffcc48 ffde78 ffeca8 fff8da ffffff'),cof=hx('160606 220a08 2e100a 3c180e 4c2212 603018 7a4424 9c6238 c89058 f0c894 ffffff'))
SK0=(P_['skin']*.70+P_['skindark']*.30).astype(np.uint8);SK1=(P_['skin']*.45+P_['skindark']*.55).astype(np.uint8)
def him(P,w):
    top,sk=(C_['pet'],SK0) if w==0 else (C_['vio'],SK1)
    return [pose('h_skinc',P,sk,'skin','skin'),pose('h_hair',P,_rm.P2['hair'],'hair','hair'),pose('h_brow',P,_rm.P2['hair'],'x','brow'),pose('j_top',P,top,'cloth','tee'),pose('j_cuf',P,top[1:],'x','cuf'),pose('h_trou',P,C_['ind' if w==0 else 'char'],'cloth','trou'),pose('h_boot',P,_rm.P2['dark'],'gloss','boot')]
def cupat(c):
    th=np.linspace(0,2*np.pi,40,endpoint=False);L=lambda pr:loft([np.stack([r*np.cos(th),np.full(40,y-.05),r*np.sin(th)],1)+c for r,y in pr])
    return [(L([(.0,0),(.026,0),(.028,.004),(.036,.03),(.0415,.06),(.043,.098),(.041,.101),(.038,.098),(.037,.090),(.0,.090)]),None,C_['saf'],'gloss','cup'),(L([(.0425,.056),(.0436,.057),(.0440,.074),(.0432,.075)]),None,C_['cream'],'x','band'),(L([(.0,.0905),(.0372,.0905)]),None,C_['cof'],'x','cof'),(L([(.0385,.099),(.0412,.1025),(.0436,.099)]),None,C_['cream'],'x','band')]
def grip(P):
    f=poser(P);q=f(np.stack([EJ+AX*.318,EJ+AX*.318+PN*.05]),'h_skinc');n=q[1]-q[0];n/=np.linalg.norm(n);return q[0]+n*.080
def lhand(P,u=.335):f=poser(P);m=np.array([-1,1,1]);return f(((EJ+AX*u)*m)[None],'h_skinc')[0]
CAM=camera(0,6,300,(0,.08,0));PLS=[((-1.3,1.6,1.4),1.9,.25),((1.5,.8,-.9),1.6,.2)]
def fin(d):
    e=d['e'];M=[np.minimum(a*g,1.3) for a,g in zip(d['PL'],(1.75,1.5))];b=pal_(d,.06+d['v'])*np.array([.62,.58,.80])+pal_(d,.22+.65*d['v'])*q8(M[0])*np.array([.58,.46,.36])+pal_(d,d['v'])*q8(M[1])*np.array([.42,.22,.30]);im=np.clip(b,0,255);im[e]=(24,8,26);return im.astype(np.uint8)
def shot(P,w=0,cam=CAM,cup=True,aon=10,wd=300,h=620,**f):
    d=render(him(P,w)+(cupat(grip(P)) if cup else []),cam,w=wd,h=h,aon=aon,aol=.35,edge=.018,pls=PLS);paint(d,**dict(dict(bd=False),**f));im=fin(d);pj_=lambda q:tuple(float(a) for a in proj(cam,np.array([q],float),wd,h)[0,:2]);g=poser(P)
    return dict(im=im,m=d['m'],cup=pj_(grip(P)+[0,.05,0]),lh=pj_(lhand(P)),lf=pj_(lhand(P,.375)),mouth=pj_(g(np.array([[0,.735,.10]]),'h_skinc')[0]))
BASE=dict(hipL=(1,0,-4),hipR=(-2,0,4),knL=(3,0,0),knR=(4,0,0),anL=(-3,0,0),anR=(-3,0,0),root=(0,0,0),rroot=(0,-14,0),neck=(4,8,0),
 shR=(-16,0,12),elR=(-84,10,0),twR=-85.,fiR=22.,f2R=40.,shL=(4,0,-20),elL=(-22,0,0),twL=60.,fiL=20.,f2L=16.)
PA=lambda q:dict(BASE,elR=(-84-22*q,10,0),neck=(4+5*q,8,0),shL=(4,0,-20-2*q))
PB=lambda q:dict(BASE,rroot=(0,24,0),neck=(2+3*q,-20,0),shR=(-10,0,16),elR=(-78-10*q,14,0),shL=(-6,0,-24),elL=(-34-6*q,0,0))
def show_(o,n):
    I=[]
    for d in o:
        i=np.full(d['im'].shape,(206,170,180),np.uint8);i[d['m']]=d['im'][d['m']];cv2.circle(i,tuple(int(v) for v in d['lf']),2,(255,0,0),-1);cv2.circle(i,tuple(int(v) for v in d['cup']),2,(0,0,255),-1);I.append(i)
    cv2.imwrite(HERE_+'t/'+n,np.concatenate(I,1)[...,::-1])
HERE_='/home/claude/px/vid/behindthecup/'
if __name__=='__main__':
    if 't' in sys.argv:show_([shot(PA(0),0,aon=4),shot(PA(1),0,aon=4),shot(PB(0),1,aon=4)],'man.png')
    if 'go' in sys.argv:
        o=dict(A=[shot(PA(k),0,aon=14) for k in np.linspace(0,1,6)],B=[shot(PB(k),1,aon=14) for k in np.linspace(0,1,4)]);pickle.dump(o,open(HERE_+'a/man.pkl','wb'),4);show_(o['A'][::5]+o['B'][::3],'man.png')
