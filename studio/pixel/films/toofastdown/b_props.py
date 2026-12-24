"""the plane (plain, no name, no colours of any airline), and the drip pump seen close"""
from room import *
import time;t0=time.time();MEp='/home/claude/px/vid/toofastdown/'
WHT=hx('1c2036 2e3452 48506e 666e8a 868ea6 a4aabe c0c4d2 d8dae2 ecedf0 fafafa ffffff');GRY=hx('141a30 20284a 323c60 485478 606c90 7a86a6 969fba b2b9cc ced2de e8eaf0 ffffff');INK=P2['dark'];MNT=hx('06201e 0a3432 104c48 186660 22807a 309a92 4cb2a6 72c8ba 9edccf c8ece2 f0faf6');AMB=hx('2e1604 4e2a08 744410 9a6218 bc8226 d8a23c ecbe5c f8d684 fdeab0 fff7da ffffff')
def jet(gear=1.,flap=1.):
    a_=np.linspace(0,2*np.pi,40,endpoint=False);L=lambda pr:loft([np.stack([np.full(40,x),yo+r*np.sin(a_),r*np.cos(a_)],1) for x,r,yo in pr])
    fus=L([(-1.62,.005,-.03),(-1.58,.06,-.03),(-1.48,.115,-.02),(-1.32,.155,-.005),(-1.1,.17,0),(.75,.17,0),(1.1,.145,.02),(1.45,.09,.055),(1.72,.035,.085),(1.76,.004,.09)])
    def wing(x0,c0,x1,c1,z1,y0,y1,th,s):
        V=[]
        for x,c,z,y,t in((x0,c0,.0,y0,th),(x1,c1,z1*s,y1,th*.35)):
            for u,v in((0,0),(.12,.6),(.4,1),(.75,.55),(1,0),(.75,-.25),(.4,-.45),(.12,-.4)):V.append((x+u*c,y+v*t,z))
        F=[]
        for i in range(8):j=(i+1)%8;F+=[(i,j,i+8),(j,j+8,i+8)]
        F+=[(8,8+i,9+i) for i in range(1,7)];m=trimesh.Trimesh(np.array(V),np.array(F),process=False);m.fix_normals();return flat(m)
    P=[(fus,None,WHT,'gloss','fus'),(cat(*[wing(-.45,.72,.42,.20,1.75,-.07,.10,.055,s) for s in(1,-1)]),None,GRY,'gloss','wing'),(cat(*[wing(1.30,.32,1.62,.14,.62,.05,.09,.025,s) for s in(1,-1)]),None,GRY,'gloss','tailp')]
    f=wing(1.22,.44,1.66,.20,.60,0,0,.03,1);v=np.asarray(f.vertices).copy();f=trimesh.Trimesh(np.stack([v[:,0],v[:,2]+.10,v[:,1]],1),f.faces,process=False);f.fix_normals();P.append((f,None,GRY,'gloss','fin'))
    if flap:P.append((cat(*[BX(.10,.30,-.12,-.095,min(s*.18,s*.75),max(s*.18,s*.75)) for s in(1,-1)]),None,GRY,'gloss','flap'))
    e=[];ei=[]
    for s in(1,-1):e.append(cyl((-.56,-.17,s*.62),(-.20,-.17,s*.62),.088,30));ei.append(cyl((-.575,-.17,s*.62),(-.55,-.17,s*.62),.070,30))
    P.append((cat(*e,*[BX(-.48,-.22,-.10,-.03,s*.62-.012,s*.62+.012) for s in(1,-1)]),None,WHT,'gloss','eng'));P.append((cat(*ei),None,INK,'x','engi'))
    if gear:
        y=-.15-.20*gear;g=[cyl((-1.18,-.12,0),(-1.18,y,0),.014)]+[cyl((.05,-.12,s*.24),(.05,y,s*.24),.020) for s in(1,-1)];w=[cyl((-1.18,y,s*.035),(-1.18,y,s*.065),.050,20) for s in(1,-1)]+[cyl((.05+k*.055,y,s*.24+q*.05),(.05+k*.055,y,s*.24+q*.09),.056,20) for s in(1,-1) for q in(1,-1) for k in(1,-1)]
        P+=[(cat(*g),None,GRY,'gloss','strut'),(cat(*w),None,INK,'gloss','wheel')]
    return P
def pitchm(P,a):
    r=rot(0,0,a);return [(trimesh.Trimesh(np.asarray(m.vertices)@r.T,m.faces,process=False),)+q for m,*q in [(p[0],*p[1:]) for p in P]]
def pimg(P,cam,w,h,aon=12):
    d=render(P,cam,w,h,aon=aon,aol=.4,edge=.05,line=(12,16,36));im=d['im'].copy();nm=np.array(d['names']+[''])[d['pid']];A=d['X'];return d,im,nm
def plane():
    o={}
    # side on, nose to the left: approach attitude, then level on its wheels
    for n,a,g in(('app',-3.5,1),('app2',-1.,1),('flare',-6.,1),('roll',0.,1)):
        P=[(q[0],np.asarray(q[0].vertices),*q[2:]) for q in jet(g)];r=rot(0,0,a);P=[(trimesh.Trimesh(np.asarray(m.vertices)@r.T,m.faces,process=False),*q) for m,*q in P]
        d=render(P,camera(-14,8,70,(0,0,0)),290,130,aon=AO,aol=.4,edge=.05,line=(12,16,36));im=d['im'];nm=np.array(d['names']+[''])[d['pid']];A=d['A']
        k=(nm=='fus')&(np.abs(A[...,1]-.045)<.019)&(A[...,0]>-1.15)&(A[...,0]<1.12)&(np.mod(A[...,0],.09)<.046);im[k]=(255,214,130);k=(nm=='fus')&(A[...,0]<-1.36)&(A[...,1]>.03);im[k]=(70,96,140)
        o[n]=dict(im=im,m=d['m'],pts={q:tuple(proj(camera(-14,8,70,(0,0,0)),(np.array([p])@r.T),290,130)[0,:2]) for q,p in dict(nose=(-1.18,-.30,0),wl=(.42,.10,1.75),wr=(.42,.10,-1.75),main=(.05,-.41,.24),nw=(-1.18,-.40,0),tail=(1.86,.70,0)).items()});print(n,round(time.time()-t0,1),flush=True)
    pickle.dump(o,open(MEp+'a/plane.pkl','wb'));show([(q['im'],q['m']) for q in o.values()],MEp+'t/plane.png',1)
def pump():
    """close: pump body with a screen, one real knob (12 turns), the drip chamber above"""
    o={};cam=camera(-14,8,560,(0,.10,0));B=[(rbox(-.20,.20,-.24,.20,-.10,.08,.035,4),None,MNT,'gloss','box'),(rbox(-.165,.165,.02,.165,.07,.088,.010,3),None,WHT,'x','rim'),(BX(-.150,.150,.033,.152,.086,.092),None,INK,'x','lcd'),(cyl((0,-.115,.075),(0,-.115,.092),.098,44),None,WHT,'x','dialp'),(cat(cyl((.13,.2,-.02),(.13,.75,-.02),.010),cyl((-.24,-.9,-.13),(-.24,.9,-.13),.018),BX(-.25,-.19,-.05,.05,-.14,-.02)),None,GRY,'gloss','rod')]
    ch=[(cyl((.06,.30,.02),(.06,.44,.02),.034,30),None,GRY,'gloss','cham'),(cat(cyl((.06,.44,.02),(.06,.475,.02),.020,20),cyl((.06,.20,.02),(.06,.30,.02),.008,10),cyl((.06,.475,.02),(.06,.62,.02),.009,10)),None,WHT,'gloss','tube')]
    for i in range(9):
        a=lp(-120,120,i/8);r=rot(0,0,-a);k=cat(cyl((0,0,.09),(0,0,.135),.066,12),BX(-.010,.010,.012,.064,.133,.142));kb=trimesh.Trimesh(np.asarray(k.vertices)@r.T+[0,-.115,0],k.faces,process=False)
        d=render(B+ch+[(kb,np.asarray(k.vertices),AMB,'gloss','knob')],cam,300,520,aon=AO,aol=.15,edge=.02,line=(12,16,36));A=d['A'];nm=np.array(d['names']+[''])[d['pid']];im=d['im'];q=(nm=='knob')&(np.abs(A[...,0])<.010)&(A[...,1]>.012)&(A[...,2]>.12);im[q]=(120,30,30);o[i]=dict(im=im,m=d['m'])
        if i==0:
            q=lambda y0,y1,x0,x1,z:proj(cam,np.array([(x0,y1,z),(x1,y1,z),(x1,y0,z),(x0,y0,z)]))[:,:2];o['lcd']=q(.033,.152,-.150,.150,.092);o['mlcd']=nm=='lcd';o['knob']=proj(cam,np.array([(0,-.115,.14)]))[0,:2];o['cham']=proj(cam,np.array([(.06,.44,.05),(.06,.31,.05)]))[:,:2];o['mch']=nm=='cham'
    print('pump',round(time.time()-t0,1));pickle.dump(o,open(MEp+'a/pump.pkl','wb'));show([(o[i]['im'],o[i]['m']) for i in(0,4,8)],MEp+'t/pump.png',1)
if __name__=='__main__':
    AO=4 if 'q' in sys.argv else 14
    if 'plane' in sys.argv:plane()
    if 'pump' in sys.argv:pump()
