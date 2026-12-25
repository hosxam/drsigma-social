"""props on their own: brass balance at 13 tilts, drip bags, vials, blood tubes, plate, box, bathroom scale, drip chamber + cannula hand-free line"""
from geo import *
from room import lathe,pal_,q8,P2
from b_room import G_,PLS
import pickle,time;t0=time.time()
A_=HERE+'a/';A=sys.argv[1:];q='q' in A;AO=4 if q else 14
Q_=dict(brass=P2['brass'],glass=hx('28445a 3c6078 547e96 70a0b4 90bcca aed4dc c8e6ea def2f4 f0fafa ffffff ffffff'),flu=hx('0c2a4a 14406a 1e5a8c 2c78ac 4296c8 64b2dc 8ccaea b2e0f4 d6f0fa f2fbfe ffffff'),amb=hx('2c1002 4e1f04 78340a a04e12 c66c1c e28c30 f2ac54 fac986 fee2b6 fff4e0 ffffff'),wh=G_['enam'],red=G_['red'],ind=G_['ind'],teal=G_['teal'],steel=G_['steel'],wood=G_['pine'],rub=hx('0c0c14 181824 262636 36364a 484860 5c5c78 747492 9090ac b0b0c6 d2d2e0 f0f0f6'),
 sug=hx('3a1430 5a2048 7e3264 a24a80 c0669a d686b0 e6a6c6 f2c4da f9deea fef2f7 ffffff'),bread=hx('341404 5c2a0a 864614 ae6624 cc883e e0a860 eec688 f8deb0 fef0d4 fffaec ffffff'),lime=hx('1c3004 345408 588410 88b81c a8d42c c8ec4c defa7a f0ffae fbffd8 ffffff ffffff'))
PL=[((-1.2,1.6,1.8),2.4,.35)]
def bk(P,ppm,cen,yaw=0,pitch=10,w=300,h=520):
    d=render(P,camera(yaw,pitch,ppm,cen),w=w,h=h,aon=AO,aol=.18,edge=.012,pls=PL);v=.12+.62*d['v']+.30*np.minimum(d['PL'][0]*1.3,1.1);a=pal_(d,v);a=a*np.array([.94,.90,.92]);a[d['e']]=(20,8,18);nm=np.array(d['names']+['']);p=nm[d['pid']];return dict(im=np.clip(a,0,255).astype(np.uint8),m=d['m'],p={n:p==n for n in set(d['names'])},cam=camera(yaw,pitch,ppm,cen))
def crop_(o):
    ys,xs=np.nonzero(o['m']);s=np.s_[max(0,ys.min()-2):ys.max()+3,max(0,xs.min()-2):xs.max()+3];o['im']=o['im'][s];o['m']=o['m'][s];o['p']={k:v[s] for k,v in o['p'].items()};o['off']=(s[1].start,s[0].start);return o
O={}
def put_(n,o):O[n]=o;print(n,o['im'].shape,round(time.time()-t0,1),flush=True)
def rotx(m,c,a):return m
def balance(a):
    """a degrees, + = right pan down"""
    P=[];c=np.array([0,.56,0]);t=math.radians(a);R=np.array([[math.cos(t),math.sin(t),0],[-math.sin(t),math.cos(t),0],[0,0,1]])
    P.append((lathe([(.001,0),(.20,0),(.205,.015),(.19,.035),(.15,.05),(.07,.07),(.035,.10),(.026,.16),(.034,.18),(.022,.21),(.018,.40),(.028,.42),(.018,.45),(.018,.60),(.030,.62),(.022,.65),(.001,.69)],48),None,Q_['brass'],'gloss','stand'))
    X_=np.linspace(-1,1,41);T=lambda p:(np.asarray(p,float)@R.T)+c;ct=np.array([T([x*.42,.030*(1-x*x)+.012*math.cos(x*9.4),0]) for x in X_]);th=np.linspace(0,2*math.pi,16,endpoint=False);tg=np.gradient(ct,axis=0);tg/=np.linalg.norm(tg,axis=1,keepdims=True);bm=[loft([c_+lp(.022,.012,abs(x))*(np.outer(np.cos(th),[-g_[1],g_[0],0])+np.outer(np.sin(th),[0,0,1.])) for c_,g_,x in zip(ct,tg,X_)])];bm[0].fix_normals();P.append((cat(*bm,cyl(c+[0,0,-.03],c+[0,0,.045],.030,28),*[ball(T([s*.42,.012,0]),(.020,.020,.020)) for s in(-1,1)]),None,Q_['brass'],'gloss','beam'));P.append((cat(ball(c+[0,0,.05],(.018,.018,.010))),None,Q_['red'],'gloss','jew'))
    nd=[cyl(T([0,-.02,.05]),T([0,-.17,.05]),.005,8)];P.append((cat(*nd),None,Q_['red'],'gloss','ndl'))
    pn=[]
    for s in(-1,1):
        e=T([s*.42,.0,0]);b=e+[0,-.30,0];ch=[]
        for k in range(3):
            an=math.pi*2*k/3+.5;r_=b+[.135*math.cos(an),0,.135*math.sin(an)];n=16;ch+=[ball(e+(r_-e)*i/n,(.0055,.0085,.0055)) for i in range(n+1)]
        P.append((cat(*ch),None,Q_['steel'],'gloss','ch'));P.append((lathe([(.001,-.045),(.06,-.040),(.11,-.022),(.140,.004),(.146,.006),(.142,.010),(.105,-.012),(.055,-.030),(.001,-.034)],44,None,b),None,Q_['brass'],'gloss','pan%d'%(s>0)));pn.append(b)
    return P,pn
def bag(pal,lab,w=.13,h=.36):
    """a drip bag: soft pillow of fluid in clear film, two ports, an eyelet, paper label"""
    def f(sg):
        def g(u,v):
            x=2*u-1;y=2*v-1;e=max(0,(1-abs(x)**3.2)*(1-abs(y)**5))**.55;return (x*w*(1-.05*math.cos(y*1.6)**4),h/2*y,sg*(.004+.050*e*(1.05-.35*y))+.0022*math.sin(x*14+y*9)*e)
        return grid(g,60,110)
    P=[(cat(f(1),f(-1)),None,Q_[pal],'gloss','bag')];P.append((cat(rbox(-w*.86,w*.86,h/2-.012,h/2+.035,-.006,.006,.005,2)),None,Q_['glass'],'gloss','top'));P.append((cat(cyl((-.035,-h/2+.01,0),(-.035,-h/2-.055,0),.013,18),cyl((.035,-h/2+.01,0),(.035,-h/2-.070,0),.015,18)),None,Q_['wh'],'gloss','port'))
    P.append((grid(lambda u,v:(lp(-w*.74,w*.74,u),lp(-.085,.090,v),.078-.020*abs(2*u-1)**2.6),30,20),None,Q_[lab],'x','lab'));return P
def chamber():
    return [(cat(lathe([(.030,.0),(.034,.008),(.034,.135),(.030,.150),(.016,.158),(.012,.18)],28,None,(0,0,0))),None,Q_['glass'],'gloss','ch'),(cyl((0,.002,0),(0,-.05,0),.010,16),None,Q_['wh'],'gloss','out')]
def vial(pal,cap,lab):
    return [(lathe([(.001,0),(.062,0),(.068,.008),(.068,.135),(.060,.160),(.034,.178),(.032,.20),(.001,.20)],40),None,Q_[pal],'gloss','gl'),(lathe([(.040,.196),(.042,.20),(.042,.234),(.038,.240),(.001,.240)],36),None,Q_[cap],'gloss','cap'),(grid(lambda u,v:(.0705*math.sin(lp(-1.25,1.25,u)),lp(.022,.120,v),.0705*math.cos(lp(-1.25,1.25,u))),40,10),None,Q_[lab],'x','lab')]
def tubes():
    P=[(cat(rbox(-.22,.22,0,.025,-.06,.06,.008,2),rbox(-.22,.22,.115,.135,-.06,.06,.008,2),*[rbox(s*.205-.014,s*.205+.014,.0,.13,-.055,.055,.006,2) for s in(-1,1)]),None,Q_['wood'],'wood3','rack')]
    for i,(x,c) in enumerate(((-.12,'ind'),(0,'amb'),(.12,'teal'))):P.append((lathe([(.001,.022),(.018,.028),(.026,.045),(.026,.165)],24,None,(x,0,0)),None,Q_['red'],'gloss','bl'));P.append((lathe([(.027,.165),(.027,.235)],24,None,(x,0,0)),None,Q_['glass'],'gloss','gl'));P.append((lathe([(.032,.230),(.033,.275),(.028,.283),(.001,.283)],24,None,(x,0,0)),None,Q_[c],'gloss','cap'))
    return P
def plate():
    P=[(lathe([(.001,.012),(.16,.012),(.20,.022),(.262,.045),(.266,.050),(.258,.050),(.20,.030),(.15,.020),(.001,.020)],72),None,Q_['wh'],'gloss','plate'),(lathe([(.222,.0385),(.236,.0445),(.234,.0455),(.220,.0395)],72),None,Q_['ind'],'x','ring')]
    def loaf(c,a,s):
        def g(sg):return grid(lambda u,v:(((2*u-1)*.105*s),sg*.020*max(0,(1-abs(2*u-1)**5)*(1-abs(2*v-1)**5))**.4+.002*math.sin(u*40+v*31),(2*v-1)*.085*s*(1-.12*abs(2*u-1))),40,36)
        m=cat(g(1),g(-1));v=np.asarray(m.vertices);R=np.array([[math.cos(a),0,math.sin(a)],[0,1,0],[-math.sin(a),0,math.cos(a)]]);return trimesh.Trimesh(v@R.T+np.array(c),m.faces,process=False)
    P.append((cat(loaf((-.06,.045,-.02),.3,1.),loaf((-.03,.080,.0),.75,.95)),None,Q_['bread'],'cloth','toast'));r=np.random.default_rng(2)
    P.append((cat(*[ball((.10+.030*math.cos(k*2.2)*(k%3),.045+.012*(k%2),.05+.030*math.sin(k*2.2)*(k%3)),(.026,.022,.026)) for k in range(6)]),None,Q_['red'],'gloss','tom'));P.append((cat(*[grid(lambda u,v,k=k:(.07+.075*u*math.cos(k*.9+2)+(v-.5)*.05*math.sin(3.14*u)*-math.sin(k*.9+2),.036+.018*math.sin(u*3)+.004*k*.3,-.09+.06*u*math.sin(k*.9+2)+(v-.5)*.05*math.sin(3.14*u)*math.cos(k*.9+2)),10,5) for k in range(7)]),None,G_['leaf'],'x','leafy'))
    P.append((cat(cyl((.33,.012,.22),(.33,.012,.0),.009,10),*[cyl((.33+a,.012,-.0),(.33+a,.016,-.13),.0045,8) for a in(-.018,-.006,.006,.018)],cyl((.308,.012,0),(.352,.012,0),.008,8)),None,Q_['steel'],'gloss','fork'));return P
def box_():return [(rbox(-.17,.17,0,.19,-.045,.045,.004,2),None,Q_['wh'],'x','box'),(BX(-.171,.171,.0,.045,-.046,.0462),None,Q_['teal'],'x','band'),(cat(*[rbox(-.13+.09*i-.030,-.13+.09*i+.030,-.004,.028,.13,.19,.013,3) for i in range(4)]),None,Q_['teal'],'gloss','pill')]
def wscale():
    P=[(rbox(-.26,.26,0,.06,-.26,.26,.03,4),None,Q_['teal'],'gloss','base'),(rbox(-.22,.22,.055,.068,-.10,.22,.006,2),None,Q_['rub'],'rug','mat'),(cyl((0,.05,-.165),(0,.072,-.165),.082,48),None,Q_['steel'],'gloss','rim'),(cyl((0,.05,-.165),(0,.075,-.165),.072,48),None,Q_['wh'],'x','dial')];return P
if __name__=='__main__':
    if q:
        L=[bk(balance(14)[0],270,(0,.36,0),0,14),bk(bag('flu','wh'),700,(0,-.02,0),-14,4),bk(vial('amb','teal','wh'),1000,(0,.12,0),0,14),bk(tubes(),560,(0,.14,0),-18,16),bk(plate(),440,(.03,.05,0),0,48),bk(box_(),660,(0,.08,.05),-20,22),bk(wscale(),470,(0,.03,0),0,52),bk(bag('sug','wh'),700,(0,-.02,0),14,4)]
        for i,l in enumerate(L):l['im'][~l['m']]=(40,30,60)
        cv2.imwrite(HERE+'t/prop.png',np.concatenate([np.concatenate([l['im'] for l in L[i:i+4]],1) for i in(0,4)],0)[...,::-1]);print(time.time()-t0)
    else:
        B=[]
        for a in np.linspace(-16,16,17):
            P,pn=balance(a);o=bk(P,270,(0,.36,0),0,14);o['pn']=proj(o['cam'],np.array(pn))[:,:2];o['a']=a;o.pop('p');B.append(o)
        print('bal',time.time()-t0,flush=True);O['bal']=B
        for n,a in dict(bagK=(bag('flu','wh'),620,(0,-.02,0),-10,4),sugar=(bag('sug','wh'),620,(0,-.02,0),10,4),chamb=(chamber(),900,(0,.06,0),0,4),thia=(vial('amb','teal','wh'),1000,(0,.12,0),0,14),tubes=(tubes(),600,(0,.14,0),-14,14),plate=(plate(),440,(.03,.05,0),0,48),box=(box_(),660,(0,.08,.05),-16,22),wsc=(wscale(),480,(0,.03,0),0,56)).items():put_(n,crop_(bk(*a)))
        o=O['wsc'];c=proj(o['cam'],np.array([[0,.076,-.165],[.072,.076,-.165],[0,.076,-.237]]))[:,:2]-np.array(o['off']);o['dial']=c
        o=O['chamb'];pickle.dump(O,open(A_+'prop.pkl','wb'))
