"""She stopped her steroid tablets: the adrenal kitchen went cold because meals were delivered."""
import sys;sys.path[:0]=['/home/claude/px/vid/coldkitchen','/home/claude/px']
from scen import *
import kit
C,DUR=cues('coldkitchen',dict(stop1=('that she stopped',0,-.05),four=('four days',0,-.10),cant=('she cant',0,-.05),why=('why',0,-.08),ster=('they were',0,-.10),year=('shed taken',0,-.10),above=('above each',0,-.10),sits=('sits a',0,-.04),adr=('the adrenal',0,-.10),kit=('like a kitchen',0,-.05),makes=('it makes',0,-.06),holds=('the hormone',0,-.10),every=('every day',0,-.10),down=('down the order',0,-.10),
 came=('then the tablets',0,-.10),meals=('meals',0,-.05),saw=('the brain saw',0,-.10),noord=('so it stopped',0,-.05),cold=('and the kitchen',0,-.10),now=('now the deliveries',0,-.12),stove=('and the stove',0,-.08),fever=('then she caught',0,-.10),body=('her body',0,-.10),none=('and there',0,-.10),vom=('shes vomiting',0,-.10),press=('her pressure',0,-.06),bug=('a stomach',0,-.10),ask=('ask what',0,-.10),emer=('this is an',0,-.10),
 dont=('dont wait',0,-.12),hydro=('hydrocortisone',0,-.10),mg=('100',0,-.05),mus=('into a muscle',0,-.08),vein=('or a vein',0,-.03),flu=('then fluids',0,-.12),fast=('fast',0,-.05),been=('been on',0,-.10),just=('dont just',0,-.05),come=('come down',0,-.08),doc=('with your doctor',0,-.10),warm=('so the kitchen',0,-.08),felt=('she felt well',0,-.10),that=('that was',0,-.08)),tail=1.0)
c=C;LOOP=DUR-.42
def L_(v,t,a,b,s1,s2='',col=GO,y=366):LB(v,t,(c[a] if isinstance(a,str) else a)+.02,(c[b] if isinstance(b,str) else b)-.04,s1,s2,None,col,y)
def lev(t):
    """cortisol, pressure 0..1 through the story"""
    co=.15+.65*ss(t,c['makes'],c['holds']);co=max(co,.80+.15*ss(t,c['meals'],c['saw']));co=lp(co,.05,ss(t,c['now']+.2,c['fever']+.2));co=lp(co,.78,ss(t,c['mg'],c['flu']))
    pr=.35+.40*ss(t,c['holds'],c['holds']+1.3);pr=lp(pr,.58,ss(t,c['stove'],c['body']));pr=lp(pr,.16,ss(t,c['vom'],c['bug']));pr=lp(pr,.36,ss(t,c['mus']+.3,c['flu']));pr=lp(pr,.74,ss(t,c['flu']+.2,c['been']))
    return co,pr
def gauges(v,t,y=25):
    if t<c['makes'] or t>=c['felt']:return
    u=ss(t,c['makes'],c['makes']+.2);y=int(lp(3,y,u));v[y-2:y+50,24:246]=INK;v[y:y+48,26:244]=(44,30,56);v[y:y+2,26:244]=(120,92,130)
    for j,(n,q) in enumerate(zip(('CORTISOL','PRESSURE'),lev(t))):
        yy=y+13+j*22;low=q<.30;co=(236,72,80) if low else (GO if j==0 else TE);txt(v,(32,yy),n,VT(32),(255,244,226) if not low else (255,150,150),'lm')
        for i in range(12):x=136+i*9;on=i<round(q*12);v[yy-5:yy+6,x:x+7]=co if on else (74,58,86);v[yy-5:yy-3,x:x+7]=np.clip(np.array(co)+44,0,255) if on else (92,74,104)
def num(v,t,a,n,s,y=82,col=GO):
    q=ss(t,a,a+.18)
    if q<=0:return
    w=12.4*len(s)+44;x=int(lp(-w,135-w/2,q));x1=int(x+w);x=max(x,1);v[y-2:y+30,max(0,x-2):x1+2]=INK;v[y:y+28,x:x1]=(246,238,218);v[y:y+28,x:x+28]=col;txt(v,(x+14,y+14),n,VT(32),INK,'mm');txt(v,(x+36,y+14),s,VT(32),INK,'lm')
def dial(v,x,y,r,q,t):
    cv2.circle(v,(x,y),r+4,INK,-1);cv2.circle(v,(x,y),r+2,(196,160,84),-1);cv2.circle(v,(x,y),r-2,INK,-1);cv2.circle(v,(x,y),r-3,(246,240,226),-1);cv2.ellipse(v,(x,y),(r-9,r-9),0,135,215,(226,60,72),5);cv2.ellipse(v,(x,y),(r-9,r-9),0,215,405,(70,176,150),5)
    for i in range(10):a=math.radians(135+270*i/9);cv2.line(v,(int(x+(r-14)*math.cos(a)),int(y+(r-14)*math.sin(a))),(int(x+(r-20)*math.cos(a)),int(y+(r-20)*math.sin(a))),INK,2)
    a=math.radians(135+270*q+1.5*math.sin(t*9));p=(int(x+(r-13)*math.cos(a)),int(y+(r-13)*math.sin(a)));cv2.line(v,(x,y),p,INK,5);cv2.line(v,(x,y),p,(220,40,56),2);cv2.circle(v,(x,y),6,INK,-1);cv2.circle(v,(x,y),3,(196,160,84),-1);txt(v,(x,y+r//2+4),'PRESSURE',SK,INK,'mm')
# ------------------------------------------------ more pictures
def joints(t):
    """her palm, tablet in it, sore finger joints glow"""
    im=BGP.copy();q=t-c['ster'];b=1.5*math.sin(t*2.3);X0,Y0,s=150,300+b,.80;w,h=330,600
    put(im,PM[0],PM[1],X0,Y0,s);jp=PALM['jp']
    for f in(2,3,4,5):
        for k in(1,2):
            if k<len(jp[f]):x,y=X0+(jp[f][k][0]-w/2)*s,Y0+(jp[f][k][1]-h/2)*s;u=ss(q,.75+.05*f,1.0+.05*f);glow(im,x,y,17+2*math.sin(t*7+f),(255,70,40),.75*u)
    x,y=X0-6*s,Y0+20*s;yy=lp(-60,y,ss(q,0,.24)**2)
    if q>.22:cv2.ellipse(im,(int(x)+4,int(y)+6),(30,16),0,0,360,(140,72,52),-1)
    spr(im,TBL[1],x,yy,.52);u=ss(q,.12,.36);box(im,lp(360,206,u),92+b,.60,lp(14,-5,u),0);return im
PM=(PALM['im'].copy(),PALM['m']);_i=PM[0].astype(int);_k=PM[1]&(_i[...,2]>_i[...,0]-6);_k[:380]=False;recol(PM[0],_k,DRS,1.1)
def year(t):
    """twelve pages, one tick each"""
    im=BGP.copy();q=t-c['year']
    for i in range(12):
        x,y=26+(i%3)*86,96+(i//3)*86;im[y+5:y+79,x+5:x+79]=(im[y+5:y+79,x+5:x+79]*.5).astype(np.uint8);im[y-1:y+75,x-1:x+77]=INK;im[y:y+74,x:x+76]=(250,242,226);im[y:y+18,x:x+76]=(178,48,70);im[y:y+2,x:x+76]=(226,104,116)
        for j in range(20):a,b=x+8+(j%5)*12,y+24+(j//5)*12;im[b:b+8,a:a+9]=(220,206,194)
        u=ss(q,.06+i*.072,.16+i*.072)
        if u>0:spr(im,TBS[1],x+38,y+48,lp(1.3,.66,u))
    return im
def vsec():
    """skin, fat, muscle and one vein, cut clean"""
    n=noise(H,W,9,3);n2=noise(H,W,2.5,5);im=BGT.copy();s=6*np.sin(X/52.)+2*n
    d=Y-(196+s);k=d>0;im[k]=ramp(np.clip(.60+.10*n+.05*n2-.004*d,0,.99),hx('5a2418 8c4630 b86c4c d89470 f0bc98 fcdcc0'),.8)[k];k=(d>0)&(d<4);im[k]=(120,60,44)
    d=Y-(222+s);r=np.random.default_rng(3);q=np.stack([r.random(170)*320-10,218+r.random(170)*92],1);D=np.full((H,W),1e9);D2=D.copy()
    for a,b in q:e=np.hypot(X-a,(Y-b)*1.1);m=e<D;D2=np.where(m,D,np.minimum(D2,e));D=np.where(m,e,D)
    k=(d>0);im[k]=ramp(np.clip(.30+.055*np.clip(D2-D,0,9)-.012*(X-X)+.04*n2,0,.99),hx('5a3408 94600e c89020 eabc48 fadc84 fff4c8'),.8)[k]
    d=Y-(306+s*.8);k=d>0;f=(d+3*np.sin(X/23.)+2*n)%17;im[k]=ramp(np.clip(.34+.032*np.minimum(f,17-f)+.10*np.sin(X*.7+n*4)*.6+.06*n2,0,.99),hx('3a0810 641018 921c26 bc3438 da5a50 f08c76 fcc0a4'),.8)[k];k=(d>0)&(d<4)|((d>0)&(f<1.6));im[k]=(52,8,18)
    return im
SEC=vsec();VY=lambda x:252+7*math.sin(x/40.)
def section(t):
    im=SEC.copy();yy=252+7*np.sin(X/40.);d=np.abs(Y-yy);k=(d<21)&(X>138+4*np.sin(Y*.5));im[k]=ramp(np.clip(.30+.022*(21-d)*0+.5*(1-np.abs((Y-yy)+8)/30),0,.99),hx('10204c 1e3c7c 3460ac 5c8cd0 98bcea d0e4fa'),.8)[k];k=(d<14)&(X>140);im[k]=ramp(np.clip(.4+.10*noise(H,W,6,4)-.012*(Y-yy),0,.99),hx('2c0618 540c26 7e1a34 a83048 c85060'),.8)[k];k=((np.abs(d-21)<1.2)|(np.abs(d-14)<.8))&(X>138);im[k]=(14,12,40)
    for i in range(9):g=np.random.default_rng(i);x=140+(g.random()*170+t*34)%170;spr(im,MI['rbc'][int(i+t*4)%8],x,VY(x)+g.uniform(-7,7),.40)
    q=t-c['mus'];u=ss(q,.0,.26);tip=(82,lp(150,352,u));mm=place(im,SYR['im'],SYR['m'],SYR['tip'],tip,-90,.62)
    if q>.26:
        r=26*min(1,(q-.26)*2.2)
        for i in range(26):g=np.random.default_rng(i);a=g.random()*6.28;z=math.sqrt(g.random())*r;bead(im,tip[0]+z*math.cos(a)*1.3,tip[1]+6+z*math.sin(a),2)
    q=t-c['vein']
    if q>-.05:
        u=ss(q,-.05,.20);an=-32;tx=lp(330,186,u);place(im,SYR['im'],SYR['m'],SYR['tip'],(tx,VY(186)-(tx-186)*.62),an,.56)
        if q>.2:
            for i in range(16):w=(q-.2)*1.1-i*.05;x=186-0+0+w*110;0<w and x<300 and bead(im,x,VY(x)+5*math.sin(i*2.3),2)
    return im
TB_=TUBE['im'].copy()
def tags(im):
    for n in('jar','jar2'):
        x0,y0=KIT['shelf']['pt'][n]
        for i in(-1,0,1):x,y=int(x0+i*65),int(y0+8);im[y-15:y+15,x-24:x+25]=INK;im[y-13:y+13,x-22:x+23]=(236,226,204);txt(im,(x,y-4),'CORTI',SK,INK,'mm');txt(im,(x,y+6),'SOL',SK,INK,'mm')
def tube(t):
    """the blood tube is pushed behind; the syringe goes first"""
    im=BGT.copy();q=t-c['dont'];h=t-c['hydro'];u=ss(q,0,.25);k=ss(h,-.02,.28);x=lp(lp(380,150,u),216,k);y=lp(236,196,k)+2*math.sin(t*3);s=lp(.95,.62,k);b=im.copy();put(b,TB_,TUBE['m'],x,y,s,lp(8,16,k));m=(b!=im).any(-1);shad(im,m,9,10,.6);im[m]=(b[m]*(1-.5*k)).astype(np.uint8)
    if h>-.02:
        a=SYR['im'];m2=SYR['m'];z=im.copy();w=lp(420,34,ss(h,0,.30));mm=place(z,a,m2,(210,45),(w+112,330+2*math.sin(t*3.4)),-34,.66);shad(im,mm,9,11,.55);im[mm]=z[mm]
    return im
BG_=BAG['bag'];LAB=BAG['lab']
def fluids(t):
    im=BGT.copy();q=t-c['flu'];oy=int(lp(-420,10,ss(q,0,.28)));m=np.roll(BAG['m'],10,0) if q>.28 else np.zeros((H,W),bool)
    y0=max(0,-oy);sh=H-abs(oy);a=np.zeros_like(im);mk=np.zeros((H,W),bool);bg=np.zeros((H,W),bool)
    if oy<0:a[:H+oy]=BAG['im'][-oy:];mk[:H+oy]=BAG['m'][-oy:];bg[:H+oy]=BG_[-oy:]
    else:a[oy:]=BAG['im'][:H-oy];mk[oy:]=BAG['m'][:H-oy];bg[oy:]=BG_[:H-oy]
    shad(im,mk,12,9,.55);im[mk]=a[mk];lv=lp(120,250,ss(q,.3,2.2))+oy;e=bg&(Y<lv)&~((np.abs(X-LAB[0])<58)&(np.abs(Y-LAB[1]-oy)<52));im[e]=(im[e]*.62+np.array([30,60,84])*.3).astype(np.uint8);e=bg&(np.abs(Y-lv-1.2*np.sin(X*.2+t*7))<1.2)&~((np.abs(X-LAB[0])<58)&(np.abs(Y-LAB[1]-oy)<52));im[e]=(240,252,255)
    txt(im,(int(LAB[0]),int(LAB[1]+oy)),'FLUIDS',VT(32),(24,64,92),'mm')
    for i in range(3):
        u=(t*4.2+i/3.)%1;x,y=BAG['cham'][0],BAG['cham'][1]+oy-26+44*u*u
        if q>.3:cv2.circle(im,(int(x),int(y)),4,(16,60,90),-1);cv2.circle(im,(int(x),int(y)),3,(170,230,250),-1);cv2.circle(im,(int(x)-1,int(y)-1),1,(255,255,255),-1)
    return im
# stairs: each step down holds a smaller tablet
def _stairs():
    im=BGP.copy()
    for i in range(5):
        x0,y0=(24+i*52 if i else 0),176+i*50
        for (a,b,c0,d,pal,z) in((x0,x0+300,y0,y0+16,'7a4218 b06a2c dc9a4c f8cc80 fff0c0',.62),(x0,x0+300,y0+16,H,'2a0e1c 4a1c2c 6e3038 944a44',.55)):
            k=(X>=a)&(Y>=b*0+c0)&(Y<d);im[k]=ramp(np.clip(z+.10*noise(H,W,5,i+2)-.0012*(Y-c0)+.06*np.sin(X*.13+i),0,.99),hx(pal),.8)[k]
        im[y0:y0+2,x0:]=(255,240,196);im[y0+16:y0+18,x0:]=(30,8,20);im[y0:,x0:x0+2]=(30,8,20)
    return im
STR=_stairs();SZ=(1.,.80,.60,.42,.26)
def stairs(t):
    im=STR.copy();q=t-c['come']
    for i in range(5):
        x,y=24+i*52+27,176+i*50
        if t<c['come']:
            if i:continue
            u=0
        else:u=q-i*.17
        if u<0:continue
        r=27*SZ[i];b=30*abs(math.sin(min(1,u/.17)*math.pi/2+math.pi/2)) if i else 0
        if t<c['come']:x+=1.5*math.sin(t*3)*0;  # waits on the top step
        cv2.ellipse(im,(int(x)+3,int(y)+3),(int(r),4),0,0,360,(120,64,30),-1);spr(im,TBL[1],x-(0 if u>.17 or not i else (1-u/.17)*50),y-r*.72-b-(0 if u>.17 or not i else (1-u/.17)*30),SZ[i]*.50*(1+.02*math.sin(t*4+i)))
    if c['just']-.05<t<c['come']+.1:                               # one straight drop, barred
        u=ss(t,c['just'],c['just']+.25);cv2.arrowedLine(im,(212,150),(212,int(lp(152,330,u))),INK,11,tipLength=.16);cv2.arrowedLine(im,(212,150),(212,int(lp(152,330,u))),(240,70,80),6,tipLength=.16)
        if t>c['just']+.32:cv2.circle(im,(212,240),34,INK,11);cv2.circle(im,(212,240),34,(255,240,230),6);cv2.line(im,(188,216),(236,264),INK,11);cv2.line(im,(188,216),(236,264),(255,240,230),6)
    return im
def bell(im,x,y,t,on):
    a=10*math.sin(t*34)*on;s=1.
    for i in(1,2):
        u=(t*1.4+i*.5)%1
        if on:cv2.ellipse(im,(int(x),int(y)),(int(54+44*u),int(54+44*u)),0,0,360,(255,150,90),2)
    S_=1.7;p=S_*np.array([[-24,18],[-20,2],[-15,-16],[-6,-26],[6,-26],[15,-16],[20,2],[24,18]],float);r=math.radians(a);R=np.array([[math.cos(r),-math.sin(r)],[math.sin(r),math.cos(r)]]);q=(p@R.T+[x,y]).round().astype(np.int32);k=R@np.array([10*math.sin(t*34+1),42]);cv2.circle(im,(int(x+k[0]),int(y+k[1])),11,INK,-1);cv2.circle(im,(int(x+k[0]),int(y+k[1])),9,(200,120,30),-1);cv2.polylines(im,[q],True,INK,5);cv2.fillPoly(im,[q],(226,150,36));q2=((p*[.35,.8]+[-12,0])@R.T+[x,y]).round().astype(np.int32);cv2.fillPoly(im,[q2],(255,216,110));q3=((S_*np.array([[-26,12],[26,12],[27,20],[-27,20]],float))@R.T+[x,y]).round().astype(np.int32);cv2.fillPoly(im,[q3],(178,100,22));cv2.polylines(im,[q3],True,INK,2)
def iris(v,z,k,t):
    """the gland opens and the lit kitchen grows out of it"""
    if k<=0:return
    R=lp(4,300,k**1.7);s=min(1.,.25+R/210.);b=view(kitchen('wide',t),150,262,1.6)[0];x,y=lp(z[0],135,k),lp(z[1],240,k);A=np.float32([[s,0,x-135*s],[0,s,y-240*s]]);w=cv2.warpAffine(b,A,(VW,VH),flags=0,borderValue=(70,34,20));yy,xx=np.mgrid[0:VH,0:VW];d=np.hypot(xx-x,yy-y);m=d<R;v[m]=w[m];v[(d>=R)&(d<R+4)]=(90,44,8);v[(d>=R+4)&(d<R+7)]=(255,226,140)
def frame(t):
    t=float(t)
    if t>=LOOP:t0=t-DUR+.0;im=binscene(0.,'hold',0.);v,p=view(im,*keys(t,[(LOOP,(150,250,1.30)),(DUR,(150,240,1.14))]));return cuts(v,t,C,['that'])
    if t<c['four']:                                                # the box goes in the bin
        im=binscene(t,'drop',0.);dx,dy=shake(t-.32,4);v,p=view(im,*keys(t,[(0,(150,240,1.14)),(.9,(150,262,1.22)),(c['stop1'],(150,290,1.42)),(c['four'],(150,322,1.75))]));v=np.roll(v,(int(dy),int(dx)),(0,1));L_(v,t,0.,'stop1','SHE FELT','SO WELL',GN,40);L_(v,t,'stop1','four','SO SHE STOPPED','HER TABLETS',RE,40)
    elif t<c['cant']+.42:                                          # legs fold, the jamb catches her
        a=c['four'];q=t-a;u=ss(q,.38,1.05);i=int(round(u*11));im=FALL[i]['im'] if q>.36 else FALL[0]['im'];dx,dy=shake(q-1.02,4);v,p=view(im,*keys(t,[(a,(150,250,1.14)),(a+.4,(152,262,1.18)),(c['cant']+.42,(176,342,1.70))]));v=np.roll(v,(int(dy),int(dx)),(0,1));L_(v,t,'four','cant','FOUR DAYS LATER','',GO,40);L_(v,t,'cant','why',"SHE CAN'T GET",'OFF THE FLOOR',RE,40)
    elif t<c['ster']:
        a=c['cant']+.42;im=FLO['f'][int(t*3)%3]['im'];v,p=view(im,*keys(t,[(a,(160,260,1.16)),(c['why'],(172,236,1.3)),(c['ster'],(196,196,2.0))]));L_(v,t,'cant','why',"SHE CAN'T GET",'OFF THE FLOOR',RE,40);L_(v,t,'why','ster','WHY?','',GO)
    elif t<c['year']:v,p=view(joints(t),*keys(t,[(c['ster'],(150,236,1.12)),(c['year'],(150,226,1.24))]));L_(v,t,'ster','year','STEROIDS','FOR HER JOINTS')
    elif t<c['above']:v,p=view(year(t),*keys(t,[(c['year'],(150,250,1.12)),(c['above'],(150,256,1.17))]));L_(v,t,'year','above','EVERY DAY','FOR A YEAR',GO,40)
    elif t<c['adr']-.12:                                           # travel in
        a=c['above'];im=body(t,ss(t,a+.5,a+.9));v,p=view(im,*keys(t,[(a,(150,250,1.12)),(a+.35,(150,262,1.16)),(c['sits'],(152,344,2.3)),(c['adr']-.1,(AL[0]-6,AL[1]+10,3.6))]));L_(v,t,'above','sits','ABOVE EACH KIDNEY','',GO,40);L_(v,t,'sits','adr','SITS A','SMALL GLAND')
    elif t<c['kit']+.40:
        a=c['adr']-.12;im,g=cap(t);v,p=view(im,*keys(t,[(a,(150,230,1.14)),(c['kit']-.2,(152,190,1.45)),(c['kit']+.40,(g[0],g[1],3.4))]));z=p(*g);k=ss(t,c['kit']-.22,c['kit']+.42);iris(v,z,k,t);L_(v,t,'adr','kit','THE ADRENAL','')
        L_(v,t,'kit','makes','LIKE A KITCHEN')
    elif t<c['holds']+.18:                                         # the lit kitchen
        a=c['kit']+.40;im=kitchen('wide',t,1.,1.,flow=ss(t,c['makes'],c['holds']));steam(im,'wide',t);beads(im,'wide',t,c['makes']-.15,12,9.);v,p=view(im,*keys(t,[(a,(150,262,1.6)),(c['makes']+.1,(150,256,1.12)),(c['holds']+.2,(168,268,1.36))]));gauges(v,t);L_(v,t,'kit','makes','LIKE A KITCHEN');L_(v,t,'makes','holds','IT MAKES','CORTISOL')
    elif t<c['every']:                                             # out through the hatch into the blood
        a=c['holds']+.18;im=kitchen('hatch',t,1.,.9,flow=1.4)
        for i in range(12):
            u=(t-a+.3-i*.13)/.7
            if 0<u<1:h=KIT['hatch']['pt']['hatch'];bead(im,lp(-10,h[0]-10+i%3*10,u),lp(300,h[1]+30,u)-90*math.sin(u*3.14),6)
        v,p=view(im,*keys(t,[(a,(140,290,1.14)),(c['every'],(176,318,1.4))]));gauges(v,t);L_(v,t,'holds','every','IT HOLDS UP YOUR','BLOOD PRESSURE',TE)
    elif t<c['down']:
        a=c['every'];im=head(t,1.,0.,a+.05);v,p=view(im,*keys(t,[(a,(150,210,1.14)),(c['down'],(140,236,1.42))]));gauges(v,t);L_(v,t,'every','down','EVERY DAY','THE BRAIN SENDS',GO)
    elif t<c['came']:
        a=c['down'];im=body(t,1.,a-.62);v,p=view(im,*keys(t,[(a,(150,214,1.5)),(c['came'],(150,346,1.9))]));gauges(v,t);L_(v,t,'down','came','DOWN THE ORDER','',GO)
    elif t<c['saw']:                                               # deliveries
        a=c['came'];im=kitchen('wide',t,1.,1.,flow=1.);steam(im,'wide',t,.7);boxes(im,t,a+.10);k=[a+.10+i*.19+.17 for i in range(8)];dy=sum(2.2*math.exp(-(t-x)*16)*math.cos((t-x)*50) for x in k if t>=x);v,p=view(im,*keys(t,[(a,(168,270,1.2)),(c['meals'],(196,320,1.52)),(c['saw'],(200,318,1.62))]));v=np.roll(v,int(round(dy)),0);gauges(v,t);L_(v,t,'came','meals','THEN THE','TABLETS CAME');L_(v,t,'meals','saw','MEALS, DELIVERED','')
    elif t<c['cold']:
        a=c['saw'];k=ss(t,c['noord'],c['noord']+.45);im=head(t,1-k,ss(t,a,a+.4),None,k);v,p=view(im,*keys(t,[(a,(140,260,1.16)),(c['noord'],(146,226,1.5)),(c['cold'],(PX+4,PY+22,2.3))]))
        if t>c['noord']:
            z=p(PX+34,PY+44);b=ss(t,c['noord'],c['noord']+.2);spv(v,SLIP,z[0],z[1],lp(1.9,1.15,b),-9);x,y=int(z[0]),int(z[1]);u=ss(t,c['noord']+.28,c['noord']+.46)
            if u>0:
                for w,cc in((9,INK),(5,(236,56,70))):cv2.line(v,(x-26,y-30),(int(x-26+52*u),int(y-30+60*u)),cc,w)
                u=ss(t,c['noord']+.44,c['noord']+.6)
                if u>0:
                    for w,cc in((9,INK),(5,(236,56,70))):cv2.line(v,(x+26,y-30),(int(x+26-52*u),int(y-30+60*u)),cc,w)
        gauges(v,t);L_(v,t,'saw','noord','THE BRAIN','SAW PLENTY');L_(v,t,'noord','cold','SO IT STOPPED','ORDERING',RE)
    elif t<c['now']:                                               # the flame dies, frost
        a=c['cold'];k=ss(t,a+.10,a+.75);im=kitchen('stove',t,1-.85*ss(t,a+.2,a+.9),1-k,ss(t,a+.45,c['now']+.2)*.72);v,p=view(im,*keys(t,[(a,(132,210,1.45)),(c['now'],(146,236,1.14))]));gauges(v,t);L_(v,t,'cold','now','AND THE KITCHEN','WENT COLD',IC)
    elif t<c['stove']:                                             # the pile leaves, still dark
        a=c['now'];im=kitchen('wide',t,.30,0.,.66,jars=lp(1,.35,ss(t,a+.2,c['stove'])),flow=lp(1,0,ss(t,a+.2,a+1.)));boxes(im,t,-9.,a+.32);v,p=view(im,*keys(t,[(a,(186,318,1.45)),(c['stove'],(150,268,1.14))]));gauges(v,t);L_(v,t,'now','stove','THE DELIVERIES','STOPPED',RE)
    elif t<c['fever']:
        a=c['stove'];im=kitchen('stove',t,.30,0.,.62);x,y=KIT['stove']['pt']['b1'];q=t-a
        for i in(0,1):                                             # the lighter clicks, nothing catches
            u=q-.22-i*.38;x_=x+(i*2-1)*26
            if 0<u<.16:
                for j in range(9):g=np.random.default_rng(j+i*20);r=60*u*5*g.random()*.5;w=g.random()*6.28;cv2.circle(im,(int(x_+r*math.cos(w)),int(y+r*math.sin(w)*.6)),1,(255,220,130),-1)
        v,p=view(im,*keys(t,[(a,(118,250,1.35)),(c['fever'],(118,238,1.85))]));gauges(v,t);L_(v,t,'stove','fever','AND THE STOVE','IS OUT',IC)
    elif t<c['body']:
        a=c['fever'];im=face(t,1.,.9);v,p=view(im,*keys(t,[(a,(150,236,1.12)),(c['body'],(146,220,1.34))]));thermo(v,lp(320,232,ss(t,a,a+.2)),232,lp(.25,.90,ss(t,a+.2,c['body']-.1)),t);gauges(v,t);L_(v,t,'fever','body','THEN A FEVER','',RE)
    elif t<c['none']:                                              # alarm in a dark kitchen
        a=c['body'];im=kitchen('hatch',t,.24,0.,.6,flow=0.);x,y=KIT['hatch']['pt']['rail'];g=.5+.3*math.sin((t-a)*5);d=np.hypot(X-150,Y-160)/230;m=(d<1)&(BB<.8*g*(1-d));im[m]=np.clip(im[m]*.7+np.array([190,46,30])*.42,0,255).astype(np.uint8);bell(im,146,166,t,1)
        v,p=view(im,*keys(t,[(a,(150,240,1.14)),(c['none'],(148,212,1.45))]));gauges(v,t);L_(v,t,'body','none','HER BODY CALLS','FOR MORE',RE)
    elif t<c['vom']:
        a=c['none'];im=kitchen('shelf',t,.55,0.,.42,jars=0.);tags(im);v,p=view(im,*keys(t,[(a,(150,250,1.18)),(c['vom'],(150,172,1.5))]));gauges(v,t);L_(v,t,'none','vom','THERE WAS NONE','',RE)
    elif t<c['press']:im=FLO['s'][int(t*4)%3]['im'];v,p=view(im,*keys(t,[(c['vom'],(150,250,1.14)),(c['press'],(146,268,1.26))]));gauges(v,t);L_(v,t,'vom','press',"SHE'S VOMITING",'',RE)
    elif t<c['bug']:
        a=c['press'];im=FLO['h'][int(t*3)%3]['im'];v,p=view(im,*keys(t,[(a,(150,250,1.14)),(c['bug'],(160,236,1.30))]));dial(v,72,int(lp(-60,132,ss(t,a,a+.22))),50,lp(.62,.10,ss(t,a+.25,c['bug']-.1)),t);gauges(v,t);L_(v,t,'press','bug','HER PRESSURE','IS DROPPING',RE)
    elif t<c['ask']:
        a=c['bug'];im=face(t,1.,.4,BGT);v,p=view(im,*keys(t,[(a,(150,200,1.2)),(c['ask'],(150,214,1.32))]));gauges(v,t);z=card(v,ss(t,a+.02,a+.2),"IT'S JUST A",'STOMACH BUG',290)
        if z is not None:cross(v,ss(t,c['ask']-.42,c['ask']-.12),*z)
    elif t<c['emer']:
        a=c['ask'];im=binscene(t,'in');glow(im,150,268,78,(255,210,120),.5*(.7+.3*math.sin(t*6)));box(im,150,316,.52,-58);spr(im,BIF,150,372,1.18);v,p=view(im,*keys(t,[(a,(150,270,1.2)),(c['emer'],(150,296,1.9))]));gauges(v,t);L_(v,t,'ask','emer','ASK WHAT','SHE STOPPED')
    elif t<c['dont']:im=FLO['f'][int(t*3)%3]['im'];v,p=view(im,*keys(t,[(c['emer'],(196,206,1.9)),(c['dont'],(156,252,1.14))]));v=edge(v,(226,44,60));gauges(v,t);L_(v,t,'emer','dont','THIS IS','AN EMERGENCY',RE)
    elif t<c['mus']:
        a=c['dont'];im=tube(t);v,p=view(im,*keys(t,[(a,(150,236,1.12)),(c['hydro'],(150,240,1.2)),(c['mus'],(150,262,1.14))]));gauges(v,t);L_(v,t,'dont','hydro',"DON'T WAIT FOR",'A BLOOD TEST',RE);num(v,t,c['hydro'],'1','HYDROCORTISONE');L_(v,t,'hydro','mg','FIRST');L_(v,t,'mg','mus','100 MILLIGRAMS')
    elif t<c['flu']:
        v,p=view(section(t),*keys(t,[(c['mus'],(140,262,1.14)),(c['vein'],(150,262,1.18)),(c['flu'],(162,260,1.3))]));gauges(v,t);num(v,t,-9,'1','HYDROCORTISONE');L_(v,t,'mus','vein','INTO A MUSCLE','',GO,384);L_(v,t,'vein','flu','OR A VEIN','',(120,170,240),384)
    elif t<c['been']:
        v,p=view(fluids(t),*keys(t,[(c['flu'],(150,250,1.14)),(c['been'],(150,262,1.3))]));gauges(v,t);num(v,t,c['flu']+.05,'2','FLUIDS',82,TE);L_(v,t,'fast','been','FAST','',TE)
    elif t<c['doc']:
        a=c['been'];v,p=view(stairs(t),*keys(t,[(a,(100,206,1.7)),(c['just'],(142,240,1.16)),(c['come'],(144,256,1.12)),(c['doc'],(160,276,1.2))]));gauges(v,t);L_(v,t,'been','just','ON STEROIDS','FOR WEEKS?');L_(v,t,'just','come',"DON'T JUST STOP",'',RE);L_(v,t,'come','doc','COME DOWN','SLOWLY',GN,384)
    elif t<c['warm']:im=DOC[int(t*3)%3]['im'];v,p=view(im,*keys(t,[(c['doc'],(150,262,1.14)),(c['warm'],(168,236,1.32))]));gauges(v,t);L_(v,t,'doc','warm','WITH YOUR DOCTOR','',GN)
    elif t<c['felt']:
        a=c['warm'];k=ss(t,a+.05,a+.95);im=kitchen('stove',t,lp(.15,1,k),k,lp(.85,0,ss(t,a+.1,a+.9)));k>.5 and steam(im,'stove',t,(k-.5)*1.6);v,p=view(im,*keys(t,[(a,(150,236,1.14)),(c['felt'],(128,222,1.38))]));gauges(v,t);L_(v,t,'warm','felt','SO THE KITCHEN','CAN WARM UP')
    elif t<c['that']:im=STA[int(t*3)%3]['im'];v,p=view(im,*keys(t,[(c['felt'],(150,262,1.14)),(c['that'],(140,200,1.6))]));L_(v,t,'felt','that','SHE FELT WELL','',GN)
    else:im=binscene(lp(t,0,ss(t,LOOP-.3,LOOP)),'hold',0.);v,p=view(im,*keys(t,[(c['that'],(150,200,1.65)),(LOOP,(150,250,1.30))]));L_(v,t,'that',LOOP-.02,'THAT WAS THE','DELIVERY TALKING',GO,382)
    return cuts(v,t,C,['four','ster','year','above','every','down','came','saw','cold','now','stove','fever','body','none','vom','press','bug','ask','emer','dont','mus','flu','been','doc','warm','felt','that'])
def spv(v,S,x,y,sc,rot):
    a,m=S;h,w=m.shape;A=cv2.getRotationMatrix2D((w/2,h/2),-rot,sc);A[0,2]+=x-w/2;A[1,2]+=y-h/2;aa=cv2.warpAffine(a,A,(VW,VH),flags=0);mm=cv2.warpAffine(m.astype(np.uint8),A,(VW,VH),flags=0)>0;v[mm]=aa[mm]
if __name__=='__main__':main('coldkitchen',frame,DUR,sys.argv)
