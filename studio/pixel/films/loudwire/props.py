"""tube, stool pot, toilet, scales, plate, bowls, tablet: clean little models"""
import sys;sys.path.insert(0,'/home/claude/px/vid/loudwire')
from people import *
PLP=[((-1.2,1.6,1.4),2.0,.3),((1.2,.6,.8),1.4,.3)]
def rnd(P,yaw,pitch,ppm,cen,w,h,aon=14,gain=.70):
    d=render(P,camera(yaw,pitch,ppm,cen),w=w,h=h,aon=aon,aol=.12,edge=.004,pls=PLP);p=np.minimum(d['PL'][0]*1.4,1.2);q=np.minimum(d['PL'][1]*1.3,1.1);a=pal_(d,.12+gain*d['v']+.24*np.minimum(p,1)+.08*q);a=a*(np.array([.70,.68,.80])+q8(p)*np.array([.34,.32,.22]));a[d['e']]=a[d['e']]*.12+np.array([12,5,16]);return dict(im=np.clip(a,0,255).astype(np.uint8),m=d['m'],pid=d['pid'],names=d['names'],X=d['X'].astype(np.float32))
W_H=K_['white'];OAT=hx('4a2c10 6e4a20 94703a b69256 d0b076 e2c894 eedcb2 f6ead0 fcf6e6 ffffff ffffff');BRAN=hx('1c0a04 34160a 502610 6e3a1a 8a5028 a46a3a bc8654 d2a474 e4c49c f2e0c4 fcf4e6');BL=hx('2a0206 4a040c 700814 960f1e b81c2a d23440 e25a5e ee8884 f6b6ae fcdcd6 ffffff');SER=hx('4a3006 745010 a0741e c69a34 e0bc56 f0d680 f8e6a8 fcf2cc fffaea ffffff ffffff')
GLS=hx('20303e 34485a 4c6478 6a8498 8aa4b6 aac2d0 c6dae4 dcebf1 eef7fa ffffff ffffff')
def tube():
    r=.10;P=[(lathe([(.001,-.62),(.05,-.60),(.085,-.56),(r,-.50),(r,-.02),(.001,-.02)],40),None,BL,'gloss','red'),(lathe([(.001,-.018),(r,-.018),(r,.26),(.001,.27)],40),None,SER,'gloss','serum'),(lathe([(r+.004,.272),(r+.004,.52)],40),None,GLS,'gloss','glass')]
    P.append((lathe([(.001,.74),(.105,.74),(.122,.72),(.122,.52),(.001,.52)],48),None,K_['must'],'gloss','cap'));P.append((lathe([(r+.006,-.34),(r+.006,-.12)],40),None,W_H,'x','label'));return P
def pot():
    P=[(lathe([(.001,-.30),(.22,-.30),(.235,-.28),(.25,.16),(.001,.16)],56),None,W_H,'gloss','pot'),(lathe([(.001,.34),(.255,.34),(.275,.32),(.275,.17),(.001,.17)],64),None,K_['cob'],'gloss','lid'),(lathe([(.244,-.18),(.2485,.08)],56),None,K_['mint'],'x','label')]
    a=np.arange(48)*2*np.pi/48;P.append((cat(*[cyl((.275*np.cos(q),.19,.275*np.sin(q)),(.275*np.cos(q),.31,.275*np.sin(q)),.006,5) for q in a]),None,K_['cob'],'x','rib'));return P
def toilet():
    sup=lambda y,rx,rz,z0:np.stack([rx*np.cos(np.linspace(0,2*np.pi,60,endpoint=False)),np.full(60,y),z0+rz*np.sin(np.linspace(0,2*np.pi,60,endpoint=False))],1)
    b=loft([sup(-.42,.001,.001,.0),sup(-.42,.13,.20,.0),sup(-.38,.125,.19,.0),sup(-.25,.11,.17,.02),sup(-.12,.15,.22,.06),sup(-.02,.20,.27,.09),sup(.03,.21,.29,.10),sup(.045,.20,.28,.10),sup(.045,.001,.001,.10)])
    lid=loft([sup(.05,.001,.001,.10),sup(.05,.215,.295,.10),sup(.075,.215,.295,.10),sup(.088,.20,.28,.10),sup(.09,.001,.001,.10)])
    P=[(b,None,W_H,'gloss','bowl'),(lid,None,K_['mint'],'gloss','lid'),(cat(rbox(-.24,.24,.06,.50,-.36,-.19,.03,4),rbox(-.26,.26,.50,.545,-.38,-.17,.02,3)),None,W_H,'gloss','tank'),(cat(cyl((0,.545,-.27),(0,.56,-.27),.035,20)),None,K_['must'],'gloss','btn')]
    P.append((BX(-1.2,1.2,-.46,-.42,-.42,1.2),None,K_['cob'],'floor','floor'));T=.16;P.append((cat(*[BX(i*T+.004,i*T+T-.004,-.42+j*T,-.42+j*T+T-.008,-.44,-.42) for i in range(-8,8) for j in range(12)]),None,K_['em'],'gloss','tl'));P.append((BX(-1.2,1.2,-.42,1.6,-.47,-.44),None,W_H,'x','gr'))
    P.append((cat(cyl((.40,.18,-.33),(.54,.18,-.33),.075,28)),None,W_H,'x','roll'));P.append((cat(BX(.405,.535,-.02,.18,-.262,-.256)),None,W_H,'x','paper'));return P
def scales():
    P=[(rbox(-.42,.42,-.05,.03,-.40,.40,.05,5),None,K_['cob'],'gloss','base'),(rbox(-.36,.36,.03,.036,-.34,.16,.004,2),None,K_['blk'],'x','mat'),(cyl((0,.032,.27),(0,.044,.27),.105,48),None,W_H,'x','dial')];return P
def plate():
    P=[(lathe([(.001,.0),(.26,.0),(.42,.045),(.43,.055),(.415,.058),(.27,.016),(.001,.014)],72),None,W_H,'gloss','plate')]
    r=np.random.default_rng(3);P.append((cat(*[ball((-.10+.10*r.normal(),.05+.03*r.random(),-.05+.075*r.normal()),(.019,.010,.010)) for _ in range(260)]),None,hx('8a8478 a69f90 c0b8a6 d6cfbd e6e0d0 f0ecde f8f5ea fdfbf4 ffffff ffffff ffffff'),'x','rice'))
    P.append((cat(ball((.13,.05,.07),(.13,.045,.075)),ball((.18,.055,.03),(.06,.035,.05))),None,hx('3a1806 5e2c0c 844416 a86024 c47e3a d89a56 e8b67a f2cea0 f8e2c4 fdf2e2 ffffff'),'gloss','chicken'))
    P.append((cat(*[ball((-.02+.045*math.cos(a)+.03*r.normal(),.05+.02*r.random(),.17+.03*math.sin(a)),(.022,.022,.022)) for a in np.linspace(0,6.28,16)]),None,hx('04200c 083818 105426 1c7034 2e8c44 48a65a 6cbe78 96d49c c0e6c2 e2f4e2 ffffff'),'gloss','peas'))
    P.append((cat(*[cyl((-.12+.035*i,.045,.15+.01*(i%2)),(-.17+.035*i,.045,.24),.016,10) for i in range(3)]),None,K_['must'],'gloss','carrot'))
    for s,x in((1,.54),(-1,-.54)):P.append((cat(rbox(x-.018,x+.018,.0,.012,-.05,.36,.006,2),rbox(x-.035,x+.035,.0,.014,-.28,-.05,.006,2)),None,W_H,'gloss','cut'))
    return P
def bowl(kind):
    P=[(lathe([(.001,-.20),(.13,-.20),(.15,-.17),(.27,-.06),(.335,.07),(.345,.09),(.33,.09),(.31,.05),(.001,.05)],72),None,K_['cob'] if kind=='oat' else K_['coral'],'gloss','bowl')];r=np.random.default_rng(5)
    if kind=='oat':
        def f(u,v):a=u*2*math.pi;q=v*.312;x,z=q*math.cos(a),q*math.sin(a);return (x,.055+.022*(1-v**4)+.010*math.sin(x*26+z*9)*math.cos(z*24-x*7)*(1-v**6),z)
        P.append((grid(f,90,30),None,OAT,'x','oats'));o=[]
        for _ in range(110):
            a,q=r.uniform(0,6.28),.29*math.sqrt(r.random());m=ball((0,0,0),(.023,.006,.015));o.append(trimesh.Trimesh(np.asarray(m.vertices)@rot(r.normal(0,14),r.uniform(0,360),r.normal(0,14)).T+np.array([q*math.cos(a),.076+.006*r.random()-.01*(q/.29)**3,q*math.sin(a)]),m.faces,process=False))
        P.append((cat(*o),None,OAT,'x','flake'));P.append((cat(*[ball((q*math.cos(a),.10,q*math.sin(a)),(.026,.022,.026)) for a,q in((.5,.10),(1.6,.12),(2.9,.08),(4.2,.13),(5.4,.09))]),None,hx('0a0828 141044 221c66 342e88 4a46a6 6864c0 8c8ad6 b2b2e6 d4d4f2 eeeefa ffffff'),'gloss','berry'))
    else:
        o=[]
        for i in range(320):
            a,q=r.uniform(0,6.28),.30*math.sqrt(r.random());L=.024+.018*r.random();d=rot(r.uniform(-30,30),r.uniform(0,360),r.uniform(-30,30))@np.array([L,0,0]);c=np.array([q*math.cos(a),.07+.045*r.random()*(1-(q/.31)**2)+.01,q*math.sin(a)]);o.append(cyl(c-d,c+d,.007+.003*r.random(),6))
        P.append((lathe([(.001,.07),(.31,.055)],50),None,BRAN,'x','bed'));P.append((cat(*o),None,BRAN,'x','bran'))
    return P
def tablet():return [(lathe([(.001,-.10),(.22,-.10),(.29,-.07),(.30,-.03),(.30,.03),(.29,.07),(.22,.10),(.001,.105)],80),None,W_H,'gloss','tab'),(rbox(-.29,.29,.098,.110,-.012,.012,.004,2),None,K_['blk'],'x','line')]
if __name__=='__main__':
    o={};o['tube']=rnd(tube(),0,6,200,(0,.06,0),120,310);o['pot']=rnd(pot(),0,14,250,(0,.02,0),170,200);o['toilet']=rnd(toilet(),-24,18,300,(.02,.05,0),300,300);o['loo']=rnd(toilet(),-20,14,185,(-.16,.06,0),300,170);o['scales']=rnd(scales(),-16,48,150,(0,0,0),150,140);o['plate']=rnd(plate(),0,54,230,(0,.02,.02),300,220);o['oat']=rnd(bowl('oat'),0,40,300,(0,-.03,0),230,220);o['bran']=rnd(bowl('bran'),0,40,300,(0,-.03,0),230,220);o['tab']=rnd(tablet(),-24,42,230,(0,0,0),160,140)
    pickle.dump(o,open(A_+'props.pkl','wb'),4);hh=310;show=[np.pad(np.where(v['m'][...,None],v['im'],np.uint8([60,70,110])),((0,hh-v['im'].shape[0]),(0,3),(0,0))) for v in o.values()];cv2.imwrite(HERE+'t/pr.png',np.concatenate(show,1)[...,::-1]);print(time.time()-t0)
