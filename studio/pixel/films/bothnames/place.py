"""our clinic: mustard wall, cobalt chairs, people facing us"""
from geo import *
t0=time.time()
def dump(n,o):pickle.dump(o,open(A_+n+'.pkl','wb'));print(n,round(time.time()-t0,1),flush=True)
Q.update(must=hx('3a2006 5a340a 805010 a66e1a c48c2c daa742 eabd5e f4cf80 fae0a6 fef0ce ffffff'),cob=hx('060a2c 0c1448 142268 1e348c 2a4ab0 3a66d0 5486e4 78a6f0 a2c6f8 ccdffc f2f8ff'),
 mag=hx('2a0420 460a34 681248 8c1c5e b02c74 cc448a de68a2 ec90bc f6b8d4 fcdcea fff4fa'),plum=hx('140824 24103c 361a56 4a2672 60368e 784ca8 9268be ae8ad2 cab0e4 e4d6f2 f8f2fe'),
 grn=hx('04201a 083428 0e4c3a 16684e 208664 32a47e 52be98 7cd2b2 a8e4cc d2f4e6 f6fffb'),tz=hx('2c3444 465062 626e80 808c9c 9ca8b4 b6c0c8 cbd3d8 dde2e4 ecefee f8f9f6 ffffff'))
FZ=.10;ZW=-.62
def ch(x,ya=22):
    s,l=chair(0.,0.);R0=rot(0,ya-90,0);T=np.array([x,0,FZ]);f=lambda m:trimesh.Trimesh(np.asarray(m.vertices)@R0.T+T,m.faces,process=False);return f(s),f(l)
CX_=(-1.24,-.62,0.,.62,1.24)
def room(cam):
    P=[(BX(-2.6,2.6,FL-.09,FL,ZW,4.6),None,Q['tz'],'floor','floor'),(BX(-2.6,2.6,.06,2.6,ZW-.09,ZW),None,Q['must'],'wall','wall'),(BX(-2.6,2.6,FL,.06,ZW-.09,ZW),None,Q['cob'],'wall','dado'),(cat(BX(-2.6,2.6,.03,.09,ZW,ZW+.025),BX(-2.6,2.6,FL,FL+.10,ZW,ZW+.018)),None,Q['cream'],'x','rail')]
    for x in CX_:s,l=ch(x);P+=[(s,None,Q['cob'],'gloss','chair'),(l,None,Q['steel'],'gloss','legs')]
    P.append((cyl((-.62,1.02,ZW),(-.62,1.02,ZW+.05),.20,40),None,Q['steel'],'x','clock'));P.append((cyl((-.62,1.02,ZW+.05),(-.62,1.02,ZW+.053),.172,40),None,Q['white'],'flatc','cface'))
    # notice board with paper slips, wall lamp
    P.append((BX(.42,1.02,.66,1.10,ZW,ZW+.03),None,Q['wood'],'wood','board'))
    for i,(a,b,w,h,p) in enumerate(((.48,.90,.14,.15,'white'),(.66,.82,.12,.20,'mag'),(.82,.90,.14,.13,'mint'),(.50,.71,.13,.14,'mint'),(.82,.70,.15,.16,'white'))):P.append((BX(a,a+w,b,b+h,ZW+.03,ZW+.036),None,Q[p],'x','slip%d'%i))
    px,pz=1.02,-.36
    th=np.linspace(0,2*np.pi,28,endpoint=False);P.append((loft([np.stack([px+.42+q*np.sin(th),np.full(28,y),pz+q*np.cos(th)],1) for q,y in((.11,FL),(.15,FL+.28),(.165,FL+.28),(.165,FL+.33),(.14,FL+.33),(.13,FL+.29),(.001,FL+.29))]),None,Q['coral'],'x','pot'))
    return P
def seatrobe(P,pal='plum',hip=0.):
    """long dress bent over the seat"""
    m,v,_,_,_=robe(dict(),None,0.);v=np.asarray(v).copy();y0=-.02;s=np.clip(y0-v[:,1],0,None);u=np.linspace(0,1.1,500);thq=np.pi/2*.97*(ss_(u,.0,.12)-ss_(u,.40,.56));cy=np.r_[0,np.cumsum(-np.cos(thq[:-1]))*(u[1]-u[0])];cz=np.r_[0,np.cumsum(np.sin(thq[:-1]))*(u[1]-u[0])]
    T=np.interp(s,u,thq);C_y=np.interp(s,u,cy);C_z=np.interp(s,u,cz);k=s>0;z=v[:,2]+.015;z=np.where(k,z*(1-.30*np.sin(T)),z);x=v[:,0]*np.where(k,1-.10*np.sin(T),1)
    w=np.stack([x,np.where(k,y0+C_y+np.sin(T)*z,v[:,1]),np.where(k,C_z+np.cos(T)*z,z)-.015],1);W0=rot(*P.get('waist',(0,0,0)));ww=ss_(v[:,1],.03,.26)[:,None];j=np.array(J['waist']);w=w*(1-ww)+((w-j)@W0.T+j)*ww
    R0=rot(*P.get('rroot',(0,0,0)));return (trimesh.Trimesh(P.get('sc',1.)*(w@R0.T)+np.array(P.get('root',(0,0,0)),float),m.faces,process=False),v,Q[pal],'cloth','robe')
def woman(P,rb='plum',hj='mag',seat=True,ph=None):
    P=dict(dict(sc=.95,sx=.86),**P);return [pose('f_skin',P,SKM,'skin','fskin'),pose('f_hijab',P,Q[hj],'cloth','hijab'),armcut('h_skinc',P,SKM,'skin',lambda c:isarm(c)&(c[:,1]<.13)),armcut('m_slv',P,Q[rb],'cloth',lambda c:c[:,1]>-9),
        seatrobe(P,rb) if seat else (lambda q:(q[0],q[1],Q[rb],q[3],q[4]))(robe(P,ph,1. if ph is not None else 0.))]+([pose('h_boot',P,Q['shoe'],'x')] if seat else [])
def L_(d,amb=(1.0,.98,.96),g=1.0):o=LITE(d);o['im']=np.clip(d['im']*np.array(amb)*g,0,255).astype(np.uint8);return o
S0=dict(rroot=(0,22,0),hipL=(-88,0,-9),hipR=(-88,0,9),knL=(84,0,0),knR=(80,0,0),waist=(2,0,0),neck=(4,-10,0),shL=(-20,0,-10),shR=(-20,0,10),elL=(-30,0,-26),elR=(-30,0,26),tw=100)
def ms(x,**k):return dict(S0,root=(x,SEAT+.085,FZ-.02),sx=.95,**k) if not k else dict(dict(S0,root=(x,SEAT+.085,FZ-.02),sx=.95),**k)
def ws(x,**k):return dict(dict(S0,root=(x,SEAT+.10,FZ-.02),knL=(82,0,0),knR=(82,0,0),shL=(-20,0,-8),shR=(-20,0,8),elL=(-34,0,-34),elR=(-34,0,34)),**k)
WIDE=camera(0,9,158,(0,.10,0));MID=camera(0,9,235,(0,-.12,0))
Mn=lambda P,cam,**f:crop(L_(faceit(render(man(P,'grn','jean',skin=TAN),cam,aon=16),**f)))
Wn=lambda P,cam,**f:crop(L_(faceit(render(woman(P),cam,aon=16),who='fskin',**f)))
def man2(P,sh,tr,hr):
    q=man(P,sh,tr,hair=hr,skin=TAN if sh in('grn','cob','mint') else None);q[-1]=pose('g_tun',P,Q[sh],'cloth');return q
def crop_c(d,n):
    k=d['pid']==d['names'].index(n);y,x=np.nonzero(k);return (float(x.mean()),float(y.mean())) if len(x) else None
if __name__=='__main__':
    B=sys.argv[1:]
    if 'test' in B:
        a=render(room(WIDE),WIDE,aon=8,aol=.5);b=render(man(ms(0.),'grn','jean'),MID,aon=8);faceit(b);d=render(woman(ws(0.)),MID,aon=8);faceit(d,who='fskin');e=render(woman(dict(root=(0,-.05,0),rroot=(0,20,0)),seat=False),WIDE,aon=8);faceit(e,who='fskin')
        show([(q['im'],q['m']) for q in(a,b,d,e)],'/home/claude/px/vid/bothnames/t/p.png',1.6);print(time.time()-t0)
    def fold(P,cols,cen,yaw=0,tilt=0):
        o=[]
        for i,(c) in enumerate(cols):
            R1=rot(tilt,yaw,0);f=lambda m:trimesh.Trimesh(np.asarray(m.vertices)@R1.T+np.array(cen)+np.array([i*.10-.05,-.03*i,.02*i]),m.faces,process=False)
            o+=[(f(BX(-.12,.12,-.16,.16,-.010,.010)),None,Q[c],'x','fold%d'%i),(f(BX(-.09,.09,.02,.09,.0101,.013)),None,Q['cream'],'flatc','tab%d'%i)]
        return o
    if 'rooms' in B:
        o={}
        for n,cam in(('W',WIDE),('M',MID)):d=render(room(cam),cam,aon=28,aol=.5);im=d['im'];im[~d['m']]=(60,66,80);o[n]=im;o[n+'c']=proj(cam,[(-.62,1.02,ZW+.06)])[0]
        dump('rooms',o)
    if 'ppl' in B:
        o={}
        tap=lambda x,a,**k:ms(x,anR=(-a,0,0),knR=(80-a*.25,0,0),**k)
        o['manM']=[Mn(tap(.0,a,neck=(4+b,-10,0)),MID) for a,b in((0,0),(10,1),(18,2),(8,1))]+[Mn(ms(.0),MID,open_=0)]
        o['manT']=[Mn(ms(.0,waist=(-6,0,0),neck=(8,-14+c_,0),shL=(-16,0,-10),shR=(-16,0,10)),MID,mouth=0) for c_ in(0,20)]
        o['manU']=[Mn(ms(.0,neck=(lp(4,-14,k),lp(-10,-30,k),0),waist=(lp(2,-2,k),0,0)),MID) for k in(.3,.7,1)]
        o['manW']=[Mn(tap(.0,a),WIDE) for a in(0,10,18,8)]
        dump('man',o);o={}
        o['M']=[Wn(ws(.0,neck=(4+a,-10,0)),MID,open_=e) for a,e in((0,1),(2,1),(2,0))]
        o['U']=[Wn(ws(.0,neck=(lp(4,-12,k),lp(-10,-30,k),0)),MID) for k in(.3,.7,1)]
        o['W']=[Wn(ws(.0,neck=(4+a,-10,0)),WIDE) for a in(0,2)]
        o['turn']=[Wn(ws(.0,neck=(6,-10-28*k,0)),MID) for k in(.5,1)]
        dump('wom',o)
    if 'row' in B:
        LC=camera(0,7,118,(0,-.02,0));o=[]
        for sh,tr,hr,sx,sc in(('coral','jean','hairp',.95,1.),('grn','plum','hairp',.92,.97),('white','jean','steel',.97,.98),('mint','cob','hairp',.90,1.02),('cob','steel','hairp',.96,.96),('violet','jean','hairp',.93,1.)):
            f=[]
            for k in range(3):
                P=dict(root=(0,-.915*(1-sc),0),sx=sx,sc=sc,rroot=(0,8,0),shL=(2,0,-15-k),shR=(2,0,15+k),elL=(-14,0,-4),elR=(-14,0,4),neck=(2+k,-6+3*k,0));d=faceit(render(man2(dict(P,tw=70),sh,tr,hr),LC,w=110,h=250,aon=14),open_=0. if k==2 and 0 else 1.);f.append(crop(L_(d)))
            o.append(f)
        dump('row',o)
    if 'aunt' in B:
        AC=camera(0,8,205,(0,.08,0));o=[]
        for rb,hj,ry,g_ in(('scrub','ivory',38,1),('terra','leaf',6,0),('mint','violet',-34,1)):
            f=[]
            for k in range(4):
                a=(0,1,.5,.8)[k];P=dict(root=(0,-.05,0),rroot=(0,ry,0),neck=(10+4*a,-ry*.2,0),shR=(-34-14*a,0,14),elR=(-74+18*a,0,22),shL=(0,0,-14),elL=(-20,0,-20),tw=60);d=faceit(render(woman(P,rb,hj,seat=False),AC,aon=12),who='fskin',mouth=(0,1,.6,1)[k]);f.append(crop(L_(d)))
            o.append(f)
        dump('aunt',o)
    if 'nurse' in B:
        NC=camera(0,8,235,(0,.02,0));o=[]
        for i,(k,m) in enumerate(((0,0),(.12,0),(.25,.25),(.38,.55),(.38,.15),(.38,.42))):
            P=dict(root=(0,-.05,0),rroot=(0,-26,0),neck=(6-4*k,-6,0),shR=(-26-26*k,0,16),elR=(-62-18*k,0,36),shL=(-26-26*k,0,-16),elL=(-62-18*k,0,-36),tw=90);y=.24+.20*k
            d=faceit(render(woman(P,'white','cob',seat=False)+fold(P,('mag','grn'),(-.13-.03*k,y-.05,.34+.05*k),-26,-12),NC,aon=14),who='fskin',mouth=m);o.append(dict(crop(L_(d)),tabs=[crop_c(d,'tab%d'%j) for j in(0,1)]))
        dump('nurse',o)
