"""his face, live: the painter from people.py plus white brows, lines, beard and glasses"""
from people import *
from people import _b8
OW=hx('5a5464 726c7a 8e8894 aaa4ae c0bac2 d2ccd0 e2dede f0eeec fcfaf8')
class Old(Man):
    def __init__(s):
        super().__init__('bust');d=ld('bust');P=d['P'];s.sk=(P[...,2]>.02)&d['m'];r=np.random.default_rng(3);s.z=P[...,2]
        X,Y=s.X,s.Y;ax=np.abs(X);b=_b8(*X.shape);st=noise(*X.shape,2.2,5,.32);st2=noise(*X.shape,1.0,6,.6);g=(s.im@np.array([.3,.59,.11]))/255.
        yc=np.interp(ax,[0,20,27,40,52,62,72],[719,720,739,747,760,782,806]);yb=np.interp(ax,[0,30,55,75],[664,671,690,728]);low=np.clip((yc-Y)/7+.4,0,1)*np.clip((Y-yb)/7,0,1);mou=np.clip((31-ax)/4,0,1)*np.clip((757-.05*ax-Y)/3,0,1)*np.clip((Y-738.5+.18*ax)/2.5,0,1);cor=np.clip((9-np.abs(ax-30))/4,0,1)*np.clip((744-Y)/4,0,1)*np.clip((Y-716)/3,0,1)
        k=np.maximum(np.maximum(low,mou),cor)*((s.z>.020)|(Y<744))*(s.z>-.012)*((ax<np.interp(Y,[700,745,765,810],[80,72,69,66])));s.bm=(b+.5+.16*st<k*1.25)&(k>.05)&d['m'];s.bc=q_(np.clip(.22+.62*g+.11*st+.05*st2+.10*np.clip((ax-20)/40,0,1)*0,0,.99),OW,b);s.under=cv2.dilate(s.bm.astype(np.uint8),np.ones((3,3)))>0
        s.G={}
    def look(s,open=1.,gaze=(0,0),smile=0.,mouth=0.,brow=0.,pain=0.,pale=0.):
        key=tuple(np.round([open,*gaze,smile,mouth,brow,pain,pale],2))
        if key in s.G:return s.G[key]
        im=s.face((open,open),(1.7,1.7),gaze,smile,mouth,brow,pain,pale).copy();X,Y=s.X,s.Y;b=_b8(*X.shape)
        def ln(k,f):im[k&s.sk]=(im[k&s.sk]*f).astype(np.uint8)
        for j,y0 in enumerate((848,857,866)):ln((np.abs(Y-y0-1.6*np.cos(X*.11+j)-(1.2*brow-.0)+.0022*X*X)<.55)&(np.abs(X)<34-4*j),.76)
        for sd in(-1,1):
            cx=36.5*sd;u=(X-cx)*sd
            for k in(-1,0,1):ln((u>19)&(u<29)&(np.abs(Y-808-k*(3+.35*(u-19)))<.5),.72)
            ln((np.abs(Y-(796.5-4.*np.clip(1-(u/15)**2,0,1)))<.6)&(np.abs(u)<14),.72);ln((np.abs(Y-(790-4.*np.clip(1-(u/14)**2,0,1)))<.5)&(np.abs(u)<11),.84)
            yy=np.clip((766-Y)/26,0,1);ln((np.abs(X*sd-(17+15*yy**.8+2*smile))<.8)&(Y<766)&(Y>741),.72)
            if pain>.2:ln((np.abs(X-4.5*sd)<.6)&(np.abs(Y-822)<6),.62)
            # brow: pale and bushy
            q=(X-cx)/19.5*sd;yb=808.5+16.5+2.6*brow+3.0*(1-(q-.35)**2)-1.6-pain*(2.4*np.clip(.2-q,0,1.2))+pain*1.0*(q>.2);th=4.1*np.clip(1.12-.55*np.clip(q+.3,0,2)**1.2,0,1);h=np.sin(u*2.1-(Y-yb)*1.2);k=(np.abs(q)<1.12)&(np.abs(Y-yb)<th*(1+.12*h));im[k]=q_(np.clip(.55+.28*h,0,.99),OW,b)[k];im[(np.abs(q)<1.1)&(Y<yb-th*(1+.12*h))&(Y>yb-th*(1+.12*h)-.9)]=(150,92,72)
        # beard, with a gap that follows the lips
        dy=0
        m=s.bm.copy();lip=(np.abs(X/(28+2*smile))**2.4+np.abs((Y-(728.8+smile*1.5-6*mouth))/(9.6+6.5*mouth))**2.2<1);bc=s.bc;m&=~lip
        im[s.under&~m&s.sk&~lip&(b>0)]=(im[s.under&~m&s.sk&~lip&(b>0)]*.8).astype(np.uint8);im[m]=bc[m]
        if pale>0:im[m]=(im[m]*(1-.12*pale)).astype(np.uint8)
        # thin gold glasses
        for sd in(-1,1):
            cx=36.5*sd;r=(np.abs((X-cx)/23.5)**2.7+np.abs((Y-806)/18.5)**2.7)**(1/2.7);k=np.abs(r-1)<.052;im[k&s.m]=(232,178,66);im[(np.abs(r-1.06)<.022)&(Y<806)&s.m]=(110,62,26);im[(np.abs(r-.955)<.02)&(Y>806)&s.m]=(255,226,140);gl=(r<.92)&(np.abs((X-cx)*.8+(Y-806)-9)<1.5);im[gl]=np.clip(im[gl]*.6+100,0,255);k=(np.abs(Y-810)<1.3)&(X*sd>60)&(X*sd<76)&s.m;im[k]=(204,146,50)
        k=(np.abs(X)<14)&(np.abs(Y-811+.018*X*X)<1.5);im[k]=(232,178,66)
        if len(s.G)>60:s.G.clear()
        s.G[key]=im;return im
if __name__=='__main__':
    o=Old();L=[o.look(),o.look(.45,pale=.15),o.look(.8,(3,2),brow=.6,mouth=.25,pale=.25),o.look(.12,pain=1.,pale=.2),o.look(.9,smile=.7)]
    cv2.imwrite('/home/claude/px/vid/cupboarddoor/t/old.png',cv2.resize(np.concatenate([np.where(o.m[...,None],a,np.uint8([20,60,50])) for a in L],1)[60:440],None,fx=1.3,fy=1.3,interpolation=0)[...,::-1])
