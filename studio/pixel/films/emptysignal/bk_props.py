"""order book, stamp, cold pack in its cloth, tablet, antibiotic bottle, thermometer"""
import sys;sys.path.insert(0,'/home/claude/px/vid/emptysignal')
import bk_room as B
from bk_room import *
LP=[((-.8,1.1,1.6),1.9,.30),((.9,.2,.9),.9,.2)]
def day(d,a=(.60,.58,.66),b=(.46,.44,.38),c=(.10,.14,.26)):
    e=d['e'];L0=np.minimum(d['PL'][0]*1.4,1.1);L1=np.minimum(d['PL'][1]*1.4,1.1);q=pal_(d,.10+.62*d['v']+.18*np.minimum(L0,1));q=q*(np.array(a)+q8(L0)*np.array(b)+q8(L1)*np.array(c));q[e]=q[e]*.12+np.array([10,6,20]);return np.clip(q,0,255).astype(np.uint8)
def spr(P,cam,w,h,edge=.012,aol=.12):d=render(P,cam,w=w,h=h,aon=16,aol=aol,edge=edge,pls=LP);return dict(im=day(d),m=d['m'],d=d)
PAG=hx('6a5648 92796a b89e88 d6c0a4 e8d8bc f4e8d0 faf2e0 fefaee ffffff')
def book():
    pz=lambda u:.075*(1-math.exp(-u/.045))*(1-.50*u/.5)+.012;P=[(cat(rbox(-.53,.53,-.40,.40,-.045,-.015,.014,4)),None,EM,'cloth','cover')]
    for i,g in enumerate((.0,.010,.020)):
        for s in(-1,1):P.append((grid(lambda u,v:(s*(.004+(.49+g*.7)*u),lp(-.365-g*.5,.365+g*.4,v),pz(.5*u)-g*1.0),46,20),None,PAG,'x','pg%d'%i))
    P.append((cat(*[rbox(sx*.50-.045,sx*.50+.045,sy*.37-.045,sy*.37+.045,-.050,-.006,.012,2) for sx in(-1,1) for sy in(-1,1)]),None,LM,'gloss','corner'));P.append((grid(lambda u,v:(.006+.022*v+.02*math.sin(u*5),lp(.40,-.52,u),pz(.03)+.010),30,4),None,RB_,'cloth','ribbon'))
    r=spr(P,camera(0,0,250,(0,-.02,0)),290,230);return dict(im=r['im'],m=r['m'])
def stamp():
    P=[(rbox(-.20,.20,0,.055,-.11,.11,.014,4),None,PK['oak'],'wood3','base'),(rbox(-.19,.19,-.028,.004,-.10,.10,.006,2),None,PC['red'],'x','rub'),(lathe([(.001,.05),(.055,.05),(.050,.075),(.030,.11),(.027,.16),(.045,.21),(.062,.255),(.060,.30),(.040,.33),(.001,.342)],40),None,PC['red'],'gloss','hnd'),(lathe([(.058,.05),(.062,.056),(.058,.066)],40),None,LM,'gloss','ring')]
    r=spr(P,camera(-14,24,330,(0,.15,0)),160,160);return dict(im=r['im'],m=r['m'])
ICE=hx('0a2a5a 12407e 1c5ca4 2e7cc4 4c9ede 74bcee 9cd6f6 c4eafc e4f8ff ffffff ffffff')
def cold():
    def pk(u,v):
        a=u*2-1;b=v*2-1;e=max(0,(1-abs(a)**6)*(1-abs(b)**6))**.45;q=.5+.5*math.cos(a*math.pi*3)*math.cos(b*math.pi*2);return (a*.31,.012+.085*e*(.72+.28*q),b*.225)
    def cl(u,v):
        a=u*2-1;b=v*2-1;x=a*.345+.01*math.sin(b*7);z=.125+b*.125+.012*math.sin(a*9);e=max(0,(1-abs(a)**8))**.4;return (x,.026+.094*e+.006*math.sin(a*22+b*6)+.005*math.sin(b*17),z)
    P=[(grid(pk,90,70),None,ICE,'gloss','pack'),(rbox(-.31,.31,.0,.02,-.225,.225,.01,3),None,ICE,'x','pb'),(grid(cl,90,60),None,PS,'cloth','cl'),(cat(*[grid(lambda u,v,c=c:(lambda p:(p[0],p[1]+.003,p[2]))(cl(u,c+.030*v)),90,4) for c in(.80,.88)]),None,EM[3:],'cloth','stripe')]
    r=spr(P,camera(-16,46,370,(0,.03,.01)),290,230);return dict(im=r['im'],m=r['m'])
def tab():
    h=[R0.wedge(i*math.pi+.35,(i+1)*math.pi+.35,.026,.0085,.0008,40) for i in range(2)];r=spr([(cat(*h),None,PK['tab'],'x','t')],camera(0,52,2600,(0,0,0)),170,150,.0024,.02);return dict(im=r['im'],m=r['m'])
AMB=hx('2a0e02 4c1c04 7a3208 a84e0e d07018 ec9430 fab85a fed68e fff0c8 ffffff')
def abx():
    P=[(lathe([(.001,0),(.105,0),(.115,.012),(.115,.27),(.10,.295),(.085,.30),(.085,.32)],50),None,AMB,'gloss','bot'),(lathe([(.10,.31),(.10,.385),(.092,.392),(.001,.394)],50),None,PS,'x','cap'),(cat(*[rbox(math.sin(a)*.1005-.004,math.sin(a)*.1005+.004,.315,.383,math.cos(a)*.1005-.004,math.cos(a)*.1005+.004,.003,1) for a in np.linspace(-1.5,1.5,17)]),None,PS[2:],'x','rib'),(lathe([(.1158,.06),(.1165,.062),(.1165,.23),(.1158,.232)],50),None,PAG[2:],'x','label')]
    cap=lambda x,z,a,y=.026:[(cyl((x,y,z),(x+.045*math.cos(a),y,z+.045*math.sin(a)),.024,20),RB_),(ball((x+.045*math.cos(a),y,z+.045*math.sin(a)),(.024,)*3),RB_),(cyl((x,y,z),(x-.045*math.cos(a),y,z-.045*math.sin(a)),.0232,20),PS),(ball((x-.045*math.cos(a),y,z-.045*math.sin(a)),(.0232,)*3),PS)]
    for j,(x,z,a) in enumerate(((-.17,.12,.5),(.02,.19,-.35),(.19,.10,1.2))):
        for i,(m,p) in enumerate(cap(x,z,a)):P.append((m,None,p,'gloss','c%d'%(i//2)))
    r=spr(P,camera(-8,16,400,(0,.17,0)),220,210);return dict(im=r['im'],m=r['m'])
def thermo():
    P=[(rbox(-.26,.10,-.045,.045,-.02,.02,.018,4),None,PS,'gloss','body'),(rbox(.09,.23,-.018,.018,-.012,.012,.010,3),None,EM[3:],'x','neck'),(cat(cyl((.23,0,0),(.29,0,0),.010,16),ball((.29,0,0),(.014,.010,.010))),None,PC['grey'][3:],'gloss','tip'),(rbox(-.20,-.02,-.026,.026,.018,.023,.004,2),None,NV[1:],'x','lcd'),(cyl((.045,0,.018),(.045,0,.026),.016,20),None,EM[3:],'x','bt')]
    c=camera(0,0,330,(.01,0,0));r=spr(P,c,210,60);return dict(im=r['im'],m=r['m'],lcd=[pr_(c,-.19,.022,210,60),pr_(c,-.03,-.022,210,60)])
def pr_(c,x,y,w,h):return tuple(float(q) for q in proj(c,np.array([(x,y,.02)],float),w,h)[0,:2])
if __name__=='__main__':
    o={k:globals()[k]() for k in('book','stamp','cold','tab','abx','thermo')};dump('props',o);L=[]
    for q in o.values():b=q['im'].copy();b[~q['m']]=(60,60,90);L.append(np.pad(b,((0,230-b.shape[0]),(0,3),(0,0))))
    cv2.imwrite(HERE+'t/props.png',cv2.resize(np.concatenate(L,1)[...,::-1],None,fx=1.3,fy=1.3,interpolation=0))
