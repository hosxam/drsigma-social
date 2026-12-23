from lib import *
from kit import VT,txt
CB_=cam_(-9,48,560,(.0,.0,.0))
PX_=[(x,z) for z in(-.055,.055) for x in(-.16,-.08,0,.08,.16)]
def scene(gone):
    P=[];A=lambda m,p,s,n:P.append((m,None,p,s,n))
    A(BX(-1,1,-.05,-.012,-1.2,1.2),B['oak'],'wood2','desk');A(grid(lambda u,v:(lp(-.32,.32,u),-.010+.002*np.sin(u*80)*np.sin(v*90),lp(-.34,.24,v)),60,60),B['cream'],'cloth','mat')
    for z in(-.33,-.30,.20,.23):A(BX(-.32,.32,-.0085,-.0065,z,z+.012),B['red'],'x','hem')
    A(rbox(-.215,.215,0,.006,-.115,.115,.003,3),B['steel'],'gloss','foil')
    do=[];ta=[];ho=[]
    for i,(x,z) in enumerate(PX_):
        if i in gone:ho.append(lathe([(.001,.0065),(.029,.0065),(.029,.006)],24,None,(x,0,z)))
        else:ta.append(lathe([(.001,.024),(.018,.023),(.025,.018),(.027,.008),(.027,.006)],28,None,(x,0,z)))
        do.append(lathe([(.030,.006),(.033,.012),(.036,.006)],28,None,(x,0,z)))
    A(cat(*do),B['steel'],'gloss','rim')
    if ho:A(cat(*ho),B['dark'],'x','hole')
    if ta:A(cat(*ta),B['red'],'gloss','tab')
    A(cat(lathe([(.001,0),(.044,0),(.054,.13),(.050,.13),(.041,.008),(.001,.008)],40,None,(.17,-.01,-.24))),B['ice'],'gloss','glass');A(lathe([(.001,.105),(.049,.105),(.001,.106)],40,None,(.17,-.01,-.24)),B['ice'],'gloss','wat')
    return P
if __name__=='__main__':
    o=[]
    for n in range(5):
        d=render(scene(range(n)),CB_,aon=14,aol=.06,edge=.01,pls=[((-.55,.8,-.5),.95,.2)]);L=lay(d,(.56,.54,.62),(WRM,),(1.25,));o.append(addl(L,(1,)))
    q=[proj(CB_,np.array([x,.02,z]))[:2] for x,z in PX_];m=[(P,None) for P in ()]
    t=render([(lathe([(.001,.018),(.018,.017),(.025,.011),(.027,.0),(.025,-.011),(.018,-.017),(.001,-.018)],36),None,B['red'],'gloss','t')],cam_(0,40,900,(0,0,0)),w=60,h=60,aon=8,pls=[((-.5,.6,.4),.9,.2)]);L=lay(t,(.7,.66,.7),(WRM,),(.9,));dump('blis',dict(f=o,q=[(float(a),float(b)) for a,b in q],tab=(addl(L,(1,)),t['m'])));svimg('blis',[o[0],o[3]])
