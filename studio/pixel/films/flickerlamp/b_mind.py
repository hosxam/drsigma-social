"""the dark room behind her eyes: one lamp that turns, a battery under it"""
from base_ import *
CM=camera(0,7,300,(0,0,0));PV=np.array([0,.115,.16]);BAT=(-.165,.165,-.335,-.215,.05,.27)
AIM=dict(face=(-.29,.27,-.36),words=(.27,.27,-.36),cup=(-.29,-.10,-.10),card=(.29,-.06,-.10),down=(0,-.215,.30),you=(.0,.16,1.2))
def shade(aim):
    a=np.array(aim,float)-PV;a/=np.linalg.norm(a);u=np.array([0,1.,0]) if abs(a[1])<.95 else np.array([1.,0,0]);x=np.cross(u,a);x/=np.linalg.norm(x);y=np.cross(a,x);R0=np.stack([x,a,y],1)   # lathe axis = aim
    f=lambda pr,n=48:(lambda m:trimesh.Trimesh(np.asarray(m.vertices)@R0.T+PV,m.faces,process=False))(lathe(pr,n))
    return [(f([(.001,-.050),(.020,-.048),(.030,-.030),(.034,-.010),(.050,.020),(.070,.055),(.080,.082),(.083,.086),(.079,.086),(.066,.056),(.045,.022),(.001,.015)]),None,PK['brass'],'gloss','shade'),(f([(.001,.012),(.018,.016),(.028,.034),(.028,.050),(.016,.066),(.001,.070)],24),None,hx('8a5a20 c89038 f0c060 fce08c fff2c0 fffbe6 ffffff ffffff'),'flatc','bulb')],a
def room_(aim):
    Z=-.55;P=[(BX(-4,4,-.62,-.58,Z,4),None,PK['ink'],'floor','floor')]
    # padded round wall: tall buttoned panels
    n=13
    def wall(u,v):
        x=lp(-.75,.75,u);q=x/.125;w=abs(math.sin(q*math.pi))**.45;y=lp(-.62,1.2,v);return (x,y,Z+.03*w+.35*(x/.75)**2+.004*math.sin(y*46))
    P.append((grid(wall,200,60),None,PK['lav'][:9]*np.array([.62,.58,.85]),'cloth','wall'))
    # frame for the face
    x,y=-.29,.27;P.append((cat(rbox(x-.100,x-.078,y-.128,y+.128,-.38,-.345,.006,2),rbox(x+.078,x+.100,y-.128,y+.128,-.38,-.345,.006,2),rbox(x-.100,x+.100,y+.106,y+.128,-.38,-.345,.006,2),rbox(x-.100,x+.100,y-.128,y-.106,-.38,-.345,.006,2)),None,PK['brass'],'gloss','frame'));P.append((BX(x-.08,x+.08,y-.108,y+.108,-.385,-.375),None,PK['teal'],'x','pic'))
    # two little shelves
    for s in(-1,1):P.append((cat(rbox(s*.29-.10,s*.29+.10,-.195,-.17,-.30,.02,.006,2),cyl((s*.29,-.19,-.14),(s*.29,-.60,-.14),.012)),None,PK['oak'],'wood3','shelf'))
    P.append((cat(lathe([(.001,0),(.036,0),(.046,.012),(.058,.055),(.062,.088),(.056,.088),(.050,.055),(.001,.05)],40,None,(-.29,-.17,-.10))),None,PK['red'],'gloss','cup'));P.append((cat(*[cyl((-.29+.060+.026*math.sin(a),-.17+.052+.026*math.cos(a),-.10),(-.29+.060+.026*math.sin(b),-.17+.052+.026*math.cos(b),-.10),.0065,8) for a,b in zip(np.linspace(0,3.14,10)[:-1],np.linspace(0,3.14,10)[1:])],lathe([(.001,0),(.075,.004),(.086,.012),(.080,.014),(.001,.008)],40,None,(-.29,-.171,-.10))),None,PK['red'],'gloss','cup2'))
    P.append((BX(.29-.052,.29+.052,-.165,-.012,-.115,-.110),None,PK['cream'],'x','card'))
    # battery plinth: dark cage, the cells are drawn live
    a,b,c,d,e,f=BAT;P.append((cat(rbox(a-.012,b+.012,d-.012,d+.012,e,f,.008,3),rbox(a-.012,b+.012,c-.012,c+.012,e,f,.008,3),rbox(a-.014,a+.012,c,d,e,f,.008,3),rbox(b-.012,b+.014,c,d,e,f,.008,3),rbox(b+.012,b+.034,(c+d)/2-.028,(c+d)/2+.028,e+.06,f-.06,.006,2)),None,PK['steel'],'gloss','cage'));P.append((BX(a,b,c,d,e,f-.012),None,PK['dark'],'x','cell'))
    P.append((cat(lathe([(.001,0),(.060,.0),(.062,.010),(.050,.018),(.016,.026),(.001,.026)],40,None,(0,d+.012,.16)),cyl((0,d+.02,.16),(-.045,-.035,.13),.0085),ball((-.045,-.035,.13),.014),cyl((-.045,-.035,.13),tuple(PV),.0085),ball(PV,.018)),None,PK['brass'],'gloss','stand'))
    s,ax=shade(aim);return P+s,ax
if __name__=='__main__':
    q=sys.argv[1]=='q';o={};I=[]
    for k,aim in AIM.items():
        P,ax=room_(aim);LP=PV+ax*.075
        d=render(P,CM,w=WP,h=HP,aon=4 if q else 11,aol=.25,edge=.012,pls=[(tuple(LP),.50,.03),((-1.,1.6,1.8),2.4,.3)])
        X=d['X']-PV;co=(X@ax)/(np.linalg.norm(X,axis=-1)+1e-9);cn=ss_(co,math.cos(math.radians(41)),math.cos(math.radians(30)));nm=np.array(d['names']+['']);p=nm[d['pid']];cn=np.where(np.isin(p,['bulb']),1.,cn);cn=np.where(p=='shade',np.maximum(cn*0,.10),cn);d['PL'][0]=d['PL'][0]*cn+.10*np.exp(-np.linalg.norm(X,axis=-1)/.35)
        r=lay(d,dict(n=(1,.9,(.24,.27,.52),(.22,.24,.46)),l=(0,2.4,(1.25,.86,.44),(0,0,0))));r.update(lamp=np.isin(p,['shade','bulb','stand']),bulb=p=='bulb',cell=p=='cell',pic=p=='pic',card=p=='card',lit=np.clip(d['PL'][0]*2.4,0,1.3).astype(np.float32),pt=pts(CM,lamp=LP,end=PV+ax*.62,pv=PV));o[k]=r;I.append(np.clip(r['n']*1.+r['l']*1.,0,255).astype(np.uint8));print(k,round(time.time()-t0,1),flush=True)
    a,b,c,d_,e,f=BAT;o['cells']=[pts(CM,a=(lp(a+.012,b-.012,i/10)+.003,d_-.014,f-.010),b=(lp(a+.012,b-.012,(i+1)/10)-.003,c+.014,f-.010)) for i in range(10)]
    if not q:dump('mind',o)
    saveim(I,'mind.png',1.)
