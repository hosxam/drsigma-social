import sys,json,subprocess
from film3 import *
Q=json.load(open('q_flat.json'));C=Q['c'];DUR=Q['dur'];N=int(DUR*30)
RED=(224,60,70);GRN=(20,150,138);BLU=(60,130,230);GOLD=(230,160,30)
HM=HB[0][1];SA=(98,190)
def ecg2(T,m):
    if m=='flat':return .18+.02*math.sin(T*3.1)
    if m=='cpr':return .18+.30*max(0,math.sin(2*math.pi*T*1.9))**2-.12
    return ecg(T,m)
def tr(im,x0,y0,x1,y1,t,md,col,amp,span=2.2):
    w=x1-x0;p=[(x0+i,int(np.clip(round((y0+y1)/2-amp*(ecg2(t-(w-i)/w*span,md(t-(w-i)/w*span))-.18)),y0,y1))) for i in range(w)];p=[np.array(p,np.int32)]
    cv2.polylines(im,p,False,tuple(int(c*.45) for c in col),3);cv2.polylines(im,p,False,col,1)
def panel_ecg(im,t,md,bad):
    x0,y0,x1,y1=34,40,266,98;im[y0-3:y1+4,x0-3:x1+4]=(8,8,14);im[y0-2:y1+3,x0-2:x1+3]=(150,164,172);im[y0:y1+1,x0:x1+1]=(6,18,22);im[y0:y1+1:10,x0:x1+1]=(10,38,42);im[y0:y1+1,x0:x1+1:10]=(10,38,42)
    tr(im,x0+2,y0+3,x1-2,y1-3,t,md,(255,80,92) if bad else (70,240,170),25)
def scl(a,m,sx,sy,cx=135,cy=250):
    A=np.float32([[sx,0,cx-cx*sx],[0,sy,cy-cy*sy]]);s=(a.shape[1],a.shape[0]);return cv2.warpAffine(a,A,s,flags=0),cv2.warpAffine(m.astype(np.uint8),A,s,flags=0)>0
def grey(a,k):g=(a@np.array([.3,.59,.11]))[...,None];return np.clip(a*(1-k)+(g*np.array([.86,.80,.98]))*k,0,255).astype(np.uint8)
STILL=(grey(HB[4][0],.38),HB[4][1])
_Y,_X=np.mgrid[0:H,0:W].astype(float)
def heart(im,t,kind,k=0.,dx=0,dy=0):
    if kind=='beat':a,m=HB[int((((t*1.7)%1-.15)%1)*24)]
    elif kind=='fib':a,m=HF[int((t*2.6%1)*24)];dx+=int(round(1.4*math.sin(t*61)));dy+=int(round(1.2*math.sin(t*47)))
    else:a,m=STILL
    if k:a,m=scl(a,m,1+.055*k,1-.075*k)
    hput(im,a,m,dx,dy);M_=np.zeros((H,W),bool);h=min(H-38,420);M_[38:38+h,15:285]=m[:h];return M_
def pad(im,cx,cy,rot,on=0.):
    q=cv2.boxPoints(((cx,cy),(58,42),rot));q2=cv2.boxPoints(((cx,cy),(48,32),rot));k=np.zeros((H,W),np.uint8);cv2.fillPoly(k,[q.astype(np.int32)],1);k=k>0;im[k]=(im[k]*.28+np.array([238,240,236])*.72).astype(np.uint8);cv2.polylines(im,[q.astype(np.int32)],True,(30,30,44),2);cv2.polylines(im,[q2.astype(np.int32)],True,(224,60,70) if on<.5 else (90,200,255),2)
    b=np.array([(3,-11),(-6,2),(0,2),(-3,11),(7,-3),(1,-3)])+np.array([cx,cy]);cv2.fillPoly(im,[b.astype(np.int32)],(240,170,30) if on<.5 else (255,255,255));cv2.polylines(im,[b.astype(np.int32)],True,(30,30,44),1)
P1,P2=(76,168),(238,372)
def pads(im,on=0.):
    for p in(bez([(P1[0]-20,P1[1]-14),(20,130),(10,110),(-6,120)],14),bez([(P2[0]+24,P2[1]+10),(284,400),(290,430),(306,440)],14)):
        q=[np.round(p).astype(np.int32)];cv2.polylines(im,q,False,(24,24,34),5);cv2.polylines(im,q,False,(214,72,66),2)
    pad(im,*P1,-32,on);pad(im,*P2,-28,on)
def bolt(im,t,k):
    r=np.random.default_rng(int(t*30))
    for j in range(3):
        n=11;u=np.linspace(0,1,n)[:,None];p=np.array(P1)*(1-u)+np.array(P2)*u;p[1:-1]+=r.normal(0,17,(n-2,2));p=[p.astype(np.int32)];cv2.polylines(im,p,False,(60,120,255),7 if j==0 else 3);cv2.polylines(im,p,False,(235,250,255),3 if j==0 else 1)
HA,HMk=S.BK['hand']
def hands(im,d,sc=1.12,al=1.):
    A=np.float32([[sc,0,28],[0,sc,150]]);
    for ox,oy,sh in((22,-30,.82),(0,0,1.)):
        B=A.copy();s=1-.035*d;B[0,0]=B[1,1]=sc*s;B[0,2]+=ox+12*d*.5;B[1,2]+=oy+15*d;a=cv2.warpAffine(HA,B,(W,H),flags=0);m=cv2.warpAffine(HMk.astype(np.uint8),B,(W,H),flags=0)>0
        s_=np.roll(np.roll(m,int(10-6*d),0),-int(5-3*d),1);im[s_]=(im[s_]*.45).astype(np.uint8);o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;im[o]=(40,18,18);im[m]=(a[m]*sh).astype(np.uint8)
def push(t):p=(t*1.9)%1;return math.sin(math.pi*cl(p/.55))**1.3
def spark(im,M_,t,n=26):
    r=np.random.default_rng(4);ys,xs=np.nonzero(M_[190:350,60:270]);
    for i in range(n):
        j=r.integers(len(ys));x,y=xs[j]+60,ys[j]+190;p=(t*r.uniform(2.2,4.2)+r.uniform())%1
        if p<.55:cv2.circle(im,(int(x),int(y)),int(2+13*p),(255,236,120) if p<.25 else (255,150,60),1);im[y-1:y+2,x-1:x+2]=(255,255,220)
def wave(im,M_,p):
    d=np.hypot((_X-SA[0]),(_Y-SA[1])*.9);R=p*260;k=M_&(d<R)&(d>R-26)&(np.tile(B8+.5,(66,38))[:H,:W]>.35);im[k]=np.clip(im[k]*.45+np.array([255,226,90])*.62,0,255).astype(np.uint8)
def node(im,t,g=1.):
    p=(t*1.7)%1;r=int(5+4*max(0,1-p*4));cv2.circle(im,SA,r+4,(120,80,10),1);cv2.circle(im,SA,r,(30,20,10),-1);cv2.circle(im,SA,r-1,(255,214,60) if g>.5 else (120,110,110),-1);cv2.circle(im,(SA[0]-1,SA[1]-1),2,(255,255,230) if g>.5 else (170,165,165),-1)
def syringe(im,x,y,p):
    I=Image.fromarray(im);d=ImageDraw.Draw(I);ol=(26,26,38);L=128
    d.rectangle((x-46,y-1,x-8,y+1),fill=(210,220,230),outline=None);d.rectangle((x-14,y-7,x,y+7),fill=(240,170,40),outline=ol)
    d.rectangle((x,y-17,x+L,y+17),fill=(206,230,238),outline=ol);e=int(x+4+(L-10)*(1-p));d.rectangle((x+2,y-14,e,y+14),fill=(255,206,120));d.rectangle((x+2,y-14,e,y-10),fill=(255,240,200));d.rectangle((e,y-15,e+7,y+15),fill=(44,44,60))
    d.rectangle((e+7,y-4,e+L-14,y+4),fill=(236,240,244),outline=ol);d.rectangle((e+L-14,y-20,e+L-6,y+20),fill=(236,240,244),outline=ol);d.rectangle((x+L-3,y-25,x+L+3,y+25),fill=(180,205,216),outline=ol)
    for i in range(1,10):d.line((x+i*12,y-17,x+i*12,y-(8 if i%5 else 3)),fill=ol)
    im[:]=np.array(I)
def film(v):
    v=(v.astype(float)@np.array([[.36,.33,.28],[.62,.58,.48],[.12,.11,.09]])).clip(0,255).astype(np.uint8);v[:, :24]=(14,12,14);v[:,-24:]=(14,12,14);return v
def perf(v,t):
    o=int(t*60)%30
    for y in range(-30+o,VH,30):
        for x in(6,VW-18):v[max(0,y):max(0,y+16),x:x+12]=(236,230,214)
    return v
def edge(v,c):e=(BM[:VH,:VW]<.32)&((np.abs(np.arange(VW)-VW/2)>VW/2-13)[None]|(np.abs(np.arange(VH)-VH/2)>VH/2-13)[:,None]);v[e]=c;return v
def cross(v,q,x,y,w,h):
    for a,b,t0 in(((x-6,y-8),(x+w+6,y+h+8),0),((x+w+6,y-8),(x-6,y+h+8),.16)):
        k=cl((q-t0)/.1)
        if k>0:
            e=(int(lp(a[0],b[0],k)),int(lp(a[1],b[1],k)))
            for th,c in((9,(60,6,16)),(6,(226,34,52)),(2,(255,120,120))):cv2.line(v,a,e,c,th)
def card(v,q,a,b,y=150):
    w,h=238,74;x=(VW-w)//2;hh=max(3,int(h*ss(q,0,.13)));y0=y+(h-hh)//2;v[y0+4:y0+hh+4,x+4:x+w+4]=(10,8,14);v[y0-2:y0+hh+2,x-2:x+w+2]=(18,16,24);v[y0:y0+hh,x:x+w]=CREAM[y0:y0+hh,x:x+w]
    if q>.12:txt(v,(VW//2,y+20),a,VT(32),(22,18,30),'mm');txt(v,(VW//2,y+50),b,VT(32),(22,18,30),'mm')
    return x,y,w,h
def shake(q,a=9):return (a*math.exp(-q*7)*math.sin(q*70),a*.8*math.exp(-q*7)*math.cos(q*61)) if q>=0 else (0,0)
def shockfx(im,t,ts):
    q=t-ts
    if 0<=q<.2:bolt(im,t,1)
def flash(v,q):
    if 0<=q<.07:v[:]=255-(255-v)//6
    elif q<.2 and q>=0:v[:]=np.clip(v.astype(int)+int(110*(1-q/.2)),0,255)
    return v
LB=lambda v,t,a,b,s1,s2,ptr=None,acc=RED,y=366:label(v,t,a,b,s1,s2,26,y,ptr,acc)
def frame(t):
    c=C;j=0
    if t<c['film']:      # flat line, pads slam, nothing
        s=.42;im=CH.copy();q=t-s;u=ss(t,s,s+.35)
        if t<s:heart(im,t+DUR,'beat')
        else:
            fz=HB[int((((s+DUR)*1.7%1-.15)%1)*24)];hput(im,grey(fz[0],.40*u),fz[1])
        if t>c['why']-.2:
            K=im.copy();pads(K);w=ss(t,c['why']-.2,c['why']+.05);m=(np.tile(B8+.5,(66,38))[:H,:W]<w);im[m]=K[m]
        panel_ecg(im,t,lambda T:'n' if T<s else 'flat',t>=s);v,p=view(im,*keys(t,[(0,(152,262,1.10)),(s,(152,262,1.10)),(s+.2,(152,256,1.15)),(c['why'],(152,254,1.13)),(c['film'],(152,262,1.10))]));LB(v,t,.75,c['why']-.05,'HIS HEART','STOPPED');LB(v,t,c['why'],c['film']-.05,'WHY IS NOBODY','SHOCKING HIM?')
        if t>s and int(t*6)%2==0 and t<2.6:edge(v,(224,30,50))
    elif t<c['look']:    # films
        a=c['film'];s=a+.5;im=CH.copy();q=t-s;q2=t-s-1.0;dx,dy=shake(q if q2<0 else q2);heart(im,t,'still',0,int(dx),int(dy));pads(im,1. if 0<=q<.25 or 0<=q2<.25 else 0);shockfx(im,t,s);shockfx(im,t,s+1.0);panel_ecg(im,t,lambda T:'flat',True);v,p=view(im,156+dx,262+dy,1.22);v=flash(flash(v,q),q2);v=film(v)
        x=card(v,t-a-.1,'SHOCK HIM','NOW!');cross(v,t-c['x'],*x);v=perf(v,t);LB(v,t,c['x']+.15,c['look']-.04,'ONLY IN FILMS','',None,RED,300)
    elif t<c['vf']:      # pacemaker
        a=c['look'];b0=c['fires'];im=CH.copy();M_=heart(im,t,'beat');p=(t*1.7)%1;
        if t>a+.5:wave(im,M_,p*1.25)
        node(im,t);panel_ecg(im,t,lambda T:'n',False);v,p=view(im,*keys(t,[(a,(152,262,1.10)),(a+.9,(150,262,1.12)),(c['node'],(128,226,1.75)),(b0-.1,(128,228,1.8)),(b0+.5,(152,264,1.14)),(c['vf'],(152,264,1.12))]));LB(v,t,c['node'],b0-.05,'PACEMAKER','STARTS EACH BEAT',p(*SA),GOLD);LB(v,t,b0+.3,c['vf']-.08,'ONE WAVE','ONE SQUEEZE',p(196,300),GRN)
    elif t<c['shock']:   # VF
        a=c['vf'];im=CH.copy();M_=heart(im,t,'fib');spark(im,M_,t);panel_ecg(im,t,lambda T:'n' if T<a+.15 else 'fib',True);v,p=view(im,*keys(t,[(a,(152,262,1.12)),(c['pump0'],(160,280,1.55)),(c['thatvf']-.1,(158,276,1.5)),(c['thatvf']+.3,(152,256,1.10))]));LB(v,t,a+.5,c['pump0']-.05,'EVERY FIBRE','FIRES ALONE',p(190,300),GOLD);LB(v,t,c['pump0'],c['thatvf']-.05,'IT SHAKES','PUMPS NOTHING',p(170,310));LB(v,t,c['thatvf'],c['shock']-.05,'VF','CHAOS');edge(v,(224,30,50)) if int(t*5)%2==0 and t>c['thatvf'] else 0
    elif t<c['but']:     # shock works
        a=c['shock'];s=a+.35;r=c['again'];im=CH.copy();q=t-s;dx,dy=shake(q);kind='fib' if t<s else 'still' if t<r else 'beat';M_=heart(im,t,kind,0,int(dx),int(dy-(14*math.exp(-q*9) if q>=0 else 0)))
        if t<s:spark(im,M_,t)
        if t>=r:wave(im,M_,((t*1.7)%1)*1.25)
        if t>=r-.35:node(im,t)
        pads(im,1. if 0<=q<.25 else 0);shockfx(im,t,s);panel_ecg(im,t,lambda T:'fib' if T<s else 'flat' if T<r else 'n',t<r);v,p=view(im,152+dx,262+dy,1.12);v=flash(v,q);LB(v,t,a+.05,s+1.1,'THE SHOCK','STOPS THEM ALL',None,BLU);LB(v,t,c['silence'],r-.05,'SILENCE','ONE CLEAN START',p(*SA),GOLD);LB(v,t,r,c['but']-.05,'PACEMAKER','TAKES OVER',p(*SA),GRN)
    elif t<c['hands']:   # flat again
        a=c['but'];im=CH.copy();M_=heart(im,t,'still');node(im,0.5,0);panel_ecg(im,t,lambda T:'flat',True);v,p=view(im,*keys(t,[(a,(152,262,1.10)),(c['nothing']+.3,(140,240,1.5)),(c['hands'],(146,248,1.42))]));LB(v,t,a+.1,c['nothing']-.05,'FLAT LINE','ASYSTOLE');LB(v,t,c['nothing'],c['wont']-.05,'NOTHING FIRES','NOTHING TO STOP',p(*SA),(120,110,130));LB(v,t,c['wont'],c['hands']-.04,'A SHOCK','WILL NOT HELP')
    elif t<c['adr']:     # CPR
        a=c['hands'];d=push(t);im=CH.copy();heart(im,t,'still',d);pads(im);
        u=ss(t,c['become']-.15,c['become']+.25)
        # blood pushed up the aorta with each push
        panel_ecg(im,t,lambda T:'cpr',False)
        w=ss(t,a,a+.18)
        if u<1 or True:
            J=im.copy();hands(J,d,1.0+.12);oy=int((1-w)*160+u*96);J=np.concatenate([im[:oy],J[:H-oy]]) if False else J
            if oy:
                J=im.copy();K=im.copy();hands(K,d);
                sh_=np.roll(K,oy,0);sm=np.roll((K!=im).any(-1),oy,0);sm[:oy]=False;J[sm]=sh_[sm]
            im=J
        if t>c['become']:
            for i in range(9):
                q=((t*1.9+i/9)%1);x=int(lp(150,(128,176,150)[i%3],q)+4*math.sin(i*3+t*5));y=int(lp(214,112,q));cv2.circle(im,(x,y),4,(70,10,16),-1);cv2.circle(im,(x,y),3,(226,50,52),-1);im[y-1:y+1,x-1:x+1]=(255,170,160)
        v,p=view(im,152,262+3*d,1.12+.02*d);LB(v,t,a+.05,c['become']-.05,'PUSH HARD','PUSH FAST',None,GRN);LB(v,t,c['become'],c['adr']-.05,'YOUR HANDS','ARE HIS HEART',None,GRN)
    elif t<c['every']:   # adrenaline
        a=c['adr'];d=push(t);im=CH.copy();heart(im,t,'still',d);pads(im);panel_ecg(im,t,lambda T:'cpr',False);v,p=view(im,152,262+3*d,1.12);v=(v*.62).astype(np.uint8);x=int(lp(290,92,ss(t,a,a+.3)));syringe(v,x,200,ss(t,a+.5,a+1.6));LB(v,t,a+.1,c['every']-.05,'ADRENALINE 1 MG','AS SOON AS YOU CAN',None,GOLD)
    elif t<c['now']:     # rhythm check
        a=c['every'];g=c['shakes'];d=push(t) if t<c['check'] else 0;im=CH.copy();M_=heart(im,t,'still' if t<g else 'fib',d);
        if t>=g:spark(im,M_,t)
        pads(im)
        if t<c['check']:hands(im,d)
        panel_ecg(im,t,lambda T:'cpr' if T<c['check'] else 'flat' if T<g else 'fib',t>=c['check']);v,p=view(im,*keys(t,[(a,(152,262,1.12)),(c['check']-.1,(152,262,1.12)),(c['check']+.35,(152,196,1.12)),(c['now'],(152,230,1.14))]));k=cl((t-a)/(c['check']-a));sec=int(120*(1-k));
        if t<c['check']:
            x,y=77,176;v[y-2:y+50,x-2:x+118]=(18,16,24);v[y:y+48,x:x+116]=(10,26,30);txt(v,(x+58,y+25),f'{sec//60}:{sec%60:02d}',VT(48),(70,240,170),'mm')
        LB(v,t,a+.05,c['check']-.05,'EVERY 2 MIN','CHECK THE RHYTHM',None,GRN);LB(v,t,c['check'],g-.05,'STILL FLAT?','KEEP PUSHING',None,GRN);LB(v,t,g,c['now']-.04,'SHAKING?','THAT IS VF')
    elif t<c['chaos']:   # now shock
        a=c['now'];s=a+.42;im=CH.copy();q=t-s;dx,dy=shake(q);M_=heart(im,t,'fib' if t<s else 'still' if t<s+.5 else 'beat',0,int(dx),int(dy-(14*math.exp(-q*9) if q>=0 else 0)));
        if t<s:spark(im,M_,t)
        pads(im,1. if 0<=q<.25 else 0);shockfx(im,t,s);panel_ecg(im,t,lambda T:'fib' if T<s else 'flat' if T<s+.5 else 'n',t<s+.5);v,p=view(im,152+dx,262+dy,1.12);v=flash(v,q);LB(v,t,a+.02,c['chaos']-.04,'NOW','YOU SHOCK',None,BLU)
    else:                # rule card, then loop to the opening frame
        a=c['chaos'];b=c['quiet'];e=c['end'];im=CH.copy();im=(im*.55).astype(np.uint8);v=im[14:14+VH,15:15+VW].copy()
        for y0,md,t0,s1,s2,ac in((62,'fib',a,'CHAOS','SHOCK IT',BLU),(214,'flat',b,'SILENCE','PUSH',GRN)):
            if t<t0:continue
            u=ss(t,t0,t0+.14);hh=max(2,int(62*u));y=y0+(62-hh)//2;v[y-2:y+hh+2,14:256]=(150,164,172);v[y:y+hh,16:254]=(6,18,22)
            if u>.95:
                v[y0:y0+62:10,16:254]=(10,38,42);v[y0:y0+62,16:254:10]=(10,38,42);tr(v,18,y0+4,252,y0+58,t,lambda T:md,(255,80,92),24)
            f=VT(48);
            if t>t0+.1:txt(v,(20,y0+68),s1,VT(32),(200,210,214));
            if t>t0+(.42 if md=='fib' else .5):txt(v,(20,y0+94),s2,f,(120,200,255) if md=='fib' else (90,240,180),'la',(8,10,16))
        if t>b+.5:
            tm=np.zeros((H,W,3),np.uint8);hands(tm,push(t),.92);tm=np.roll(tm,int(lp(300,214,ss(t,b+.5,b+.75))),0);tm[:200]=0;z=tm[14:14+VH,15:15+VW];k=z.any(-1);v[k]=z[k]
        if t>e:
            w=ss(t,e,e+.3);im=CH.copy();heart(im,t,'beat');panel_ecg(im,t-DUR,lambda T:'n',False);v2,_=view(im,152,262,1.10);v=mosaic(v if w<.5 else v2,1-abs(2*w-1))
    for k in('film','look','vf','shock','but','hands','adr','every','now','chaos'):
        d=t-c[k]
        if -.10<d<.13:v=mosaic(v,1-abs(d)/(.10 if d<0 else .13))
    return v
def run(frame,N,argv,raw):
    if argv[1]=='still':
        out=[frame(float(x)) for x in argv[2:]]
        for j in range(0,len(out),7):
            r=out[j:j+7];r+=[r[0]*0]*(7-len(r));cv2.imwrite(f'st{j//7}.png',np.concatenate(r,1)[...,::-1])
    else:
        f=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{VW}x{VH}','-r','30','-i','-','-vf','scale=1080:1920:flags=neighbor','-c:v','libx264','-crf','15','-preset','veryfast','-tune','animation','-pix_fmt','yuv420p','tmp.'+raw],stdin=subprocess.PIPE)
        for i in range(N):f.stdin.write(frame(i/30).tobytes())
        f.stdin.close();print(f.wait());subprocess.run(['mv','tmp.'+raw,raw])
if __name__=='__main__':run(frame,N,sys.argv,'flat_raw.mp4')
