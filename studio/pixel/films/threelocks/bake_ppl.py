"""her room at night in cobalt; bed, mother and staff recoloured from earlier films in the series"""
import sys;sys.path.insert(0,'/home/claude/px/vid/threelocks')
import r3
from r3 import *
sys.path.append('/home/claude/px/vid/slowdoor')
from bake_people import P_,rec,dress                         # slowdoor's
import importlib.util
from bake_room import bed as _bed,relief,edge_,poly
from film3 import ramp
W,H=300,520;Y,X=np.mgrid[0:H,0:W].astype(float);BB=np.tile(B8+.5,(66,38))[:H,:W];nz=lambda s,k,ax=1.:noise(H,W,s,k,ax);OL=(14,10,30)
SH=hx('2a3458 4a5884 7484ac a2b2d0 c8d4e6 e6eef8 fafcff ffffff')
def room():
    glow=np.exp(-(((X-92)/110)**2+((Y-130)/130)**2));v=.30+.04*nz(30,3)+.015*nz(1.5,4)+.34*glow-.10*Y/H;im=ramp(np.clip(v,0,.99),hx('0a1440 14246a 203a92 3458b8 5c84d4 90b4ea c4dcf8'),.9)
    # tiles
    k=(Y>232)&(Y<384);g=ramp(np.clip(.44+.05*nz(9,8)-.0016*(Y-232)+.18*glow+.05*((X//25+Y//17)%2),0,.99),hx('062a3c 0c465a 16667a 2a8c98 56b4b4 96dcd0'),.8);im[k]=g[k];gr=k&((X%25<1)|((Y-232)%17<1));im[gr]=(im[gr]*.62).astype(np.uint8);hl=k&((X%25<2)&(X%25>=1));im[hl]=np.minimum(255,im[hl].astype(int)+22).astype(np.uint8);im[227:233]=(238,196,92);im[232:234]=OL
    fl=ramp(np.clip(.40+.05*nz(18,8,3)-.0009*(Y-384)+.07*(np.sin((X-150)/(np.abs(Y-310)+1)*28)>.95),0,.99),hx('0c1030 1a2250 2c3a74 465a98 7088bc a4badc'),.9);k=Y>=384;im[k]=fl[k];im[380:385]=OL
    # window with blinds, first light
    x0,y0,x1,y1=26,52,150,196;im[y0-8:y1+10,x0-8:x1+8]=OL;im[y0-7:y1+9,x0-7:x1+7]=(214,224,240);s=ramp(np.clip(.10+.85*((Y-y0)/(y1-y0))+.05*nz(10,9,4),0,.99),hx('141a56 2c2c78 5c3c8c 9c4c88 dc6c70 f89c60 ffd07c fff0b8'),1.);im[y0:y1,x0:x1]=s[y0:y1,x0:x1];q=np.random.default_rng(6);xx=x0;i=0
    while xx<x1:
        w=int(q.integers(8,17));h=int(q.integers(12,44)) if i!=5 else 84;b=min(x1,xx+w);i+=1;im[y1-h:y1,xx:b]=(34,24,78);im[y1-h:y1,xx:xx+1]=(150,80,130)
        if i==6:im[y1-h-16:y1-h,(xx+b)//2:(xx+b)//2+2]=(34,24,78)
        for yy in range(y1-h+4,y1-2,6):
            for a in range(xx+3,b-2,4):
                if q.random()<.35:im[yy:yy+2,a:a+2]=(255,206,110)
        xx+=w
    for y in range(y0,y0+46,7):im[y:y+4,x0:x1]=(196,210,236);im[y+4:y+5,x0:x1]=(70,84,140);im[y:y+1,x0:x1]=(240,246,255)
    im[y0:y1,87:90]=(214,224,240);im[y0:y1,90]=OL
    # lamp on an arm
    for a,b in(((236,0),(236,30)),((236,30),(214,52))):cv2.line(im,a,b,OL,7);cv2.line(im,a,b,(176,192,220),4)
    c=(204,62);cv2.ellipse(im,c,(34,14),-24,0,360,OL,-1);cv2.ellipse(im,c,(32,12),-24,0,360,(220,230,244),-1);cv2.ellipse(im,(203,65),(26,7),-24,0,360,(255,246,206),-1)
    return im
def recl(im,k,pal,ga=1.,off=0.):return rec(im,k,pal,ga,off)
def bedset(pp,b):
    f=_bed(np.full((H,W,3),(1,2,3),np.uint8),pp,1,b);m=(f!=np.array([1,2,3])).any(-1);a=f.astype(int);r,g,bl=a[...,0],a[...,1],a[...,2]
    big=m&(X>112)&(Y>264)&(Y<432)&(((g>r+4)&((g>=bl-1)|((X>166)&(Y>296))))|((r>225)&(g>225)&(X>134)));big=cv2.morphologyEx(big.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5)))>0;big&=m
    dk=a.sum(-1)<75;o=recl(f,big&~dk,SH,1.22,.05);st=big&~dk&(X>146)&(np.sin((X*.35+Y*.94)/5.2+.5*np.sin(X/24))>.93);o[st]=(o[st]*np.array([.42,.55,.95])).astype(np.uint8);hem=big&(r>225)&(g>205)&(bl<215);o[hem]=(236,92,92);return o,m
if __name__=='__main__':
    src=pickle.load(open('/home/claude/px/vid/pe/a/body.pkl','rb'));O={}
    pp=[(dress(a,m,'rose','lilac',1.15,.95),m) for a,m in src['bed'][6:10]]
    fl=lambda a,m:(a[:,::-1].copy(),m[:,::-1].copy())
    O['mid']=[fl(dress(a,m,'gold','plum',1.15,1.1),m) for a,m in src['st']];O['doc']=[fl(dress(a,m,'navy','coat',1.15,1.12),m) for a,m in src['st']]
    O['wall']=room();O['bed']=[[bedset(p,b) for b in(0,1,2)] for p in(pp[1],pp[2])]
    f=pickle.load(open('/home/claude/px/vid/pe/a/face.pkl','rb'));O['face']=[]
    for q in f[:3]:
        im,m,fc,P=q['im'],q['m'],q['face'],q['P'];a=im.astype(int);blue=m&(a[...,2]>a[...,0]+4)&(P[...,1]<.62);bl=cv2.medianBlur(blue.astype(np.uint8),3)>0;sc=m&~fc&~bl;z=rec(im,sc&(a.sum(-1)>70),P_['rose'],1.0,.0);z=rec(z,bl&(a.sum(-1)>70),P_['lilac'],.82);O['face'].append(dict(im=z,m=m,face=fc,P=P))
    pickle.dump(O,open(AD+'people.pkl','wb'))
    a=O['wall'].copy();w,k=O['mid'][3];x0,y0=150,180
    f,m=O['bed'][0][0];a[m]=f[m];b=O['wall'].copy();f,m=O['bed'][1][2];b[m]=f[m]
    from facepe import paint
    d=O['face'][0];S1=paint(d['im'],d['P'],d['face'],.10,1.,(0,0),1.,0.,-.75,0.,.8);S2=paint(d['im'],d['P'],d['face'],.9,0,(0,0),1.,0.,.8,0.,.2)
    r3.show([a,b,rgba(*O['mid'][2]),rgba(*O['doc'][5]),rgba(S1,d['m']),rgba(S2,d['m'])],D+'tmp/q.png',k=1)
