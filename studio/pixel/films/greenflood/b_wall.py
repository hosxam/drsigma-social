"""close-up: still bile | pipe-lining cells zipped together | small blood vessel. k 0..1 = stretched. Also the stone."""
import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
Q='/home/claude/px/vid/greenflood/';X,Y=X_,Y_;n1,n2,n4,n12=[noise(H,W,s,i+31) for i,s in enumerate((1,2,4,12))];INK=(12,5,20);PIT=62;Y0=-20;LEAK=(2,4,6)
CP=[hx(a) for a in('3a1030 6a2048 963660 bc5274 dc7a8c f2a6a8 fccfc4 fff0e4','34102e 5e1c48 8a3062 b04a78 d07092 eaa0ae fac8c8 ffeee6')];NU=hx('1c0c3a 321c5e 503488 7454ac 9c7ecc c6b0e6');STG=hx('03140c 06261a 0c3c24 145630 20703a 3a8a44 68a456 a0c078');BL=hx('2a040c 48080e 6c1018 901c20 b03028');ZIP=hx('5a2c06 a86414 e8a830 fcdc70 fffad0');CAPW=hx('4a0c1c 7c1c2c a83440 d05a58 ee8c80 fcc0ac')
bulge=lambda k:16*k*np.sin(np.pi*np.clip(Y/H,0,1))
def gapy(i):return Y0+i*PIT+PIT/2      # junction i sits below cell i
def frame(k):
    b=bulge(k);x=X-b;im=ramp(np.clip(.34+.13*np.sin(Y*.03+n12*1.3)+.07*n4+.04*n2-.0012*(X-60),0,.99),STG,.9).astype(np.uint8);k_=x>196;im[k_]=ramp(np.clip(.34+.10*np.sin(Y*.09+n12)+.05*n2,0,.99),hx('1a0a1c 2e1228 482036 683248 8c4c5c'),.9).astype(np.uint8)[k_]
    q=x>212;v=.40+.16*np.sin(Y*.02+n12)+.05*n2-.002*(X-250);im[q]=ramp(np.clip(v,0,.99),BL,.9).astype(np.uint8)[q]
    op=lambda i:(k*1.0 if i in LEAK else .30*k);cut=np.zeros((H,W),bool)
    for i in LEAK:cut|=np.abs(Y-gapy(i)-1.5*n4)<np.maximum(0,(k-.45)/.55)*11
    for x0,x1,P in((197,202,CP[0]),(210,219,CAPW)):       # floor under the cells, wall of the vessel
        m=(x>x0-1.5)&(x<x1+1.5)&~cut;im[m]=INK;m=(x>x0)&(x<x1)&~cut;im[m]=ramp(np.clip(.55+.14*np.sin(Y*.16+n4)+.06*n1-.03*(x-x0),0,.99),P,.8).astype(np.uint8)[m]
    for i in range(10):
        cy=Y0+i*PIT;up=2+9*op(i-1);dn=2+9*op(i);y1=cy-PIT/2+up;y2=cy+PIT/2-dn;c=(y1+y2)/2;h=(y2-y1)/2;w=43+3*k;cx=149;dx=np.abs(x-cx+1.2*np.sin(Y*.3+i))-(w-10);dy=np.abs(Y-c+1.3*np.sin(x*.10+i*2)+.5*n4)-(h-10);d=np.hypot(np.maximum(dx,0),np.maximum(dy,0))+np.minimum(np.maximum(dx,dy),0)-10
        fr=(x<cx-w+1)&(x>cx-w-8-1.5*np.sin(Y*1.1))&(np.abs(Y-c)<h-5);im[fr]=(60,16,48);fr&=(Y.astype(int)%4<2);im[fr]=(236,150,160)
        im[d<2]=INK;m=d<0;v=.52-.0045*(x-cx)-.012*(Y-c)+.09*np.clip(-d/14,0,1)+.05*n2+.03*n1;im[m]=ramp(np.clip(v,0,.99),CP[i%2],.85).astype(np.uint8)[m];m=(d<-1)&(d>-3.4)&((Y-c)+(x-cx)*.5<0);im[m]=np.minimum(255,im[m].astype(int)+38).astype(np.uint8)
        e=np.hypot((x-cx-14)/16,(Y-c)/min(14,h*.62));im[e<1.12]=(26,8,36);m=e<1;im[m]=ramp(np.clip(.52-.012*(x-cx-14)-.018*(Y-c)+.10*n4,0,.99),NU,.9).astype(np.uint8)[m]
        r=np.random.default_rng(i+5)
        for _ in range(7):
            a,bb=r.uniform(-34,-6),r.uniform(-h*.6,h*.6);e=np.hypot(x-cx-a,(Y-c-bb)*1.4);m=(e<4.2)&(d<-3);im[m]=(110,30,70);m=(e<3)&(d<-3);im[m]=(250,180,160)
    for i in range(9):      # the seals: a zip of gold teeth near the bile side
        o=op(i);gy=gapy(i);g=2+9*o;broken=(i in LEAK and k>.55)
        for j in range(4):
            xx=112+j*7
            for s in(-1,1):
                yy=gy+s*(g*(1. if broken else .55)+1.5);ln=3.2 if broken else g*.6+3.2;m=(np.abs(x-xx-(s*1.7))<2.9)&(np.abs(Y-yy)<ln+1.2);im[m]=INK;m=(np.abs(x-xx-(s*1.7))<1.8)&(np.abs(Y-yy)<ln);im[m]=ramp(np.clip(.68-.10*(x-xx)+.05*n1,0,.99),ZIP if not broken else ZIP[:4],.6).astype(np.uint8)[m]
    return im
if __name__=='__main__':
    F=[frame(i/9.) for i in range(10)];s=open('/home/claude/px/vid/quietstones/bake_stone.py').read().split("o=dict(R=")[0].replace("'/home/claude/px/vid/quietstones/'\nP1","'/home/claude/px/vid/greenflood/'\nP1");exec(s)
    S={n:fac(0,r,P1[0]) for n,r in(('big',26),('sml',9),('hug',62))};pickle.dump(dict(F=F,stone=S,gaps=[gapy(i) for i in range(9)]),open('/home/claude/px/vid/greenflood/a/wall.pkl','wb'))
    c=np.zeros((H,150,3),np.uint8)
    for i,(n,j) in enumerate((('big',0),('big',7),('hug',3),('sml',2))):a,m=S[n][j];h=len(a);c[4+i*130:4+i*130+h,4:4+h][m]=a[m]
    cv2.imwrite('/home/claude/px/vid/greenflood/t/wall.png',np.concatenate([F[0],F[5],F[9],c],1)[...,::-1])
