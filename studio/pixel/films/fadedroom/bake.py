from fw import *
t0=time.time()
def sv(n,o):
    pickle.dump(o,open(HERE+f'a/{n}.pkl','wb'));print(n,len(o),round(time.time()-t0),flush=True);z=[np.where(d['m'][...,None],d['im'],np.uint8([40,60,90])) for d in o[::max(1,len(o)//5)]];cv2.imwrite(HERE+f'tmp/b_{n}.png',np.concatenate(z,1)[...,::-1])
cy=lambda i,n:math.cos(2*math.pi*i/n)
CH_=dict(shL=(-96,0,-12),elL=(-66,0,0),shR=(-48,0,10),elR=(-104,0,0))
def b_slump():return [cast2(ROOMW+TAB,CWID,SLUMP(1.1*cy(i,6)),k=.5+.5*cy(i,6)) for i in range(6)]
def b_cheer():
    o=[]
    for i in range(6):q=.5-.5*cy(i,6);P=sit(CHR,AZ,waist=20-10*q,neck=-6-4*q,dz=.06,**CH_);P['shL']=(-90-22*q,0,-12);P['shR']=(-44-18*q,0,10);P['root']=(P['root'][0],P['root'][1]+.05*q,P['root'][2]);o.append(cast2(ROOMW+TAB,CWID,P,open=1.,mouth=.6+.4*q,brow=0,SM=1.))
    return o
def b_empty():return [cast2(ROOMW+TAB,CWID),cast2(ROOMW,CWID)]
def b_noTab():return [cast2(ROOMW,CWID,SLUMP(1.1*cy(i,4)),k=.5+.5*cy(i,4)) for i in range(4)]
def b_chair():return [cast2(WCH,CWID)]
def stand(k,**kw):
    """k 0 standing by his chair .. 1 seated"""
    P=sit(FCH,FAZ,waist=16,neck=6,**kw);y1=P['root'][1];zh=lp_(.12,-.20,k);y=lp_(FL+AH+.80,y1,k);q=rot(0,FAZ,0)@np.array([0,0,zh]);P['root']=(FCH[0]+q[0],y,FCH[1]+q[2]);P['waist']=(16*k+30*math.sin(math.pi*k),0,0)
    for s,f in(('L',.30),('R',.24)):h,kn,a=leg(0,f-zh,FL+AH-y);P['hip'+s]=(h,0,0);P['kn'+s]=(kn,0,0);P['an'+s]=(a,0,0)
    A=dict(shL=(6,0,-10),shR=(6,0,10),elL=(-24,0,0),elR=(-24,0,0),twL=85,twR=85);return dict(P,**mix(A,{a:P[a] for a in A},ss_(k,.4,1.)))
def b_join():return [cast2(ROOMW+WCH,CWID,SLUMP(),stand(ss_(i/7,0,1))) for i in range(8)]
def b_both():return [cast2(ROOMW+WCH,CWID,SLUMP(1.1*cy(i,6)),sit(FCH,FAZ,waist=18+1.0*math.sin(i),neck=4),k=.5+.5*cy(i,6)) for i in range(4)]
CTW=dict(yaw=-10,pitch=8,ext=2.12,cen=(-.08,FL+1.10,-.1),w=300,h=520)
from handp import HAND
def b_talk():
    o=[]
    for i in range(8):F=sit(FCH,FAZ,waist=20+1.2*cy(i,8),neck=3+3*math.sin(i*1.9),dz=.03);o.append(cast2(ROOMW+WCH,CTW,SLUMP(1.0*cy(i,8),neck=20-2*(i%2)),F,k=.5+.5*cy(i,8),ff=dict(mouth=(.1,.55,.25,.6,.15,.5,.3,0.)[i]),open=.5))
    return o
def b_stay():
    o=[]
    for i in range(6):q=ss_(i/5,0,1);F=sit(FCH,FAZ,waist=20+8*q,neck=2,dz=.03+.05*q);b={a:F[a] for a in HAND};F.update(mix(b,HAND,q));o.append(cast2(ROOMW+WCH,CTW,SLUMP(neck=lp_(20,14,q)),F,open=lp_(.45,.65,q),ff=dict(mouth=.0)))
    F=sit(FCH,FAZ,waist=28,neck=2,dz=.08);F.update(HAND)
    for i in range(4):F['neck']=(2+2*(i%2),0,0);o.append(cast2(ROOMW+WCH,CTW,SLUMP(.4*cy(i,4),neck=14),F,k=.5+.5*cy(i,4),open=.65,ff=dict(mouth=(.3,.0,.4,.1)[i])))
    return o
def b_lift():
    o=[]
    for i in range(9):q=ss_(i/8,0,1);o.append(cast2(ROOMW+WCH,CWID,SLUMP(waist=lp_(15,6,q),neck=lp_(24,-1,q),ny=lp_(0,14,q)),sit(FCH,FAZ,waist=lp_(18,10,q),neck=lp_(4,0,q)),open=lp_(.45,.9,q),SM=lp_(-.35,.55,q),brow=lp_(-.7,-.2,q),ff=dict(SM=.5)))
    return o
CB=dict(yaw=-44,pitch=3,ext=1.02,cen=(-.36,FL+1.20,-.2),w=300,h=520)
def b_bust():
    o=[]
    for i in range(6):o.append(cast2(ROOMW,CB,SLUMP(.7*cy(i,6),waist=6,neck=6),k=.5+.5*cy(i,6),open=(.52,.52,.5,.02,.5,.52)[i],aon=18,aol=.08))
    for i in range(4):o.append(cast2(ROOMW,CB,SLUMP(.7*cy(i,4),waist=9,neck=17,nr=3),k=.5+.5*cy(i,4),open=(.34,.3,.02,.3)[i],aon=18,aol=.08))
    return o
def b_plate():return [cast2(['w_floor','w_rug']+TAB,dict(yaw=-10,pitch=38,ext=.62,cen=(TBC[0]-.02,TBH+.02,TBC[1]),w=300,h=520),aol=.04,aon=20)]
# bedroom
MT_=FL+.52
def bedset():
    zc=0.
    add_('b_mat',rbox(-1.02,1.05,MT_-.20,MT_,-.48,.42,.05,4),'white','x');add_('b_box',rbox(-1.05,1.08,FL+.08,MT_-.17,-.49,.44,.03,3),'walnut','cartilage')
    add_('b_head',rbox(-1.13,-1.05,FL+.05,MT_+.50,-.52,.47,.03,3),'walnut','cartilage')
    def pil(u,v):x=lp_(-1.02,-.60,u);z=lp_(-.40,.34,v);e=max(0,(1-abs(2*u-1)**5)*(1-abs(2*v-1)**4));return (x,MT_+.10*e**.6-.035*math.exp(-((x+.80)/.12)**2-((z+.03)/.13)**2)+.004*math.sin(x*50+z*30),z)
    add_('b_pil',grid(pil,60,50),'cream','bone')
    def bl(u,v):
        x=lp_(-.47,1.0,u);z=lp_(-.47,.52,v);b=.275*math.exp(-(abs(z+.03)/.34)**6)*(1-.30*ss_(x,.0,.7));side=ss_(z,.40,.47);return (x,MT_+.03+b+.010*math.sin(x*24+z*9+2*math.sin(z*8))+.006*math.sin(x*51-z*22)-side*.30*((v-.88)/.12 if v>.88 else 0),min(z,.455+.012*math.sin(x*30)))
    add_('b_bl',grid(bl,110,70),'plum','bone');add_('b_fold',grid(lambda u,v:(lambda p:(lp_(-.52,-.36,u),p[1]+.022*math.sin(math.pi*u)+.006,p[2]))(bl(0.03+.1*u,v)),14,70),'white','bone')
    add_('n_tab',cat(rbox(-.90,-.10,FL+.30,FL+.335,.62,.98,.01,2),rbox(-.86,-.14,FL-.4,FL+.30,.66,.94,.01,2)),'walnut','cartilage')
    add_('n_clk',rbox(-.68,-.26,FL+.34,FL+.515,.74,.84,.025,4),'dark','cartilage');add_('n_scr',BX(-.655,-.285,FL+.36,FL+.495,.835,.842),'dark')
    add_('n_btn',rbox(-.54,-.40,FL+.512,FL+.528,.77,.81,.006,2),'coral','cartilage')
    return ['w_floor','w_wall','w_skirt','b_mat','b_box','b_head','b_pil','b_bl','b_fold','n_tab','n_clk','n_scr','n_btn','w_win','w_sky','w_cur','w_rod']
def b_bed():
    L=bedset();o=[]
    for i in range(6):
        P=dict(rroot=(-90,90,0),root=(-.10,MT_+.115,-.03),neck=(9+.8*cy(i,6),32,0),waist=(3,0,0),shL=(4,0,9),shR=(4,0,-9),elL=(-4,0,0),elR=(-4,0,0));d=cast2(L,dict(yaw=-6,pitch=20,ext=1.62,cen=(-.56,FL+.74,0.),w=300,h=520),P,Lh=who(SKM,'cream','navy'),k=.5+.5*cy(i,6),open=(.8,.8,.8,.8,.05,.8)[i],aon=16);v=d['view'];f=lambda q:(lambda a:[float(a[0]*v['s']+150),float(260-a[1]*v['s'])])((np.array(q,float)-v['c'])@v['R'].T);d['pts']['clk']=[f(q) for q in((-.655,FL+.495,.842),(-.285,FL+.495,.842),(-.285,FL+.36,.842),(-.655,FL+.36,.842))];o.append(d)
    return o
def b_book():
    def pg(s):return grid(lambda u,v:(s*lp_(.004,.150,u),TBH+.012+.022*math.sin(math.pi*min(1,u*1.0)**.6)*(1-.55*u),lp_(-.105,.105,v)),50,30)
    f=lambda m:loc(m,(TBC[0],0,TBC[1]),0);add_('k_pg',f(cat(pg(1),pg(-1))),'cream');add_('k_cov',f(rbox(-.162,.162,TBH+.001,TBH+.010,-.114,.114,.004,3)),'crim','cartilage');add_('k_top',BX(-1,2,TBH-.03,TBH,-.4,1.4),'walnut')
    d=cast2(['k_top','k_cov','k_pg'],dict(yaw=0,pitch=62,ext=.62,cen=(TBC[0],TBH,TBC[1]),w=300,h=520),aol=.03,aon=20);return [d]
def b_beach():return [cast2(ACH,dict(yaw=-10,pitch=11,ext=2.6,cen=(-.27,FL+.95,-.2),w=300,h=520),SLUMP(1.1*cy(i,4)),k=.5+.5*cy(i,4)) for i in range(4)]
# the doctor's room
def office():
    add_('o_wall',cat(BX(-6,8,FL-3,6.5,ZW-.05,ZW)),'lemon');add_('o_dado',BX(-6,8,FL,FL+.86,ZW,ZW+.02),'sky');add_('o_rail',BX(-6,8,FL+.86,FL+.91,ZW,ZW+.04),'white')
    add_('o_pot',lathe([(.10,.0),(.12,.55),(.15,.60),(.15,.72),(.11,.72),(.001,.69)],(.03,FL,-.80)),'coral','cartilage');add_('o_leaf',leaves((.03,FL+.70,-.80),24,.52,8),'leaf','bone')
    add_('o_pic',cat(BX(-.62,-.12,FL+1.45,FL+1.88,ZW,ZW+.03)),'walnut');add_('o_pin',BX(-.58,-.16,FL+1.49,FL+1.84,ZW+.02,ZW+.035),'cream')
    A=armchair((-.50,-.20),40,'coral','oa');B=armchair((.56,-.20),-40,'coral','ob');return ['w_floor','o_wall','o_dado','o_rail','o_pot','o_leaf','o_pic','o_pin','w_rug']+A+B
def b_therapy():
    L=office();o=[]
    for i in range(6):
        P=sit((-.50,-.20),40,waist=9+1.*cy(i,6),neck=6-3*(i%2));D=sit((.56,-.20),-40,waist=10-1.*cy(i,6),neck=6+2*math.sin(i*2));o.append(cast2(L,dict(yaw=0,pitch=9,ext=3.1,cen=(.03,FL+1.12,-.2),w=300,h=520),P,D,Lf=DOC,k=.5+.5*cy(i,6),open=.7,mouth=(0,.3,.5,.2,.45,.1)[i],SM=0.,brow=-.4,ff=dict(open=.9,mouth=(.1,0,0,0,0,.2)[i],SM=.4)))
    return o
def b_door():
    office();o=[];X0,X1,Y1=-.42,.42,FL+2.02
    add_('d_wall',cat(BX(-6,X0,FL-1,6,.0,.06),BX(X1,8,FL-1,6,.0,.06),BX(X0,X1,Y1,6,.0,.06)),'sky');add_('d_frm',cat(BX(X0-.07,X0,FL,Y1+.07,.0,.10),BX(X1,X1+.07,FL,Y1+.07,.0,.10),BX(X0-.07,X1+.07,Y1,Y1+.07,.0,.10)),'white');add_('d_sgn',rbox(-.27,.27,Y1+.14,Y1+.34,.06,.085,.008,2),'white','cartilage')
    add_('d_mat',BX(-.40,.40,FL,FL+.012,.16,.62),'coral')
    for i in range(9):
        a=-(4+82*ss_(i/8,0,1));h=np.array([X0,0,.03]);f=lambda m:(setattr(m,'vertices',(np.asarray(m.vertices)-h)@rot(0,-a,0).T+h),m)[1]
        add_('d_leaf',f(cat(rbox(X0+.005,X1-.005,FL+.01,Y1-.005,.01,.055,.008,2))),'walnut','cartilage');add_('d_pan',f(cat(rbox(X0+.10,X1-.10,FL+.20,FL+.85,.05,.066,.008,2),rbox(X0+.10,X1-.10,FL+1.02,FL+1.86,.05,.066,.008,2))),'food','cartilage');add_('d_knb',f(ball((X1-.075,FL+.95,.085),.028)),'brass','cartilage')
        D=dict(rroot=(0,8,0),root=(.05,0,-.42),shL=(4,0,-10),elL=(-20,0,0),twL=85,shR=(-20,0,20),elR=(-62,-28,0),neck=(4,0,0));o.append(cast2(['w_floor','o_wall','o_dado','o_rail','o_leaf','o_pot','d_wall','d_frm','d_sgn','d_mat','d_leaf','d_pan','d_knb'],dict(yaw=10,pitch=7,ext=2.75,cen=(.0,FL+1.18,0),w=300,h=520),None,D,Lf=DOC,ff=dict(open=.95,SM=.7,brow=-.3)))
    return o
def b_case():
    add_('s_case',cat(rbox(.18,.64,FL+.03,FL+.40,.36,.54,.03,3),cyl((.33,FL+.39,.45),(.33,FL+.45,.45),.010),cyl((.49,FL+.39,.45),(.49,FL+.45,.45),.010),cyl((.32,FL+.455,.45),(.50,FL+.455,.45),.013)),'coral','cartilage');add_('s_band',cat(rbox(.25,.285,FL+.025,FL+.405,.355,.545,.01,2),rbox(.535,.57,FL+.025,FL+.405,.355,.545,.01,2)),'brass','cartilage');add_('s_tag',BX(.36,.47,FL+.14,FL+.27,.54,.544),'cream')
    return [cast2(['s_case','s_band','s_tag'],CWID)]
def b_pill():
    add_('k_top',BX(-1,2,TBH-.03,TBH,-.4,1.4),'walnut');add_('m_pad',rbox(TBC[0]-.115,TBC[0]+.115,TBH,TBH+.008,TBC[1]-.17,TBC[1]+.17,.003,2),'white')
    add_('m_tab',lathe([(.030,.008),(.034,.014),(.034,.022),(.030,.028),(.018,.031),(.001,.032)],(TBC[0]+.0,TBH,TBC[1]+.03),40),'sky','cartilage')
    d=cast2(['k_top','m_pad','m_tab'],dict(yaw=-14,pitch=58,ext=.62,cen=(TBC[0],TBH,TBC[1]),w=300,h=520),aol=.03,aon=20);return [d]
if __name__=='__main__':
    for n in sys.argv[1:]:sv(n,globals()['b_'+n]())
