import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
import kit
sys.path.insert(0,'/home/claude/px/vid/brothercall');import facepe as FP
BR='/home/claude/px/vid/brothercall/'
C,DUR=cues('brothercall',dict(im=('im her',0,-.05),how=('how is she',0,-.05),why=('why cant',0,-.08),feel=('it feels',0,-.06),what=('but whats',0,-.05),bel=('belongs',0,-.03),look=('now look',0,-.06),see=('you cant see',0,-.05),bro=('he may be',0,-.05),boss=('he may be',1,-.05),one=('he may be',2,-.05),hid=('hiding',0,-.05),really=('and if',0,-.06),adult=('shes an',0,-.04),being=('being family',0,-.04),dopen=('open the',0,.0),she=('she does',0,-.08),say=('you could',0,-.06),dont=('dont worry',0,-.03),kind=('it sounds',0,-.05),then=('but then',0,-.06),here=('shes here',0,-.02),back=('you cant take',0,-.10),try_=('try this',0,-.06),disc=('i cant discuss',0,-.05),wo=('without',0,-.03),but2=('but i can',0,-.06),name=('name and',0,.0),numb=('number',0,.0),walk=('then walk',0,-.06),bed=('bed and',0,-.15),ask=('and ask',0,-.02),ifs=('ask her',0,.04),yes=('yes',0,.13),write=('write it',0,.06),call=('and call',0,-.02),law=('the law',0,-.05),few=('few',0,-.03),wor=('a worried',0,-.06),isnt=('isnt one',0,-.03),again=('the phone rings',1,-.06),how2=('how is she',1,-.05),thats=('thats her',0,-.05)),tail=1.0)
c=C
pk=lambda n:pickle.load(open(BR+'a/'+n+'.pkl','rb'))
DE,FA_,FI,LO,HS,PA,HN,SI,WA,HL=[pk(n) for n in('desk','face','file','lock','hs','pad','hand','sil','ward','hall')]
X,Y=X_,Y_;TL=np.tile(B8+.5,(66,90))[:H,:720];INK=(12,8,20)
def stamp(im,s,x,y,sc=1.,al=1.,fl=False,rot=0.,out=False,piv=None):
    a,m=(s['im'],s['m']) if isinstance(s,dict) else s
    if fl:a,m=a[:,::-1],m[:,::-1]
    h,w=m.shape;px,py=(w/2,h/2) if piv is None else piv
    A=cv2.getRotationMatrix2D((px,py),rot,sc);A[0,2]+=x-px;A[1,2]+=y-py;S=(im.shape[1],im.shape[0]);aa=cv2.warpAffine(a,A,S,flags=0);mm=cv2.warpAffine(m.astype(np.uint8),A,S,flags=0)
    if out:im[cv2.dilate(mm,np.ones((3,3),np.uint8))>0]=INK
    mm=mm>0
    if al<1:mm&=TL[:im.shape[0],:im.shape[1]]<al
    im[mm]=aa[mm];return mm
def warp(im,tex,quad,m0=None):
    h,w=tex.shape[:2];A=cv2.getPerspectiveTransform(np.float32([(0,0),(w,0),(w,h),(0,h)]),np.float32(quad));S=(im.shape[1],im.shape[0]);a=cv2.warpPerspective(tex,A,S,flags=0);m=cv2.warpPerspective(np.ones((h,w),np.uint8) if m0 is None else m0.astype(np.uint8),A,S,flags=0)>0;im[m]=a[m]
def motes(im,t,col=(255,226,160),n=14,box=(0,0,300,520)):
    x0,y0,x1,y1=box
    for i in range(n):x=int(x0+(i*47+9*math.sin(t*.7+i)+t*6)%(x1-x0));y=int(y0+(i*83-t*9)%(y1-y0));im[y,x]=col
def glow(im,x,y,r,col,k):
    g=np.clip(1-np.hypot(X-x,Y-y)/r,0,1);q=TL[:H,:W]<g*k;im[q]=np.clip(im[q].astype(int)+col,0,255)
def arcs(im,x,y,t,a0,a1,col=(255,236,190),r=60,n=3,v=1.5):
    for i in range(n):
        p=(t*v+i/n)%1;R=int(8+r*p)
        if p<.86:cv2.ellipse(im,(int(x),int(y)),(R,R),0,a0,a1,INK,4);cv2.ellipse(im,(int(x),int(y)),(R,R),0,a0,a1,col,2 if p<.6 else 1)
# ---------------------------------------------------------------- score: always in the same corner
def lockst(t):
    if t<.30:return 1
    if c['yes']<=t<c['law']:return 1
    if c['again']<=t<c['again']+.62:return 1
    return 0
LT=[.30,c['yes'],c['law'],c['again']+.62]
def score(v,t):
    op=lockst(t);x,y,w,h=12,26,90,42;q=min([t-a for a in LT if t>=a] or [9]);dy=int(round(4*math.exp(-q*9)*math.sin(q*50))) if q<.6 else 0
    if c['being']<t<c['she']:dy=int(round(2*math.sin(t*70)*(1 if (t-c['dopen'])%9<.35 and t>c['dopen'] else 0)))
    y+=dy;col=(70,230,160) if op else (255,196,70);v[y+3:y+h+3,x+3:x+w+3]=(4,6,10);v[y-1:y+h+1,x-1:x+w+1]=(8,8,14);v[y:y+h,x:x+w]=(12,30,34);v[y:y+2,x:x+w]=col
    lx,ly=x+15,y+24;k=(14,10,20)
    if op:cv2.ellipse(v,(lx+7,ly-5),(6,7),0,180,360,col,2);cv2.line(v,(lx+1,ly-5),(lx+1,ly-1),col,2)
    else:cv2.ellipse(v,(lx,ly-3),(6,7),0,180,360,col,2);cv2.line(v,(lx-6,ly-4),(lx-6,ly),col,2);cv2.line(v,(lx+6,ly-4),(lx+6,ly),col,2)
    v[ly-1:ly+10,lx-9:lx+10]=col;v[ly+2:ly+7,lx-1:lx+2]=k
    txt(v,(x+31,y+6),'HER FILE',SK,(150,206,200));txt(v,(x+w-7,y+h//2+7),'OPEN' if op else 'SHUT',VT(32),col,'rm')
def lb(v,t,a,b,s1,s2='',ptr=None,acc=RED,y=366):LB(v,t,a,b,s1,s2,ptr,acc,y)
# ---------------------------------------------------------------- desk
FPT=DE['pt']
def steam(im,t):
    for i in range(16):
        p=(t*.42+i/16)%1;x=int(275+5*math.sin(p*7+i*.4+t));y=int(385-46*p)
        if TL[y%64,x%64]>p:im[y:y+2,x:x+1]=(196,214,222)
def ringing(t,a,b):return a<=t<b and ((t-a)%1.02)<.72
def desk(t,s,ring=False,arc=False):
    im=s['im'].copy();r=np.random.default_rng(int(t*3))
    for i in range(5):x,y=int(r.integers(4,112)),int(r.integers(4,55));im[y,x]=(255,255,240) if im[y,x].sum()>400 else im[y,x]
    steam(im,t);motes(im,t,(255,220,140),9,(200,300,300,420))
    if ring:
        px,py=FPT['phone']
        for sg in(-1,1):arcs(im,px+sg*52,py,t,(-48 if sg>0 else 132),(48 if sg>0 else 228),(255,206,96),34,2,3.2)
    if arc:arcs(im,107,90,t,150,260,(255,236,190),40,3,1.3)
    return im
def hook(t):
    if t<.33:s=DE['cov'][int(np.searchsorted((.09,.17,.24,.29),t,'right'))];r=True
    elif t<1.20:r=True;s=(DE['ring'][0],DE['rest'],DE['ring'][1],DE['rest'])[int(t*30)//2%4]
    else:k=(t-1.20)/.36;s=DE['lift'][min(5,int(k*6))] if k<1 else DE['lift'][5];r=False
    return desk(t,s,r,t>1.6)
OK_=(150,264,1.12)
def desk_cam(t):
    a=.018*max(0,1-t*3);return keys(t,[(0.,OK_),(.45,OK_),(1.1,(146,270,1.16)),(1.62,(148,250,1.12)),(c['how']-.1,(148,240,1.16)),(c['why'],(140,170,1.7))])
def finale(t):
    a=c['again'];q=t-a;e=DUR-.30
    if t>=e:s=(DE['restc'][0],DE['restc'][1],DE['cov'][1],DE['cov'][0])[min(3,int((t-e)/.30*4))];r=True
    elif q<.62:s=DE['cov'][0 if q<.40 else 1 if q<.46 else 2 if q<.52 else 3 if q<.57 else 4];r=True
    else:
        r=ringing(t,a,c['how2']) or t>DUR-.75;s=(DE['ring'][0],DE['rest'],DE['ring'][1],DE['rest'])[int(t*30)//2%4] if r else DE['rest']
    return desk(t,s,r)
# ---------------------------------------------------------------- faces
def _bgf(x0,dk):
    a=HL['bg']['im'][:,x0:x0+300];a=cv2.resize(a[60:320,60:210],(W,H),interpolation=0);return (a*np.array(dk)).astype(np.uint8)
BGN=_bgf(120,(.60,.62,.70));BGP=_bgf(330,(.46,.50,.66))
NT=dict(N=(.84,.86,.96),P=(.86,.82,.96))
WARM=np.clip((X-120)/220,0,1)*np.clip((Y-80)/300,0,1)
def face(im,who,t,q=0.,nd=0,x=0,y=0,sc=1.,**k):
    S=FA_[who];i=4+min(3,nd-1) if nd>0 else int(np.argmin([abs(q-a) for a in(0,.35,.7,1.)]));f=S[i]
    if ((t+.9)%2.9)<.12:k['o']=.05
    a=FP.paint(f['im'],f['P'],f['face'],**k)
    if q>.05 and not nd:
        P=f['P'];u=(P[...,0]+.0075)/.0215;v=P[...,1]-.6985;h=np.clip(1-np.abs(u)**2.4,0,1)**.7;m=f['face']&(P[...,2]>-.04)&(np.abs(u)<1);o=m&(v<.0014*h)&(v>-.0125*q*h);a[o]=(58,12,22);tt=o&(v>-.0040*h)&(np.abs(u)<.80);a[tt]=(244,236,224);l=m&(v<=-.0125*q*h)&(v>-(.0125*q+.0072)*h);a[l]=(a[l]*.4+np.array([196,84,84])*.6).astype(np.uint8)
    a=a.astype(float)*np.array(NT[who]);w=(TL[:H,:W]<WARM*.9);a[w]=a[w]*np.array([1.12,1.0,.84]);return stamp(im,(np.clip(a,0,255).astype(np.uint8),f['m']),150+x,260+y,sc,out=True)
def nurse(t,q=0.,hx_=0,**k):
    im=BGN.copy();b=1.6*math.sin(t*2.2);face(im,'N',t,q,x=8,y=22+b,sc=1.0,**k);stamp(im,HS['ear'],44+hx_,232+b+math.sin(t*3)*.8,1.12,rot=6,out=True)
    e=bez([(66+hx_,330+b),(60,420),(20,470),(-10,540)],70);cord2(im,e,7);return im
def talk(t,a,b):return 0 if not a<t<b else (.35,.7,0,.35,.7,.35)[int(t*9)%6]
# ---------------------------------------------------------------- cord drawn as a coil along a path
CR=hx('30040c 5c0a14 8c1420 bc2430 e04848 f88a7a ffd0bc')
def cord2(im,P,R=9,ph=0.,step=.50,w=5):
    P=np.asarray(P,float);d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];n=int(d[-1]/(R*1.25)*16);s=np.linspace(0,d[-1],n);C_=np.stack([np.interp(s,d,P[:,i]) for i in(0,1)],1);T=np.gradient(C_,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9;N=np.stack([-T[:,1],T[:,0]],1);a=np.arange(n)/16*2*np.pi+ph;Q=C_+N*(R*np.cos(a))[:,None]+T*(R*.42*np.sin(a))[:,None];fr=np.sin(a)
    q=np.round(Q).astype(int)
    for pas in(0,1):
        for i in range(n-1):
            if (fr[i]>0)==(pas==1):cv2.line(im,tuple(map(int,q[i])),tuple(map(int,q[i+1])),INK,w+2)
        for i in range(n-1):
            if (fr[i]>0)==(pas==1):v=.30+.30*fr[i]-.25*math.cos(a[i])*N[i,1];p=tuple(map(int,q[i]));r=tuple(map(int,q[i+1]));cv2.line(im,p,r,tuple(int(z) for z in CR[int(cl(v,0,.99)*6)]),w);(v>.5) and cv2.line(im,(p[0]-1,p[1]-1),(r[0]-1,r[1]-1),tuple(int(z) for z in CR[int(cl(v+.25,0,.99)*7)]),1)
# ---------------------------------------------------------------- the file
def tex(w,h,bg=(248,242,224)):a=np.zeros((h,w,3),np.uint8);a[:]=bg;return a
_s=tex(130,46,(40,110,160));_s[3:43,3:127]=(222,240,248);txt(_s,(65,23),'HOSPITAL',VT(32),(20,60,110),'mm')
_h=tex(130,46);cv2.circle(_h,(26,20),12,(200,70,128),-1);cv2.ellipse(_h,(26,46),(20,18),0,180,360,(200,70,128),-1);cv2.ellipse(_h,(26,21),(7,8),0,0,360,(170,106,74),-1);txt(_h,(54,6),'HERS',VT(32),(120,30,80))
def lifile(t):
    im=FI['shut']['im'].copy();pq=np.array(FI['plate']);a=c['what'];k=ss(t,a+.05,a+.55)
    if k>0:warp(im,_h,pq)
    if k<1:
        q=pq.copy();ce=q.mean(0);R=math.radians(-58*k);r=(q-ce)*(1+.7*k);q=np.stack([r[:,0]*math.cos(R)-r[:,1]*math.sin(R),r[:,0]*math.sin(R)+r[:,1]*math.cos(R)],1)+ce+np.array([60*k,330*k*k-70*math.sin(math.pi*min(1,k*1.3))*(k<.8)])
        if k>0:
            z=im.copy();cv2.fillPoly(z,[(q+[6,9]).astype(np.int32)],(20,14,40));im=(im//2+z//2)
        warp(im,_s,q)
    if t>c['bel']:
        for i in range(3):
            p=(t-c['bel'])*1.3-i*.22
            if 0<p<1:cv2.ellipse(im,(int(pq[:,0].mean()),int(pq[:,1].mean())),(int(50+90*p),int(20+60*p)),-8,0,360,(255,170,205) if p<.6 else (190,110,160),2)
    motes(im,t);return im
# ---------------------------------------------------------------- inside the line
_R=np.hypot(X-150,(Y-262)*1.0)+1e-3;_TH=np.arctan2(Y-262,X-150)
TUN=hx('08020a 1c0410 380a1a 621226 921e30 c03840 e86a58 ffb490')
def tunnel(t,sp=9.,dark=0.,lit=(1,1,1)):
    cx,cy=150+10*math.sin(t*1.7),262+8*math.cos(t*1.3);R=np.hypot(X-cx,Y-cy)+1e-3;th=np.arctan2(Y-cy,X-cx);z=330./R;u=z*2.2+t*sp-th/(2*np.pi)*1.;f=u-np.floor(u);r=np.clip(1-((f-.45)/.40)**2,0,1)**.5;v=(.12+.75*r*(.55+.45*np.sin(th+2.2))+.22*np.clip(1-((f-.30)/.08)**2,0,1)*r)*np.clip((R-16)/150,0,1)**.62*(1-dark);return (ramp(np.clip(v,0,.99),TUN,.9)*np.array(lit)).astype(np.uint8)
def dive(t):
    a=c['look'];q=(t-a)/1.05
    if q<1:
        s=1.0*math.exp(3.4*max(0,q-.18)/.82);im=np.zeros((H,W,3),np.uint8);im[:]=BGN//3;cx,cy=HS['cupc'];stamp(im,HS['cup'],lp(150,150,q),262,s,rot=-14*(1-q),piv=(float(cx),float(cy)))
        if s>4:m=np.hypot(X-150,Y-262)<9*s*.98*1.0;z=tunnel(t);im[m]=z[m]
        return im
    return tunnel(t,dark=.0)
SHAD={}
def sil(t,k,rim,bg,x=0,y=0,sc=1.,lit=1.):
    s=SI[k];key=(k,)
    if key not in SHAD:
        m=s['m'];g=np.clip(s['v'],0,1);n=s['name'];hr=np.isin(n,['hair','brow']);r=np.clip((s['r0']+s['r1'])*1.9,0,1)*np.clip(1.2-s['nz'],0,1);r[hr]*=.25;SHAD[key]=(m,g,r,n)
    m,g,r,n=SHAD[key];a=np.zeros((H,W,3));a[:]=np.array((8,8,18))*(.6+1.1*g[...,None]);rr=np.floor(np.clip(r*lit,0,1)*5+TL[:H,:W]*.9)/5;a+=rr[...,None]*np.array(rim)
    for nm,col in(('flow',(150,40,84)),('wrap',(110,96,84)),('stem',(20,70,56)),('tie',(170,34,44)),('phone',(110,130,160))):
        q=n==nm;a[q]=a[q]*.5+np.array(col)*(.35+.8*g[q])[...,None]
    return stamp(bg,(np.clip(a,0,255).astype(np.uint8),m),150+x,268+y,sc)
def bgglow(t,pal,x=150,y=210,r=130,sp=.6):
    v=.10+.80*np.exp(-(((X-x)**2+(Y-y)**2)/(2*(r*.55)**2)))+.03*np.sin(np.hypot(X-x,Y-y)/9-t*4);im=ramp(np.clip(v,0,.99),hx(pal),.9);R=_R/330.;z=tunnel(t,2.2);k=TL[:H,:W]<np.clip((_R-165)/110,0,1);im[k]=(z[k]*.55).astype(np.uint8);return im
def who(t):
    if t<c['boss']:im=bgglow(t,'0a0408 2a1008 542008 8a3c0c c06a1c eea040 ffd484',150,190,170);sil(t,'bro',(255,176,80),im,-16+2*math.sin(t*2),1.5*math.sin(t*3))
    elif t<c['one']:im=bgglow(t,'04060e 081626 0c2c46 124c70 2478a0 54acd0 a4e0f4',150,190,170);sil(t,'boss',(110,206,255),im,2*math.sin(t*2),1.5*math.sin(t*3))
    else:
        im=np.zeros((H,W,3),np.uint8);im[:]=(ramp(np.clip(.16+.10*noise1,0,.99),hx('050308 0c0610 180a18 281020'),.9));x0,x1,y0=74,226,96;u=np.clip((Y-y0)/400,0,1);d=(X>x0)&(X<x1)&(Y>y0);im[d]=ramp(np.clip(.92-.42*u-.25*np.abs(X-150)/76,0,.99),hx('1c040a 440812 7a101c b0202a dc4438 f88050'),.9)[d]
        for w,col in((8,(18,8,14)),(4,(92,34,38))):cv2.rectangle(im,(x0-4,y0-4),(x1+4,560),col,w)
        sil(t,'still',(255,80,60),im,0,8+.8*math.sin(t*1.6))
    return im
noise1=noise(H,W,14,5)
# ---------------------------------------------------------------- the lock and two keys
HO=np.array(LO['hole']);_ym=lambda s:np.argwhere(s['m'])
FT=_ym(LO['her']);HB=(float(FT[:,1].mean()+14),float(FT[:,0].min()+26))
def lockbg(op=False):return LO['unl' if op else 'shut']['im'].copy()
def shadow(im,s,dx,dy,sx,sy):
    A=np.float32([[1,0,dx+sx],[0,1,dy+sy]]);m=cv2.warpAffine(s['m'].astype(np.uint8),A,(W,H),flags=0)>0;im[m]=(im[m]*.55).astype(np.uint8)
def put2(im,s,dx,dy):
    A=np.float32([[1,0,dx],[0,1,dy]]);a=cv2.warpAffine(s['im'],A,(W,H),flags=0);m=cv2.warpAffine(s['m'].astype(np.uint8),A,(W,H),flags=0)>0;im[m]=a[m]
def hkey(im,dx,dy,hand=True):
    """her key, her hand"""
    shadow(im,LO['her'],dx,dy,-10,22);put2(im,LO['her'],dx,dy)
    if hand:h=HN['key'];a=h['J'][1][-1];b=h['J'][2][-1];stamp(im,h,HB[0]+dx+4,HB[1]+dy+2,.62,rot=20,out=True,piv=((a[0]+b[0])/2-2,(a[1]+b[1])/2))
def keys2(t):
    im=lockbg();a=c['really']
    if t<c['she']+.10:
        inn=ss(t,a+.12,a+.62);dy=-170*(1-inn);dx=40*(1-inn);j=0
        for b in(a+.70,c['adult']+.1,c['adult']+.42,c['being']+.12,c['being']+.44):
            q=t-b
            if 0<=q<.26:dy+=-9*math.sin(math.pi*q/.26);dx+=2.2*math.sin(q*75)
        o=ss(t,c['dopen']-.05,c['dopen']+.55);dx+=150*o;dy+=-60*math.sin(math.pi*min(1,o*1.1))+330*o*o;shadow(im,LO['fam'],dx,dy,-10,22);put2(im,LO['fam'],dx,dy)
        for b in(a+.70,c['adult']+.1,c['being']+.12,c['dopen']):
            q=t-b
            if .0<=q<.18:
                for i in range(7):an=i*.9+.3;r0,r1=10+90*q,18+150*q;cv2.line(im,(int(HO[0]+r0*math.cos(an)),int(HO[1]+r0*math.sin(an))),(int(HO[0]+r1*math.cos(an)),int(HO[1]+r1*math.sin(an))),(255,244,190),2)
    else:
        k=ss(t,c['she']+.02,c['she']+.42);hkey(im,170*(1-k)+1.5*math.sin(t*4),-90*(1-k)-26-2*math.sin(t*3))
        if k>.9:glow(im,HO[0],HO[1],70,(60,44,10),.5+.2*math.sin(t*7))
    motes(im,t);return im
def unlock(t):
    a=c['yes']-.42;k=ss(t,a,a+.26);op=t>=c['yes'];im=lockbg(op);hkey(im,60*(1-k),-60*(1-k)+ (2 if op else 0));q=t-c['yes']
    if q>=0:
        for i in range(12):
            an=i*math.pi/6;r0,r1=14+150*q,24+230*q
            if q<.3:cv2.line(im,(int(HO[0]+r0*math.cos(an)),int(HO[1]+r0*math.sin(an))),(int(HO[0]+r1*math.cos(an)),int(HO[1]+r1*math.sin(an))),(170,255,200),2)
    return im
# ---------------------------------------------------------------- kind words down the cord
WORDS="SHE'S DOING WELL"
CP=bez([(-30,120),(30,190),(60,262),(130,262),(210,262),(236,200),(192,172)],160);CL_=np.r_[0,np.cumsum(np.hypot(*np.diff(CP,axis=0).T))]
_cb=[None]
def cordbg():
    if _cb[0] is None:
        v=.55-.62*np.clip((X*.7+Y*.35)/330,0,1)+.05*noise1;im=ramp(np.clip(v,0,.99),hx('04060c 07101a 0a1e2a 0e323c 185050 2c7468 58a08a'),.9);_cb[0]=im
    return _cb[0].copy()
_cl=[None]
def leak(t):
    a=c['then'];im=cordbg();k=ss(t,c['here'],c['here']+.35)
    if k>0:glow(im,214,190,int(60+120*k),(70,14,10),.75*k)
    sil(t,'bro' if t<c['here'] else 'still',(255,80,60) if t>=c['here'] else (90,110,150),im,72,86+math.sin(t*2),.80,.55+.75*k)
    if _cl[0] is None:
        L=np.zeros((H,W,3),np.uint8);L[:]=(255,0,255);cord2(L,CP,9,0);_cl[0]=(L,~(L==np.array([255,0,255])).all(-1))
    im[_cl[0][1]]=_cl[0][0][_cl[0][1]];sp=(t-a)*330+30
    for i,ch in enumerate(WORDS):
        s=sp-(len(WORDS)-1-i)*17
        if ch==' ' or s<4 or s>CL_[-1]:continue
        x,y=np.interp(s,CL_,CP[:,0]),np.interp(s,CL_,CP[:,1]);y+=3*math.sin(t*20+i);x,y=int(x),int(y)
        cv2.rectangle(im,(x-9,y-12),(x+9,y+12),INK,-1);cv2.rectangle(im,(x-8,y-11),(x+8,y+11),(246,238,214),-1);txt(im,(x,y),ch,VT(32),(150,20,40),'mm')
    if t>c['back']-.05:
        q=t-c['back'];r=ss(q,0,.22);g=.5+.5*math.sin(q*16);h=HN['pen'];stamp(im,h,lp(-60,96+8*g,r),lp(200,226+4*g,r),.70,fl=True,rot=-14,out=True,piv=(420-64,153))
    return im
# ---------------------------------------------------------------- the pad
def scribble(a,x0,y0,w,k,seed,h=9):
    r=np.random.default_rng(seed);n=int(w/3);p=[(x0+i*3,y0+h*math.sin(i*1.25+r.uniform(-.5,.5))*r.uniform(.35,1)) for i in range(n)];m=max(0,int(n*k))
    if m>1:cv2.polylines(a,[np.array(p[:m]).astype(np.int32)],False,(24,40,110),2)
    return p[max(0,min(n-1,m))]
PM=cv2.getPerspectiveTransform(np.float32([(0,0),(200,0),(200,284),(0,284)]),np.float32(PA['q']))
def padp(x,y):v=PM@np.array([x,y,1.]);return v[0]/v[2],v[1]/v[2]
_pb=PA['bg']['im']
def onpad(im,a):
    """ink only, so the lit paper stays"""
    z=cv2.warpPerspective(a,PM,(W,H),flags=0,borderValue=(255,255,255));m=(z.sum(-1)<600);im[m]=z[m]
def pen(im,x,y,t):
    x,y=padp(x,y);h=HN['pen'];gx,gy=x+42,y-56;cv2.line(im,(int(x-4),int(y+12)),(int(gx+6),int(gy+16)),(70,40,40),5)
    cv2.line(im,(int(x),int(y)),(int(gx+34),int(gy-46)),INK,9);cv2.line(im,(int(x)+5,int(y)-7),(int(gx+34),int(gy-46)),(196,36,44),6);cv2.line(im,(int(x)+4,int(y)-8),(int(gx+32),int(gy-46)),(255,140,120),1);cv2.line(im,(int(x),int(y)),(int(x)+6,int(y)-8),(240,206,120),4);stamp(im,h,gx,gy,.62,rot=16,out=True,piv=(64,153))
def paper():return np.full((284,200,3),255,np.uint8)
def pad1(t):
    im=_pb.copy();a=paper();txt(a,(14,40),'NAME',VT(48),(150,24,40));txt(a,(14,150),'NUMBER',VT(48),(150,24,40));cv2.line(a,(14,128),(186,128),(120,130,160),1);cv2.line(a,(14,240),(186,240),(120,130,160),1)
    k1=cl((t-c['but2']-.30)/.62);k2=cl((t-c['but2']-1.02)/.50);p=scribble(a,18,112,150,k1,3)
    if k2>0:p=scribble(a,18,224,160,k2,8,8)
    onpad(im,a);e=ss(t,c['but2'],c['but2']+.28);pen(im,p[0]+90*(1-e),p[1]-40*(1-e),t);return im
def pad2(t):
    im=_pb.copy();a=paper();txt(a,(12,30),'SHE SAID',VT(48),(150,24,40));txt(a,(62,96),'YES',VT(48),(16,130,96));cv2.rectangle(a,(16,102),(46,132),(24,30,60),2);q=t-c['write'];k=cl((q+.02)/.16);P=[(20,116),(30,128),(52,92)]
    cv2.polylines(a,[np.array(P[:1]+[P[1]]).astype(np.int32)],False,(16,150,106),5) if k>.4 else None
    k>.8 and cv2.line(a,P[1],P[2],(16,150,106),5);p=scribble(a,16,196,164,cl((q-.12)/.42),5);onpad(im,a);p=P[min(2,int(k*3))] if k<1 else p;pen(im,*p,t);return im
# ---------------------------------------------------------------- bedside and corridor
def hall(t):
    q=t-c['walk'];x0=int(30+230*q);im=HL['bg']['im'][:,x0:x0+300].copy();stamp(im,HL['walk'][int(q*13)%8],150,260+abs(math.sin(q*13/8*2*math.pi))*-3);return im
def ward(t):
    q=t-c['bed'];s=WA['ask'][(0,1)[int(q*8)%2]] if q<.62 else WA['nod'][1];im=s['im'].copy();Q_=np.array(WA['lcd']);n=60;p=[]
    for i in range(n):u=.05+.90*i/n;v=.5+.08*math.sin(i*.35-t*5);p.append(Q_[0]*(1-u)*(1-v)+Q_[1]*u*(1-v)+Q_[2]*u*v+Q_[3]*(1-u)*v)
    z=im.copy();cv2.polylines(z,[np.array(p).astype(np.int32)],False,(40,120,110),1);im[WA['mlcd']]=z[WA['mlcd']];motes(im,t);return im
def patient(t):
    q=t-c['ifs'];im=BGP.copy();n=0
    if q>.16:n=int(round(3*math.sin(math.pi*cl((q-.16)/.50))))
    face(im,'P',t,0.,n,x=-6,y=20,worry=.12*(1-ss(q,.08,.2)),smile=.95*ss(q,.08,.24),gaze=(lp(-.30,.10,ss(q,.05,.2)),lp(.14,0,ss(q,.05,.2))));return im
# ---------------------------------------------------------------- the law
def _pages():
    im=PA['book']['im'].copy();a=np.full((284,200,3),255,np.uint8);d=(60,34,40);g=(150,100,20)
    cv2.line(a,(100,60),(100,200),g,7);cv2.line(a,(64,206),(136,206),g,9);cv2.line(a,(36,84),(164,84),g,6);cv2.circle(a,(100,62),9,g,-1)
    for x in(36,164):cv2.line(a,(x,84),(x-22,146),g,2);cv2.line(a,(x,84),(x+22,146),g,2);cv2.ellipse(a,(x,146),(26,16),0,0,180,g,-1)
    M1=cv2.getPerspectiveTransform(np.float32([(0,0),(200,0),(200,284),(0,284)]),np.float32(PA['ql']));z=cv2.warpPerspective(a,M1,(W,H),flags=0,borderValue=(255,255,255));m=z.sum(-1)<600;im[m]=z[m];return im
LAW=_pages();LM=cv2.getPerspectiveTransform(np.float32([(0,0),(200,0),(200,284),(0,284)]),np.float32(PA['qr']))
def law(t):
    im=LAW.copy();a=np.full((284,200,3),255,np.uint8);txt(a,(100,30),'THE LAW',VT(48),(150,24,40),'mm');cv2.line(a,(20,54),(180,54),(150,24,40),2)
    for i in range(4):
        k=ss(t,c['law']+.25+i*.16,c['law']+.42+i*.16);y=88+i*46
        if k>0:cv2.circle(a,(28,y),9,(176,120,24),-1);cv2.circle(a,(28,y-2),3,(40,20,20),-1);cv2.line(a,(28,y),(28,y+5),(40,20,20),2);cv2.line(a,(48,y-5),(48+int(130*k),y-5),(60,60,96),4);cv2.line(a,(48,y+6),(48+int((70+(i*37)%50)*k),y+6),(130,130,160),3)
    z=cv2.warpPerspective(a,LM,(W,H),flags=0,borderValue=(255,255,255));m=z.sum(-1)<600;im[m]=z[m]
    if t>c['wor']:
        q=t-c['wor'];hit=c['isnt']-c['wor'];x1=lp(-150,-8,ss(q,0,hit)) if q<hit else -8-46*ss(q,hit+.04,hit+.5);y0=404+(0 if q<hit else 10*ss(q,hit,hit+.5));sh=1. if q<hit else 1-.45*ss(q,hit,hit+.6);p=[]
        for i in range(0,176):u=i/175;am=30*sh*math.sin(math.pi*u)**.7*(.55+.45*math.sin(i*.09+t*5));p.append((x1+i+58,y0-6+am*math.sin(i*.42-t*26)))
        p=[np.array(p).astype(np.int32)]
        for w,col in((9,INK),(5,(224,60,80)),(2,(255,190,180))):cv2.polylines(im,p,False,col,w)
        if hit<=q<hit+.25:
            for i in range(9):an=math.radians(-150+i*15);r0,r1=8+110*(q-hit),18+190*(q-hit);cv2.line(im,(int(196+r0*math.cos(an)),int(372+r0*math.sin(an))),(int(196+r1*math.cos(an)),int(372+r1*math.sin(an))),(255,232,170),2)
    motes(im,t);return im
# ---------------------------------------------------------------- film
CUT=['why','feel','look','bro','boss','one','really','say','then','try_','but2','walk','bed','ifs','lk','write','cb','law','again']
C['lk']=round(c['yes']-.28,3);C['cb']=round(c['call']+.10,3);C['zz']=0.
def frame(t):
    if t<c['why']:
        cx,cy,z=desk_cam(t);j=math.sin(t*95)*1.6 if t<1.2 else 0;v,p=view(hook(t),cx+j,cy+j*.6,z)
        lb(v,t,.05,1.42,'HER BROTHER','IS ON THE PHONE',None,RED,156);lb(v,t,c['im'],c['how'],'I\'M HER','BROTHER');lb(v,t,c['how'],c['why'],'HOW IS SHE?')
    elif t<c['feel']:
        a=c['why'];v,p=view(nurse(t,0,worry=.8,gaze=(-.22*math.sin((t-a)*5),-.02)),*keys(t,[(a,(150,250,1.12)),(c['feel'],(150,240,1.24))]));lb(v,t,a+.02,c['feel']-.02,"WHY CAN'T YOU",'TELL HIM?')
    elif t<c['look']:
        a=c['feel'];v,p=view(lifile(t),*keys(t,[(a,(140,270,1.12)),(c['what'],(140,250,1.22)),(c['look'],(134,226,1.55))]));lb(v,t,a+.02,c['what'],'IT FEELS LIKE',"THE HOSPITAL'S",None,BLU);lb(v,t,c['what'],c['look']-.02,"WHAT'S IN IT",'BELONGS TO HER',None,(200,70,128))
    elif t<c['bro']:
        v,p=view(dive(t),150,262,1.12);lb(v,t,c['look']+.02,c['see']-.02,'LOOK DOWN','THE PHONE LINE');lb(v,t,c['see'],c['bro']-.02,"YOU CAN'T",'SEE HIM')
    elif t<c['really']:
        k='bro' if t<c['boss'] else 'boss' if t<c['one'] else 'one';a=c[k];b=dict(bro=c['boss'],boss=c['one'],one=c['really'])[k];v,p=view(who(t),*keys(t,[(a,(150,250,1.12)),(b,(150,222,1.34 if k!='one' else 1.42))]))
        if k=='bro':lb(v,t,a+.02,b-.02,'HER BROTHER?','',None,GOLD)
        elif k=='boss':lb(v,t,a+.02,b-.02,'HER BOSS?','',None,BLU)
        else:lb(v,t,a+.02,b-.02,'THE ONE PERSON',"SHE HIDES FROM?")
    elif t<c['say']:
        a=c['really'];v,p=view(keys2(t),*keys(t,[(a,(156,250,1.12)),(c['being'],(160,250,1.24)),(c['she'],(156,240,1.14)),(c['say'],(160,240,1.26))]));lb(v,t,a+.02,c['adult'],"HE REALLY IS",'HER BROTHER?',None,GOLD);lb(v,t,c['adult'],c['being'],"SHE'S AN ADULT",'',None,(200,70,128));lb(v,t,c['being'],c['she'],"FAMILY DOESN'T",'OPEN THE FILE');lb(v,t,c['she'],c['say']-.02,'SHE DOES','',None,GRN)
    elif t<c['then']:
        a=c['say'];v,p=view(nurse(t,talk(t,c['dont'],c['kind']-.1),smile=.9 if t>c['kind']-.1 else .55,worry=0.),*keys(t,[(a,(150,262,1.20)),(c['then'],(150,250,1.12))]))
        if t>c['dont']-.05:card(v,t-c['dont']+.05,"DON'T WORRY,","SHE'S DOING WELL",330)
        lb(v,t,c['kind'],c['then']-.02,'IT SOUNDS KIND','',None,GOLD,70)
    elif t<c['try_']:
        a=c['then'];v,p=view(leak(t),*keys(t,[(a,(140,230,1.12)),(c['back'],(156,250,1.20)),(c['try_'],(146,246,1.13))]));lb(v,t,a+.02,c['back'],'NOW HE KNOWS',"SHE'S HERE");lb(v,t,c['back'],c['try_']-.02,"YOU CAN'T",'TAKE IT BACK')
        if t>c['back']+.05:q=t-c['back']-.05;b=card(v,q,"DON'T WORRY,","SHE'S DOING WELL",72);cross(v,q-.16,*b)
    elif t<c['but2']:
        a=c['try_'];im=nurse(t,talk(t,c['disc'],c['but2']-.12),smile=.22,worry=.0)[:,::-1].copy();v,p=view(im,*keys(t,[(a,(150,240,1.26)),(c['but2'],(150,256,1.12))]));lb(v,t,a+.02,c['disc'],'TRY THIS','',None,GRN);lb(v,t,c['disc'],c['wo'],"I CAN'T DISCUSS",'ANY PATIENT',None,GRN);lb(v,t,c['wo'],c['but2']-.02,'WITHOUT THEIR','PERMISSION',None,GRN)
    elif t<c['walk']:
        a=c['but2'];v,p=view(pad1(t),*keys(t,[(a,(150,262,1.12)),(c['walk'],(154,276,1.22))]));lb(v,t,a+.02,c['walk']-.02,'BUT I CAN TAKE','NAME AND NUMBER',None,GRN)
    elif t<c['bed']:v,p=view(hall(t),150,256,1.12);lb(v,t,c['walk']+.02,c['bed']-.02,'THEN WALK','TO HER BED',None,GRN)
    elif t<c['ifs']:a=c['bed'];v,p=view(ward(t),*keys(t,[(a,(160,262,1.10)),(c['ifs'],(156,262,1.13))]));lb(v,t,a+.02,c['ifs']-.02,'AND ASK HER','',None,GRN)
    elif t<c['lk']:v,p=view(patient(t),*keys(t,[(c['ifs'],(150,250,1.14)),(c['lk'],(150,244,1.2))]));lb(v,t,c['ifs']+.02,c['write']-.02,'IF SHE','SAYS YES',None,GRN)
    elif t<c['write']:v,p=view(unlock(t),*keys(t,[(c['lk'],(158,244,1.16)),(c['write'],(160,244,1.26))]));lb(v,t,c['ifs']+.02,c['write']-.02,'IF SHE','SAYS YES',None,GRN)
    elif t<c['cb']:v,p=view(pad2(t),*keys(t,[(c['write'],(150,250,1.14)),(c['cb'],(152,256,1.2))]));lb(v,t,c['write']+.02,c['cb']-.02,'WRITE IT DOWN','',None,GRN)
    elif t<c['law']:a=c['cb'];v,p=view(desk(t,DE['talk'][0] if int(t*8)%2 else DE['lift'][5]),*keys(t,[(a,(146,220,1.30)),(c['law'],(146,212,1.42))]));lb(v,t,a+.02,c['law']-.02,'AND CALL HIM','',None,GRN)
    elif t<c['again']:
        a=c['law'];v,p=view(law(t),*keys(t,[(a,(150,250,1.12)),(c['wor'],(156,262,1.18)),(c['again'],(150,280,1.13))]));lb(v,t,a+.02,c['wor'],'THE LAW HAS','A FEW EXCEPTIONS',None,GOLD);lb(v,t,c['wor'],c['again']-.02,'A WORRIED VOICE',"ISN'T ONE OF THEM",None,RED,70)
        if t>c['isnt']+.12:b=p(20,380);cross(v,t-c['isnt']-.12,b[0],b[1],150,34)
    else:
        a=c['again'];r=ringing(t,a,c['how2']) or t>DUR-.75;j=math.sin(t*95)*1.3 if r else 0;cx,cy,z=keys(t,[(a,(148,262,1.12)),(c['how2'],(148,262,1.14)),(c['thats'],(150,268,1.15)),(DUR-.55,(156,280,1.20)),(DUR-.02,OK_)]);v,p=view(finale(t),cx+j,cy+j*.6,z);lb(v,t,a+.05,c['how2'],'THE PHONE','RINGS AGAIN',None,RED,156);lb(v,t,c['how2'],c['thats'],'HOW IS SHE?','',None,RED,156);lb(v,t,c['thats'],DUR-.32,"THAT'S HER",'ANSWER TO GIVE',None,(200,70,128),156)
    v=cuts(v,t,C,CUT);score(v,t);return v
if __name__=='__main__':main('brothercall',frame,DUR,sys.argv)
