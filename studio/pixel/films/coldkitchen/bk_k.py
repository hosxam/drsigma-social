"""the kitchen inside the adrenal: a vault of golden cortex cells, range, copper pot, jars, order tube, hatch into the bloodstream"""
import sys;sys.path[:0]=['/home/claude/px/vid/unsentorder','/home/claude/px']
from room import *
import geo,time,pickle;t0=time.time()
OUT='/home/claude/px/vid/coldkitchen/';V=lambda p,m,s,n:(m,None,p,s,n)
ADR=hx('2e1404 562a08 844a0e b06c18 d49028 eab044 f6cc6c fce09c fff0c8 fffae8 ffffff')
COP=hx('240a08 441410 70261a 9c3e26 c25c36 dc7e4c eea26e f8c498 fee2c4 fff4e6 ffffff')
ENA=hx('06141c 0a2430 103a48 185262 226c7a 348890 52a4a4 7cc0b8 aad8cc d6eee4 f6fdfa')
TIL=hx('2c2434 4a3c50 6c5a70 8e7a8c ac98a4 c6b4b8 d8c8c4 e8dad0 f4eade fcf6ec ffffff')
STL=hx('141a28 222a3c 343e52 4a566c 647086 808c9e 9ea8b6 bac2cc d4dae0 eaeef0 ffffff');IRN=hx('08080e 101018 181822 22222e 2e2e3c 3e3e4e 525264 6c6c7e 8c8c9c b4b4c0 dcdce4')
BRS=P2['brass'];FLA=hx('1c0c20 30163a 4a2654 663a6c 825284 9e6e9a b88eb0 ceaec6 e2ccda f2e6ec ffffff');FLB=hx('40303c 645060 887284 a894a0 c2b0b8 d6c8cc e6dcdc f2ecea faf8f6 ffffff ffffff')
F0=-.9;ZB=-1.0
def cave():
    """gland tissue round the room: plump lipid-rich cells, arch plus the cut face in front"""
    g=np.random.default_rng(4);o=[];ic=trimesh.creation.icosphere(2);T=.118
    def add(x,y,z,r):v=ic.vertices*np.array([r*g.uniform(.92,1.15),r*g.uniform(.92,1.15),r*.8])@rot(0,0,g.uniform(0,90)).T+[x,y,z];o.append(trimesh.Trimesh(v,ic.faces,process=False))
    for i in range(-12,13):
        for j in range(-10,32):
            x,y=i*T+(j%2)*T/2+g.uniform(-.012,.012),F0+j*T*.88+g.uniform(-.012,.012);e=math.hypot(x/.75,max(0,y-.62)/.82)
            if e<1.:continue
            z=.10-.30*max(0,1.16-e)/.16;add(x,y,z,.070*g.uniform(.9,1.12))
    return cat(*o)
def tiles(x0,x1,y0,y1,hole=None,T=.118):
    o=[]
    for i in range(int((x1-x0)/T)+1):
        for j in range(int((y1-y0)/T)+1):
            a,b=x0+i*T,y0+j*T
            if hole and a+T>hole[0]-.01 and a<hole[1]+.01 and b+T>hole[2]-.01 and b<hole[3]+.01:continue
            o.append(rbox(a+.004,a+T-.004,b+.004,b+T-.004,ZB-.012,ZB+.006,.004,1))
    return cat(*o)
HO=(.44,.80,-.30,.22)
def kitchen():
    P=[V(ADR,cave(),'gloss','cave')];h=HO;A=lambda p,m,s,n:P.append(V(p,m,s,n))
    A(TIL[:7],cat(BX(-1.3,h[0],F0,1.9,ZB-.1,ZB-.004),BX(h[1],1.3,F0,1.9,ZB-.1,ZB-.004),BX(h[0],h[1],F0,h[2],ZB-.1,ZB-.004),BX(h[0],h[1],h[3],1.9,ZB-.1,ZB-.004)),'x','grout');A(TIL,tiles(-1.18,1.14,F0,1.7,h),'gloss','tile')
    A(hx('3a0610 5c0a18 801422 a4202c c4343a'),BX(-.2,1.3,-.9,.8,-1.42,-1.40),'flatc','ves');fr=lambda a,b,c,d:rbox(a,b,c,d,ZB-.10,ZB+.035,.012,2)
    A(BRS,cat(fr(h[0]-.035,h[0],h[2]-.03,h[3]+.035),fr(h[1],h[1]+.035,h[2]-.03,h[3]+.035),fr(h[0]-.035,h[1]+.035,h[3],h[3]+.035)),'gloss','hfr');A(P2['beam'],rbox(h[0]-.07,h[1]+.07,h[2]-.045,h[2],ZB-.14,ZB+.17,.012,2),'wood3','sill')
    T=.225;a=[];b=[]
    for i in range(-5,5):
        for k in range(-5,5):(a if (i+k)%2 else b).append(BX(i*T+.004,(i+1)*T-.004,F0-.02,F0,k*T+.004,(k+1)*T-.004))
    A(FLA,cat(*a),'gloss','ta');A(FLB,cat(*b),'gloss','tb');A(IRN,BX(-1.2,1.2,F0-.05,F0-.006,-1.2,1.2),'x','fg')
    # range
    A(ENA,cat(rbox(-.37,.37,-.84,-.14,-.98,-.42,.018,3),rbox(-.37,.37,-.14,.14,-.99,-.955,.01,2)),'gloss','range');A(IRN,cat(rbox(-.39,.39,-.14,-.10,-1.,-.39,.010,2),*[cyl((x,F0,z),(x,-.84,z),.025) for x in(-.33,.33) for z in(-.93,-.47)]),'gloss','top')
    A(ENA,rbox(-.30,.30,-.76,-.30,-.425,-.395,.016,3),'gloss','door');A(IRN,rbox(-.21,.21,-.67,-.42,-.398,-.388,.012,2),'gloss','win');A(BRS,cat(cyl((-.27,-.345,-.352),(.27,-.345,-.352),.012),cyl((-.25,-.345,-.352),(-.25,-.345,-.40),.009),cyl((.25,-.345,-.352),(.25,-.345,-.40),.009),*[cyl((x,-.205,-.425),(x,-.205,-.375),.026,20) for x in(-.27,-.135,0,.135,.27)],cyl((-.41,-.115,-.355),(.41,-.115,-.355),.010)),'gloss','brs')
    g=[]
    for cx,cz,R in((-.12,-.68,.150),(.235,-.68,.095)):
        for i in range(6):an=i*np.pi/3+.26;c_,s_=np.cos(an),np.sin(an);g+=[cyl((cx+.03*c_,-.018,cz+.03*s_),(cx+R*c_,-.018,cz+R*s_),.0085,8),cyl((cx+R*c_,-.018,cz+R*s_),(cx+R*c_,-.10,cz+R*s_),.0085,8)]
        g.append(lathe([(.001,-.10),(R*.55,-.10),(R*.55,-.072),(R*.42,-.060),(.001,-.058)],30,None,(cx,0,cz)))
    A(IRN,cat(*g),'gloss','grate')
    A(COP,cat(lathe([(.001,-.008),(.165,-.008),(.182,.012),(.186,.205),(.198,.212),(.198,.222),(.176,.222),(.172,.02),(.001,.012)],60,None,(-.12,0,-.68)),*[lathe([(.034,-.010),(.046,0),(.034,.010),(.026,0),(.034,-.010)],20,rot(90,0,0)@rot(0,0,0),(-.12+s*.205,.15,-.68)) for s in(-1,1)]),'gloss','pot');A(ADR,lathe([(.001,.186),(.172,.186),(.172,.180),(.001,.180)],50,None,(-.12,0,-.68)),'gloss','soup')
    A(IRN,cat(lathe([(.001,-.008),(.088,-.008),(.112,.040),(.106,.040),(.084,.0),(.001,.0)],40,None,(.235,0,-.68)),cyl((.32,.03,-.60),(.43,.05,-.42),.011,10)),'gloss','pan')
    hw=lambda y,a,z0,z1:np.array([(-a-.0,y,z0),(a,y,z0),(a,y,z1),(-a,y,z1)])
    A(STL,cat(loft([hw(.78,.36,-1.,-.50),hw(.83,.36,-1.,-.50),hw(1.02,.15,-1.,-.76),hw(1.7,.15,-1.,-.76)]),rbox(-.375,.375,.745,.80,-1.,-.48,.012,2)),'gloss','hood')
    # shelves with jars, ladles
    A(P2['beam'],cat(*[rbox(-.84,-.46,y-.028,y,-1.,-.80,.008,2) for y in(.24,.60)],*[cyl((x,y-.03,-.98),(x,y-.13,-.99),.012,8) for x in(-.80,-.50) for y in(.24,.60)]),'wood3','shelf')
    J=[(x,y) for y in(.24,.60) for x in(-.755,-.65,-.545)];jr=lambda r,h_,y0=0:[(.001,y0),(r,y0),(r*1.04,y0+.01),(r*1.04,h_-.02),(r*.8,h_),(.001,h_)]
    A(hx('2a3c4c 425a6a 5e7a88 7c98a2 9cb4bc bccdd2 d6e2e4 ecf3f3 ffffff ffffff ffffff'),cat(*[lathe(jr(.046,.175),26,None,(x,y,-.90)) for x,y in J]),'gloss','jar');A(BRS,cat(*[lathe([(.001,.175),(.043,.175),(.045,.18),(.045,.205),(.001,.212)],24,None,(x,y,-.90)) for x,y in J]),'gloss','lid')
    A(BRS,cat(cyl((-.84,.06,-.96),(-.44,.06,-.96),.009),*[cyl((x,.06,-.945),(x,-.13,-.945),.007,8) for x in(-.76,-.65,-.54)],*[ball((x,-.155,-.94),(.036,.036,.014)) for x in(-.76,-.65,-.54)]),'gloss','ladle')
    # order tube, ticket rail over the hatch
    A(BRS,cat(cyl((.62,1.7,-.84),(.62,.80,-.84),.050,26),lathe([(.050,.82),(.054,.80),(.080,.735),(.088,.735),(.060,.815)],30,None,(.62,0,-.84)),*[lathe([(.050,y-.02),(.062,y-.02),(.062,y+.02),(.050,y+.02)],26,None,(.62,0,-.84)) for y in(.92,1.22)]),'gloss','tube');A(STL,cat(rbox(.42,.84,.545,.585,-1.,-.955,.008,2),*[ball((x,.565,-.95),(.012,.012,.012)) for x in(.48,.57,.66,.75)]),'gloss','rail')
    A(BRS,cat(cyl((0,1.7,-.12),(0,1.13,-.12),.007,8)),'gloss','cord');A(ENA,lathe([(.001,1.15),(.03,1.145),(.05,1.11),(.135,1.03),(.13,1.03),(.045,1.10),(.001,1.12)],40,None,(0,0,-.12)),'gloss','shade');A(hx('fff0c0 fff8e0 ffffff'),ball((0,1.045,-.12),(.036,.036,.036)),'flatc','bulb');return P
PLS=[((0,.95,-.12),1.25,.30),((-.03,-.02,-.36),.62,.35),((.9,1.0,1.6),2.4,.35)]
CAM=dict(wide=camera(0,7,190,(0,.30,-.3)),stove=camera(-22,12,470,(-.02,-.10,-.6)),shelf=camera(16,3,640,(-.655,.47,-.9)),hatch=camera(-14,5,420,(.58,.16,-.9)))
PT=dict(b1=(-.12,-.055,-.53),pot=(-.12,.22,-.68),b2=(.235,-.055,-.60),pan=(.235,.04,-.68),hatch=((HO[0]+HO[1])/2,(HO[2]+HO[3])/2,ZB),mouth=(.62,.735,-.84),rail=(.615,.55,-.94),lamp=(0,1.03,-.12),oven=(0,-.545,-.385),floor=(.55,F0,-.35),bell=(-.42,1.02,-.7),jar=(-.65,.30,-.85),jar2=(-.65,.66,-.85),pr=(.066,-.055,-.68),pl=(-.306,-.055,-.68))
if __name__=='__main__':
    P=kitchen();n=int(sys.argv[1]) if len(sys.argv)>1 else 14;o={};S=[]
    for k,c in CAM.items():
        d=render([q for q in P if k=='wide' or q[4]!='cave'],c,aon=n,aol=.22,edge=.018 if k=='wide' else .010,pls=PLS);e=d['e'];nm=np.array(d['names']+['']);p=nm[d['pid']];L=[np.minimum(q*g,1.3) for q,g in zip(d['PL'],(1.5,1.9,1.4))];r={};soft=(p=='bulb')|(p=='ves')
        for i,(kk,co,am) in enumerate((('n',(.26,.36,.52),(.26,.30,.46)),('l',(.50,.40,.24),(.10,.08,.05)),('f',(1.0,.46,.14),(.02,.01,0)))):
            q=(2,0,1)[i];a=pal_(d,.18+.64*d['v']+.24*np.minimum(L[q],1))*(np.array(am)+q8(L[q])*np.array(co));a[e]=a[e]*.15+(np.array([10,5,18]) if i==0 else 0);r[kk]=np.clip(a,0,255).astype(np.uint8)
        r['ny']=(d['N']@c['R'][:,1] if 0 else (d['N']@c['R'])[...,1]).astype(np.float16);r['X']=d['X'].astype(np.float16);r['v']=d['v'].astype(np.float16);r['p']=d['pid'].astype(np.int8);r['names']=d['names'];r['e']=e;r['pt']={a:tuple(float(z) for z in proj(c,np.array([b]))[0,:2]) for a,b in PT.items()};r['ppm']=c['ppm'];o[k]=r;print(k,round(time.time()-t0),flush=True)
        u8=lambda a:np.clip(a,0,255).astype(np.uint8);S+=[u8(r['n'].astype(int)+r['l']+r['f']),u8(r['n'].astype(int))]
    pickle.dump(o,open(OUT+'a/kit.pkl','wb'));cv2.imwrite(OUT+'t/k.png',np.concatenate(S,1)[...,::-1])
