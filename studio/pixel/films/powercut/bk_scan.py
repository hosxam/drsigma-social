"""painted pictures: the two scan planes (head, belly), the inside of the cord artery, the womb wall, the calendar"""
import sys;sys.path.insert(0,'/home/claude/px/vid/powercut')
from kit import *
A_='/home/claude/px/vid/powercut/a/';X,Y=X_,Y_;BB=np.tile(B8+.5,(66,38))[:H,:W];nz=lambda s,k:noise(H,W,s,k)
PH=hx('020104 0c0708 20120a 3e260e 66421a 926428 bc8e40 e0b868 f8dc9c fff6d8')
# ------------------------------------------------ scan planes. head middle (150,168), belly middle (150,392)
HC,HR=(150.,168.),(78.,63.);BC,BR,BN=(150.,392.),51.,72.
def scan(seed):
    sp=.55*noise(H,W,1.0,seed)+.35*noise(H,W,2.,seed+50)+.10*nz(5,seed+90);e=np.full((H,W),.30)+.10*nz(16,3)         # womb tissue
    def el(c,r,w=0.,f=0):return np.sqrt(((X-c[0])/r[0])**2+((Y-c[1])/r[1])**2)
    wob=.02*nz(20,8)
    for c,r in((HC,(112,86)),(BC,(108,88))):                      # the water round him
        d=el(c,r)+wob*2;k=d<1;e[k]=.07;q=(d>=1)&(d<1.07);e[q]=.52
    # head: skull ring strongest where the beam meets it square on
    d=el(HC,HR);a=np.arctan2((Y-HC[1])/HR[1],(X-HC[0])/HR[0]);br=.45+.55*np.abs(np.sin(a))**.8;k=d<1.0;e[k]=.30+.07*nz(7,9)[k];dd=(d-1)*HR[1]
    x,y=X-HC[0],Y-HC[1];k=(np.abs(y)<1.5+.4*np.sin(x/5))&(np.abs(x)<66)&~((x<-22)&(x>-42));e[k]=.86                 # midline with the gap at the front
    k=(np.abs(np.abs(y)-4)<1.1)&(x<-22)&(x>-42);e[k]=.80;k=(np.abs(y)<3)&(x<-22)&(x>-42);e[k]=.05
    for s in(-1,1):k=((x-4)/20)**2+((y-s*13)/11)**2<1;e[k]=.13;k=np.abs(((x-4)/20)**2+((y-s*13)/11)**2-1)<.12;e[k]=.40;k=(np.abs(y-s*(33+.004*(x-12)**2*-1.))<1.1)&(np.abs(x-8)<40);e[k]=.55
    for i in range(16):u=i/16*6.283;k=np.abs(np.hypot(x-60*math.cos(u),(y-47*math.sin(u)))-5)<.9;e[k&(d<.93)]=.42
    sk=np.abs(dd)<3.4;e[sk]=np.maximum(e[sk],(br*1.0)[sk]);k=(dd>3.4)&(dd<8);e[k]=.40
    # belly: round, skin line, liver texture, spine, stomach bubble, vein
    x,y=X-BC[0],Y-BC[1];d=np.hypot(x,y*1.02)*(1+.012*np.sin(3*np.arctan2(y,x)+1));k=d<BR;e[k]=.36+.10*nz(5,12)[k];k=np.abs(d-BR+1)<2.4;e[k]=.80*(.6+.4*np.abs(np.sin(np.arctan2(y,x)))[k])
    k=((x+18)/11)**2+((y-14)/8)**2<1;e[k]=.03;k=np.abs(((x+18)/11)**2+((y-14)/8)**2-1)<.2;e[k]=.55                      # stomach
    P=np.array([(-46,-8),(-30,-10),(-16,-13),(-6,-20),(-1,-30)])+BC;dv=polyd(X,Y,bez([tuple(p) for p in P],30))[0];e[dv<3.2]=.06;e[(dv>=3.2)&(dv<4.4)]=.62
    for q in((35,0),(28,-9),(28,9)):e[np.hypot(x-q[0],y-q[1])<4.2]=1.
    k=(np.hypot(x-24,y+1)<4.6);e[k]=.05;e[np.abs(np.hypot(x-24,y+1)-5)<.8]=.6
    for s in(-1,1):
        for u in(.5,1.1,1.7,2.3):k=np.hypot(x-43*math.cos(u),y-s*43*math.sin(u))<3.0;e[k]=.95
    sh=np.zeros((H,W),bool)
    for yy in(-8,8):sh|=(np.abs(y-yy*(1+(x-35)/90))<4)&(x>40)
    e[sh]*=.45
    ap=(150,-150);R_=np.hypot(X-ap[0],Y-ap[1]);th=np.arctan2(X-ap[0],Y-ap[1]);v=.035+e*(.98+.42*sp)*(.94+.06*np.sin(th*260))*np.clip(1.12-.0004*Y,0,1.2)
    return ramp(np.clip(v,0,.99),PH,.7).astype(np.uint8)
# ------------------------------------------------ the artery inside the cord, cut along its length. lumen 196..304
def artery():
    n,n3=nz(2,3),nz(7,4);mid=250+4*np.sin(X/47);d=np.abs(Y-mid)-50+1.5*np.sin(X/21+(Y>mid)*2);jl=ramp(np.clip(.40+.16*np.sin((Y+10*np.sin(X/40)+8*n3)/7.)*.6+.10*nz(14,6)+.05*n-.10*(Y/H),0,.99),hx('1c1438 32245a 4c3a7e 6c589e 9080ba b4a8d2 d6cee8 f2eef8'),.8);im=jl.astype(np.uint8)
    # neighbours: the big vein above, the twin artery below
    for y0,r,p in((66,54,'3a0610 6d0f1c a81e2a d63f3f f07a66 ffb9a0'),(438,40,'140c30 261a52 40307c 5e4ca2 8674c0 b4a6dc')):
        q=np.abs(Y-y0-5*np.sin(X/52+1))-r;k=q<0;im[k]=ramp(np.clip(.62-.55*np.abs(q/r+1)**2*0-.5*np.clip((Y-y0)/r,-1,1)*.5+.05*n+.05*np.sin(X/9+Y/5),0,.99),hx(p),.8)[k];im[(q>=0)&(q<5)]=(236,190,196);im[np.abs(q-5.5)<.9]=(40,16,48);im[np.abs(q)<.8]=(60,12,40)
    k=d<30;v=.46+.26*np.sin(d*1.05+1.6*np.sin(X*.05)+n3)+.07*n-.010*d;im[k]=ramp(np.clip(v,0,.99),hx('2c0a2a 501648 82285e b0446e d86c7e f09a90 fcc8b0'),.7)[k]
    nu=k&(np.sin(X*.17+d*.8)>.90)&(np.sin(d*1.05+1.6*np.sin(X*.05)+n3)>.1);im[nu]=(76,30,96);im[np.abs(d-30)<.9]=(30,8,36)
    k=d<9;p=((X+7)/25)%1;im[k]=ramp(np.clip(.72+.20*np.cos((p-.5)*6.28)-.05*d+.03*n,0,.99),hx('6a2038 a03c50 cc6a72 eea09a fcd2c4 fff0e6'),.6)[k];nu=(np.abs(p-.5)<.18)&(np.abs(d-5)<2);im[nu]=(104,46,120)
    lum=d<0;im[lum]=ramp(np.clip(.42-.40*np.abs((Y-mid)/50)**2+.05*nz(3,9)+.10*np.cos((Y-mid+16)/26),0,.99),hx('0c0418 1c0828 340e36 501642 70204a'),.9)[lum];im[np.abs(d)<.9]=(255,214,206)
    return im,lum
# ------------------------------------------------ the womb: a wall all round, dim water
def womb():
    a=np.arctan2(Y-268,X-150);e=np.sqrt(((X-150)/134)**2+((Y-268)/216)**2)+.010*np.sin(a*5+1)+.006*np.sin(a*11);n,n3=nz(2,4),nz(8,5)
    w=ramp(np.clip(.16+.30*np.exp(-(((X-110)/90)**2+((Y-170)/120)**2))+.05*nz(26,6)+.03*np.sin(Y/11+X/23+n3),0,.99),hx('060824 0c1238 142050 20326c 324c8a 4c6ca8 7494c6'),.95)
    s=(e-1)*150;m=ramp(np.clip(.56+.20*np.sin(s*.62+1.8*np.sin(a*9)+n3)+.08*np.sin(s*1.7+a*30)+.06*n-.010*s-.18*(X/W)-.0002*Y,0,.99),hx('16061c 2e0c30 4e1844 742a56 9c4468 c0667a dc9092 f2beb0'),.8);im=w.copy();k=e>1;im[k]=m[k]
    for i in range(46):
        u=i/46*6.283+.03*math.sin(i*3);q=1.10+.035*math.sin(i*2.3);x,y=150+134*q*math.cos(u),268+216*q*math.sin(u);g=((X-x)/3.4)**2+((Y-y)/3.4)**2;im[g<1.7]=(24,6,30);im[g<1]=(196,60,72) if i%2 else (80,104,190)
    k=(e>1)&(s<5);im[k]=ramp(np.clip(.74+.12*np.sin(a*70)+.06*n-.2*(X/W),0,.99),hx('5a2c50 8c5270 bc8094 e2b0b4 f8dcd4'),.7)[k];im[np.abs(s-5)<.9]=(40,10,40);im[np.abs(s)<.9]=(20,8,40);return im.astype(np.uint8),e<1
# ------------------------------------------------ the calendar on her wall
CX0,CY0,CW,CH_=24,142,36,34
def cal():
    im=ramp(np.clip(.34+.05*nz(3,3)+.07*nz(30,4)+.05*np.sign(np.sin(X/8.5))*.5+.34*np.exp(-(((X-40)/120)**2+((Y-120)/190)**2)),0,.99),hx('0a1230 121e48 1c2e62 2c447e 42609a 6484b4'),.9);im=im.astype(np.uint8)
    x0,y0,x1,y1=16,108,284,350;im[y0+6:y1+8,x0+6:x1+8]=(im[y0+6:y1+8,x0+6:x1+8]*.45).astype(np.uint8);im[y0-2:y1+2,x0-2:x1+2]=(16,12,30);pp=ramp(np.clip(.82+.05*nz(2,5)+.04*nz(18,6)-.0003*(X+Y),0,.99),hx('8a7c78 b0a296 ccc0ae e2d8c4 f0e8d6 f8f2e4 fffaf0'),.7);im[y0:y1,x0:x1]=pp[y0:y1,x0:x1]
    im[y0:y0+31,x0:x1]=ramp(np.clip(.60+.06*nz(3,7)-.006*(Y-y0),0,.99),hx('04242a 0a3c42 125c60 1e8080 3aa8a2 76d0c4'),.8)[y0:y0+31,x0:x1];txt(im,(150,y0+18),'BIRTHDAY?',VT(48) if 0 else VT(32),(246,255,248),'mm')
    for i in range(13):x=30+i*20;cv2.circle(im,(x,y0+3),4,(20,16,36),-1);cv2.ellipse(im,(x,y0-3),(3,8),0,0,360,(200,208,220),2)
    for r in range(6):
        for c in range(7):
            x,y=CX0+c*CW,CY0+r*CH_-2;im[y,x:x+CW]=im[y:y+CH_,x]=(188,176,160)
            if (r+c)%2==0:q=im[y+1:y+CH_,x+1:x+CW];q[:]=(q*[.97,.965,.95]).astype(np.uint8)
    im[y1:y1+3,x0+2:x1-2]=(200,190,174);im[y1+3:y1+5,x0+5:x1-5]=(150,140,136);return im
if __name__=='__main__':
    o=pickle.load(open(A_+'scan.pkl','rb')) if 'cal' in sys.argv else dict(scan=[scan(s) for s in(1,2,3,4)],art=artery(),womb=womb(),cal=cal());o['cal']=cal();pickle.dump(o,open(A_+'scan.pkl','wb'));cv2.imwrite(A_+'../t/scan.png',np.concatenate([o['scan'][0],o['art'][0],o['womb'][0],o['cal']],1)[...,::-1])
