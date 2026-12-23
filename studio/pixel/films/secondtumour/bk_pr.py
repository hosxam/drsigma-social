"""steel tray with instruments, the blocking gloved hand, urine cup, theatre doors"""
from bk_th import *
AO=5 if TEST else 18
def handle(x,z0,z1,y=.012):return rbox(x-.0055,x+.0055,y-.003,y+.003,z0,z1,.0025,3)
def tray():
    P=[(cat(rbox(-.30,.30,-.012,0,-.20,.20,.005,4),rbox(-.305,.305,-.006,.016,.192,.206,.006,3),rbox(-.305,.305,-.006,.016,-.206,-.192,.006,3),rbox(-.309,-.295,-.006,.016,-.2,.2,.006,3),rbox(.295,.309,-.006,.016,-.2,.2,.006,3)),None,Q['steelw'],'gloss','tray'),(rbox(-.284,.284,0,.005,-.18,.18,.002,5),None,Q['drape'],'cloth','cloth')]
    S=[];D=[]
    for x in(-.225,-.165):                                    # two scalpels
        S.append(handle(x,-.02,.13));bl=np.array([(x-.0055,.012,-.02),(x+.0055,.012,-.02),(x+.0065,.012,-.045),(x+.001,.012,-.078),(x-.0065,.012,-.052)]);v=np.concatenate([bl,bl-[0,.003,0]]);S.append(flat(trimesh.convex.convex_hull(v)))
    def ringh(cx,cz,r=.020):th=np.linspace(0,2*np.pi,22,endpoint=False);return cat(*[cyl((cx+r*np.sin(a),.013,cz+r*1.2*np.cos(a)),(cx+r*np.sin(b),.013,cz+r*1.2*np.cos(b)),.0042,8) for a,b in zip(th,np.roll(th,-1))])
    for x,l in((-.085,.15),(.0,.13),(.085,.15),(.17,.13)):          # clamps and scissors
        for s in(-1,1):S+=[ringh(x+s*.023,.125),cyl((x+s*.014,.013,.104),(x-s*.0035,.013,.01),.0046,8),cyl((x-s*.0035,.013,.01),(x-s*.001+(.006*s if x==.0 else 0),.013,.01-l*.75),.0042,8)]
        S.append(cyl((x,.010,.01),(x,.020,.01),.007,14))
    for s in(-1,1):S.append(cyl((.245+s*.009,.010,.10),(.245+s*.001,.012,-.12),.0038,8))    # forceps
    S.append(cyl((.245,.010,.095),(.245,.010,.13),.007,10));P.append((cat(*S),None,Q['steelw'],'gloss','inst'))
    D=[rbox(-.13+i*.09,-.06+i*.09,.005,.017,-.165,-.115,.006,3) for i in range(4)];P.append((cat(*D),None,Q['white'],'cloth','swab'));return P
def cup():
    th=np.linspace(0,2*np.pi,50,endpoint=False);R=lambda r,y:np.stack([r*np.sin(th),np.full(50,y),r*np.cos(th)],1)
    b=loft([R(.001,-.05),R(.030,-.05),R(.033,-.047),R(.0385,.030)]);l=loft([R(.0415,.028),R(.0425,.031),R(.0425,.047),R(.040,.050),R(.001,.050)]);lab=loft([R(.0342,-.034),R(.0378,.012)]);c=lab.triangles_center;lab=trimesh.Trimesh(lab.vertices,lab.faces[c[:,2]>.008],process=False)
    rb=cat(*[BX(-.0008+.0425*np.sin(a),.0008+.0425*np.sin(a),.032,.046,.0425*np.cos(a)-.0008,.0425*np.cos(a)+.0008) for a in th[::2]]);return [(b,None,hx('3a2204 6a4208 9a660e c48a18 e0aa2c f2c848 fadc72 fdeca4 fff6d2 ffffff ffffff'),'gloss','cup'),(cat(l,rb),None,Q['coral'],'gloss','lid'),(lab,None,Q['white'],'x','lab')]
def doors(a,b):
    zb=-.6;P=[(BX(-1.6,1.6,FL-.05,FL,-2.4,1.2),None,Q['flo'],'floor','floor')];X=[(-.80,-.10),(.10,.80)];D=.86
    P.append((cat(BX(-1.6,-.80,FL,2.4,zb-.1,zb),BX(-.10,.10,FL,2.4,zb-.1,zb),BX(.80,1.6,FL,2.4,zb-.1,zb),BX(-.8,-.1,D,2.4,zb-.1,zb),BX(.1,.8,D,2.4,zb-.1,zb)),None,Q['plum'],'wall','wall'))
    P.append((BX(-1.6,1.6,FL,2.4,-2.42,-2.4),None,Q['pad'],'x','back'))
    P.append((cat(BX(-1.6,-.86,-.10,-.02,zb,zb+.02),BX(-.04,.04,-.10,-.02,zb,zb+.02),BX(.86,1.6,-.10,-.02,zb,zb+.02)),None,Q['steelw'],'gloss','rail'))
    fr=[]
    for x0,x1 in X:fr+=[BX(x0-.05,x0,FL,D+.05,zb-.1,zb+.03),BX(x1,x1+.05,FL,D+.05,zb-.1,zb+.03),BX(x0-.05,x1+.05,D,D+.05,zb-.1,zb+.03)]
    P.append((cat(*fr),None,Q['steelw'],'gloss','fr'))
    for i,((x0,x1),an) in enumerate(zip(X,(a,b))):
        j=np.array([x0 if i==0 else x1,0,zb-.05]);R0=rot(0,an if i==0 else -an,0);f=lambda m:trimesh.Trimesh((m.vertices-j)@R0.T+j,m.faces,process=False);cx=(x0+x1)/2;th=np.linspace(0,2*np.pi,40,endpoint=False);z=zb-.02
        c=lambda r,zz:np.stack([cx+r*np.sin(th),.38+r*np.cos(th),np.full(40,zz)],1)
        P+=[(f(BX(x0+.005,x1-.005,FL+.01,D-.005,zb-.06,z)),None,Q['drape'] if i==0 else Q['shirt'],'cloth','door%d'%i),(f(cat(BX(x0+.02,x1-.02,FL+.02,FL+.34,z,z+.008),loft([c(.145,z),c(.145,z+.02),c(.115,z+.02),c(.115,z)]),BX(*((x1-.16,x1-.05) if i==0 else (x0+.05,x0+.16)),-.18,.10,z,z+.010))),None,Q['steelw'],'gloss','kick'),(f(loft([c(.115,z+.004),c(.001,z+.004)])),None,Q['glas'],'gloss','port')]
    for i,(x0,x1) in enumerate(X):P.append((rbox(x0+.02,x1-.02,D+.12,D+.32,zb,zb+.10,.02,4),None,Q['pad'],'gloss','sign%d'%i))
    return P
DC=camera(0,3,176,(0,.32,0))
if __name__=='__main__':
    t0=time.time();o={}
    TC=camera(-14,52,440,(0,0,.0));d=render(tray(),TC,w=330,h=300,aon=AO,aol=.05,edge=.004,pls=[((-.5,.8,-.2),1.1,.2)]);L=np.minimum(d['PL'][0]*1.5,1.4)[...,None];n=d['im'].astype(float);o['tray']=dict(on=(n*(np.array([.62,.68,.74])+L*np.array([.70,.62,.46]))).clip(0,255).astype(np.uint8),off=(n*np.array([.34,.44,.62])).astype(np.uint8),m=d['m'],sc=[tuple(map(float,proj(TC,(x,.012,-.05),330,300)[:2])) for x in(-.225,-.165)])
    d=render(cup(),camera(-14,14,2100,(0,0,0)),w=220,h=260,aon=AO,aol=.03,edge=.004,line=(24,14,8));o['cup']=dict(im=d['im'],m=d['m'],lab=np.array(d['names']+[''])[d['pid']]=='lab')
    st=[(0,0),(28,0),(62,0),(88,0),(0,28),(0,62),(0,88)];D_=[]
    for a,b in st:
        d=render(doors(a,b),DC,aon=AO,aol=.35,edge=.03,pls=[((0,1.7,1.0),1.7,.2)]);L=np.minimum(d['PL'][0]*1.4,1.3)[...,None];nm=np.array(d['names']+[''])[d['pid']];D_.append(dict(im=(d['im']*(np.array([.46,.48,.62])+L*np.array([.62,.56,.50]))).clip(0,255).astype(np.uint8),back=(nm=='back'),door=nm.astype('U4')=='door',z=d['X'][...,2].astype(np.float16)))
    o['doors']=D_;o['sg']=[tuple(map(float,proj(DC,(x,.86+.22,-.5))[:2])) for x in(-.45,.45)];print(o['sg'],o['tray']['sc'],time.time()-t0,flush=True)
    # the hand that stops everything: flat glove, seen from above, fingers to the left
    from bk_hd import stop;o['hand']=stop(5 if TEST else 16);print(time.time()-t0)
    pickle.dump(o,open(A_+('pr_t' if TEST else 'pr')+'.pkl','wb'))
    def on(q,k='im',b=(60,60,70)):a=q[k].copy();a[~q['m']]=b;return a
    pad=lambda a,h=520:np.pad(a,((0,h-a.shape[0]),(0,4),(0,0)))
    cv2.imwrite(T_+'pr.png',np.concatenate([pad(on(o['tray'],'on')),pad(on(o['cup'])),pad(D_[0]['im']),pad(D_[2]['im']),pad(D_[6]['im']),pad(on(o['hand']))],1)[...,::-1])
