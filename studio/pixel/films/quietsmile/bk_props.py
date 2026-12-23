"""hospital cot with him in it (and a younger baby with a drip), bottle, urine pot, blood tubes"""
from bk_room import *
W1=lambda n,o:(pickle.dump(o,open(A_+n+'.pkl','wb')),print(n,round(time.time()-t0,1),flush=True))
NV=hx('0a1430 122044 1c3060 28447e 385c9c 4e78b4 6c96c8 90b2d8 b4cde6 d6e5f2 f6fafd');WH=PC['white'];AMB=hx('5a2c06 8c5208 b87410 dc9c20 f0bc3c fad468 fee694 fff2c0 fffbe4 ffffff');RD=PC['red'];CLR=hx('4a6478 6c8a9e 8eacbe b0cad8 cce0ea e0eff5 f0f8fb fafdff ffffff ffffff')
YS=hx('5a4a10 86701c b0962c d2b848 e8d070 f6e498 fdf2c0 fffae0 ffffff')
def cotp(drip=False):
    P=[(BX(-2.4,2.4,-.95,-.90,-2.4,2.0),None,NV,'floor','floor')]
    P.append((rbox(-.30,.30,-.10,-.03,-.46,.44,.03,4),None,PL_['linen'],'cloth','matt'));P.append((grid(lambda u,v:(lp(-.285,.285,u),-.022+.006*math.sin(u*17+v*9)+.005*math.sin(v*31-u*8),lp(-.44,.42,v)),60,70),None,U_['plum'] if drip else hx('0a2a2c 104044 18585c 227276 309090 48aaa6 6cc2ba 98d8ce c4eae2 e6f8f4 ffffff'),'x','sheet'))
    r=.014;y=.13;c=[(-.33,y,-.50),(.33,y,-.50),(.33,y,.48),(-.33,y,.48)];P.append((cat(*[cyl(a,b,r,10) for a,b in zip(c,c[1:]+c[:1])],*[cyl((a[0],-.14,a[2]),a,r,10) for a in c],*[cyl((s*.33,-.14,z),(s*.33,y,z),.008,8) for s in(-1,1) for z in np.linspace(-.38,.36,7)],*[cyl((x,-.14,z),(x,y,z),.008,8) for z in(-.50,.48) for x in(-.2,-.07,.07,.2)]),None,WH,'gloss','rail'))
    P.append((rbox(-.36,.36,-.17,-.10,-.52,.50,.03,4),None,U_['rasp'],'gloss','tray'));P.append((cat(*[cyl((x,-.15,z),(x*1.05,-.86,z),.018,10) for x in(-.30,.30) for z in(-.44,.42)]),None,PC['grey'],'gloss','leg'))
    if drip:
        x,z=.46,-.40;P.append((cat(cyl((x,-.9,z),(x,1.0,z),.012),cyl((x-.09,.98,z),(x+.09,.98,z),.009)),None,PC['grey'],'gloss','pole'));P.append((rbox(x-.075,x+.075,.60,.93,z-.02,z+.05,.03,4),None,CLR,'gloss','bag'));P.append((BX(x-.05,x+.05,.68,.82,z+.048,z+.054),None,U_['teal'],'x','lab'));P.append((cyl((x,.50,z+.01),(x,.60,z+.01),.018),None,CLR,'gloss','cham'))
    return P
def lying(sm,lid,ph,sc,turn=0,roll=0,suit=None):
    global BS
    import bk_room as M;M.BS=sc;b,T=M.bab((0,.075*sc/.075,-.02),rot(-74,0,0),ph,sm,lid,.12,turn,roll)
    if suit is not None:b=[(q[:2]+(suit,)+q[3:]) if q[4]=='b_suit' else q for q in b]
    return b,T
CC=camera(-14,46,400,(.0,.04,-.05))
if __name__=='__main__':
    A=sys.argv[1:];q=4 if 't' in A else 13;import bk_room as M;M.city=lambda im,s:im;M.LT[:]=[((-2.2,2.6,1.4),3.4,.28),((1.5,1.1,-1.6),2.2,.2)]
    if 'cot' in A:
        o={}
        MP=base('M',root=(-.10,.02,-.86),rroot=(0,6,0),neck=(20,4,0),waist=(16,0,0))
        MP=hands_(MP,R=((-.15,.16,.37),(.1,-.45,.9)),L=((.24,.16,.37),(-.1,-.45,.9)));m,_=W('M',MP);o['a']=[]
        for ph,l,tn in(((0,0,0),) if q==4 else ((0,0,0),(.25,0,4),(.5,0,0),(.75,0,-4),(.5,1,0))):b,_=lying(1.,l,ph,.082,tn);o['a'].append(shot(cotp()+b+m,CC,(('fskinM',dict(brow=.4)),),aon=q,sm=1.,lid=l,g=(1.15,1.0))['im'])
        o['b']=[]
        for ph in((0,) if q==4 else (0,.25,.5,.75)):
            b,T=lying(0.,1,ph,.070,0,0,U_['seat']);w=T(np.array([[-1.62,5.55,.42]]))[0];ps=[np.array([.46,.50,-.39]),np.array([.44,.12,-.30]),np.array([.10,.02,.20]),np.array([-.2,.05,.16]),w];from scipy.interpolate import CubicSpline
            w=T(np.array([[1.60,5.45,.38]]))[0];ps=[np.array([.46,.50,-.39]),np.array([.47,.22,-.30]),np.array([.42,.15,-.16]),np.array([.28,.06,-.10]),w];f=CubicSpline(np.linspace(0,1,5),np.array(ps))(np.linspace(0,1,40));e=T(np.array([[1.52,5.1,.25]]))[0]
            ex=[(cat(*[cyl(a,c,.0055,8) for a,c in zip(f,f[1:])]),None,WH,'gloss','line'),(cyl(e,w,.024,16),None,WH,'cloth','wrap')];o['b'].append(shot(cotp(True)+b+ex,CC,(),aon=q,sm=0.,lid=1,g=(1.15,1.0))['im'])
        o['cham']=proj(CC,np.array([[.46,.55,-.39]]))[0,:2]
        if q==4:cv2.imwrite(HERE+'t/cot.png',cv2.resize(np.concatenate([o['a'][0],o['b'][0]],1)[...,::-1],None,fx=2,fy=2,interpolation=0));print(time.time()-t0)
        else:W1('cot',o)
    if 'props' in A:
        L0=[((-1.6,1.8,2.2),2.8,.25),((1.6,.6,1.),2.,.2)]
        def pr(P,ppm,w,h,yaw=0,pitch=10,roll=0,cen=(0,0,0)):
            cam=camera(yaw,pitch,ppm,cen);c,s=math.cos(math.radians(roll)),math.sin(math.radians(roll));cam['R']=np.array([[c,-s,0],[s,c,0],[0,0,1]])@cam['R'];d=render(P,cam,w=w,h=h,aon=18,aol=.4,edge=.03,pls=L0);r=litp(d,(.56,.52,.48),(.30,.28,.34),(.58,.55,.66),1.5,1.4);nm=np.array(d['names']+['']);r['p']=nm[d['pid']];return dict(im=r['im'],m=r['m'],p=r['p'])
        o={}
        # urine pot, lid beside and on
        def pot(l,lid=1.):
            P=[(lathe([(.001,-.5),(.40,-.5),(.44,-.46),(.47,l)],48),None,AMB,'gloss','liq'),(lathe([(.47,l),(.02,l+.002)],48),None,AMB[3:],'x','top'),(lathe([(.475,l),(.50,.46),(.485,.46),(.46,l)],48),None,CLR,'gloss','cup')]
            P.append((BX(-.30,.30,-.34,.06,.455,.47),None,WH,'x','lab'));P.append((cat(BX(-.24,.24,-.02,.0,.47,.476),BX(-.24,.10,-.10,-.08,.47,.476),BX(-.24,.18,-.18,-.16,.47,.476)),None,NV,'x','ln'))
            if lid<9:P.append((lathe([(.001,.62+lid),(.50,.62+lid),(.535,.58+lid),(.535,.42+lid),(.50,.42+lid)],40),None,U_['sun'],'gloss','lid'))
            return P
        o['pot']=[pr(pot(lp(-.44,.22,i/5),99),150,190,230,pitch=16) for i in range(6)];o['potl']=[pr(pot(.22,z),150,190,230,pitch=16) for z in(.35,.12,0.)]
        def vial(l,cap,liq):return [(lathe([(.001,-1.0),(.10,-.97),(.155,-.88),(.165,-.80),(.165,l)],32),None,liq,'gloss','liq'),(lathe([(.165,l),(.17,.70),(.15,.70)],32),None,CLR,'gloss','cup'),(BX(-.10,.10,-.55,.15,.155,.170),None,WH,'x','lab'),(cat(BX(-.07,.07,.02,.04,.17,.174),BX(-.07,.04,-.08,-.06,.17,.174)),None,NV,'x','ln'),(lathe([(.001,1.02),(.19,1.02),(.205,.98),(.205,.70),(.17,.70)],32),None,cap,'gloss','cap')]
        PU=hx('1a0838 30125a 4a2080 6632a4 844cc0 a26cd6 c090e6 dab6f2 eedafa fbf4fe');BLO=hx('1a0206 34060e 540a16 78121e 9c1e28 be3036 da5048 ee7e6c faae98 ffdcd0')
        o['tube']=[pr(vial(lp(-.92,.42,i/5),PU,BLO),112,80,250,pitch=8) for i in range(6)];o['csf']=pr(vial(.05,U_['teal'],CLR),112,80,250,pitch=8);o['ur']=pr(vial(.25,U_['sun'],AMB),112,80,250,pitch=8)
        # feeding bottle, teat to the upper left
        MK=hx('8a8478 b0a898 d0c8b8 e6dfd0 f3eee2 fbf8f0 ffffff ffffff')
        def bot(l):return [(lathe([(.001,-.95),(.26,-.95),(.30,-.90),(.30,l)],36),None,MK,'gloss','milk'),(lathe([(.30,l),(.31,.40),(.24,.52)],36),None,CLR,'gloss','cup'),(cat(*[BX(-.06,.02 if i%2 else .07,-.75+i*.16,-.735+i*.16,.292,.306) for i in range(7)]),None,NV,'x','tick'),(lathe([(.001,.62),(.25,.62),(.27,.58),(.27,.46),(.25,.44)],32),None,U_['teal'],'gloss','ring'),(lathe([(.001,1.02),(.045,1.01),(.065,.95),(.060,.86),(.10,.74),(.20,.64),(.24,.61)],32),None,hx('6a3a1c 965a2e c08048 dca468 f0c48e fadcb4 ffeed4 fff8ec'),'gloss','teat')]
        o['bot']=[pr(bot(l),118,230,230,pitch=6,roll=42,cen=(0,.03,0)) for l in(.30,.10,-.12,-.3)]
        W1('props',o);showim([dict(im=x['im'],m=x['m']) for x in(o['pot'][0],o['pot'][5],o['potl'][2],o['tube'][0],o['tube'][5],o['csf'],o['ur'],o['bot'][0],o['bot'][3])],'t/props.png',1.3,(130,60,90))
