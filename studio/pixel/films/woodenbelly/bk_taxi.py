"""inside the cab at night, seen from the dashboard: the driver at the wheel, hand in the small of his back, hand on his upper belly"""
import sys
from bk_er import *
VIN=hx('0a0a10 15151e 22222e 32323f 454452 5a5866 72707c 8e8c96 acaab2 ccCACe f0eef0'.lower());AMB=hx('1c1006 341e0a 4e3010 6c4618 8a5e24 a87a36 c2984e d8b46e eacc94 f6e2bc fff6e4');BLK=hx('040408 08080e 0e0e16 161620 20202c 2c2c3a 3c3c4c 525264 6e6e80 9494a4 c4c4d0')
FXX=.34
def cabin():
    X=.80;P=[(cat(rbox(-X,X,-.50,-.17,-.75,-.32,.06,4),rbox(-X,X,-.22,.40,-.95,-.74,.07,4),*[rbox(s*.45-.12,s*.45+.12,.40,.57,-.92,-.80,.05,4) for s in(-1,1)]),None,AMB,'cloth','rear')]
    s=[]
    for c in(-FXX,FXX):s+=[rbox(c-.25,c+.25,-.24,.50,-.36,-.20,.07,5),rbox(c-.14,c+.14,.57,.76,-.34,-.23,.05,4),cyl((c-.07,.48,-.28),(c-.07,.60,-.28),.010),cyl((c+.07,.48,-.28),(c+.07,.60,-.28),.010),rbox(c-.25,c+.25,-.30,-.14,-.25,.30,.06,4)]
    P.append((cat(*s),None,VIN,'cloth','seat'))
    y0,y1=.26,.88;d=[]
    for q in(-1,1):
        a,b=sorted((q*X,q*(X+.10)));d+=[BX(a,b,-.6,y0,-1.0,.9),BX(a,b,y1,1.1,-1.0,.9),BX(a,b,y0,y1,-1.0,-.86),BX(a,b,y0,y1,-.36,-.26),BX(a,b,y0,y1,.60,.9)]
    P.append((cat(*d),None,VIN,'wall','door'));P.append((cat(BX(-X,X,.30,.36,-1.25,-.9),BX(-X-.1,X+.1,.90,1.1,-1.3,-.9),BX(-X-.1,-X+.09,.3,1.,-1.25,-1.0),BX(X-.09,X+.1,.3,1.,-1.25,-1.0)),None,VIN,'wall','shelf'));P.append((BX(-X-.1,X+.1,1.0,1.1,-1.3,.7),None,AMB,'wall','roof'))
    P.append((BX(-X,X,-.62,-.55,-1.2,.9),None,BLK,'x','floor'))
    # belt on the door pillar, steering wheel
    return P
WC=np.array([FXX,.13,.40]);WR=rot(-26,0,0)
def wheel():
    th=np.linspace(0,2*np.pi,60,endpoint=False);a=np.stack([.175*np.cos(th),.175*np.sin(th),0*th],1);T=[cyl(p,q,.0145,10) for p,q in zip(a,np.roll(a,-1,0))]+[ball((0,-.01,0),(.055,.045,.025)),cyl((-.17,0,0),(.17,0,0),.013),cyl((0,0,0),(0,-.17,0),.013)];m=cat(*T);return [(trimesh.Trimesh(np.asarray(m.vertices)@WR.T+WC,m.faces,process=False),None,BLK,'gloss','wheel')]
wp=lambda g:np.array([.175*math.cos(math.radians(g)),.175*math.sin(math.radians(g)),.0])@WR.T+WC
SIT=dict(sc=1.,sx=1.,rroot=(0,0,0),root=(FXX,-.055,-.10),hipL=(-80,0,-8),hipR=(-80,0,8),knL=(62,0,0),knR=(62,0,0),waist=(0,0,0),neck=(6,0,0))
N3=(0,-.2,-1)
def poses():
    A=dict(SIT);L_=lambda P:hold2(P,wp(28)+[0,.0,-.03],'L',(-.5,.55,.7),(0,-.3,1))
    A=L_(A);A=hold2(A,wp(152)+[0,.0,-.03],'R',(.5,.55,.7),(0,-.3,1));o=[A,dict(A,neck=(8,-7,2))]
    B=dict(SIT,waist=(14,0,-6),neck=(2,4,8));B=L_(B);B=hold2(B,poser(B)(np.array([[-.05,.13,-.15]]),'b_tee')[0],'R',(1,-.2,.0),(.0,.0,1));o+=[B,dict(B,neck=(-2,8,12))]
    C=dict(SIT,waist=(12,0,3),neck=(20,6,-4));C=L_(C);t=bel(C,-.0,.235,.03);C=hold2(C,t,'R',(1,.12,.1),-beln(C,0,.23));o+=[C,dict(C,neck=(14,-8,-2))];return o
PLT=[((.2,.9,1.4),1.5,.25),((1.5,1.0,.5),1.2,.15),((.34,.05,.62),.55,.15)]   # sky fill, street lamp by the window, dash glow
CT=camera(-9,7,352,(.27,.33,0))
def go(P,cam,aon,face,edge=.02):
    d=render(cabin()+patient(P)+wheel(),cam,aon=aon,aol=.3,edge=edge,pls=PLT);k,fl,wd=flannel(d);paint(d,**dict(dict(o=.9,mouth=0.,brow=-.3),**face),who='skin');d['ovm']|=k;d['ovc'][k]=fl[k];e=d['e'];o={}
    for n,L,c,amb in(('f',d['PL'][0]*1.3,(.44,.50,.74),(.26,.30,.46)),('s',d['PL'][1]*1.7,(1.25,.78,.34),(0,0,0)),('r',d['PL'][2]*1.1,(.35,.95,.80),(0,0,0))):
        a=pal_(d,.18+.66*d['v']+.24*np.minimum(L,1))*(np.array(amb)+q8(np.minimum(L,1.25))*np.array(c));a[e]=a[e]*.1+np.array([5,4,8]);a[~d['m']]=0;o[n]=np.clip(a,0,255).astype(np.uint8)
    o['m']=d['m'];o['pt']=proj(cam,bel(P,0,.235)[None])[0,:2];return o
if __name__=='__main__':
    a=sys.argv[1];q='q' in sys.argv
    if a=='pose':pickle.dump(poses(),open(AA+'tp.pkl','wb'))
    TP=pickle.load(open(AA+'tp.pkl','rb'));F=[dict(),dict(gaze=-.003),dict(o=.5,mouth=.35,brow=-1.),dict(o=.05,mouth=.5,brow=-1.),dict(o=.7,mouth=.1,brow=-1.),dict(o=.35,mouth=.35,brow=-1.)];o=[]
    for i in((0,2,4) if q else range(6)):o.append(go(TP[i],CT,4 if q else 11,F[i]));print(i,time.time()-t0,flush=True)
    pickle.dump(o,open(AA+'taxi.pkl','wb'));cv2.imwrite(TT+'taxi.png',np.concatenate([np.clip(z['f'].astype(int)+z['s']*.7+z['r']*.6,0,255).astype(np.uint8) for z in o],1)[...,::-1])
