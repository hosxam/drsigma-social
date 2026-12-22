from rend import *
KN,CR,CO,SERO,ART,VEI,OUTL,INN,FAT=range(20,29)
PAL={KN:hx('06201f 0b3533 12524e 1c736c 2f968c 55b7aa 8ad4c6 c4ece0'),CR:hx('4a3428 7a5c46 a88868 ccb08c e6d2b0 f6e8d0 fff8ea'),CO:hx('4a0e14 7a1c22 ac3230 d4523e ee7a58 fca684 ffd2b8'),INN:hx('031012 06201f 0b3533 12524e 1c736c'),
 SERO:hx('2a0810 4e1220 7a2230 a23a42 c25a56 d87a6c e89a86 f4baa2 fcd6c0 ffeade ffffff'),ART:hx('5a0a16 981a22 cc3030 ee5c48 ffa088'),VEI:hx('141a4a 263a86 4462b4 7498d8 b0ccf0'),OUTL:hx('0c0408 0c0408'),FAT:hx('3a1c06 643a0c 8e5e18 b48430 d0a44c e4c06e f0d692 f8e6b4')}
CX=140.;R0=186.;LEN=300
def spine(q,sock):
    """q = distance down the axis -> centre and in-plane normal (tangent rotates to the right at the ankle)"""
    yy=np.linspace(-200,900,2200);b0,b1,ang=(330,395,84) if sock else (330,470,62);an=np.radians(ang)*ss(yy,b0,b1)+(.10*np.sin(yy/70.) if not sock else .05*np.sin(yy/60.));dx=np.sin(an);dy=np.cos(an);x=np.cumsum(dx)*.5;y=np.cumsum(dy)*.5;i=np.searchsorted(yy,0);x+=CX-x[i]-(4 if sock else 0);y+=0-y[i]
    return np.stack([np.interp(q,yy,x),np.interp(q,yy,y)],-1),np.stack([np.interp(q,yy,dy),-np.interp(q,yy,dx)],-1)
def prof(s,D,k,sock,sq=0.):
    r1,r2,r3=(33.,47.,60.) if sock else (30.,46.,64.);La=np.pi*(r2-r1)/2;Lr=np.pi*(r3-r2)/2;rim=R0+D
    y0=rim+s;r0=np.where(y0<R0+300,(52. if sock else 40+18*ss(y0,R0-60,R0+40)),52);r=np.empty_like(s);y=np.empty_like(s)
    a=s<0;r[a]=r1+((50 if sock else 40)-r1)*ss(-(rim+D+s[a]),-(rim-16),-(rim-80));y[a]=rim+D+s[a]
    q=(s>=0)&(s<La);u=s[q]/La*np.pi;r[q]=(r1+r2)/2-(r2-r1)/2*np.cos(u);y[q]=rim+D+(r2-r1)/2*np.sin(u);q=(s>=La)&(s<La+D);r[q]=r2;y[q]=rim+D-(s[q]-La)
    q=(s>=La+D)&(s<La+D+Lr);u=(s[q]-La-D)/Lr*np.pi;r[q]=(r2+r3)/2-(r3-r2)/2*np.cos(u);y[q]=rim-(r3-r2)/2*np.sin(u);q=s>=La+D+Lr;yy=rim+s[q]-La-D-Lr;r[q]=lerp(r3,52 if sock else 58,ss(yy,rim+40,rim+130));y[q]=yy
    r=r*k+r0*(1-k);y=y*k+y0*(1-k);return r,y
lerp=lambda a,b,k:a+(b-a)*k
TOE=505.
def surf(D,k,sock):
    s0=-(R0+D+D+150) if not sock else -136.;s1=520.
    s=np.linspace(s0,s1,760);r,y=prof(s,D,k,sock);r=gf(r,2.2,mode='nearest');y=gf(y,2.2,mode='nearest')
    if sock:
        y=np.minimum(y,TOE-.01);e=np.clip((TOE-y)/52,0,1);r=r*np.sqrt(np.clip(1-(1-e)**2.2,0,1));r=r*(1+.16*np.exp(-((y-372)/30)**2))
        r+=2.4*np.sin(s/17.+1)*np.exp(-((y-(R0+D+20))/60)**2)*k
    else:r=r+1.6*np.sin(s/19.)+1.0*np.sin(s/7.7)
    C,N=spine(y,sock);th=np.linspace(0,2*np.pi,97);cr=1+(.02*np.sin(th*3+s[:,None]/40) if sock else .025*np.sin(th*2+s[:,None]/33));R_=r[:,None]*cr;P=np.zeros((len(s),97,3));P[...,0]=C[:,None,0]+N[:,None,0]*R_*np.cos(th);P[...,1]=C[:,None,1]+N[:,None,1]*R_*np.cos(th);P[...,2]=R_*np.sin(th)
    A=np.zeros((len(s),97,4));A[...,0]=s[:,None];A[...,1]=th;A[...,2]=y[:,None];A[...,3]=((y>R0+D-9)&(s<20+D*k))[:,None] ;return P,A,s,y,C
def one(D,k,sock,aon=18,pitch=20):
    S=Scene();P,A,s,y,C=surf(D,k,sock);S.grid(P,A,1);q=S.cast(R=rot(0,pitch),c=(150,260,0),aon=aon,aol=40);m,A=q['m'],q['A'];s,th,y=A[...,0],A[...,1],A[...,2];pid=np.full((H,W),255,np.uint8);PX=np.stack([s,np.cos(th)*50,np.sin(th)*50],-1);n1=vn(PX,.12,3);n2=vn(PX,.45,5)
    inside=(q['N']@np.array([0,0,1])<2)&m&False
    if sock:
        cs=s/4.6;u=th*50/5.2;v_=np.abs((u%1)-.5)*2;st=((cs+v_*.75)%1);ht=1.5*np.sin(st*np.pi)*(1-.35*v_)+.5*n2;tin=-.10*(st<.14)-.05*(v_>.86)+.03*n1
        rib=s<s.min()*0-136+44;ht=np.where(rib,1.9*np.abs(np.sin(th*17)),ht);tin=np.where(rib,-.12*(np.abs(np.sin(th*17))<.22)+.03*n1,tin)
        pi=np.full((H,W),KN);b=((s+136-44)%46);pi[(s>-136+44)&(b>14)&(b<34)&(y<352)]=CR;pi[rib]=CO;pi[y>TOE-46]=CO
        hl=(np.abs(y-372)<44-20*np.cos(th))&(np.cos(th)<-.0);hl=(np.abs(y-366)<34*np.clip(-np.cos(th)*1.5,0,1));pi[hl]=CO
        gl=.05
    else:
        ht=.9*n1+.3*n2+.10*np.sin(s*.9+n1*2);tin=.05*n1;pi=np.full((H,W),SERO)
        for j,(c0,per,off,wd) in enumerate(((ART,34.,0.,1.0),(VEI,34.,4.4,1.25))):
            g=(s+off+7*np.sin(th*1.3+j*.2)+3*np.sin(th*4+s*.05)+2.*n1);d=np.abs((g%per)-per/2);cell=np.floor(g/per);reach=np.cos(th-.5)*1.0+.25*np.sin(cell*2.3);k_=(d<wd*np.clip(.35+reach,0,1.1));pi[k_&(reach>-.25)]=c0
            g2=(th*26+5*np.sin(s*.11+j)+n1*4+off);k_=(np.abs((g2%31)-15)<.8)&(reach>-.1)&(n1>-.2);pi[k_]=c0
        gl=.5
    v=light(q['N'],q['ao'],ht,gl,.12,.60)+tin;
    e=edges(q['P'],m,4.);pid[m]=pi[m];pid[e]=OUTL
    return dict(pid=pid,v=(np.clip(v,0,1)*255).astype(np.uint8),y=y.astype(np.float32),s=s.astype(np.float32),m=m,part=q['part'])
def cuffpos(D,k,sock=True):
    S=np.array([-136.]);r,y=prof(np.array([-136.,0.]),D,k,sock);return y[0]
ST=[(d,float(ss(d,0,26))) for d in np.linspace(0,74,16)]
if __name__=='__main__':
    if sys.argv[1]=='t':
        o=[]
        for so,i in((1,0),(1,6),(1,15),(0,0),(0,6),(0,15)):d=one(*ST[i],bool(so),8);o.append(color(d['pid'],d['v']/255.,PAL))
        cv2.imwrite('/tmp/sb/t2.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=1.6,fy=1.6,interpolation=0))
    else:
        o=dict(sock=[],bow=[])
        for D,k in ST:
            for n,b in(('sock',True),('bow',False)):d=one(D,k,b,20);d.update(D=D,k=k,cuff=cuffpos(D,k,b));o[n].append(d)
        pickle.dump(o,open(OUT+'sock.pkl','wb'))
