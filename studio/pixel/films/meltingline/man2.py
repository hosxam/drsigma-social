"""live laughing face: grey moustache, laugh lines, cheeks up, eyes squeezed"""
import sys;sys.path.insert(0,'/home/claude/px/vid/meltingline')
src=open('/home/claude/px/vid/meltingline/man.py').read();a=src.index("        X,Y=s.X,s.Y;n1=noise");b=src.index("MN=[Man(d)")
exec(src[:a]+"        s.age()\n"+"""    def age(s):
        X,Y=s.X,s.Y;ax=np.abs(X);n1=noise(s.h,s.w,.7,4);lum=s.im@np.array([.3,.59,.11])/255.;t=np.tile(B8+.5,(s.h//8+1,s.w//8+1))[:s.h,:s.w];p=hx('16141c 2c2a34 484652 6a6874 8c8a94 b0aeb6 d2d0d6')
        g=np.clip((ax-np.interp(Y,[770,800,835,870],[68,63.5,60,47]))/6.,0,1)*np.clip((Y-790)/14,0,1)*np.clip((905-Y)/8,0,1);k=s.m&(lum>.12)&(Y>774)&(Y<900)&(t<g*.95);v=np.clip(.10+.72*lum+.12*n1,0,.99);s.im[k]=p[(v*7).astype(int)][k]
        jaw=s.m&(ax<62)&(Y<np.interp(ax,[0,20,30,44,56,66],[718,716,728,734,752,790]))&(Y>690);k=jaw&(n1>1.15);s.im[k]=(s.im[k]*.66+np.array([90,90,104])*.22).astype(np.uint8)
"""+src[b:src.index("if __name__")].replace("OS=[0,.2,.4]","OS=[0,.2,.4,.6]"))
FA.PAL['J'].update(SK=hx('260f0a 48201a 6e3828 945238 b66f4c ce8c64 e2a880 f0c49e f8dcc0 feeedc'),BR=hx('16141c 2c2a34 484652 6a6874 9a98a2'))
TS=hx('24222c 3c3a46 5a5864 7e7c88 a3a1ab c6c4cc e6e4ea f8f7fa')
_n=noise(560,330,.55,9)
def laugh(t,o,q=1.,lift=0.):
    """o jaw 0..1, q laugh strength: cheeks, crow's feet, squeezed eyes; returns im,m"""
    f,m=face(t,o,eye=(lp(1,.42,q),lp(1,.42,q)),brow=(.35*q,.35*q),smile=.8*q,blink=q<.4);j=int(np.argmin([abs(o-a) for a in OS]));M_=MN[j];X,Y=M_.X,M_.Y;ax=np.abs(X);f=f.astype(float)
    # mouth corners pulled up and out: warp the lower face
    g=np.exp(-(((ax-27)/13)**2+((Y-724)/13)**2))*5.5*q
    f=cv2.remap(f.astype(np.float32),(M_.xx-np.sign(X)*g*.75*M_.s/1000).astype(np.float32),(M_.yy+g*M_.s/1000).astype(np.float32),0,borderMode=cv2.BORDER_REPLICATE).astype(float)
    b=np.tile(B8+.5,(71,42))[:X.shape[0],:X.shape[1]]
    ch=np.exp(-(((ax-37)/13)**2+((Y-762)/9)**2))*q;k=m&(b<ch*1.1);f[k]=np.clip(f[k]*np.array([1.10,.98,.94])+np.array([12,6,4]),0,255)
    for r0,yo in((0,0),):   # nose to mouth folds
        yy=np.linspace(0,1,40);px_=np.interp(np.clip((752-Y)/36,0,1),yy,16+20*yy**.8);k=m&(np.abs(ax-px_)<1.0)&(Y<752)&(Y>716);f[k]*=lp(.85,.58,q);k=m&(ax-px_>1.)&(ax-px_<2.8)&(Y<750)&(Y>718);f[k]=np.clip(f[k]*(1+.16*q),0,255)
    for i in range(4):
        an=(-.55+.36*i);xe=50+(ax-50);d=(Y-808)-(ax-52)*an;k=m&(ax>52)&(ax<61+2*(i%2))&(np.abs(d)<.55);f[k]*=lp(.9,.62,q)
    k=m&(np.abs(Y-(797-.010*(ax-33)**2))<.7)&(ax>21)&(ax<46);f[k]*=lp(.92,.68,q)
    # moustache
    up=5.5*np.clip(1-(ax/27)**2,0,1)**.7;c=733.5+1.5*o+ .0*ax;top=747-.012*ax**1.75+g*0+2.0*q*(ax/25)**2;bot=735.-.004*ax**2+3.4*q*(ax/25)**2-2.5*(ax/27)**2;e=1.2*_n[:X.shape[0],:X.shape[1]];k=m&(ax<28)&(Y<top+e*.6)&(Y>bot+e)&~((ax<1.4)&(Y>742));v=np.clip(.50-.0045*X+.05*(Y-740)/1.0*.6+.13*_n[:X.shape[0],:X.shape[1]]+.12*np.sin(ax*1.6-Y*.6),0,.99);f[k]=TS[np.clip(np.floor(v*8+(b-.5)*.8),0,7).astype(int)][k]
    ed=k&~(cv2.erode(k.astype(np.uint8),np.ones((3,3),np.uint8))>0)&(Y<bot+2);f[ed]=(40,30,38)
    return np.clip(f,0,255).astype(np.uint8),m
def put_face(im,t,o,q,dx=0,dy=0,rot=0.,sc=1.):
    f,m=laugh(t,o,q);A=cv2.getRotationMatrix2D((165,430),rot,sc);A[0,2]+=150-165+dx;A[1,2]+=260-280+dy;ff=cv2.warpAffine(f,A,(W,H),flags=0,borderMode=cv2.BORDER_REPLICATE);mm=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0,borderMode=cv2.BORDER_CONSTANT)>0
    lo=int(430+(560-430)*sc+260-280+dy)
    if lo<H:mm[lo-3:]|=mm[lo-5];ff[lo-3:]=ff[lo-5]
    e=cv2.dilate(mm.astype(np.uint8),np.ones((3,3)))>0;im[e]=(16,8,18);im[mm]=ff[mm];return im
if __name__=='__main__':
    o=[]
    for a in((0,0),(0,1),(.2,1),(.4,1),(.62,1),(.3,.5)):
        im=np.zeros((H,W,3),np.uint8);im[:]=(150,214,196);o.append(put_face(im,1.,*a))
    cv2.imwrite(D_+'t/man.png',np.concatenate(o,1)[...,::-1])
