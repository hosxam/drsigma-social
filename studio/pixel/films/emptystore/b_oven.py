from lib import *
CO=cam_(0,20,236,(0,1.22,0))
def oven():
    P=[];A=lambda m,p,s,n:P.append((m,None,p,s,n));cx,cy,rw,rh=0,1.24,.36,.33;Z=-.55
    # wall with an arched hole: columns of thin boxes
    xs=np.linspace(-rw,rw,49);bl=[BX(-3,-rw,-1,3.4,Z-.12,Z),BX(rw,3,-1,3.4,Z-.12,Z),BX(-rw,rw,-1,cy,Z-.12,Z)]
    for a,b in zip(xs,xs[1:]):m=(a+b)/2;bl.append(BX(a,b,cy+rh*np.sqrt(max(0,1-(m/rw)**2)),3.4,Z-.12,Z))
    A(cat(*bl),B['brick'],'brick','wall')
    vs=[]
    for i in range(17):                         # arch stones
        t=np.pi*(i+.5)/17;w=.075;m=rbox(-w*.50,w*.50,0,.115,-.02,.05,.010,2);v=np.asarray(m.vertices)@rot(0,0,np.degrees(t)-90).T+np.array([cx+rw*np.cos(t),cy+rh*np.sin(t),Z]);vs.append(trimesh.Trimesh(v,m.faces,process=False))
    A(cat(*vs),B['stone'],'wall','arch');A(rbox(-.52,.52,cy-.07,cy,Z-.1,Z+.12,.012,2),B['stone'],'wall','sill')
    A(cat(BX(-rw-.1,rw+.1,cy-.02,cy,-1.8,Z-.02)),B['brick'],'floor','oflo')
    A(cat(*[BX(a,b,cy+rh*np.sqrt(max(0,1-((a+b)/2/rw)**2))*1.03,cy+.6,-1.8,Z-.12) for a,b in zip(xs[::2],xs[2::2])],BX(-rw-.05,-rw,cy,cy+.5,-1.8,Z),BX(rw,rw+.05,cy,cy+.5,-1.8,Z)),B['brick'],'brick','vault');A(BX(-.6,.6,cy-.1,cy+.7,-1.85,-1.8),B['brick'],'brick','oback')
    A(cat(*[cyl((-.26+i*.05,cy+.03+.03*(i%3),-1.45-.06*(i%2)),(-.10+i*.05,cy+.05+.02*(i%2),-1.30),.028,9) for i in range(6)]),B['beam'],'wood3','logs')
    A(rbox(-1.6,1.6,.80,.86,-.25,.62,.014,3),B['oak'],'wood2','bench');A(cat(rbox(-1.6,1.6,.70,.80,-.21,.58,.01,2)),B['oak'],'wood3','apron')
    # hanging tools, a small shelf with jars
    A(cat(cyl((-.60,2.02,Z+.03),(.60,2.02,Z+.03),.010),*[cyl((x,2.02,Z+.03),(x,1.93,Z+.035),.006,8) for x in(-.48,-.30,.32,.50)]),B['steel'],'gloss','rack')
    A(cat(*[lathe([(.001,-.02),(.075,-.01),(.085,.02),(.08,.02),(.07,-.004),(.001,-.012)],24,rot(80,0,0),(x,1.84,Z+.05)) for x in(-.48,.50)],lathe([(.05,-.012),(.055,.0),(.05,.012)],20,rot(90,0,0),(.32,1.87,Z+.04))),B['brass'],'gloss','pans')
    return P
PLS=[((0,1.41,-1.15),.75,.35),((-1.2,2.4,1.6),1.9,.2),((0,1.37,-.35),.62,.25)]
if __name__=='__main__':
    d=render(oven(),CO,aon=16,aol=.22,edge=.02,pls=PLS);L=lay(d,(.44,.36,.46),((1.5,.78,.30),DAY,(1.5,.70,.28)),(2.0,1.15,.95));dump('oven',dict(n=L['n'],f=np.clip(L['L'][0].astype(int)+L['L'][2],0,255).astype(np.uint8),l=L['L'][1],pt=pts(CO,dict(mouth=(0,1.30,-.6),fire=(0,1.27,-1.35),bench=(0,.87,.2),bl=(-.36,.87,.2),br=(.36,.87,.2)))));print(pts(CO,dict(mouth=(0,1.30,-.6),fire=(0,1.27,-1.35),bench=(0,.87,.2),bl=(-.36,.87,.2),br=(.36,.87,.2))));svimg('oven',[addl(L,(1,1,1)),addl(L,(.2,.6,.2))])
