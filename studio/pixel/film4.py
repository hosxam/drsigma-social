import sys,json,subprocess

from film3 import *
import film3 as F
C=json.load(open('c4.json'));R=C['R'];o=C['off'];sg=C['segs'];DUR=C['dur'];N=int(DUR*30)
A,B_,C_,D_,E_,F_=o;K0=F_-.75;K1=F_+40.15-sg[5][0];dD=sg[3][0]-D_;dE=sg[4][0]-E_
Pk=22.8-dD   # kidneys start
VM=[(B_,C_,0.,C_-B_),(C_,D_-.55,6.3,6.3+D_-.55-C_),(D_-.55,D_,10.95,11.54),(D_,Pk,sg[3][0],22.8),(Pk,Pk+1.3,22.8,24.1),(Pk+1.3,E_,24.72,25.68),(E_,K0,sg[4][0],38.82),(K0,K1,38.82,40.15),(K1,99,40.15,40.15+99-K1)]
def old(P):
    for a,b,c,d in VM:
        if a<=P<b:return c+(P-a)*(d-c)/(b-a)
def new(t):   # old video time -> new seconds
    for a,b,c,d in VM:
        if c<=t<d:return (a+(t-c)*(b-a)/(d-c))/R
def vhs(v,k,T):
    r=np.random.default_rng(int(T*30));sh=(7*k*np.sin(np.arange(VH)/9+T*40)*(np.sin(np.arange(VH)/60-T*17)>.2)).astype(int);v=np.stack([np.roll(v[y],sh[y],0) for y in range(VH)])
    for _ in range(int(8*k)):y=r.integers(VH);v[y:y+r.integers(1,4),r.integers(0,90):r.integers(150,VW)]=(236,236,236)
    v[::3]=(v[::3]*.76).astype(np.uint8);return v
def redge(v,on):
    if on:e=(BM[:VH,:VW]<.32)&((np.abs(np.arange(VW)-VW/2)>VW/2-13)[None]|(np.abs(np.arange(VH)-VH/2)>VH/2-13)[:,None]);v[e]=(224,30,50)
    return v
def frame4(T):
    P=T*R
    if P<B_:
        t=T+DUR;im=cheart(t,DUR-.04,'sick');k=ss(T,.34,.6);v,p=view(im,*keys(T,[(0,(152,262,1.10)),(.34,(152,262,1.10)),(.62,(156,246,1.16)),(2.2,(157,249,1.2))]))
        label(v,T,.55,B_/R-.02,'HOW CAN INSULIN','KILL HIM?',26,366,None,(224,60,70));v=redge(v,T>.4 and int(T*7)%2==0)
        if P>B_-.3:v=vhs(v,1,T)
    else:
        t=old(P)
        if 38.82<=t<40.15:
            q=P-K0;im=F.bed(t,'k',3.2,pump='READY');v,p=view(im,226,190,1.7+.05*q);v=(v*.42).astype(np.uint8);u=ss(q,.05,.18);w,h=238,74;x,y=(VW-w)//2,150
            sx=int(5*math.sin(q*90)*max(0,1-(q-1.2)*5)) if q>1.2 else 0;x+=sx
            hh=max(3,int(h*u));y0=y+(h-hh)//2;v[y0+4:y0+hh+4,x+4:x+w+4]=(10,8,14);v[y0-2:y0+hh+2,x-2:x+w+2]=(18,16,24);v[y0:y0+hh,x:x+w]=CREAM[y0:y0+hh,x:x+w]
            if u>.95:
                txt(v,(VW//2+sx,y+20),'START INSULIN',VT(32),(22,18,30),'mm');txt(v,(VW//2+sx,y+50),'RIGHT NOW',VT(32),(22,18,30),'mm')
                for a,b,t0 in(((x-6,y-8),(x+w+6,y+h+8),1.12),((x+w+6,y-8),(x-6,y+h+8),1.3)):
                    k=cl((q-t0)/.1)
                    if k>0:
                        e=(int(lp(a[0],b[0],k)),int(lp(a[1],b[1],k)))
                        for th,c in((9,(60,6,16)),(6,(226,34,52)),(2,(255,120,120))):cv2.line(v,a,e,c,th)
            label(v,q,1.16,K1-K0-.03,'WRONG ORDER','',26,300,None,(224,60,70))
        elif t>=52.2:
            u=T;v,p=view(cheart(T,0,'ok'),152,262,1.10);label(v,t,52.32,99 if 0 else 53.86,'ONE NUMBER','DECIDES',26,366,None,(140,80,240))
        elif t>=50.3:
            v,p=view(F.bed(t,'k',3.6,pump='RUN',sal=True,kr=True,prog=.6),*keys(t,[(50.3,(200,180,1.3)),(52.2,(172,178,1.36))]));label(v,t,50.4,52.15,'SAME PATIENT','SAME INSULIN',26,366,p(230,205))
        else:v=F.frame(t)
        if P<B_+.5:v=vhs(v,1-(P-B_)/.6,T);label(v,T,B_/R+.02,B_/R+.62,'<< REWIND','',26,60,None,(224,60,70))
    for c in(D_,Pk+1.3,E_,K0,K1,K1+50.3-40.15,K1+52.2-40.15):
        d=P-c
        if -.12<d<.15 and c!=B_:v=mosaic(v,1-abs(d)/(.12 if d<0 else .15))
    return v
if __name__=='__main__':
    if sys.argv[1]=='still':
        ts=[float(x) for x in sys.argv[2:]];out=[]
        for i in range(N):
            v=None;T=i/30
            if any(abs(T-x)<.017 for x in ts):out.append(frame4(T))
            else:
                t=old(T*R) if T*R>=B_ else None
                if t and (11.55<=t<22.8 or 25.75<=t<30.5 or 32<=t<37.05):F.T_=t;F.micro(t)
        for j in range(0,len(out),7):
            r=out[j:j+7];r+=[r[0]*0]*(7-len(r));cv2.imwrite(f'st{j//7}.png',np.concatenate(r,1)[...,::-1])
    else:
        f=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{VW}x{VH}','-r','30','-i','-','-vf','scale=1080:1920:flags=neighbor','-c:v','libx264','-crf','15','-preset','veryfast','-tune','animation','-pix_fmt','yuv420p','v4.tmp.mp4'],stdin=subprocess.PIPE)
        for i in range(N):f.stdin.write(frame4(i/30).tobytes())
        f.stdin.close();print(f.wait());subprocess.run(['mv','v4.tmp.mp4','v4.mp4'])
