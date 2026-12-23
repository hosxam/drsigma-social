from lib import *
from kit import VT,txt
CD=cam_(-7,50,560,(0,.02,0))
def warp(im,mask,tex,cam,q,w,h,shade=None):
    """paint a flat picture onto a quad given in metres (tl,tr,br,bl)"""
    p=np.array([proj(cam,np.array(a,float),w,h)[:2] for a in q],np.float32);th,tw=tex.shape[:2];M=cv2.getPerspectiveTransform(np.array([[0,0],[tw,0],[tw,th],[0,th]],np.float32),p);a=cv2.warpPerspective(tex,M,(w,h),flags=0);m=(cv2.warpPerspective(np.ones((th,tw),np.uint8),M,(w,h),flags=0)>0)&mask&(a!=(1,2,3)).any(-1)
    s=1. if shade is None else shade[...,None];im[m]=np.clip(a*s,0,255).astype(np.uint8)[m];return M
def desk():
    P=[];A=lambda m,p,s,n:P.append((m,None,p,s,n))
    A(BX(-1,1,-.05,0,-1,1),B['oak'],'wood2','desk');A(rbox(-.245,.245,.0,.006,-.40,.36,.004,3),B['green'],'cloth','pad')
    A(cat(BX(-.245,-.225,.006,.008,-.40,.36),BX(.225,.245,.006,.008,-.40,.36)),B['brass'],'x','trim')
    A(rbox(-.165,.165,.007,.010,-.325,.115,.0015,3),B['white'],'x','paper')
    # ink pad, pen, cup of tea
    A(cat(rbox(.255,.40,.0,.022,-.12,-.02,.006,3)),B['dark'],'gloss','ink');A(rbox(.265,.39,.022,.026,-.11,-.03,.003,2),B['red'],'cloth','inkp')
    A(cyl((-.215,.014,.05),(-.195,.014,.27),.006),B['teal'],'gloss','pen');A(cyl((-.195,.014,.27),(-.194,.014,.29),.004),B['brass'],'gloss','nib')
    A(cat(lathe([(.001,0),(.036,0),(.046,.075),(.041,.075),(.033,.008),(.001,.008)],36,None,(-.225,.0,-.44)),lathe([(.075,0),(.078,.006),(.001,.006)],36,None,(-.225,0,-.44))),B['cream'],'gloss','cup');A(lathe([(.001,.062),(.040,.062),(.001,.063)],36,None,(-.225,0,-.44)),B['crust'],'gloss','tea')
    return P
PLS=[((-.55,.85,-.55),.95,.2)]
PAP=[(-.165,.0105,-.325),(.165,.0105,-.325),(.165,.0105,.115),(-.165,.0105,.115)]
def papertex(w=330,h=440):
    t=np.zeros((h,w,3),np.uint8);t[:]=(1,2,3)
    t[0:62]=(26,92,110);txt(t,(w//2,32),'BLOOD COUNT',VT(48),(240,248,240),'mm')
    for i in range(3):y=88+i*13;t[y:y+4,22:22+(130,96,150)[i]]=(150,158,164)
    # one honest bar: low, normal
    y=150;txt(t,(22,y-6),'BLOOD',VT(32),(30,30,44));x0,x1=22,308;t[y+32:y+60,x0-3:x1+3]=(30,30,44);t[y+35:y+57,x0:x0+110]=(224,120,110);t[y+35:y+57,x0+110:x1]=(110,196,150);mx=x0+206;t[y+24:y+68,mx-4:mx+5]=(30,30,44);t[y+26:y+66,mx-2:mx+3]=(255,250,240)
    for i in range(7):
        y=252+i*24;
        if 262<y<392 and False:continue
        t[y:y+4,22:22+(250,200,268,230,190,260,140)[i]]=(178,184,188)
    return t
if __name__=='__main__':
    W_,H_=300,520;d=render(desk(),CD,aon=16,aol=.07,edge=.01,pls=PLS);nm=np.array(d['names']+[''])[d['pid']];L=lay(d,(.54,.54,.66),(WRM,),(1.35,));f=addl(L,(1,));sh=np.clip((f@np.array([.3,.59,.11]))/225.,.35,1.08);warp(f,nm=='paper',papertex(),CD,PAP,W_,H_,sh);o=dict(bg=f,pt=pts(CD,dict(stamp=(.02,.011,.02),pap=(0,.01,-.1),box=(.04,.0,.24))))
    # stamp mark, on the same perspective
    def mark(word,col):
        t=np.zeros((110,230,3),np.uint8);t[:]=(1,2,3);cv2.rectangle(t,(5,5),(224,104),col,7);txt(t,(116,56),word,VT(48),col,'mm');q=np.random.default_rng(3).random((110,230))<.07;t[q]=(1,2,3);a=np.zeros((H_,W_,3),np.uint8);z=np.radians(-9);c=np.array([.0,.0]);
        Q=[(np.array([[np.cos(z),-np.sin(z)],[np.sin(z),np.cos(z)]])@np.array(p))+[.0,.015] for p in((-.125,-.06),(.125,-.06),(.125,.06),(-.125,.06))];M=warp(a,np.ones((H_,W_),bool),t,CD,[(x,.0105,y) for x,y in Q],W_,H_);return a,(a>0).any(-1)
    o['mark']=mark('NORMAL',(12,122,84))
    # wooden stamp, on its own
    cs=cam_(-7,38,560,(0,.10,0));S=[(rbox(-.10,.10,0,.034,-.045,.045,.006,3),None,B['oak'],'wood3','base'),(rbox(-.098,.098,-.010,.0,-.043,.043,.002,2),None,B['red'],'x','rub'),(lathe([(.030,.034),(.022,.055),(.016,.085),(.020,.115),(.034,.140),(.038,.160),(.032,.182),(.014,.194),(.001,.195)],36),None,B['red'],'gloss','grip')];d=render(S,cs,w=180,h=190,aon=16,aol=.06,edge=.01,pls=[((-.5,.6,.4),.9,.2)]);L=lay(d,(.60,.58,.70),(WRM,),(1.0,));a=addl(L,(1,));k=d['m'];ol=k&~(cv2.erode(k.astype(np.uint8),np.ones((3,3)))>0);a[ol]=(22,8,12);o['stamp']=(a,k)
    # box of iron tablets
    cb=cam_(-12,46,600,(0,.03,0));x,y,z=.112,.052,.055;S=[(rbox(-x,x,0,y,-z,z,.003,3),None,B['white'],'x','box')];d=render(S,cb,w=200,h=150,aon=16,aol=.05,edge=.01,pls=[((-.5,.6,.4),.9,.2)]);L=lay(d,(.60,.60,.70),(WRM,),(1.0,));a=addl(L,(1,));k=d['m'];sd=np.clip((a@np.array([.3,.59,.11]))/215.,.3,1.1)
    t=np.zeros((110,224,3),np.uint8);t[:]=(1,2,3);t[0:26]=(196,64,36);t[84:]=(196,64,36);txt(t,(112,57),'IRON TABLETS',VT(32),(60,22,20),'mm');u=np.zeros((52,224,3),np.uint8);u[:]=(1,2,3);u[30:]=(196,64,36)
    for i in range(6):cv2.circle(u,(24+i*35,16),8,(196,64,36),-1)
    warp(a,k&(d['N'][...,2]>.0),t,cb,[(-x,y,-z),(x,y,-z),(x,y,z),(-x,y,z)],200,150,sd);warp(a,k,u,cb,[(-x,y,z),(x,y,z),(x,0,z),(-x,0,z)],200,150,sd);ol=k&~(cv2.erode(k.astype(np.uint8),np.ones((3,3)))>0);a[ol]=(22,8,12);o['box']=(a,k)
    dump('desk',o);b=o['bg'].copy();a,m=o['mark'];b[m]=a[m];c=np.zeros((520,200,3),np.uint8)+70;c[:190,:180][o['stamp'][1]]=o['stamp'][0][o['stamp'][1]];c[250:400,:200][o['box'][1]]=o['box'][0][o['box'][1]];svimg('desk',[b,c]);print(o['pt'])
