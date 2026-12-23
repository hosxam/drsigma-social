"""the people, rendered with the camera of their place so they stand in it exactly"""
import bake1 as B1
from bake1 import *
def fob(P,side='R'):
    c=hpt(P,side);u=hpt(P,side,(0,-.05,0))-c;u/=np.linalg.norm(u)+1e-9;c=c+u*.07+np.array([0,.012,.0]);b=rbox(-.024,.024,-.045,.045,-.012,.012,.010,3);A=frame_(u);v=np.asarray(b.vertices)@A.T+c;return [(trimesh.Trimesh(v,b.faces,process=False),None,PC['tyre'],'gloss','fob')],c+u*.05
def crop_(o,pad=1):
    ys,xs=np.nonzero(o['m']);a,b,c,e=max(0,ys.min()-pad),ys.max()+1+pad,max(0,xs.min()-pad),xs.max()+1+pad;return dict(im=o['im'][a:b,c:e],m=o['m'][a:b,c:e],o=(c,a),pt=o.get('pt'))
def one(who,P,cam,face={},ph=None,amp=0.,sit=False,key=None,extra=True,mood='park',pls=PLS,aon=11):
    L,P=woman(who,P,ph,amp,sit,extra);pts=[]
    if key:f,c=fob(P,key);L+=f;pts.append(c)
    pts.append(poser(P)(np.array([[0,.75,.06]]),'f_skin')[0]);ft=np.array(P['root'],float);ft[1]=FL0;pts.append(ft);return crop_(people([L],cam,[('fskin',face)],WP,HP,aon,mood,pts,pls=pls))
def lg(who):return FL0+.915*WHO[who]['sc']+.0
ARMS=dict(L=((.17,.10,.16),(-.9,.25,.5)))
def rest(who,root,ry,**kw):
    """bag arm held in front (A) or hands folded (B)"""
    P=base(who,root=(root[0],lg(who),root[1]),rroot=(0,ry,0),shL=(0,0,-13),shR=(0,0,13),elL=(-14,0,0),elR=(-14,0,0),neck=(1,0,0),waist=(5,0,0));P.update(kw);return P
def bhook():
    o={}
    for who,x,z,ry in(('A',-.42,.42,14),('B',.46,.50,-6)):
        P=rest(who,(x,z),ry);bent=dict(L=((.20,.10,.20),(-.75,-.1,.6))) if who=='A' else dict(L=((.12,.12,.19),(-.9,-.1,.3)))
        P=hands_(P,**bent);up=hands_(P,R=((-.24,.36,.44),(.10,.30,.95)));dn=hands_(P,R=((-.27,-.02,.20),(.1,-.8,.5)));k=[]
        for q,f in((0.,dict(brow=.2)),(.55,dict(brow=.3)),(1.,dict(brow=.5,mouth=.25)),(1.,dict(brow=.9,mouth=0.)),(1.,dict(o=.0,brow=.5)),(.8,dict(brow=.9))):
            M_=mix(dn,up,q);k.append(one(who,M_,CP,dict(dict(gaze=-.002),**f),key='R'))
        o[who]=k;print(who,time.time()-t0,flush=True)
    dump('hook',o);return [o['A'][0],o['A'][3],o['B'][0],o['B'][3]]
def bwalk():
    o={}
    for nm,ry in(('r',72),('l',-72)):
        P=hands_(rest('A',(0.,.55),ry,waist=(5,0,0),neck=(6,0,0)),L=((.18,.10,.22),(-.6,-.1,.7)));k=[]
        for i in range(8):
            q=i/8;a=22*math.sin(2*math.pi*q);k.append(one('A',dict(P,shR=(a,0,13),root=(0,P['root'][1]+.012*abs(math.sin(2*math.pi*q)),.55)),CP,dict(brow=-.9),q,1.))
        o[nm]=k;print(nm,time.time()-t0,flush=True)
    dump('walk',o);return [o['r'][0],o['r'][2],o['l'][4]]
def blev():
    P=hands_(rest('A',(-.02,.55),34),L=((.20,.10,.20),(-.75,-.1,.6)));up=hands_(P,R=((-.12,.42,.44),(.35,.45,.8)));o=[one('A',up,C2,dict(brow=.5,mouth=m,o=e),key='R') for m,e in((0.,1.),(.5,1.),(.3,.0))];dump('lev2A',o);return o[:2]
def bsitB():
    S=dict(hipL=(-86,0,-4),hipR=(-86,0,4),knL=(82,0,0),knR=(80,0,0));k=[];Z=-.30;Y=-.40
    st=rest('B',(.18,.10),6);st=hands_(st,L=((.12,.12,.19),(-.9,-.1,.3)),R=((-.16,.06,.24),(.5,-.5,.7)))
    k.append(one('B',st,CB_,dict(brow=.2),key='R'))
    si=base('B',root=(.18,Y,Z),rroot=(0,6,0),waist=(9,0,0),neck=(8,0,0),shL=(-22,0,-6),shR=(-22,0,6),elL=(-46,0,0),elR=(-46,0,0),**S);si=hands_(si,L=((.05,.10,.30),(-.9,-.1,.35)),R=((-.05,.13,.33),(.75,-.1,.55)))
    md=dict(si,root=(.18,-.24,-.18),waist=(24,0,0));k.append(one('B',md,CB_,dict(brow=.2),sit=True,key='R'))
    for n,f in(((8,0,0),dict(brow=.3)),((20,0,0),dict(o=.5,brow=.6)),((6,34,0),dict(brow=.6,gaze=.002)),((6,-30,0),dict(brow=.6,gaze=-.002))):k.append(one('B',dict(si,neck=n),CB_,f,sit=True,key='R'))
    dump('sitB',k);return k[:4]
def blibr():
    """the slow librarian: an old man, white hair, cream shirt, green waistcoat"""
    WH_=PC['white'];RAW['h_vest']=shell(lambda c:tors(c)&(np.abs(c[:,0])<.19)&(c[:,1]>.05)&(c[:,1]<.60)&~((c[:,2]>0)&(np.abs(c[:,0])<(c[:,1]-.36)*.42)),.030,8);o={}
    def m(P,f):
        P=dict(dict(sc=.95,sx=.92,twL=0.,twR=0.),**P);L=[pose('h_skinc',P,SKA,'skin','skin'),pose('h_hair',P,WH_,'hair','hair'),pose('h_brow',P,WH_,'x','brow'),pose('h_trou',P,PC['navy'][:9],'cloth'),pose('h_boot',P,PC['tyre'],'x'),pose('b_tee',P,PC['teal'],'cloth'),armcut('m_slv',P,PC['teal'],'cloth',lambda c:c[:,1]>-9),pose('h_vest',P,PC['yel'],'cloth')];c=hpt(P,'R');return crop_(people([L],CL_,[('skin',f)],WP,HP,11,'room',[c]))
    k=[]
    for i in range(8):
        q=i/8;a=15*math.sin(2*math.pi*q);k.append(m(dict(WALKM(q),hipL=(-a,0,0),hipR=(a,0,0),knL=(max(0,a)*1.2+8,0,0),knR=(max(0,-a)*1.2+8,0,0),shL=(a*.6-8,0,-13),shR=(-a*.6-8,0,13),elL=(-26,0,0),elR=(-26,0,0),root=(0,FL0+.86,-.10),rroot=(0,-68,0),waist=(20,0,0),neck=(-4,0,0)),dict(o=.6)))
    o['walk']=k;B=dict(sc=.95,sx=.92,twL=0.,twR=0.,root=(1.08,FL0+.87,-.22),rroot=(0,-150,0),waist=(6,0,0),neck=(-6,0,0),shL=(-6,0,-13),shR=(-6,0,13),elL=(-30,0,0),elR=(-30,0,0));R0=[]
    t=np.array([SLOT[0]+.06,SHY[SLOT[1]]+.16,-.55])
    k_='libreach'
    if k_ not in _P:_P[k_]=hold2(B,t,'R',(-.3,.35,-.9),(-1,0,0));pickle.dump(_P,open(A_+'pose2.pkl','wb'))
    r=_P[k_]
    for q in(0,.5,1.,):R0.append(m(mix(B,r,q),{}))
    o['reach']=R0;dump('libr',o);return [k[0],k[2],R0[0],R0[2]]
_P=pickle.load(open(A_+'pose2.pkl','rb')) if os.path.exists(A_+'pose2.pkl') else {}
def bkit():
    S=dict(hipL=(-86,0,-4),hipR=(-86,0,4),knL=(82,0,0),knR=(80,0,0));bg=kitchen();LK_=[((-1.6,1.9,1.6),2.2,.20),((-.4,1.5,.5),1.2,.22)];o=[]
    b=base('B',root=(-.30,-.34,-.40),rroot=(0,20,0),waist=(6,0,0),neck=(10,0,0),shL=(-22,0,-6),shR=(-22,0,6),elL=(-46,0,0),elR=(-46,0,0),**S);b=hands_(b,L=((.10,.18,.36),(-.9,0,.35)),R=((-.08,.19,.36),(.9,0,.35)))
    dd=rest('D',(.52,-.42),-12,waist=(10,0,0),neck=(4,-14,0));d1=hands_(dd,R=((-.26,.34,.36),(-.55,.35,.6)),L=((.16,.16,.26),(-.7,-.1,.6)))
    for m,e,gz in((0,1.,0),(1.,1.,0),(.5,1.,0)):
        L1,_=woman('B',b,sit=True);L2,_=woman('D',d1);L2=[(q[0],q[1],q[2],q[3],'d'+q[4]) for q in L2]
        P=bg+L1+L2;d=render(P,CK,w=WP,h=HP,aon=11,aol=.3,edge=.02,pls=LK_);mm=None
        for who,kw in(('fskin',dict(brow=.6,gaze=.002)),('dfskin',dict(mouth=m,brow=.5,gaze=-.002))):
            # painter only knows the name fskin
            nm=list(d['names']);d['names']=['fskin' if n==who else ('_' if n in('fskin','dfskin') else n) for n in nm];paint(d,**dict(dict(o=1.,mouth=0.,bd=False),**kw),who='fskin');d['names']=nm
            if mm is None:mm,c=d['ovm'].copy(),d['ovc'].copy()
            else:k=d['ovm'];mm|=k;c[k]=d['ovc'][k]
        d['ovm'],d['ovc']=mm,c;q=lit(d,CK,'room');q['im'][~d['m']]=(12,8,20);q['cam']=1;pr=lambda *p:tuple(proj(CK,np.array([p],float),WP,HP)[0,:2]);q['pot']=pr(-.86,.10,-1.12);q['env']=pr(.12,-.12,.36);q['win']=[pr(-1,1.5,-1.41),pr(0,1.5,-1.41),pr(0,.67,-1.41),pr(-1,.67,-1.41)];q['mwin']=np.array(d['names']+[''])[d['pid']]=='win';o.append(q)
    dump('kitchen',o);return o[:1]
def bend_():
    """A gives B her arm: 8 steps together"""
    o=[];ry=24;A=rest('A',(-.27,.45),ry);A=hands_(A,L=((.20,.10,.24),(-.55,0,.8)));A=dict(A,twR=0.);B=rest('B',(.27,.42),ry-6);
    # A's right side is on the viewer's left; she offers the left arm, the bag moves to the right hand
    from pset import bag as bag_
    ela=poser(A)(np.array([[.325,.20,-.02]]),'h_skinc')[0]
    rel=(np.array(ela)-np.array(B['root'],float))@rot(*B['rroot']);B=hands_(B,R=(tuple(rel+np.array([0,.045,.02])),(-.5,-.15,.85)),L=((.13,.02,.20),(-.6,-.5,.5)))
    for i in range(8):
        q=i/8;a=14*math.sin(2*math.pi*q);bob=.010*abs(math.sin(2*math.pi*q));A_i=dict(A,shR=(a,0,14),root=(A['root'][0],A['root'][1]+bob,A['root'][2]),neck=(3,14,0));B_i=dict(B,root=(B['root'][0],B['root'][1]+bob,B['root'][2]),neck=(4,-18,0))
        L1,PA=woman('A',A_i,q,.75,extra=False);h=hpt(PA,'R');L1+=bag(h+np.array([0,-.02,0]));L2,PB=woman('B',B_i,q,.75);L=[(m,v,p,s,'a'+n) for m,v,p,s,n in L1]+L2
        d=render(L,CP,w=WP,h=HP,aon=10,aol=.3,edge=.02,pls=PLS);mm=None
        for who,kw in(('fskin',dict(brow=.3,gaze=-.002,mouth=.0)),('afskin',dict(brow=.4,gaze=.002,mouth=.25))):
            nm=list(d['names']);d['names']=['fskin' if n==who else ('_' if n in('fskin','afskin') else n) for n in nm];paint(d,**dict(dict(o=1.,bd=False),**kw),who='fskin');d['names']=nm
            if mm is None:mm,c=d['ovm'].copy(),d['ovc'].copy()
            else:k=d['ovm'];mm|=k;c[k]=d['ovc'][k]
        d['ovm'],d['ovc']=mm,c;u=lit(d,CP,'park');o.append(crop_(u))
    dump('arm',o);return o[:3]
if __name__=='__main__':
    R=[]
    for k in sys.argv[1:]:R+=dict(hook=bhook,walk=bwalk,lev=blev,sit=bsitB,libr=blibr,kit=bkit,arm=bend_)[k]()
    showim(R,'t/b2.png',2)
