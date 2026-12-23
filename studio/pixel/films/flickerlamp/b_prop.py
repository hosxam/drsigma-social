"""small things: glass at six levels, jug, tablets, probe clip, meter, drip bag, hearing aid, playing cards box"""
from base_ import *
PL2=[((-.5,.9,.9),1.2,.2),((.7,.5,.6),1.0,.2)]
C2=lambda ppm,yaw=0,p=12,c=(0,0,0):camera(yaw,p,ppm,c)
def go(P,cam,w,h,aon=16,edge=.004,aol=.05):
    d=render(P,cam,w=w,h=h,aon=aon,aol=aol,edge=edge,pls=PL2);o=lay(d,dict(a=(0,1.1,(.52,.50,.46),(.48,.48,.54))));nm=np.array(d['names']+['']);return dict(im=o['a'],m=d['m'],p=nm[d['pid']],X=d['X'].astype(np.float32))
if __name__=='__main__':
    o={}
    WA=hx('0c2c44 124664 1c6488 2c84a8 48a2c2 6cbcd4 94d2e2 bce4ee dcf2f6 f4fbfc ffffff')
    # glass (mask only: rim, wall, water) as solid pieces, blended live
    o['glass']=go([(lathe([(.001,0),(.030,0),(.032,.004),(.041,.12),(.0385,.12),(.030,.010),(.001,.010)],60),None,PK['steel'][3:],'gloss','g')],C2(1500,0,14,(0,.058,0)),160,230,edge=.02)
    o['water']=[go([(lathe([(.001,.010),(.0298,.010),(lp(.030,.0383,k),.010+.104*k),(.001,.0101+.104*k)],60),None,WA,'gloss','w')],C2(1500,0,14,(0,.058,0)),160,230,6,edge=.02) for k in(.02,.2,.4,.6,.8,.92)]
    J=lathe([(.001,0),(.062,0),(.075,.02),(.080,.09),(.066,.15),(.052,.18),(.060,.215),(.055,.215),(.047,.18),(.001,.17)],60);hd=cat(*[cyl((.062+.045*math.sin(a),.115+.055*math.cos(a),0),(.062+.045*math.sin(b),.115+.055*math.cos(b),0),.009,10) for a,b in zip(np.linspace(-.1,3.3,14)[:-1],np.linspace(-.1,3.3,14)[1:])])
    o['jug']=go([(J,None,PK['teal'][2:],'gloss','jug'),(hd,None,PK['teal'][2:],'gloss','jug')],C2(900,0,12,(.01,.105,0)),180,230)
    print('jug',time.time()-t0,flush=True)
    tb=lambda r,h:lathe([(.001,-h),(r*.86,-h),(r,-h*.55),(r,h*.55),(r*.86,h),(r*.80,h),(.001,h*1.04)],56)
    T0=tb(.011,.0042);sc=cat(rbox(-.0085,.0085,.0041,.0046,-.0005,.0005,.0002,1));o['tab']=go([(T0,None,PK['lav'],'gloss','t'),(sc,None,PK['lav'][:7],'x','sc')],C2(5200,18,48),150,130,edge=.002,aol=.01)
    # blister and box
    bx=rbox(-.055,.055,0,.030,-.022,.022,.002,2);o['box']=go([(bx,None,PK['white'],'x','box'),(BX(-.0552,.0552,.0,.009,-.0222,.0222),None,PK['lav'],'x','band')],C2(1500,-14,18,(0,.012,0)),200,110)
    st=rbox(-.05,.05,0,.0015,-.024,.024,.0008,2);bb=cat(*[ball((x,.0015,z),(.0068,.0045,.0068)) for x in np.linspace(-.040,.040,5) for z in(-.0115,.0115)]);o['blis']=go([(st,None,PK['steel'][2:],'gloss','st'),(bb,None,PK['lav'],'gloss','bb')],C2(1600,12,46),200,130,edge=.003)
    # finger probe: two jaws, a window of red light
    a=rbox(-.013,.013,.002,.015,-.030,.030,.005,4);b=rbox(-.0125,.0125,-.015,-.002,-.030,.028,.005,4);w_=rbox(-.007,.007,.0148,.0156,-.004,.016,.0006,2);R0=rot(90,0,0);tr=lambda m:trimesh.Trimesh(np.asarray(m.vertices)@R0.T,m.faces,process=False)
    o['clip']=go([(tr(a),None,PK['blue'],'gloss','j'),(tr(b),None,PK['white'],'gloss','j2'),(tr(w_),None,PK['red'][5:],'flatc','lite')],C2(2300,0,-6),100,170)
    # sugar meter, strip
    m_=rbox(-.027,.027,-.045,.045,-.008,.008,.012,4);sn=rbox(-.019,.019,-.002,.030,.0075,.0086,.002,2);bt=lathe([(.001,0),(.009,0),(.008,.003),(.001,.003)],30,rot(90,0,0),(0,-.022,.0078));sp=rbox(-.0035,.0035,-.085,-.043,-.001,.001,.0004,2);o['meter']=go([(m_,None,PK['wine'],'gloss','m'),(sn,None,PK['dark'],'x','scr'),(bt,None,PK['cream'],'gloss','bt'),(sp,None,PK['white'],'x','sp')],C2(1500,-12,10,(0,-.018,0)),110,220)
    # drip bag
    def bag(u,v):
        a=u*2*math.pi;y=lp(-.095,.095,v);e=(1-abs(2*v-1)**6)**.5;return ((.050*math.copysign(abs(math.cos(a))**.6,math.cos(a)))*(.35+.65*e),y,.020*e*math.sin(a))
    o['bag']=go([(grid(bag,60,50),None,WA[2:],'gloss','bag'),(rbox(-.045,.045,.090,.106,-.004,.004,.003,2),None,PK['white'],'gloss','top'),(cat(cyl((-.014,-.095,0),(-.014,-.118,0),.005),cyl((.014,-.095,0),(.014,-.112,0),.006)),None,PK['blue'],'gloss','port'),(lathe([(.001,-.165),(.0095,-.160),(.0105,-.125),(.004,-.118),(.001,-.118)],30,None,(-.014,0,0)),None,WA[3:],'gloss','cham'),(cyl((-.014,-.165,0),(-.014,-.25,0),.0022),None,PK['steel'],'gloss','tube')],C2(1000,-10,4,(0,-.045,0)),130,290)
    print('bag',time.time()-t0,flush=True)
    # hearing aid: body behind the ear, hook, thin tube, dome
    q=np.linspace(0,1,40);C_=np.stack([.012*np.sin(q*2.2)-.002,lp(-.016,.018,q),0*q],1);rr=.0052*np.interp(q,[0,.08,.5,.9,1],[.35,.95,1.15,.85,.55]);R_=[]
    for c,r in zip(C_,rr):th=np.linspace(0,2*np.pi,30,endpoint=False);R_.append(np.stack([c[0]+r*1.15*np.cos(th),np.full(30,c[1]),r*.75*np.sin(th)],1))
    R_=[np.repeat(R_[0].mean(0)[None],30,0)]+R_+[np.repeat(R_[-1].mean(0)[None],30,0)];e_=C_[-1];tq=[(e_[0]+.0005,e_[1]-.001,0),(e_[0]-.004,e_[1]+.006,0),(e_[0]-.013,e_[1]+.007,.001),(e_[0]-.019,e_[1]-.002,.002),(e_[0]-.020,e_[1]-.014,.003),(e_[0]-.016,e_[1]-.021,.005)];tq=np.array(K_.bez(tq[:4],14) if 0 else tq)
    from scipy.interpolate import CubicSpline as CS;tt=np.linspace(0,1,len(tq));tq=CS(tt,tq)(np.linspace(0,1,40));o['aid']=go([(loft(R_),None,PK['steel'][1:],'gloss','body'),(cat(*[cyl(a,b,.0010,8) for a,b in zip(tq,tq[1:])]),None,PK['white'],'gloss','tube'),(ball(tq[-1],(.0036,.0030,.0036)),None,PK['blue'],'gloss','dome'),(ball((C_[24][0]+.001,C_[24][1],.0040),(.0016,.0032,.0008)),None,PK['red'],'gloss','btn')],C2(3800,-8,4,(-.003,.004,0)),190,220,edge=.002,aol=.01)
    dump('prop',o);L=[]
    for k,q in o.items():
        for z in(q if isinstance(q,list) else [q]):i=z['im'].copy();i[~z['m']]=(90,70,80);L.append(i)
    saveim(L,'prop.png',1.)
