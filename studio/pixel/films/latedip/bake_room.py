"""her room: bottle green, first grey light, rain on the glass. running doctor, mother's face, hands"""
from sculpt import *
import importlib.util
from PIL import Image
def relief(z,pal,base=.5,amp=.42,tint=0.,d=.8):
    gy,gx=np.gradient(z);N=np.stack([-gx,-gy,np.ones_like(z)],-1);N/=np.linalg.norm(N,axis=-1,keepdims=True);v=base+amp*(N@np.array([-.55,-.62,.56])-.56)+tint;return ramp(np.clip(v,0,.99),pal,d)
def edge_(im,k,c=OL):e=(cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0)&~k;im[e]=c
def room():
    g=np.exp(-(((X-84)/110)**2+((Y-120)/120)**2));g2=np.exp(-(((X-262)/60)**2+((Y-196)/70)**2));v=.26+.04*nz(30,3)+.015*nz(1.5,4)+.26*g+.34*g2-.10*Y/H;GW=hx('06201c 0c322a 16483a 22604c 347a60 549878 86b890 c4d8a4');im=ramp(np.clip(v,0,.99),GW,.9)
    # striped paper above, panelling below
    k=(Y<250)&(((X+6)%22)<2);im[k]=(im[k]*.82).astype(np.uint8);k=(Y<250)&(((X+6)%22)==11);im[k]=np.minimum(255,im[k]*1.12).astype(np.uint8)
    pn=(Y>=250)&(Y<372);z=4*np.clip(np.minimum(np.abs(((X+20)%60)-30)*-1+27,np.minimum(Y-262,360-Y))/3.,-1,1);p=relief(z+.05*nz(1.6,3)+.25*np.sin(Y/7.+nz(24,4)*3),hx('2a1a20 4a2c2e 704440 986456 bc8a70 dcb494 f4dcbc fff4e0'),.40,.5,.20*g2+.10*g);im[pn]=p[pn];im[246:252]=(236,206,160);im[250:253]=OL
    fl=((X-150)/(np.abs(Y-250)+1)*3.2);v=.34+.10*((np.floor(fl)+np.floor(26*np.log(np.clip(Y-300,1,999)/60.)))%2)+.04*nz(16,3)+.12*g2-.0006*(Y-372);f=ramp(np.clip(v,0,.99),hx('10141e 1e2a36 344652 526a72 7c9492 b0c0b0'),.9);k=Y>=372;im[k]=f[k];im[368:374]=OL
    x0,y0,x1,y1=30,44,146,206;im[y0-9:y1+11,x0-9:x1+9]=OL;im[y0-8:y1+10,x0-8:x1+8]=(232,222,200);s=ramp(np.clip(.16+.62*(Y-y0)/(y1-y0)+.10*nz(14,9,2.4),0,.99),hx('20304a 34486a 506a8c 7890aa a4b6c2 d2d6cc f2e6cc'),1.);im[y0:y1,x0:x1]=s[y0:y1,x0:x1]
    q=np.random.default_rng(12);xx=x0
    while xx<x1:                                            # far town, domes and palms in the rain
        w=int(q.integers(12,24));h=int(q.integers(14,40));b=min(x1,xx+w);im[y1-h:y1,xx:b]=(50,70,96);im[y1-h:y1,xx]=(96,118,140)
        if q.random()<.4:cv2.ellipse(im,((xx+b)//2,y1-h),((b-xx)//2,8),0,180,360,(50,70,96),-1);im[y1-h-13:y1-h-7,(xx+b)//2]=(50,70,96)
        for yy in range(y1-h+5,y1-3,7):
            for a in range(xx+3,b-2,5):
                if q.random()<.35:im[yy:yy+2,a:a+2]=(255,214,130)
        xx+=w
    glass=np.zeros((H,W),bool);glass[y0:y1,x0:x1]=True
    im[y0:y1,86:90]=(232,222,200);im[y0:y1,90]=OL;im[122:126,x0:x1]=(232,222,200);im[126,x0:x1]=OL;glass[:,86:91]=False;glass[122:127]=False;im[y1+9:y1+17,16:162]=OL;im[y1+10:y1+16,17:161]=(246,238,218)
    k=(X>150+2*np.sin(Y/19))&(X<186+2*np.sin(Y/23+1))&(Y>28)&(Y<244+2*np.sin(X/3.));z=6*np.abs(np.sin((X+3*np.sin(Y/60)+nz(40,6)*2)/6.5))**.6;c=relief(z,hx('2c1038 4a1c54 6e3074 945090 ba78ac dca6c8 f4d4e2'),.5,.44,.01*nz(1.5,7));im[k]=c[k];edge_(im,k);im[24:29,14:196]=OL;im[25:28,14:196]=(224,186,110)
    # wall lamp
    im[196:226,258:264]=OL;im[196:225,259:263]=(196,150,80);k=(np.abs(X-261)<(11+(Y-164)*.38))&(Y>164)&(Y<198);im[(np.abs(X-261)<13+(Y-164)*.38)&(Y>162)&(Y<200)]=OL;im[k]=ramp(np.clip(.86-.018*np.abs(X-256),0,.99),hx('b06c28 e8a848 fcd880 fff4c8'),.7)[k];r=np.hypot(X-261,(Y-190)*.9);k=(r<84)&(BB<.34*(1-r/84));im[k]=np.minimum(255,im[k].astype(int)+[70,50,14]).astype(np.uint8)
    return im,glass
if __name__=='__main__':
    R,G=room();O=dict(wall=R,glass=G)
    PE='/home/claude/px/vid/pe/a/';from bake_people_ import rec
    f=pickle.load(open(PE+'face.pkl','rb'))[0];im,m,fc,P=f['im'],f['m'],f['face'],f['P'];a=im.astype(int);blue=m&(a[...,2]>a[...,0]+4)&(P[...,1]<.62);bl=cv2.medianBlur(blue.astype(np.uint8),3)>0;sc=m&~fc&~bl;dk=a.sum(-1)>70
    z=rec(im,sc&dk,VIO,1.0,.02);z=rec(z,bl&dk,MINT,.86);O['face']=dict(im=z,m=m,face=fc,P=P)
    h=pickle.load(open('/home/claude/px/vid/coveredexit/a/hands.pkl','rb'))['point'];O['point']=(rec(h['im'],h['m']&(h['im'].astype(int).sum(-1)>90),hx('04222c 084050 0e6478 1c8ca0 40b4c0 7cd4d8 b8ecea e8fcfa ffffff'),1.05),h['m'])
    b=pickle.load(open(PE+'body.pkl','rb'));from bake_people_ import dress;O['mid']=[(dress(a,m,'gold','emer',1.15,1.05)[:,::-1].copy(),m[:,::-1].copy()) for a,m in b['st'][1:5]]
    pickle.dump(O,open(AD+'room.pkl','wb'))
    S=pickle.load(open(AD+'sculpt.pkl','rb'));T=[]
    for k in('back','side'):
        q=R.copy();d=S[k][0];A=np.roll(d['im'],150,0);M=np.roll(d['m'],150,0);q[M]=A[M];T.append(q)
    T+=[rgba(z,m),rgba(*O['point']),rgba(*O['mid'][0])]+[rgba(S[k]['im'],S[k]['m']) for k in('pump','cot')];show(T,D+'tmp/r.png',k=1)
