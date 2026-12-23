"""gallbladder cut open: folded lining, muscle coat, outer skin; neck, twisting exit pipe, main bile pipe; painted on the ray-traced liver"""
import sys;sys.path.insert(0,'/home/claude/px');sys.path.insert(0,'/home/claude/px/vid/quietstones')
from kit import *
from field import *
from scipy.ndimage import gaussian_filter
n1,n2,n4,n12=[noise(H,W,s,i+3) for i,s in enumerate((1,2,4,12))];X,Y=X_,Y_
MUC=hx('1c2004 38400a 5a6414 7e8a20 a4ae30 c4c848 dede74 f0eea8 fcfad8');MUS=hx('3c0a1a 681a2a 96303a be4c4c dc7462 f2a284 fdd0b0');SER=hx('5a3c2a a88058 dcbc88 f8e6bc fffbe6');BIL=hx('141a04 2c3808 4a5c0e 6c8216 90a622 b4c63c d6de6c f2f2ac')
hc,hi,hg=cells(H,W,15,12,hx('2a300a 46500e 687618 8c9a26 b0b83c d0d060 ecea98'),(34,40,8),5,warp=n12*4,jit=.45,lw=1.2)
INK=(20,5,12);MUR=hx('4a0410 7a0c1c ae1a24 dc3230 f45a44 ff8c68 ffc4a0')
def render(sq,bk,base):
    im=base.copy();P,R=bag(sq,bk);A,ia=dist(X,Y,P,R);B,ib=dist(X,Y,CB0,RB);B=np.where(Y<CB0[0][1]-6,99,B)
    body=ia<NB;wt=np.where(body,8.+3.5*sq,5.);wt=gaussian_filter(wt,3);nb=n2*.0
    d=np.minimum(A/np.maximum(wt,1)*8,B/4.6*8)   # wall depth in units, 0 lumen edge .. 8 outside
    # soft shadow of the whole thing on the liver
    o=(d<9.4)&(Y<318+(X<170)*200);s=np.roll(np.roll(o,10,0),7,1)&~o;im[s]=(im[s]*.5).astype(np.uint8)
    im[d<9.6]=INK;k=d<8.4;im[k]=ramp(np.clip(.72+.06*n2-.0022*(X-60)-.0012*(Y-140),0,.99),SER,.6)[k]
    k=d<6.7;im[k]=(74,16,30);ph=(ia*2.1+n4*.9);k=d<6.2;mv=.56+.05*bk*sq+.17*np.sin(d*3.4+n4*.6)+.10*np.sin(ph*1.7)+.05*n1-.0016*(X-90);im[k]=ramp(np.clip(mv,0,.99),MUR if bk and sq>.3 else MUS,.7)[k]
    # lining: comb of small folds standing into the space
    fold=1.2*np.sin(ia*2.3+Y*.12)+.8*np.sin(ia*4.9+X*.21);k=d<2.6+.8*np.sin(ia*3.1+(X+Y)*.35);im[k]=(58,44,10);k=d<2.0+.8*np.sin(ia*3.1+(X+Y)*.35);im[k]=ramp(np.clip(.70+.10*n1+.18*np.sin(ia*3.1+(X+Y)*.35)-.0016*(X-90),0,.99),MUC,.6)[k]
    L=(A<-.6+.0*fold)|(B<-.4);im[(A<.3)|(B<.5)]=(24,26,6)
    # hollow back wall: shading of a concave tube lit from the upper left
    def hollow(D,ix,PP,RR):
        ux=(X-PP[ix,0])/RR[ix];uy=(Y-PP[ix,1])/RR[ix];q=np.clip(ux*ux+uy*uy,0,1);nz=np.sqrt(1-q);return .20+.52*np.clip(ux*.50+uy*.42+nz*.62,0,1)-.10*np.clip(-ux-uy,0,2)
    v=np.where(A<B,hollow(A,ia,P,R),hollow(B,ib,CB0,RB))
    lum=np.dot(hc.astype(float),[.3,.59,.11])/255.;t=v*.72+(lum-.45)*.42*(A<-2)+.03*n2;im[L]=ramp(np.clip(t,0,.99),BIL,.8)[L]
    # spiral folds in the neck and the exit pipe
    pc=ia-NB
    for q in range(0,len(CY0)-4,6):
        j=NB+q;a=P[min(j+2,len(P)-1)]-P[max(0,j-2)];a=a/np.linalg.norm(a);c=np.array([-a[1],a[0]]);sd=1 if (q//6)%2 else -1;r=R[j];e0=P[j]+c*sd*(r+1.5);e1=P[j]+c*sd*(r*.22)+a*3.2
        if q<4:continue
        ux=(X-e0[0])*c[0]+(Y-e0[1])*c[1];uy=(X-e0[0])*a[0]+(Y-e0[1])*a[1]+.25*np.abs(ux);rr=np.sqrt((ux/(r*1.15))**2+(uy/3.1)**2);k=L&(rr<1.35);im[k]=(34,34,8);k=L&(rr<1);im[k]=ramp(np.clip(.62-.09*uy,0,.99),MUC,.6)[k]
    return im,L
if __name__=='__main__':
    LV=pickle.load(open(Q+'a/liv.pkl','rb'))['near'];b=LV['nogb'];bg=bgd('08101c 0e1c2c 163042 204a58 2c6670',5,(190,430,120));base=bg.copy();m=b['m'];s=np.roll(np.roll(m,9,0),7,1)&~m;base[s]=(base[s]*.5).astype(np.uint8);base[m]=b['im'][m]
    # push the surroundings back a little
    base[m]=np.clip(base[m]*np.array([.80,.74,.84]),0,255).astype(np.uint8)
    o={}
    for bk in(0,1):o[bk]=[render(k/8,bk,base) for k in range(9)]
    pickle.dump(dict(f=o,base=base,bg=bg),open(Q+'a/sec.pkl','wb'));ST=pickle.load(open(Q+'a/stone.pkl','rb'));a=[o[0][0][0].copy(),o[0][8][0],o[1][8][0]]
    for i,(x,y) in enumerate(((88,322),(118,318),(98,292),(126,290),PLUG)):q=ST['s'][i][3];put(a[0],q[0],q[1],x,y)
    cv2.imwrite(Q+'t/sec.png',cv2.resize(np.concatenate(a,1),None,fx=2,fy=2,interpolation=0)[...,::-1])
